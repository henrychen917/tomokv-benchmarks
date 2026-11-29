#!/usr/bin/env python3
"""busy-audit.py > results/busy-audit.tsv: server CPU busy share (record.json server_cpu_busy_pct) of every LOOPBACK
cell of every server, beside the same cell over the network where one exists: finds loopback cells in which a server
was not working at capacity (found 25 Nov: Garnet at pipeline 1 with small requests is 33 to 63% busy on loopback
and 100% over the network). One line per source, row, engine, variant and facet: runs, median M ops/s, busy min-max."""
import json, glob, os, sys, collections, statistics as st
P = 'Projects'; B = P + '/cx-benchint/out/campaign-phases/stages'
CACHE = P + '/v11-wave/paper3/results/.busy-cache.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def busy(f):
    if f not in cache:
        fd = os.open(f, os.O_RDONLY)
        try:
            r = json.load(open(f)); cache[f] = (r['metrics']['q_ops_s'] / 1e6, r.get('server_cpu_busy_pct'))
        except Exception: cache[f] = None
        finally: os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED); os.close(fd)
    return cache[f]
cells = collections.OrderedDict(); n = 0
def stage(source, d, net, want=None):
    global n
    cj = d + '/campaign.json'
    if not os.path.exists(cj): return
    for s in json.load(open(cj))['schedule']:
        c = s['case']; p = c.get('parameters') or {}
        if want and not want(c, p): continue
        a = sorted(glob.glob(f"{d}/{s['run_id']}/attempt-*"))
        if not a or not os.path.exists(a[-1] + '/record.json'): continue
        x = busy(a[-1] + '/record.json')
        if not x or x[1] is None: continue
        key = (net, source, c['row'], c.get('engine') or '?', f"rl={p.get('read_local', '')},atomic={p.get('atomic', '')}", c.get('facet') or '')
        cells.setdefault(key, []).append(x); n += 1
        if n % 100 == 0:
            json.dump(cache, open(CACHE + '.tmp', 'w')); os.replace(CACHE + '.tmp', CACHE); print(f'... {n} records', file=sys.stderr, flush=True)
for d in sorted(glob.glob(P + '/cx-loopcal/out/loopcal/headline-*/C0*-P*')): stage('loopback/' + d.split('/')[-2], d, 'loopback')
for d in sorted(glob.glob(P + '/cx-ycsb/out/ycsb-loopback-*/stage')): stage('ycsb-loopback/' + d.split('/')[-2], d, 'loopback')
for d in sorted(glob.glob(P + '/cx-mk91/out/mk91/loop-*')):
    if os.path.isdir(d): stage('multikey-loopback/' + os.path.basename(d), d, 'loopback')
for d in sorted(glob.glob(P + '/cx-loopcal/out/loopcal/valsize-*/*')):
    if os.path.isdir(d): stage('valsize-loopback/' + d.split('/')[-2], d, 'loopback')
for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/mkcores-*')):
    if os.path.isdir(d): stage('multikey-cores-loopback/' + os.path.basename(d).rsplit('-k', 1)[0], d, 'loopback')
for pat, name in (('loop-*', 'multikey-loopback'), ('core-loop-*', 'core-loopback'), ('corescale91-*', 'corescale91-loopback'), ('skew-tomokv-*', 'skew-112')):
    for d in sorted(glob.glob(P + '/v11-wave/paper3/runs112/' + pat)):
        if os.path.isdir(d): stage(name + '/' + os.path.basename(d), d, 'loopback')
# the network side: pipeline 1 and 4 of the headline rows and the multi-key / YCSB pipeline-1 cells (enough to compare)
small = lambda c, p: p.get('pipeline') in (1, 4) and p.get('cores', 32) == 32 and p.get('value_bytes', 256) == 256
stage('A-main', B + '/A-main', 'nic', lambda c, p: c['row'] in ('C01', 'C02', 'C03', 'C04', 'C05', 'C10') and small(c, p))
for d in sorted(glob.glob(B + '/V111-headline/*')) + sorted(glob.glob(B + '/V111-headline-rl1/*')): stage('V111-headline', d, 'nic', lambda c, p: small(c, p))
for d in sorted(glob.glob(B + '/V111-headline-others/*/C0*-P*')): stage('V111-headline-others', d, 'nic', lambda c, p: small(c, p))
for d in sorted(glob.glob(P + '/cx-ycsb/out/ycsb-paper-short-*/stage')): stage('ycsb', d, 'nic', lambda c, p: p.get('pipeline') == 1)
for d in sorted(glob.glob(P + '/cx-mk91/out/mk91/nic-*')):
    if os.path.isdir(d): stage('multikey/' + os.path.basename(d), d, 'nic', lambda c, p: p.get('pipeline') == 1)
json.dump(cache, open(CACHE + '.tmp', 'w')); os.replace(CACHE + '.tmp', CACHE)
print('network\tsource\trow\tengine\tvariant\tfacet\truns\tmops_median\tbusy_min_pct\tbusy_max_pct')
for (net, source, row, eng, var, facet), v in cells.items():
    print(f"{net}\t{source}\t{row}\t{eng}\t{var}\t{facet}\t{len(v)}\t{st.median(q for q, _ in v):.3f}\t{min(b for _, b in v):.0f}\t{max(b for _, b in v):.0f}")
