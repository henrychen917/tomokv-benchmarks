#!/usr/bin/env python3
"""export-grid.py OUT RUNDIR... (mainline ops, 3 Dec 2026; owner: "upload it to a new branch of the benchmark repo with only
this"). Builds a compact, self-describing export of the 1.1.6 throughput grid for the benchmark repository:

  results/<plan>.csv           one row per run: configuration, status, throughput, per-request CPU costs, NIC rates and the
                               LINE flag, latency percentiles per class, TomoKV batch counters (no raw telemetry blobs)
  histograms/<plan>/<run>/     memtier HDR latency histograms of the measure phase (gzip)
  profiles/<plan>/<run>/       rendered perf reports of profiled runs (gzip; raw perf data stays off the repository)
  plans/<plan>.tsv             the quickab plans that produced them
  README.md                    method, columns and the completion status of every plan
"""
import csv, gzip, json, re, shutil, sys, time
from pathlib import Path

csv.field_size_limit(sys.maxsize)
out = Path(sys.argv[1]); rundirs = [Path(p) for p in sys.argv[2:]]
Q = Path('/home/user/Projects/v11-wave/paper3/quickab')
for sub in ('results', 'histograms', 'profiles', 'plans'):
    (out / sub).mkdir(parents=True, exist_ok=True)

ARM = {'tkur0': 'TomoKV io_uring', 'tkur1': 'TomoKV io_uring + ReadLocal', 'tkep0': 'TomoKV epoll',
       'tkep1': 'TomoKV epoll + ReadLocal', 'garnet': 'Garnet', 'dragonfly': 'Dragonfly',
       'dragonfly-classic': 'Dragonfly classic', 'redis': 'Redis'}
MIX = {'g': 'GET', 's': 'SET', '11': 'GET:SET 1:1', '91': 'GET:SET 9:1'}
KEEP = ['status', 'mops', 'cyc_req', 'cyc_u', 'cyc_k', 'ins_req', 'ins_u', 'ins_k', 'ipc', 'far_req',
        'context_switches_req', 'client_busy', 'server_busy', 'nic_rx_gbps', 'nic_tx_gbps', 'line', 'value_bytes', 'profiled']
LAT = ['p50_us', 'p95_us', 'p99_us', 'p999_us', 'p9999_us']


def batch(tele):
    try:
        t = json.loads(tele or '{}'); b = t['measure']['info']['before']['Stats']; a = t['measure']['info']['after']['Stats']
    except Exception:
        return {}
    s = dict(passes=0, requests=0, empty_passes=0, parks=0, wakes_sent=0); seen = False
    for k in a:
        if re.match(r'(pass_requests|idle)_thread_\d+$', k):
            seen = True
            for f in s:
                if f in a[k]:
                    s[f] += a[k][f] - b.get(k, {}).get(f, 0)
    if not seen or not s['requests']:
        return {}
    return dict(req_per_pass=round(s['requests'] / max(s['passes'] - s['empty_passes'], 1), 2),
                empty_passes_per_kreq=round(1000 * s['empty_passes'] / s['requests'], 3),
                parks_per_kreq=round(1000 * s['parks'] / s['requests'], 3),
                wakes_sent_per_kreq=round(1000 * s['wakes_sent'] / s['requests'], 3))


status = []
for rd in rundirs:
    res = rd / 'results.tsv'
    if not res.exists():
        continue
    plan = rd.name
    rows = list(csv.DictReader(open(res), delimiter='\t'))
    fields = ['run', 'configuration', 'transport', 'cores', 'mix', 'pipeline', 'connections', 'repeat'] + KEEP
    fields += [f'{c}_{l}' for c in ('total', 'get', 'set') for l in LAT]
    fields += ['req_per_pass', 'empty_passes_per_kreq', 'parks_per_kreq', 'wakes_sent_per_kreq']
    with open(out / 'results' / f'{plan}.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        w.writeheader()
        for r in rows:
            m = re.match(r'(\w+)-([nl])(\d+)p(\d+)c(\d+)x(\w+)-([\w-]+)-(\d+)(-loop)?$', r['name'])
            o = {k: r.get(k, '') for k in KEEP}
            o['run'] = r['name']
            if m:
                o.update(configuration=ARM.get(m.group(7), m.group(7)),
                         transport='loopback' if (m.group(2) == 'l' or m.group(9)) else 'network', cores=m.group(3),
                         pipeline=m.group(4), connections=m.group(5), mix=MIX.get(m.group(6), m.group(6)), repeat=m.group(8))
            try:
                cl = json.loads(r.get('classes_json') or '{}')
            except Exception:
                cl = {}
            for c in ('total', 'get', 'set'):
                for l in LAT:
                    v = (cl.get(c) or {}).get(l)
                    o[f'{c}_{l}'] = '' if v is None else round(float(v), 1)
            o.update(batch(r.get('telemetry_json')))
            w.writerow(o)
            run = rd / r['name']
            for h in sorted(run.glob('measure.MT.hdr*')):
                d = out / 'histograms' / plan / r['name']; d.mkdir(parents=True, exist_ok=True)
                with open(h, 'rb') as src, gzip.open(d / (h.name + '.gz'), 'wb') as dst:
                    shutil.copyfileobj(src, dst)
            for rep in ('flat.report.txt', 'c2c.report.txt', 'c2c.shared.txt', 'c2c-levels.txt', 'c2c-levels-by-sym.txt',
                        'flat.header.txt', 'c2c.header.txt', 'profile.json'):
                if (run / rep).exists():
                    d = out / 'profiles' / plan / r['name']; d.mkdir(parents=True, exist_ok=True)
                    with open(run / rep, 'rb') as src, gzip.open(d / (rep + '.gz'), 'wb') as dst:
                        shutil.copyfileobj(src, dst)
    ok = sum(r['status'] == 'ok' for r in rows)
    status.append((plan, len(rows), ok, sum(r.get('line') in ('1', 'True', 'true') for r in rows)))
    base = re.sub(r'^value-\d+-', 'value-', plan)
    for cand in (Q / 'plans' / f'{plan}.tsv', Q / 'plans' / f'{base}.tsv'):
        if cand.exists():
            shutil.copy(cand, out / 'plans' / cand.name)
            break

lines = ['# TomoKV 1.1.6 throughput grid', '',
         'Measurements of TomoKV 1.1.6 against Garnet 2.2.8, Dragonfly 2.1 (default and classic connection loop) and Redis '
         '8.10.3 on one AMD EPYC 9754 (128 cores, 16 eight-core L3 domains). This branch holds only this grid.', '',
         '## Method', '',
         '- Server on cores 0 to N-1 (8, 16, 32, 48, 64); load generator on the other 64 cores and their SMT siblings: one '
         'memtier_benchmark 2.5.1 process with up to 128 threads.',
         '- Closed loop, 1,024 connections, 4,194,304 keys, 256-byte values, uniform keys, 100% GET hits; 5 s warm-up, 15 s '
         'measured; three repeats per cell, run as three full passes.',
         '- Network runs cross a 25 Gbit/s link between network namespaces on the same host. A run is LINE when the busier '
         'direction of the server NIC reaches 22.5 Gbit/s over the measured interval; LINE cells were run again on loopback.',
         '- TomoKV runs fused mode (thread-mode 1s) with write-back policy 2, NIC-core placement, atomics on, reordering off; '
         'ReadLocal off or on; network engine io_uring or epoll. Competitors boot exactly as in the November 2026 paper '
         'campaign. November campaign cells are reused for the competitors at 32 cores (not in this branch).',
         '- Latency columns are memtier closed-loop latency from send, in microseconds, per class (total, GET, SET). '
         'histograms/ holds the HDR histograms of the measured phase.',
         '- Profiled runs (profiles/) are explanation, never throughput results.', '',
         '## Completion', '', '| Plan | Runs | Status ok | LINE |', '| --- | --- | --- | --- |']
lines += [f'| {p} | {n} | {ok} | {ln} |' for p, n, ok, ln in status]
lines += ['', f'Exported {time.strftime("%Y-%m-%d %H:%M %Z")}.', '']
(out / 'README.md').write_text('\n'.join(lines))
print('exported', len(status), 'plans to', out)
