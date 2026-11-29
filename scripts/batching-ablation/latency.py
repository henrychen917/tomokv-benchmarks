#!/usr/bin/env python3
"""latency.py [NAME ...] (batching ablation, 27 Nov 2026).
Reads the latency the standalone tool recorded for each cell (cx-bench17/build/bench17/batchabl-NAME) and prints
tab-separated lines, one per window:
  open-loop windows (measure-*): offered rate, latency FROM THE INTENDED SEND TIME (p50, p99, p99.9, p99.99 in
      microseconds); every ablation cell has one at 50% of the arm's own capacity (5 s), the latency cells have
      20 s windows at fixed absolute rates;
  closed-loop capacity windows (capacity-*): latency from send at saturation (median of the three windows).
Without arguments: every batchabl-* directory, written to LATENCY.tsv. With names: those cells, to stdout."""
import json, re, statistics, sys
from pathlib import Path
OUT = Path('cx-bench17/build/bench17'); A = Path('v11-wave/paper3/batchabl')
HEAD = ['name', 'kind', 'load', 'offered_mops', 'achieved_mops', 'p50_us', 'p99_us', 'p999_us', 'p9999_us', 'status', 'timing_valid', 'bad_window', 'windows']
def one(name):
    d = OUT / f'batchabl-{name}'; rows = []
    for rp in sorted(d.glob('measure-*-rep*/record.json')):
        try:
            r = json.loads(rp.read_text()); cls = r['metrics']['classes']
        except (ValueError, KeyError):
            continue                                  # a window that is being written or that failed before measuring
        if not cls:
            continue
        # all classes together when the cell is a mix: use the class with most samples
        c = max(cls.values(), key=lambda v: v.get('latency_from_intended', {}).get('n', 0))
        L = c['latency_from_intended']
        load = r.get('load'); off = r.get('offered_rate_ops_s') or 0
        tag = f'{load:g}%' if isinstance(load, (int, float)) and load <= 100 and not re.search(r'-r\d', rp.parent.name.split('-rep')[0]) else 'rate'
        m = re.search(r'-(u\d+|r\d+)-', rp.parent.name); tag = ('rate' if m and m.group(1).startswith('r') else tag)
        rows.append([name, 'open', tag, f'{off / 1e6:.4f}', f"{r['metrics'].get('q_ops_s', 0) / 1e6:.4f}", f"{L['p50_us']:.1f}", f"{L['p99_us']:.1f}", f"{L['p999_us']:.1f}",
                     f"{L['p9999_us']:.1f}", str(r.get('status')), str(r.get('timing_valid')), str((r.get('bad_window') or {}).get('bad')), '1'])
    caps = []
    for rp in sorted(d.glob('capacity-*-rep*/record.json')):
        try:
            r = json.loads(rp.read_text()); cls = r['metrics']['classes']
        except (ValueError, KeyError):
            continue
        if not cls:
            continue
        c = max(cls.values(), key=lambda v: v.get('latency_from_send', {}).get('n', 0))
        caps.append((r['metrics']['q_ops_s'], c['latency_from_send'], r.get('status')))
    if caps:
        med = lambda k: statistics.median(x[1][k] for x in caps)
        rows.append([name, 'closed', 'saturation', '', f'{statistics.median(x[0] for x in caps) / 1e6:.4f}', f"{med('p50_us'):.1f}", f"{med('p99_us'):.1f}", f"{med('p999_us'):.1f}",
                     f"{med('p9999_us'):.1f}", '/'.join(sorted({str(x[2]) for x in caps})), '', '', str(len(caps))])
    return rows
names = sys.argv[1:]
if names:
    for n in names:
        for r in one(n): print('\t'.join(r))
else:
    allrows = []
    for d in sorted(OUT.glob('batchabl-*')):
        n = d.name[len('batchabl-'):]
        if n.startswith('dry'): continue
        allrows += one(n)
    with open(A / 'LATENCY.tsv.tmp', 'w') as o:
        o.write('\t'.join(HEAD) + '\n')
        for r in allrows: o.write('\t'.join(r) + '\n')
    (A / 'LATENCY.tsv.tmp').replace(A / 'LATENCY.tsv')
    print(f'{len(allrows)} latency lines for {len({r[0] for r in allrows})} cells -> {A / "LATENCY.tsv"}')
