#!/usr/bin/env python3
"""make-arms.py (batching ablation, 27 Nov 2026): writes arms/ARM.json (a one-arm list for the standalone
tool) for every arm of the ablation, and arms.tsv (arm, what it is, binary, sha256, settings). Variant binaries come
from variants.tsv (build-variants.sh); `base` is the paper binary of TomoKV 1.1.2."""
import csv, hashlib, json
from pathlib import Path
A = Path('v11-wave/paper3/batchabl')
BASE = 'v11-wave/paper3/bin/tomokv-v1.1.2-d4f59f32'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(BASE) == 'd4f59f3262e57f9811fa0815193f5ae8e182a87747e9858d1bb82133d300c2f7'
var = {}
for line in (A / 'variants.tsv').read_text().splitlines():
    f = line.split('\t')
    if len(f) >= 5 and f[3] != 'BUILD-FAILED':
        assert sha(f[4]) == f[3], f[0]
        var[f[0]] = (f[4], f[3], f[1], f[2])
WB0 = {'policy': 0, 'small_pipe': 16, 'complete_visits': 3}
WBMAX = {'policy': 1, 'small_pipe': 64, 'complete_visits': 0}
arms = {}   # arm -> (description, dict)
def tomo(label, what, binary=BASE, digest=None, **kw):
    d = dict(label=label, binary=binary, sha256=digest or sha(binary), read_local=kw.pop('read_local', 0), reorder=0, extra_args=kw.pop('extra', []), capacity=True)
    d.update(kw); arms[label] = (what, d)
tomo('base', 'TomoKV 1.1.2 as released: parse quantum 32, execute quantum 32, composite write-back rule, io_uring')
tomo('wb0', 'write-back never waits (--wb-policy 0): every visit sends the replies that are done', wb=WB0)
tomo('wbmax', 'write-back waits for the whole pipeline up to 64 deep, no visit limit (--wb-small-pipe 64 --wb-complete-visits 0)', wb=WBMAX)
tomo('epoll', 'network engine epoll: one recv and one send system call per connection service', net_io='epoll')
tomo('rl', 'local reads on (--read-local 1), io_uring', read_local=1)
tomo('rlepoll', 'local reads on (--read-local 1) and network engine epoll', read_local=1, net_io='epoll')
tomo('epollwb0', 'epoll and write-back never waits', net_io='epoll', wb=WB0)
tomo('zc1', 'every GET value borrowed instead of copied (--zc-min 1): at most 16 pieces = about 5 replies per send', extra=['--zc-min', '1'])
tomo('zc1wb0', 'every GET value borrowed instead of copied (--zc-min 1) and write-back never waits', extra=['--zc-min', '1'], wb=WB0)
for name, (path, digest, i, e) in sorted(var.items()):
    if name == 'ctl':
        continue
    if i == '-':   # a mutant of build-mutant.sh: its description is in mutations/NAME.json
        what = json.loads((A / 'mutations' / f'{name}.json').read_text())['what'] + ' (build variant)'
        if name == 'wbi':
            tomo('wbi', what, path, digest, net_io='epoll')
            tomo('wbizc1', what + '; and every GET value borrowed instead of copied (--zc-min 1)', path, digest, net_io='epoll', extra=['--zc-min', '1'])
            continue
        if name.startswith('ev'):
            tomo(name, what, path, digest, net_io='epoll')
        else:
            tomo(name, what, path, digest)
        if name == 'cb64k':
            tomo('cb64krl', what + '; with local reads on (--read-local 1)', path, digest, read_local=1)
        if name in ('cq8', 'cq16'):
            tomo(name + 'rl', what + '; with local reads on (--read-local 1)', path, digest, read_local=1)
        if name == 'wbw1':
            tomo('wbw1wb0', what + '; and write-back never waits', path, digest, wb=WB0)
            tomo('wbw1epoll', what + '; with epoll (one synchronous send per reply)', path, digest, net_io='epoll')
            tomo('wbw1zc1', what + '; and every GET value borrowed instead of copied (--zc-min 1): zero copy, one reply per send', path, digest, extra=['--zc-min', '1'])
        continue
    what = (f'parse quantum {i} and execute quantum {e} (build variant)' if i == e else f'parse quantum {i}, execute quantum {e} (build variant)')
    tomo(name, what, path, digest)
    if name in ('w1', 'w4'):
        tomo(name + 'wb0', what + ' and write-back never waits', path, digest, wb=WB0)
    if name == 'w1':
        tomo('w1epollwb0', what + ', epoll, write-back never waits', path, digest, net_io='epoll', wb=WB0)
# split mode (2s) at explicit IO:executor splits on the released binary (needs the standalone tool's split-mode arms)
for io in (4, 14, 16, 18, 20, 24, 28):
    d = dict(label=f's2r{io}', engine='tomokv-2s', ratio=[io, 32 - io], binary=BASE, sha256=sha(BASE), reorder=0, extra_args=[], capacity=True)
    arms[f's2r{io}'] = (f'split mode (2s), IO:executor {io}:{32 - io} on 32 server CPUs', d)
for e, what in (('dragonfly', 'Dragonfly (campaign pin), io_uring proactors'), ('garnet', 'Garnet (campaign pin)'), ('redis', 'Redis (campaign pin, io-threads as calibrated)')):
    arms[e] = (what, dict(label=e, engine=e, capacity=True, reorder=0, extra_args=[]))
(A / 'arms').mkdir(exist_ok=True)
with open(A / 'arms.tsv', 'w') as out:
    out.write('arm\twhat\tbinary\tsha256\tsettings\n')
    for label, (what, d) in arms.items():
        f = A / 'arms' / f'{label}.json'; text = json.dumps([d]) + '\n'
        if not f.exists() or f.read_text() != text:
            f.write_text(text)
        settings = ' '.join(filter(None, [f"wb={d['wb']['policy']}/{d['wb']['small_pipe']}/{d['wb']['complete_visits']}" if 'wb' in d else '', f"net_io={d['net_io']}" if 'net_io' in d else '', ' '.join(d['extra_args'])]))
        out.write(f"{label}\t{what}\t{d.get('binary', 'campaign pin')}\t{d.get('sha256', '')}\t{settings}\n")
print(len(arms), 'arms:', ' '.join(arms))
