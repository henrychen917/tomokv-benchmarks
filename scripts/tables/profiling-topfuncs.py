#!/usr/bin/env python3
"""profiling-topfuncs.py [--top N]: which functions take most CPU, per server and profiling cell
(pipelines 1 and 32; GET, SET, MGET and MSET).
Source: the one profiled run of every PRF cell (campaign stages A-main = Redis, Dragonfly, Dragonfly classic loop,
Garnet; B-main = TomoKV 1.1 fused and split). Each has a perf record capture of the server CPUs (999 Hz for 20 s) at
tomobench-profiles/STAGE/RUN/attempt-001/self.data with the kernel symbols saved beside it. This script
runs `perf report` on each capture (read-only, one at a time) and writes
  tables/profiling-top-functions.tsv   stage, engine, tomokv_version, operation, pipeline, rank, percent, object, symbol
  tables/profiling-objects.tsv         the same split by object only (server binary, kernel, libc, ...)
Percentages are of all samples on the server CPUs during the capture, user and kernel together. Reports are cached in
results/.topfuncs-cache.json keyed by capture path."""
import glob, json, os, re, subprocess, sys
P = 'Projects'; S = P + '/cx-benchint/out/campaign-phases/stages/'; R = P + '/v11-wave/paper3/results/'; T = P + '/v11-wave/paper3/tables/'
TOP = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 15
CACHE = R + '.topfuncs-cache.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def head_tail(f, n=3_000_000):
    sz = os.path.getsize(f)
    with open(f, 'rb') as fh:
        head = fh.read(min(n, sz)).decode('utf-8', 'replace'); fh.seek(max(0, sz - 400_000)); tail = fh.read().decode('utf-8', 'replace')
    return head, tail
runs = []
for stage in ('A-main', 'B-main'):
    for pj in sorted(glob.glob(S + stage + '/*/attempt-*/profiles.json')):
        d = os.path.dirname(pj); rec = d + '/record.json'
        if not os.path.exists(rec): continue
        head, tail = head_tail(rec)
        if not re.search(r'"row": "PRF"', tail): continue
        e = re.search(r'"engine": \{\s*"engine": "([a-z0-9-]+)"', head); f = re.search(r'"facet": "([^"]+)"', head)
        if not e or not f: continue
        op = re.search(r'operation=([A-Z]+)', f.group(1)); pl = re.search(r'pipeline=(\d+)', f.group(1))
        root = json.load(open(pj)).get('root') or ''
        runs.append((stage, e.group(1), op.group(1) if op else '?', int(pl.group(1)) if pl else 0, root))
print(f'{len(runs)} profiled PRF runs', file=sys.stderr)
def report(root, sort):
    key = f'{root}|{sort}'
    if key in cache: return cache[key]
    data, ks = root + '/self.data', root + '/kallsyms'
    if not os.path.exists(data): cache[key] = None; return None
    cmd = ['nice', '-n', '19', 'perf', 'report', '-i', data, '--stdio', '--no-children', '--sort', sort]
    if os.path.exists(ks): cmd.append('--kallsyms=' + ks)
    try: out = subprocess.run(cmd, capture_output=True, text=True, timeout=600).stdout
    except Exception: out = ''
    rows = []
    for line in out.splitlines():
        if not line.strip() or line.lstrip().startswith('#'): continue
        m = re.match(r'\s*([0-9.]+)%\s+(.*)$', line)
        if m: rows.append((float(m.group(1)), re.sub(r'(\s+-)+$', '', re.sub(r'\s+', ' ', m.group(2).strip()))))
    cache[key] = rows[:60]
    json.dump(cache, open(CACHE + '.tmp', 'w')); os.replace(CACHE + '.tmp', CACHE)
    return cache[key]
ENG = ['redis', 'dragonfly', 'dragonfly-classic', 'garnet', 'tomokv-1s', 'tomokv-2s']
runs.sort(key=lambda r: (['GET', 'SET', 'MGET', 'MSET'].index(r[2]) if r[2] in ('GET', 'SET', 'MGET', 'MSET') else 9, r[3], ENG.index(r[1]) if r[1] in ENG else 9))
with open(T + 'profiling-top-functions.tsv.tmp', 'w') as ft, open(T + 'profiling-objects.tsv.tmp', 'w') as fo:
    ft.write('stage\tengine\ttomokv_version\toperation\tpipeline\trank\tpercent\tobject\tsymbol\n')
    fo.write('stage\tengine\ttomokv_version\toperation\tpipeline\trank\tpercent\tobject\n')
    for stage, eng, op, pl, root in runs:
        ver = '1.1' if eng.startswith('tomokv') else ''
        clean = lambda rs: [(p, re.sub(r'(\s+-)+$', '', x)) for p, x in rs]
        sym = clean(report(root, 'dso,symbol') or []); obj = clean(report(root, 'dso') or [])
        for i, (pct, rest) in enumerate(sym[:TOP], 1):
            m = re.match(r'(\S+)\s+\[(.)\]\s+(.*)$', rest)
            o, s = (m.group(1), ('kernel: ' if m.group(2) == 'k' else '') + m.group(3)) if m else ('', rest)
            ft.write(f'{stage}\t{eng}\t{ver}\t{op}\t{pl}\t{i}\t{pct:.2f}\t{o}\t{s[:160]}\n')
        for i, (pct, rest) in enumerate(obj[:8], 1):
            fo.write(f'{stage}\t{eng}\t{ver}\t{op}\t{pl}\t{i}\t{pct:.2f}\t{rest[:80]}\n')
        print(f'{eng:18} {op:4} P{pl:<2} {len(sym):3} symbols; top: ' + (f'{sym[0][0]:.1f}% {sym[0][1][:70]}' if sym else 'NO REPORT'), file=sys.stderr)
os.replace(T + 'profiling-top-functions.tsv.tmp', T + 'profiling-top-functions.tsv'); os.replace(T + 'profiling-objects.tsv.tmp', T + 'profiling-objects.tsv')
print(f'wrote {T}profiling-top-functions.tsv and profiling-objects.tsv', file=sys.stderr)
