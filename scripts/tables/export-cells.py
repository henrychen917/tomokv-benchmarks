#!/usr/bin/env python3
"""export-cells.py > tables/all-cells.tsv: every recorded run set of the paper in ONE table, one line per cell, arm
and command class (plus a line ALL per cell). Medians over the recorded runs. Throughput in M operations per second
(logical commands for multi-key rows), latency in microseconds: closed-loop rows from send, open-loop rows also from
the intended send time. limit = the harness's label per run (SERVER / CLIENT / LINE). Sources: the campaign stages
(A-main other servers, B-main TomoKV 1.1, V11-presentation, the V111 stages on 1.1.1), the loopback headline set,
the multi-key arms, YCSB when present. Per-run values are cached (results/.small-cache.json, .record-cache.json);
every file is dropped from the page cache after reading (the records are 20-50 MB each)."""
import json, glob, os, statistics as st, sys, collections
P = 'Projects'; B = P + '/cx-benchint/out/campaign-phases/stages'; R = P + '/v11-wave/paper3/results'
def load(path):
    if not os.path.exists(path): return {}
    try: return json.load(open(path))
    except Exception: return {}
rcache = load(R + '/.record-cache.json'); scache = load(R + '/.small-cache.json')
def slurp(f):
    fd = os.open(f, os.O_RDONLY)
    try:
        with os.fdopen(os.dup(fd), 'rb') as h: data = h.read()
        os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
    finally: os.close(fd)
    return json.loads(data)
def label(f):
    if f not in rcache:
        try:
            r = slurp(f); rcache[f] = dict(q=r['metrics']['q_ops_s'] / 1e6, label=r.get('validity'))
        except Exception: rcache[f] = None
    return rcache[f]
def small(a):
    if a in scache: return scache[a]
    out = None
    try:
        if os.path.exists(a + '/measure.RESULT.json'):
            cl = slurp(a + '/measure.RESULT.json').get('classes') or {}
            classes = {}
            for k, v in cl.items():
                s = v.get('latency_from_send') or {}; i = v.get('latency_from_intended') or {}
                classes[k] = [v.get('q_ops_s') or 0, s.get('p50_us'), s.get('p99_us'), s.get('p999_us'), i.get('p50_us'), i.get('p99_us'), i.get('p999_us')]
            out = dict(q=sum(c[0] for c in classes.values()), classes=classes, all=None)
        elif os.path.exists(a + '/measure.MT.json'):
            A = slurp(a + '/measure.MT.json').get('ALL STATS') or {}
            def one(d):
                pl = d.get('Percentile Latencies') or {}; us = lambda x: (None if x is None else 1000 * x)
                return [d.get('Ops/sec') or 0, us(pl.get('p50.00')), us(pl.get('p99.00')), us(pl.get('p99.90')), None, None, None]
            classes = {n.lower(): one(A[k]) for k, n in (('Gets', 'get'), ('Sets', 'set')) if (A.get(k) or {}).get('Ops/sec')}
            out = dict(q=(A.get('Totals') or {}).get('Ops/sec') or 0, classes=classes, all=one(A.get('Totals') or {}))
    except Exception:
        out = None
    scache[a] = out
    return out
# ---- efficiency counters per run (2026-11-26): perf stat on the server CPUs inside the measurement window, the
# CPU-time split, network per request and memory per key, read from the END of record.json (the last 2 MB hold
# telemetry.derived, resource_metrics and server_cpu_busy_pct; the record itself is 20-50 MB). Only with --efficiency.
EFF = sys.argv[sys.argv.index('--efficiency') + 1] if '--efficiency' in sys.argv else None
ecache = load(R + '/.eff-cache.json') if EFF else {}
ED = ['cycles_per_request', 'cycles_per_request_user', 'cycles_per_request_kernel', 'kernel_cycles_share', 'instructions_per_request', 'instructions_per_request_user',
      'instructions_per_request_kernel', 'ipc', 'ipc_user', 'ipc_kernel', 'context_switches_per_1000_requests', 'dram_fills_per_request', 'l3_misses_per_request', 'l3_miss_rate',
      'joules_per_1000_requests', 'mean_core_watts']
ER = ['cpu_user_share', 'cpu_system_share', 'cpu_softirq_share', 'interrupts_per_request', 'rx_packets_per_request', 'tx_packets_per_request', 'rx_bytes_per_request',
      'tx_bytes_per_request', 'bytes_per_key_after_preload']
def _obj(text, key):
    i = text.rfind('"%s": {' % key)
    if i < 0: return {}
    j = text.index('{', i); depth = 0
    for k in range(j, len(text)):
        ch = text[k]
        if ch == '{': depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                try: return json.loads(text[j:k + 1])
                except Exception: return {}
    return {}
def eff(f):
    if f in ecache: return ecache[f]
    out = None
    try:
        sz = os.path.getsize(f)
        with open(f, 'rb') as fh:
            fh.seek(max(0, sz - 2_000_000)); tail = fh.read().decode('utf-8', 'replace')
        d = _obj(tail, 'derived'); rm = _obj(tail, 'resource_metrics')
        import re as _re
        b = _re.search(r'"server_cpu_busy_pct": ([0-9.eE+-]+)', tail)
        out = {k: d.get(k) for k in ED}; out.update({k: rm.get(k) for k in ER}); out['server_busy_pct'] = float(b.group(1)) if b else None
        if not d and not rm: out = None
    except Exception:
        out = None
    ecache[f] = out
    return out
cells = collections.OrderedDict()
# --runs FILE (added 29 Nov 2026): also write one line per run and class (rate, latency, counters on the ALL line)
RUNS = sys.argv[sys.argv.index('--runs') + 1] if '--runs' in sys.argv else None
run_rows = []
def take(source, stage_dir, network, version):
    cj = stage_dir + '/campaign.json'
    if not os.path.exists(cj): return
    try: sched = json.load(open(cj))['schedule']
    except Exception: return
    for s in sched:
        c = s['case']; p = c.get('parameters') or {}; e = c.get('engine') or s.get('engine') or '?'
        key = (source, network, c['row'], e, version(e) if callable(version) else version, str(p.get('read_local', '')), str(p.get('atomic', '')), str(p.get('reorder', '')), c.get('facet') or '')
        cell = cells.setdefault(key, dict(declared=0, runs=[]))
        cell['declared'] += 1
        ds = sorted(glob.glob(f"{stage_dir}/{s['run_id']}/attempt-*"))
        if not ds or not os.path.exists(ds[-1] + '/record.json'): continue
        m = small(ds[-1])
        if not m: continue
        lab = label(ds[-1] + '/record.json') if '--no-labels' not in sys.argv else None
        cell['runs'].append((m, (lab or {}).get('label')))
        e_ = None
        if EFF or RUNS:
            e_ = eff(ds[-1] + '/record.json')
            if e_ and EFF: cell.setdefault('eff', []).append(e_)
        if RUNS:
            run_rows.append((key, s['run_id'], os.path.basename(ds[-1]), m, (lab or {}).get('label'), e_))
tk = lambda v: (lambda e: v if e.startswith('tomokv') else '')
n = 0
def stage(source, d, network, version):
    global n
    take(source, d, network, version); n += 1
    if n % 20 == 0:
        json.dump(rcache, open(R + '/.record-cache.json.tmp', 'w')); os.replace(R + '/.record-cache.json.tmp', R + '/.record-cache.json')
        json.dump(scache, open(R + '/.small-cache.json.tmp', 'w')); os.replace(R + '/.small-cache.json.tmp', R + '/.small-cache.json')
        print(f"... {n} stage directories, {len(cells)} cells", file=sys.stderr, flush=True)
for d in sorted(glob.glob(P + '/cx-mk91/out/mk91/nic-*')):
    if os.path.isdir(d): stage('multikey/' + os.path.basename(d), d, 'nic', tk('1.1.1+fix' if '-fix-' in d else '1.1.1'))
for d in sorted(glob.glob(P + '/cx-loopcal/out/loopcal/headline-*/C0*-P*')): stage('loopback/' + d.split('/')[-2], d, 'loopback', tk('1.1.1'))
for name in ('V111-headline', 'V111-headline-rl1', 'V111-latency', 'V111-latency-r2'):
    for d in sorted(glob.glob(f'{B}/{name}/*')): stage(name, d, 'nic', tk('1.1.1'))
for d in sorted(glob.glob(B + '/V111-headline-others/*/C0*-P*')): stage('V111-headline-others', d, 'nic', tk('1.1.1'))
for d in sorted(glob.glob(B + '/V111-wb/*/*')): stage('V111-wb/' + d.split('/')[-2], d, 'nic', tk('1.1.1'))
for d in sorted(glob.glob(B + '/V11-presentation/*')): stage('V11-presentation', d, 'nic', tk('1.1'))
for d in sorted(glob.glob(P + '/cx-ycsb/out/ycsb-paper-short-*/stage')): stage('ycsb', d, 'nic', tk('1.1.1'))
for d in sorted(glob.glob(P + '/cx-ycsb/out/ycsb-loopback-*/stage')): stage('ycsb-loopback', d, 'loopback', tk('1.1.1'))
for d in sorted(glob.glob(P + '/cx-mk91/out/mk91/recheck-dragonfly/C*')): stage('recheck-dragonfly', d, 'nic', tk('1.1.1'))
for d in sorted(glob.glob(P + '/cx-loopcal/out/loopcal/p16check-*')):
    if os.path.isdir(d): stage('loopback-p16check/' + os.path.basename(d), d, 'loopback', tk('1.1.1'))
# the 1.1.2 window of 25 November (steps/p112.sh): the TomoKV arms are 1.1.2, the other servers unchanged
for d in sorted(glob.glob(P + '/cx-mk91/out/mk91/spot112/rl*-C0*-P*')):
    if os.path.isdir(d): stage('spot112', d, 'nic', tk('1.1.2'))
for d in sorted(glob.glob(P + '/cx-mk91/out/mk91/loop-*')):
    if os.path.isdir(d): stage('multikey-loopback/' + os.path.basename(d), d, 'loopback', tk('1.1.2'))
for d in sorted(glob.glob(P + '/cx-loopcal/out/loopcal/skew-*')):
    if os.path.isdir(d): stage('skew-loopback/' + os.path.basename(d), d, 'loopback', tk('1.1.2'))
for d in sorted(glob.glob(P + '/cx-loopcal/out/loopcal/valsize-*/*')):
    if os.path.isdir(d): stage('valsize-loopback/' + d.split('/')[-2], d, 'loopback', tk('1.1.2'))
for d in sorted(glob.glob(P + '/cx-mk91/out/mk91/core-rl112*')):
    if os.path.isdir(d): stage('core-rl112', d, 'nic', tk('1.1.2'))
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/core-rl112*')):
    if os.path.isdir(d): stage('core-rl112', d, 'nic', tk('1.1.2'))
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/core-rl0-p16-112*')):
    if os.path.isdir(d): stage('core-rl0-112', d, 'nic', tk('1.1.2'))
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/core-rl1-p16-111*')):
    if os.path.isdir(d): stage('core-rl1-111', d, 'nic', tk('1.1.1'))
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/loop-*')) + sorted(glob.glob(P + '/v11-wave/paper3/runs112/nic-tomokv-*')):
    if os.path.isdir(d): stage(('multikey-loopback/' if '/loop-' in d else 'multikey/') + os.path.basename(d), d, 'loopback' if '/loop-' in d else 'nic', tk('1.1.2'))
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/skew-*')):
    if os.path.isdir(d): stage('skew-112/' + os.path.basename(d), d, 'nic' if 'skew-nic' in d else 'loopback', tk('1.1.2'))
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/core-loop-*')):
    if os.path.isdir(d): stage('core-loopback/' + os.path.basename(d), d, 'loopback', tk('1.1.2'))
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/corescale91-*')):
    if os.path.isdir(d): stage('corescale91-loopback/' + os.path.basename(d).split('corescale91-', 1)[1], d, 'loopback', tk('1.1.2'))   # rlR-cN
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/mkcores-*')):
    if os.path.isdir(d): stage('multikey-cores-loopback/' + os.path.basename(d).rsplit('-k', 1)[0], d, 'loopback', tk('1.1.2'))   # the source carries the core count: mkcores-ARM[-m91]-cN
stage('B-main', B + '/B-main', 'nic', tk('1.1'))
stage('A-main', B + '/A-main', 'nic', tk('1.1'))
json.dump(rcache, open(R + '/.record-cache.json', 'w')); json.dump(scache, open(R + '/.small-cache.json', 'w'))
med = lambda v: (st.median(v) if v else None)
f = lambda x, d=3: ('' if x is None else f"{x:.{d}f}")
print('\t'.join(['source', 'network', 'row', 'engine', 'tomokv_version', 'read_local', 'atomic', 'reorder', 'facet', 'runs', 'declared', 'mops_median', 'mops_min', 'mops_max', 'limit', 'class', 'class_mops', 'p50_us', 'p99_us', 'p999_us', 'p50_intended_us', 'p99_intended_us', 'p999_intended_us']))
for key, cell in cells.items():
    runs = cell['runs']; q = [m['q'] / 1e6 for m, _ in runs]
    head = list(key) + [str(len(runs)), str(cell['declared']), f(med(q)), f(min(q) if q else None), f(max(q) if q else None), '/'.join(sorted(set(str(l) for _, l in runs if l)))]
    alls = [m['all'] for m, _ in runs if m.get('all')]
    col = lambda rows, i: med([r[i] for r in rows if r[i] is not None])
    print('\t'.join(head + ['ALL', f(med(q))] + [f(col(alls, i), 1) if alls else '' for i in range(1, 7)]))
    names = sorted(set(k for m, _ in runs for k in m['classes']))
    for k in names:
        rows = [m['classes'][k] for m, _ in runs if k in m['classes']]
        print('\t'.join(head + [k, f(med([r[0] / 1e6 for r in rows]))] + [f(col(rows, i), 1) for i in range(1, 7)]))

if EFF:
    json.dump(ecache, open(R + '/.eff-cache.json.tmp', 'w')); os.replace(R + '/.eff-cache.json.tmp', R + '/.eff-cache.json')
    cols = ['server_busy_pct'] + ED + ER
    with open(EFF + '.tmp', 'w') as out:
        out.write('\t'.join(['source', 'network', 'row', 'engine', 'tomokv_version', 'read_local', 'atomic', 'reorder', 'facet', 'runs', 'mops_median', 'limit', 'counter_runs'] + cols) + '\n')
        for key, cell in cells.items():
            runs = cell['runs']; q = [m['q'] / 1e6 for m, _ in runs]; es = cell.get('eff') or []
            vals = [med([e[c] for e in es if e.get(c) is not None]) for c in cols]
            out.write('\t'.join(list(key) + [str(len(runs)), f(med(q)), '/'.join(sorted(set(str(l) for _, l in runs if l))), str(len(es))] + [('' if v is None else f'{v:.4f}') for v in vals]) + '\n')
    os.replace(EFF + '.tmp', EFF)
    print(f'efficiency: {sum(1 for c in cells.values() if c.get("eff"))} of {len(cells)} cells have counters -> {EFF}', file=sys.stderr)

if RUNS:
    ecols = ['server_busy_pct'] + ED + ER
    with open(RUNS + '.tmp', 'w') as out:
        out.write('\t'.join(['source', 'network', 'row', 'engine', 'tomokv_version', 'read_local', 'atomic', 'reorder', 'facet', 'run_id', 'attempt', 'run_mops', 'limit',
                              'class', 'class_mops', 'p50_us', 'p99_us', 'p999_us', 'p50_intended_us', 'p99_intended_us', 'p999_intended_us'] + ecols) + '\n')
        for key, run_id, attempt, m, lab, e_ in run_rows:
            head = list(key) + [run_id, attempt, f(m['q'] / 1e6, 4), str(lab or '')]
            lines = []
            if m.get('all'): lines.append(('ALL', m['all']))
            else: lines.append(('ALL', [m['q']] + [None] * 6))
            lines += [(k, v) for k, v in sorted(m['classes'].items())]
            for i, (cls, v) in enumerate(lines):
                cvals = [f(v[0] / 1e6, 4)] + [f(v[j], 1) if v[j] is not None else '' for j in range(1, 7)]
                evals = [('' if (e_ is None or e_.get(c) is None) else f'{e_[c]:.4f}') for c in ecols] if i == 0 else [''] * len(ecols)
                out.write('\t'.join(head + [cls] + cvals + evals) + '\n')
    os.replace(RUNS + '.tmp', RUNS)
    print(f'runs: {len(run_rows)} runs -> {RUNS}', file=sys.stderr)
