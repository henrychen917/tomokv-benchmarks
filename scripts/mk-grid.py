#!/usr/bin/env python3
"""mk-grid.py TOMOKV_BINARY OUTDIR (mainline ops, 3 Dec 2026; owner: "go full grid", "rerun 32c for only our server").

Writes the overnight throughput grid for the paper as quickab plans, one file per repeat so every cell gets a first run
before any cell gets a second:
  grid-r1.tsv, grid-r2.tsv, grid-r3.tsv   network, 1,024 connections, 256-byte values
    cores 16, 32, 64, 8, 48 (in that order) x depth 1, 4, 8, 16, 32 x mixes get, set, 1:1, 9:1
    TomoKV 1.1.6: io_uring and epoll x ReadLocal off/on (ReadLocal skipped for SET only)
    Garnet, Dragonfly, Dragonfly classic, Redis: every cell except 32 cores (November's 5-run campaign cells are reused),
    plus Dragonfly classic at 32 cores depth 8 (missing in November) and one 32-core depth-16 1:1 spot check each for
    Redis and Dragonfly classic (repeat 1 only)
    engine order rotates by repeat
  conn-r{1,2,3}.tsv    16 cores, 1:1, connections 64/256/1,024/4,096 x depth 1 and 16, all configurations, network
  budget-r{1,2,3}.tsv  16 cores, 1:1, fixed 1,024 outstanding: 1,024x1, 256x4, 64x16, 32x32, all configurations, network
  value-r{1,2,3}.tsv   16 cores, 1:1, depth 1 and 16, loopback, all configurations (the value size is a run-level quickab
                       option: the chain runs this plan once per size 32, 256, 1024, 4096 into separate run dirs)
"""
import sys
from pathlib import Path

tomokv, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
TF = '--wb-policy 2 --wb-small-pipe 64'
TOMO = [('tkur0', TF), ('tkur1', TF + ' --read-local 1'), ('tkep0', TF + ' --net-io epoll'),
        ('tkep1', TF + ' --net-io epoll --read-local 1')]
COMP = ['garnet', 'dragonfly', 'dragonfly-classic', 'redis']
CORES = [16, 32, 64, 8, 48]
DEPTHS = [1, 4, 8, 16, 32]
MIXES = ['get', 'set', '1:1', '9:1']
MIXTAG = {'get': 'g', 'set': 's', '1:1': '11', '9:1': '91'}


def arms(rep):
    a = [(name, tomokv, fl) for name, fl in TOMO] + [(e, f'engine:{e}', '-') for e in COMP]
    k = (rep - 1) % len(a)
    return a[k:] + a[:k]


def row(tag, mode, cores, mix, depth, conns, arm, binary, flags, rep):
    m = 'n' if mode == 'net' else 'l'
    name = f'{tag}-{m}{cores}p{depth}c{conns}x{MIXTAG[mix]}-{arm}-{rep}'
    return f'{name}\t{binary}\t{mode}\t0-{cores - 1}\tclosed\t{mix}\t{depth}\t{conns}\t-\t{flags}\t-\n'


def write(path, header, rows):
    path.write_text(header + ''.join(rows))
    return len(rows)


total = 0
for rep in (1, 2, 3):
    rows = []
    for cores in CORES:
        for depth in DEPTHS:
            for mix in MIXES:
                for arm, binary, flags in arms(rep):
                    is_tomo = arm.startswith('tk')
                    if is_tomo and mix == 'set' and arm.endswith('1'):
                        continue  # ReadLocal has no effect on SET only
                    if not is_tomo and cores == 32:
                        gap = arm == 'dragonfly-classic' and depth == 8
                        spot = rep == 1 and arm in ('redis', 'dragonfly-classic') and depth == 16 and mix == '1:1'
                        if not (gap or spot):
                            continue  # November campaign cell reused
                    rows.append(row('gr', 'net', cores, mix, depth, 1024, arm, binary, flags, rep))
    total += write(out / f'grid-r{rep}.tsv', f'# grid repeat {rep} (mainline 3 Dec): network, 1,024 connections, 256-byte values\n', rows)
    rows = []
    for depth in (1, 16):
        for conns in (64, 256, 1024, 4096):
            for arm, binary, flags in arms(rep):
                rows.append(row('cn', 'net', 16, '1:1', depth, conns, arm, binary, flags, rep))
    total += write(out / f'conn-r{rep}.tsv', f'# connection sweep repeat {rep}: 16 cores, 1:1, network\n', rows)
    rows = []
    for conns, depth in ((1024, 1), (256, 4), (64, 16), (32, 32)):
        for arm, binary, flags in arms(rep):
            rows.append(row('bu', 'net', 16, '1:1', depth, conns, arm, binary, flags, rep))
    total += write(out / f'budget-r{rep}.tsv', f'# fixed 1,024-outstanding budget repeat {rep}: 16 cores, 1:1, network\n', rows)
    rows = []
    for depth in (1, 16):
        for arm, binary, flags in arms(rep):
            rows.append(row('va', 'loop', 16, '1:1', depth, 1024, arm, binary, flags, rep))
    total += write(out / f'value-r{rep}.tsv', f'# value-size plan repeat {rep}: 16 cores, 1:1, loopback (run once per size)\n', rows)
# Profiled pass (owner 3 Dec: profile every grid cell, ~5.5-6.5 h; run with quickab --profile flat,c2c; profiled rows
# are explanation, never throughput results): every grid cell once, including the competitors at 32 cores, whose
# throughput comes from November but whose profiles do not exist.
rows = []
for cores in CORES:
    for depth in DEPTHS:
        for mix in MIXES:
            for arm, binary, flags in arms(1):
                if arm.startswith('tk') and mix == 'set' and arm.endswith('1'):
                    continue
                rows.append(row('pf', 'net', cores, mix, depth, 1024, arm, binary, flags, 1))
total += write(out / 'prof.tsv', '# profiled pass (run with --profile flat,c2c): every grid cell, network, 1,024 connections\n', rows)
print(total, 'rows written to', out)
for p in sorted(out.glob('*.tsv')):
    print(f'  {p.name}: {sum(1 for l in p.read_text().splitlines() if l and not l.startswith("#"))}')
