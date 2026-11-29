#!/usr/bin/env python3
"""rebuild.py (batching ablation, 27 Nov 2026): RESULTS.clean.tsv = collect.py run again over every measured cell
(every cx-bench17/build/bench17/batchabl-NAME that has its capacity windows and its counter files), so that every
line comes from the same version of collect.py. The cell's parameters are read from the tool's own run.json, not
from the plan files (plans are rewritten while the queue runs). RESULTS.tsv (appended by the driver) is left alone."""
import json, subprocess, sys
from pathlib import Path
A = Path('v11-wave/paper3/batchabl'); OUT = Path('cx-bench17/build/bench17')
cells = []
for d in OUT.glob('batchabl-*'):
    name = d.name[len('batchabl-'):]
    if name.startswith('dry') or not (d / 'capacity.json').exists() or not (A / 'counters' / f'{name}.perf.csv').exists():
        continue
    try:
        a = json.loads((d / 'run.json').read_text())
        g = a['arguments']; arm = a['arms'][0]['label']
        cells.append(((d / 'run.json').stat().st_mtime, [name, arm, str(g['server_cpus']), str(g['pipeline']), f"{float(g['set_share']):g}", str(g['connections'])]))
    except Exception as e:
        print(f'{name}: run.json not usable ({type(e).__name__})', file=sys.stderr)
cells.sort()
head = subprocess.run(['python3', str(A / 'collect.py'), '--header'], capture_output=True, text=True, check=True).stdout
lines = [head]; bad = []
for _, args in cells:
    r = subprocess.run(['python3', str(A / 'collect.py')] + args, capture_output=True, text=True)
    if r.returncode != 0 or '\tmed\t' not in r.stdout: bad.append(args[0])
    lines.append(r.stdout)
(A / 'RESULTS.clean.tsv.tmp').write_text(''.join(lines)); (A / 'RESULTS.clean.tsv.tmp').replace(A / 'RESULTS.clean.tsv')
print(f'{len(cells)} cells rebuilt, {len(bad)} without a median line {bad[:5]}')
