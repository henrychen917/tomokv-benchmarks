#!/usr/bin/env python3
"""check-variants.py BINARY... (batching ablation, 27 Nov 2026): functional check of each binary before the measurement
window. Boots it in fused mode on loopback (CPUs 100-107, port 28110), sends from 4 connections a pipeline of 300
commands each (SET k v / GET k interleaved, written in ONE send, plus an MSET/MGET pair) and checks every reply and its
order; then stops the server by its pid. Prints one line per binary."""
import os, signal, socket, subprocess, sys, tempfile, time
PORT = 28110
def resp(*a):
    return b''.join([b'*%d\r\n' % len(a)] + [b'$%d\r\n%s\r\n' % (len(x), x) for x in a])
def read_reply(f):
    line = f.readline()
    if not line: raise EOFError
    t, rest = line[:1], line[1:-2]
    if t in (b'+', b'-', b':'): return t + rest
    if t == b'$':
        n = int(rest)
        if n < 0: return None
        data = f.read(n + 2); return data[:-2]
    if t == b'*':
        return [read_reply(f) for _ in range(int(rest))]
    raise ValueError(line)
for binary in sys.argv[1:]:
    d = tempfile.mkdtemp(prefix='abl-check-', dir=os.environ.get('TMPDIR', '/tmp'))
    p = subprocess.Popen(['taskset', '-c', '100-107', binary, '--port', str(PORT), '--bind', '127.0.0.1', '--thread-mode', '1s',
                          '--read-local', '0', '--reorder', '0', '--atomic', '1', '--save', '', '--appendonly', 'no', '--dir', d, '--databases', '1'] + os.environ.get('ABL_EXTRA', '').split(),
                         stdout=open(d + '/server.log', 'w'), stderr=subprocess.STDOUT, env=dict(os.environ, LC_ALL='C'))
    ok = True; note = ''
    try:
        for _ in range(100):
            try:
                socket.create_connection(('127.0.0.1', PORT), timeout=0.2).close(); break
            except OSError:
                time.sleep(0.1)
        else:
            raise RuntimeError('no listener after 10 s')
        conns = [socket.create_connection(('127.0.0.1', PORT), timeout=10) for _ in range(4)]
        expect = []
        for ci, s in enumerate(conns):
            buf = []; exp = []
            for i in range(150):
                k = b'c%d-k%d' % (ci, i); v = (b'v%d-%d-' % (ci, i)) * 20
                buf.append(resp(b'SET', k, v)); exp.append(b'+OK')
                buf.append(resp(b'GET', k)); exp.append(v)
            buf.append(resp(b'MSET', b'c%d-a' % ci, b'1', b'c%d-b' % ci, b'2')); exp.append(b'+OK')
            buf.append(resp(b'MGET', b'c%d-a' % ci, b'c%d-b' % ci, b'c%d-none' % ci)); exp.append([b'1', b'2', None])
            s.sendall(b''.join(buf)); expect.append(exp)
        n = 0
        for s, exp in zip(conns, expect):
            f = s.makefile('rb')
            for want in exp:
                got = read_reply(f); n += 1
                if got != want:
                    ok = False; note = f'reply {n}: got {str(got)[:40]} want {str(want)[:40]}'; break
            s.close()
        c = socket.create_connection(('127.0.0.1', PORT), timeout=5); f = c.makefile('rb')
        c.sendall(resp(b'INFO', b'server')); info = read_reply(f).decode()
        ver = [l for l in info.splitlines() if l.startswith(('redis_version', 'tomokv_version', 'multiplexing_api', 'redis_git_sha1'))]
        c.close()
        note = note or f'{n} replies in order; ' + ' '.join(ver)
    except Exception as e:
        ok = False; note = f'{type(e).__name__}: {e}'
    finally:
        p.send_signal(signal.SIGTERM)
        try: rc = p.wait(timeout=15)
        except subprocess.TimeoutExpired:
            p.kill(); rc = 'killed'
    print(f"{'ok  ' if ok and rc == 0 else 'FAIL'} {os.path.basename(binary)} exit={rc} | {note}")
