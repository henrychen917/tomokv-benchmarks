#!/usr/bin/env python3
"""profiling-table.py [--json]: the profiling rows: IPC, instructions per request, kernel
and user share per server, at pipelines 1 and 32, for GET, SET, MGET and MSET.
Source: the three measured repetitions of every PRF cell (campaign stages A-main = Redis, Dragonfly, Dragonfly
classic loop, Garnet; B-main = TomoKV 1.1 fused and split), each with `perf stat` on the server CPUs strictly inside
the measurement window (record.json: telemetry.derived, resource_metrics, cpu.server). Medians over the runs.
Writes tables/profiling.tsv and prints one block per operation and pipeline. "Per request" is per command: an MGET or
MSET of 8 keys is one request. Counters cover the 32 server CPUs system-wide, so kernel network work on those CPUs is
included and work on the load generator's CPUs is not. Extracted values are cached in results/.prf-cache.json."""
import glob, json, os, re, statistics as st, sys
from multiprocessing import Pool
P = 'Projects'; S = P + '/cx-benchint/out/campaign-phases/stages/'; R = P + '/v11-wave/paper3/results/'; T = P + '/v11-wave/paper3/tables/'
CACHE = R + '.prf-cache.json'
D = ['cycles_per_request', 'cycles_per_request_user', 'cycles_per_request_kernel', 'kernel_cycles_share', 'instructions_per_request', 'instructions_per_request_user',
     'instructions_per_request_kernel', 'ipc', 'ipc_user', 'ipc_kernel', 'context_switches_per_1000_requests', 'dram_fills_per_request', 'l3_misses_per_request', 'l3_miss_rate',
     'joules_per_1000_requests', 'mean_core_watts']
RM = ['cpu_user_share', 'cpu_system_share', 'cpu_softirq_share', 'interrupts_per_request', 'rx_packets_per_request']
def is_prf(f):
    sz = os.path.getsize(f)
    with open(f, 'rb') as fh:
        fh.seek(max(0, sz - 400_000)); tail = fh.read().decode('utf-8', 'replace')
    return bool(re.search(r'"row": "PRF"', tail))
def extract(f):
    try: r = json.load(open(f))
    except Exception as e: return f, {'error': str(e)[:80]}
    if r.get('row') != 'PRF': return f, {'row': r.get('row')}
    t = r.get('telemetry') or {}; d = t.get('derived') or {}; rm = r.get('resource_metrics') or {}; cs = (r.get('cpu') or {}).get('server') or {}
    out = {'row': 'PRF', 'engine': r['engine']['engine'], 'facet': r['facet'], 'profiled': bool(r.get('profiled')), 'rep': r.get('repetition'),
           'q': (r.get('metrics') or {}).get('q_ops_s'), 'validity': r.get('validity'), 'busy': r.get('server_cpu_busy_pct'), 'busy_cores': cs.get('mean_busy_cores'),
           'telemetry_status': t.get('status')}
    for k in D: out[k] = d.get(k)
    for k in RM: out[k] = rm.get(k)
    return f, out
def main():
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    files = [f for stage in ('A-main', 'B-main') for f in sorted(glob.glob(S + stage + '/*/attempt-*/record.json'))]
    todo = [f for f in files if f not in cache]
    cand = [f for f in todo if is_prf(f)]
    for f in todo:
        if f not in cand: cache[f] = {'row': 'other'}
    if cand:
        with Pool(4) as pool:
            for f, out in pool.imap_unordered(extract, cand): cache[f] = out
    json.dump(cache, open(CACHE + '.tmp', 'w')); os.replace(CACHE + '.tmp', CACHE)
    cells = {}
    for f, v in cache.items():
        if v.get('row') != 'PRF' or v.get('profiled') or 'profiled=1' in v.get('facet', '') or v.get('q') is None: continue
        op = re.search(r'operation=([A-Z]+)', v['facet']).group(1); pl = int(re.search(r'pipeline=(\d+)', v['facet']).group(1))
        cells.setdefault((op, pl, v['engine']), []).append(v)
    med = lambda rs, k: (lambda xs: st.median(xs) if xs else None)([r[k] for r in rs if r.get(k) is not None])
    ENG = ['redis', 'dragonfly', 'dragonfly-classic', 'garnet', 'tomokv-1s', 'tomokv-2s']; OPS = ['GET', 'SET', 'MGET', 'MSET']
    rows = []
    for (op, pl, eng), rs in sorted(cells.items(), key=lambda kv: (OPS.index(kv[0][0]), kv[0][1], ENG.index(kv[0][2]) if kv[0][2] in ENG else 9)):
        row = {'engine': eng, 'tomokv_version': '1.1' if eng.startswith('tomokv') else '', 'operation': op, 'pipeline': pl, 'runs': len(rs),
               'mops_median': med(rs, 'q') / 1e6, 'limit': '/'.join(sorted(set(r['validity'] or '' for r in rs))), 'server_busy_pct': med(rs, 'busy'), 'busy_cores': med(rs, 'busy_cores')}
        for k in D + RM: row[k] = med(rs, k)
        rows.append(row)
    if '--json' in sys.argv: print(json.dumps(rows)); return
    cols = ['engine', 'tomokv_version', 'operation', 'pipeline', 'runs', 'mops_median', 'limit', 'server_busy_pct', 'busy_cores'] + D + RM
    fmt = lambda v: '' if v is None else (f'{v:.4f}' if isinstance(v, float) else str(v))
    with open(T + 'profiling.tsv.tmp', 'w') as f:
        f.write('\t'.join(cols) + '\n')
        for r in rows: f.write('\t'.join(fmt(r[c]) for c in cols) + '\n')
    os.replace(T + 'profiling.tsv.tmp', T + 'profiling.tsv')
    n = lambda v, d=0: '-' if v is None else f'{v:,.{d}f}'
    for op in OPS:
        for pl in (1, 32):
            sel = [r for r in rows if r['operation'] == op and r['pipeline'] == pl]
            if not sel: continue
            print(f'\n{op}, pipeline {pl}' + (' (8 keys per command)' if op in ('MGET', 'MSET') else ''))
            print(f"  {'server':18} {'M req/s':>8} {'limit':>7} {'busy %':>6} {'cycles/req':>11} {'instr/req':>10} {'IPC':>5} {'kernel % of cycles':>19} {'user/sys/softirq % of CPU time':>31} {'L3 miss/req':>11}")
            for r in sel:
                sh = '-' if r['cpu_user_share'] is None else f"{100*r['cpu_user_share']:.0f}/{100*r['cpu_system_share']:.0f}/{100*r['cpu_softirq_share']:.0f}"
                print(f"  {r['engine']:18} {r['mops_median']:8.3f} {r['limit']:>7} {n(r['server_busy_pct']):>6} {n(r['cycles_per_request']):>11} {n(r['instructions_per_request']):>10} {n(r['ipc'], 2):>5} "
                      f"{n(100*r['kernel_cycles_share'], 0) if r['kernel_cycles_share'] is not None else '-':>19} {sh:>31} {n(r['l3_misses_per_request'], 1):>11}")
    print(f'\n{len(rows)} cells written to {T}profiling.tsv', file=sys.stderr)
if __name__ == '__main__': main()
