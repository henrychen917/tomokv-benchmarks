#!/usr/bin/env python3
"""summarize.py [--write] (batching ablation, 27 Nov 2026): reads RESULTS.tsv (collect.py) and
LATENCY.tsv (latency.py, refreshed here) and prints the ablation as plain-text tables: per network, server CPUs,
operation and pipeline depth, every arm measured in that cell with its rate, its rate relative to the released build
(`base`) in the same cell, instructions per request (user + kernel), cycles per request, system calls per request,
replies per send, and latency (open loop at half of the arm's own capacity, from the intended send time).
--write also writes tables/batching-ablation.tsv (one line per cell and arm; medians of three windows with the min
and max of the rate) and tables/batching-ablation-latency.tsv (the latency cells at fixed absolute rates)."""
import csv, re, subprocess, sys
from collections import defaultdict
from pathlib import Path
A = Path('v11-wave/paper3/batchabl'); T = Path('v11-wave/paper3/tables')
subprocess.run(['python3', str(A / 'latency.py')], check=True, stdout=subprocess.DEVNULL)
subprocess.run(['python3', str(A / 'rebuild.py')], check=True, stdout=subprocess.DEVNULL)
rows = list(csv.DictReader(open(A / 'RESULTS.clean.tsv'), delimiter='\t'))
arms = {r['arm']: r for r in csv.DictReader(open(A / 'arms.tsv'), delimiter='\t')}
lat = defaultdict(dict)
for r in csv.DictReader(open(A / 'LATENCY.tsv'), delimiter='\t'):
    # an open-loop window counts only if the tool accepted it: sustained and send timing valid (at most 1% of the
    # sends more than 10 microseconds late); flagged windows are listed in LATENCY.tsv but not quoted
    if r['kind'] == 'open' and r['load'].endswith('%'):
        if r['status'] == 'sustained' and r['timing_valid'] == 'True': lat[r['name']]['half'] = r
        else: lat[r['name']]['half_flagged'] = r
    if r['kind'] == 'closed': lat[r['name']]['sat'] = r
OPS = {'0': 'GET', '100': 'SET', '10': 'GET:SET 9:1', '50': 'GET:SET 1:1'}
cells = defaultdict(dict)
for r in rows:
    if not r.get('mops'):
        continue
    net = 'loopback' if r['name'].startswith('lo') else 'network'
    key = (net, int(r['server_cpus']), OPS.get(r['set_share'], f"SET {r['set_share']}%"), int(r['pipeline']), int(r['connections']))
    slot = cells[key].setdefault(r['name'], {'reps': []})
    if r['rep'] == 'med': slot['med'] = r
    else: slot['reps'].append(r)
f = lambda v, d=0: '-' if v in ('', None) else f'{float(v):,.{d}f}'
ORDER = ['base', 'wb0', 'wbmax', 'wbw16', 'wbw8', 'wbw4', 'wbw2', 'wbw1', 'wbw1wb0', 'wbw1epoll', 'wbw1zc1', 'w16', 'w8', 'w4', 'w2', 'w1', 'if16', 'if8', 'if4', 'if1',
         'w4wb0', 'w1wb0', 'rob16', 'rob4', 'rob1', 'rcv1024', 'rcv256', 'rcv64', 'sb8', 'sb1', 'cq64', 'cq32', 'cq16', 'cq8', 'cq4', 'cq2', 'cq1', 'sq64', 'sq8', 'sq1', 'zc1', 'zc1wb0', 'epoll', 'wbi', 'wbizc1', 'ev8', 'ev1',
         'epollwb0', 'w1epollwb0', 'rl', 'rlepoll', 'cq8rl', 'cq16rl', 'garnet', 'dragonfly', 'redis']
rank = lambda name_arm: (ORDER.index(name_arm[1]) if name_arm[1] in ORDER else 99, name_arm[0])
out = []
for key in sorted(cells):
    net, cpus, op, pipe, conns = key
    group = cells[key]
    base = next((s['med'] for n, s in group.items() if s.get('med') and s['med']['arm'] == 'base' and not re.search(r'-r\d+$', n)), None)
    print(f'\n== {op}, pipeline {pipe}, {net}, {cpus} server CPUs, {conns} connections')
    print(f"{'arm':11s} {'M req/s':>7s} {'vs base':>7s} {'limit':>6s} {'busy':>5s} {'instr/req user+kernel':>21s} {'cycles/req u+k':>15s} {'IPC':>4s} {'syscalls/req':>12s} {'replies/send':>12s} | {'half load: M/s':>14s} {'p50':>5s} {'p99':>6s} {'p99.9':>7s} | {'sat p99':>8s}")
    for name, arm in sorted(((n, s['med']['arm']) for n, s in group.items() if s.get('med')), key=rank):
        m = group[name]['med']; reps = group[name]['reps']
        rel = f"{100 * float(m['mops']) / float(base['mops']):.0f}%" if base and float(base['mops']) else '-'
        vals = [float(x['mops']) for x in reps if x.get('mops')]
        label = arm + ('*' if re.search(r'-r\d+$', name) else '')
        h = lat.get(name, {}).get('half'); s = lat.get(name, {}).get('sat')
        hl = f"{f(h['offered_mops'], 2):>14s} {f(h['p50_us']):>5s} {f(h['p99_us']):>6s} {f(h['p999_us']):>7s}" if h else f"{('flagged' if lat.get(name, {}).get('half_flagged') else '-'):>14s} {'-':>5s} {'-':>6s} {'-':>7s}"
        print(f"{label:11s} {f(m['mops'], 2):>7s} {rel:>7s} {m['limit'][:6]:>6s} {f(m['server_busy_pct']):>4s}% {f(m['instr_user_per_req']) + ' + ' + f(m['instr_kernel_per_req']):>21s} "
              f"{f(m['cycles_user_per_req']) + ' + ' + f(m['cycles_kernel_per_req']):>15s} {f(m['ipc'], 2):>4s} {f(m['syscalls_per_req'], 4):>12s} {f(m['replies_per_send_since_boot'], 1):>12s} | {hl} | {f(s['p99_us']) if s else '-':>8s}")
        out.append([net, str(cpus), op, str(pipe), str(conns), arm, m['engine'], arms.get(arm, {}).get('what', ''), name, str(len(vals)), m['mops'],
                    f'{min(vals):.4f}' if vals else '', f'{max(vals):.4f}' if vals else '', rel.rstrip('%') if rel != '-' else '', m['limit'], m['server_busy_pct'],
                    m['instr_user_per_req'], m['instr_kernel_per_req'], m['cycles_user_per_req'], m['cycles_kernel_per_req'], m['ipc'], m['syscalls_per_req'], m['req_per_syscall'],
                    m['interrupts_per_req'], m['ctx_switches_per_1000_req'], m['replies_per_send_since_boot'], m['req_per_enter_since_boot'], m['wb_reasons_since_boot'],
                    h['offered_mops'] if h else '', h['p50_us'] if h else '', h['p99_us'] if h else '', h['p999_us'] if h else '', h['status'] if h else ('flagged: send timing' if lat.get(name, {}).get('half_flagged') else ''),
                    s['p50_us'] if s else '', s['p99_us'] if s else '', s['p999_us'] if s else '', m['counter_seconds'], m['counter_running_pct_min']])
HEAD = ['network', 'server_cpus', 'operation', 'pipeline', 'connections', 'arm', 'engine', 'arm_description', 'run', 'windows', 'mops_median', 'mops_min', 'mops_max', 'percent_of_base',
        'limit', 'server_busy_pct', 'instr_user_per_req', 'instr_kernel_per_req', 'cycles_user_per_req', 'cycles_kernel_per_req', 'ipc', 'syscalls_per_req', 'req_per_syscall',
        'interrupts_per_req', 'ctx_switches_per_1000_req', 'replies_per_send_since_boot', 'req_per_enter_since_boot', 'wb_reasons_since_boot',
        'half_load_offered_mops', 'half_load_p50_us', 'half_load_p99_us', 'half_load_p999_us', 'half_load_status', 'saturation_p50_us', 'saturation_p99_us', 'saturation_p999_us',
        'counter_seconds', 'counter_running_pct_min']
latcells = []
p = A / 'LATENCY-CELLS.tsv'
if p.exists():
    seen = set()
    for line in p.read_text().splitlines():
        c = line.split('\t')
        if len(c) < 10 or c[1] != 'open' or (c[0], c[3]) in seen: continue
        seen.add((c[0], c[3])); latcells.append(c)
    if latcells:
        print('\n== latency at fixed absolute rates (open loop, 20 s, from the intended send time), network, 8 server CPUs')
        print(f"{'cell':26s} {'offered M/s':>11s} {'achieved':>9s} {'p50 us':>8s} {'p99 us':>9s} {'p99.9 us':>10s} {'p99.99 us':>10s}  status")
        for c in latcells:
            print(f"{c[0]:26s} {f(c[3], 2):>11s} {f(c[4], 2):>9s} {f(c[5], 1):>8s} {f(c[6], 1):>9s} {f(c[7], 1):>10s} {f(c[8], 1):>10s}  {c[9]}")
if '--write' in sys.argv:
    with open(T / 'batching-ablation.tsv', 'w') as o:
        o.write('\t'.join(HEAD) + '\n')
        for r in out: o.write('\t'.join(r) + '\n')
    with open(T / 'batching-ablation-latency.tsv', 'w') as o:
        o.write('\t'.join(['cell', 'kind', 'load', 'offered_mops', 'achieved_mops', 'p50_us', 'p99_us', 'p999_us', 'p9999_us', 'status', 'timing_valid', 'bad_window', 'windows']) + '\n')
        for c in latcells: o.write('\t'.join(c) + '\n')
    print(f'\nwrote {T / "batching-ablation.tsv"}: {len(out)} lines; batching-ablation-latency.tsv: {len(latcells)} lines')
