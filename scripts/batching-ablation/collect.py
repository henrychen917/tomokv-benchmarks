#!/usr/bin/env python3
"""collect.py NAME ARM SERVER_CPUS PIPELINE SET_SHARE CONNECTIONS (batching ablation, 27 Nov 2026).

Joins one invocation of the standalone tool (cx-bench17/build/bench17/batchabl-NAME: three closed-loop whole-pipeline
windows of 20 s, a fresh server each) with the counters the driver recorded around it (counters/NAME.perf.csv:
`perf stat -a -C SERVER_CPUS -I 1000`; counters/NAME.sys.tsv: interrupts and busy time of the same CPUs, once per
second). Each window is placed on the wall clock by the generator's own arrival_end_unix_ns; the counters are taken
from the seconds that lie wholly inside [start + 1.5 s, end - 1.5 s] and divided by the request rate of the same span.

System calls are counted without tracing: ex_ret_brn_far (retired far control transfers, AMD) counts one for every
SYSCALL, SYSRET, interrupt or exception delivery and IRET; so syscalls = far/2 - interrupts - page faults (validated on
this machine: 1,000,000 getppid calls read 1,001,390; a syscall-free loop read its timer ticks).

Prints tab-separated lines: one per window and one median line (rep = med). With --header prints the header only."""
import json, re, statistics, sys
from pathlib import Path

COLS = ['name', 'arm', 'engine', 'server_cpus', 'pipeline', 'set_share', 'connections', 'rep', 'mops', 'limit',
        'generator_busy_pct', 'server_busy_pct', 'instr_user_per_req', 'instr_kernel_per_req', 'cycles_user_per_req',
        'cycles_kernel_per_req', 'ipc', 'syscalls_per_req', 'req_per_syscall', 'interrupts_per_req',
        'ctx_switches_per_1000_req', 'replies_per_send_since_boot', 'req_per_enter_since_boot', 'wb_reasons_since_boot',
        'counter_seconds', 'counter_running_pct_min']
if len(sys.argv) > 1 and sys.argv[1] == '--header':
    print('\t'.join(COLS)); sys.exit(0)

name, arm, scpus, pipe, share, conns = sys.argv[1:7]
P = Path('Projects'); A = P / 'v11-wave/paper3/batchabl'; OUT = P / 'cx-bench17/build/bench17' / f'batchabl-{name}'

def ncpus(text):
    n = 0
    for part in text.split(','):
        lo, _, hi = part.partition('-'); n += int(hi or lo) - int(lo) + 1
    return n

t0 = float((A / 'counters' / f'{name}.t0').read_text().strip())
bins = []                       # (start, end, {event: count}, min running pct)
cur = None; prev = 0.0
for line in (A / 'counters' / f'{name}.perf.csv').read_text().splitlines():
    f = line.split(',')
    if len(f) < 6 or line.startswith('#'):
        continue
    try:
        ts = float(f[0])
    except ValueError:
        continue
    if cur is None or ts != cur[0]:
        if cur is not None:
            bins.append((t0 + prev, t0 + cur[0], cur[1], cur[2])); prev = cur[0]
        cur = [ts, {}, 100.0]
    try:
        cur[1][f[3]] = float(f[1]); cur[2] = min(cur[2], float(f[5] or 100))
    except ValueError:
        cur[1][f[3]] = float('nan')
if cur is not None:
    bins.append((t0 + prev, t0 + cur[0], cur[1], cur[2]))
sysrows = [tuple(map(int, l.split('\t'))) for l in (A / 'counters' / f'{name}.sys.tsv').read_text().splitlines() if l.strip()]

def at(t_ns, col):              # linear interpolation of a cumulative column
    for (a, b) in zip(sysrows, sysrows[1:]):
        if a[0] <= t_ns <= b[0]:
            w = (t_ns - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0
            return a[col] + w * (b[col] - a[col])
    return None

rows = []
records = sorted(OUT.glob('capacity-*-rep*/record.json'))
for rp in records:
    d = rp.parent
    rec = json.loads(rp.read_text())
    m = re.search(r'-rep(\d+)$', d.name); rep = m.group(1) if m else '?'
    res = json.loads((d / 'measure.RESULT.json').read_text())
    dur = float(rec['case']['duration_s']); end = res['arrival_end_unix_ns'] / 1e9; start = end - dur
    lo, hi = start + 1.5, end - 1.5
    sel = [b for b in bins if b[0] >= lo and b[1] <= hi]
    secs = sum(b[1] - b[0] for b in sel)
    wins = [w for w in rec['metrics']['windows'] if 2 <= w['t_s'] < dur - 2]
    rate = statistics.mean(w['completed'] for w in wins) if wins else float('nan')
    ev = {}
    for b in sel:
        for k, v in b[2].items():
            ev[k] = ev.get(k, 0.0) + v
    per = lambda k: (ev.get(k, float('nan')) / secs) / rate if secs and rate else float('nan')
    irq0, irq1 = at(int(lo * 1e9), 1), at(int(hi * 1e9), 1)
    b0, b1, j0, j1 = at(int(lo * 1e9), 2), at(int(hi * 1e9), 2), at(int(lo * 1e9), 3), at(int(hi * 1e9), 3)
    irq = ((irq1 - irq0) / (hi - lo)) / rate if None not in (irq0, irq1) and rate else float('nan')
    busy = 100.0 * (b1 - b0) / (j1 - j0) if None not in (b0, b1, j0, j1) and j1 > j0 else float('nan')
    sysc = per('ex_ret_brn_far') / 2 - irq - per('page-faults')
    iu, ik, cu, ck = per('instructions:u'), per('instructions:k'), per('cycles:u'), per('cycles:k')
    boot_send = boot_enter = float('nan'); reasons = ''
    log = d / 'server.log'
    if log.exists():
        text = log.read_text(errors='replace')
        # sends=COMPLETED/SUBMITTED: with borrowed (zero-copy) replies one logical send continues in windows of 16
        # pieces, so the SUBMITTED count is the number of send operations (fixed 27 Nov 14:45; equal for copied replies)
        w = re.search(r'^wb: retired=(\d+) .*? sends=(\d+)/(\d+)', text, re.M)
        if w and int(w.group(3)):
            boot_send = int(w.group(1)) / int(w.group(3))
        enters = sum(int(x) for x in re.findall(r'^t\d+ exec\w+ .*?io_enters=(\d+)', text, re.M))
        if w and enters:
            boot_enter = int(w.group(1)) / enters
    diag = d / 'post-window-diagnostics.json'
    if diag.exists():
        c = json.loads(diag.read_text()).get('counters', {})
        served = {k[len('wb_served_'):]: int(v) for k, v in c.items() if k.startswith('wb_served_') and str(v).isdigit() and int(v)}
        tot = sum(served.values())
        if tot:
            reasons = ' '.join(f'{k}:{100 * v / tot:.0f}%' for k, v in sorted(served.items(), key=lambda kv: -kv[1]))
    gen = rec['metrics'].get('generator', {}).get('cpu_busy_pct', float('nan'))
    limit = rec.get('validity', '?')
    lab = rec.get('labels', {})
    if lab.get('wire_limited'): limit = 'LINE'
    if lab.get('client_limited'): limit = 'CLIENT'
    rows.append([rec['metrics']['q_ops_s'] / 1e6, limit, gen, busy, iu, ik, cu, ck, (iu + ik) / (cu + ck) if cu + ck else float('nan'),
                 sysc, 1 / sysc if sysc and sysc > 0 else float('nan'), irq, 1000 * per('context-switches'), boot_send, boot_enter,
                 reasons, secs, min((b[3] for b in sel), default=float('nan')), rep, rec['engine']['engine']])

def fmt(v):
    if isinstance(v, str): return v
    if v != v: return ''
    return f'{v:.4f}' if abs(v) < 100 else f'{v:.1f}'

if not rows:
    print('\t'.join([name, arm, '?', str(ncpus(scpus)), pipe, share, conns, 'none'] + [''] * (len(COLS) - 8))); sys.exit(1)
for r in rows:
    print('\t'.join([name, arm, r[19], str(ncpus(scpus)), pipe, share, conns, r[18]] + [fmt(x) for x in r[:18]]))
med = []
for i in range(18):
    vals = [r[i] for r in rows]
    if isinstance(vals[0], str):
        med.append('/'.join(sorted(set(vals))) if i == 1 else vals[len(vals) // 2])
    else:
        ok = [v for v in vals if v == v]
        med.append(statistics.median(ok) if ok else float('nan'))
print('\t'.join([name, arm, rows[0][19], str(ncpus(scpus)), pipe, share, conns, 'med'] + [fmt(x) for x in med]))
