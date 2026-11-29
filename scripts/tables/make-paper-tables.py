#!/usr/bin/env python3
"""make-paper-tables.py > tables/paper-tables.md: draft tables in the paper's format (25 Nov 16:00): the NETWORK number
in every cell; in a row where Garnet or TomoKV is limited by the 25 Gbit/s link over the network, a second number
marked * for Garnet and for TomoKV = the same cell over loopback. A loopback number is NOT used when the run had an
idle server (results/busy-audit.tsv under 95% busy, record page 102p): marked with a dagger instead.
Source: tables/all-cells.tsv (run results/finish-window.sh first). Million operations per second unless stated."""
import csv, re, sys, collections
T = 'v11-wave/paper3/'
cells = [r for r in csv.DictReader(open(T + 'tables/all-cells.tsv'), delimiter='\t') if r['class'] == 'ALL' and r['mops_median']]
busy = {}
for r in csv.DictReader(open(T + 'results/busy-audit.tsv'), delimiter='\t'):
    if r['network'] == 'loopback': busy[(r['row'], r['engine'], r['variant'], r['facet'])] = float(r['busy_min_pct'])
VER = ['1.1.2', '1.1.1+fix', '1.1.1', '1.1', '']
def pick(net, row, eng, facet, rl='0', atomic='1', skip=('spot112', 'multikey-cores-loopback', 'corescale91-loopback', 'core-loopback', 'core-rl112', 'core-rl0-112', 'core-rl1-111')):
    best = None
    for r in cells:
        if r['network'] != net or r['row'] != row or r['engine'] != eng or r['facet'] != facet or r['source'].split('/')[0] in skip: continue
        if eng.startswith('tomokv') and (r['read_local'] != rl or r['atomic'] != atomic): continue
        if int(r['runs']) == 0: continue
        key = (VER.index(r['tomokv_version']) if r['tomokv_version'] in VER else 9, -int(r['runs']))
        if best is None or key < best[0]: best = (key, r)
    return best[1] if best else None
notes = collections.OrderedDict()
def cell(row, eng, facet, rl='0', atomic='1', star=False, scale=1.0, digits=2, nic_missing_ok=False):
    n = pick('nic', row, eng, facet, rl, atomic); l = pick('loopback', row, eng, facet, rl, atomic) if star else None
    f = lambda r: f"{float(r['mops_median']) * scale:,.{digits}f}"
    s = '—' if not n else f(n) + ('ʷ' if 'LINE' in n['limit'] else '') + ('' if n['runs'] == n['declared'] else f" ({n['runs']}/{n['declared']})")
    if star:
        if l:
            b = busy.get((row, eng, f"rl={rl},atomic={atomic}", facet))
            if b is not None and b < 95 and eng != 'redis': s += ' †'
            else: s += f" / {f(l)}*"
        elif eng in ('garnet',) or eng.startswith('tomokv'): s += ' / no loopback run'
    return s
def limited(row, facet, arms):
    for eng, rl, at in arms:
        n = pick('nic', row, eng, facet, rl, at)
        if n and 'LINE' in n['limit']: return True
    return False
out = ['# Draft tables in the paper\'s format', '',
       'Every cell: the number over the network (25 Gbit/s link). In a row where Garnet or TomoKV is limited by the link over the network (ʷ), Garnet and TomoKV carry a second number marked \\*: the same cell over loopback.',
       '', '- ʷ = this network run is labelled link-limited by the harness.', '- \\* = over loopback, same cell, campaign CPU pools (TomoKV: 1.1.1 for the headline and YCSB, 1.1.2 for multi-key, value size and skew; 1.1.2 is level with 1.1.1 in the spot checks).',
       '- † = a loopback run exists but ran with an idle server (under 95% CPU busy; Garnet at pipeline 1): not a capacity result, the network number stands.',
       '- (n/m) = fewer runs completed than declared.', '- — = not measured.', '']
GT = [('garnet', '0', '1'), ('tomokv-1s', '0', '1'), ('tomokv-1s', '1', '1')]
# ---- headline
out += ['## Headline (million operations per second; 32 server cores; 256-byte values)', '']
for row, mix in (('C01', 'GET'), ('C02', 'SET'), ('C03', 'GET:SET 9:1'), ('C04', 'GET:SET 1:1'), ('C05', 'GET:SET 1:9')):
    out += [f'**{mix}**', '', '| Pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |', '|---|---|---|---|---|---|']
    for p in (1, 4, 8, 16, 32):
        facet = f'value_bytes=256,pipeline={p}' if row in ('C01', 'C02') else f'pipeline={p}'
        st = limited(row, facet, GT)
        out.append(f"| {p} | {cell(row, 'redis', facet)} | {cell(row, 'dragonfly', facet)} | {cell(row, 'garnet', facet, star=st)} | {cell(row, 'tomokv-1s', facet, star=st)} | {cell(row, 'tomokv-1s', facet, rl='1', star=st)} |")
    out.append('')
out += ['Note: the memtier cells of GET at pipelines 16 and 32, 9:1 at 32 and 1:1 at 32 are shaped by memtier\'s 4,096-byte reply buffer on both networks; the whole-pipeline numbers are in deep-read.tsv (loopback only).', '']
# ---- multi-key
out += ['## Multi-key (thousand MGET + MSET commands per second; K keys per command; 256 connections)', '']
for mix, suffix in (('9:1', ',c10mix=[0.9, 0.1]'), ('1:1', '')):
    out += [f'**MGET:MSET {mix}**', '', '| K, pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads | TomoKV, atomic off | TomoKV, atomic off, local reads |', '|---|---|---|---|---|---|---|---|']
    arms = GT + [('tomokv-1s', '0', '0'), ('tomokv-1s', '1', '0')]
    for k in (2, 8, 32):
        for p in (1, 8):
            facet = f'k={k},pipeline={p}{suffix}'; st = limited('C10', facet, arms)
            c = lambda eng, rl='0', at='1', s=st: cell('C10', eng, facet, rl, at, star=s, scale=1000, digits=0)
            out.append(f"| K={k}, P{p} | {c('redis', s=False)} | {c('dragonfly', s=st)} | {c('garnet')} | {c('tomokv-1s')} | {c('tomokv-1s', '1')} | {c('tomokv-1s', '0', '0')} | {c('tomokv-1s', '1', '0')} |")
    out.append('')
# ---- value size
out += ['## Value size, SET at pipeline 32 (million SETs per second)', '', '| Value size | Redis | Dragonfly | Garnet | TomoKV |', '|---|---|---|---|---|']
for size in (32, 64, 128, 256, 512, 1024, 4096):
    facet = f'value_bytes={size},mix=set,pipeline=32'; st = limited('C25', facet, GT[:2])
    out.append(f"| {size} B | {cell('C25', 'redis', facet)} | {cell('C25', 'dragonfly', facet)} | {cell('C25', 'garnet', facet, star=st)} | {cell('C25', 'tomokv-1s', facet, star=st)} |")
out += ['', 'GET and the 1:1 mix by value size at pipeline 32 are link-limited over the network for most sizes and have no loopback number (the load generator cannot drive them; value-size.tsv has the network cells).', '']
# ---- skew
out += ['## Skew, GET:SET 9:1 (million operations per second)', '', '| Keys, pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |', '|---|---|---|---|---|---|']
for dist, name in (('uniform', 'uniform'), ('zipf:0.9', 'Zipf 0.9'), ('zipf:1.2', 'Zipf 1.2')):
    for p in (1, 16):
        facet = f'distribution={dist},pipeline={p}'; st = limited('C09', facet, GT)
        out.append(f"| {name}, P{p} | {cell('C09', 'redis', facet)} | {cell('C09', 'dragonfly', facet)} | {cell('C09', 'garnet', facet, star=st)} | {cell('C09', 'tomokv-1s', facet, star=st)} | {cell('C09', 'tomokv-1s', facet, rl='1', star=st)} |")
out.append('')
# ---- YCSB
out += ['## YCSB (million operations per second; 1 KB records as hashes)', '', '| Workload, pipeline | Redis | Dragonfly | Garnet | TomoKV |', '|---|---|---|---|---|']
for w in 'ABCF':
    for p in (1, 16):
        facet = f'pipeline={p}'; st = limited('YCSB-' + w, facet, GT[:2])
        out.append(f"| {w}, P{p} | {cell('YCSB-' + w, 'redis', facet)} | {cell('YCSB-' + w, 'dragonfly', facet)} | {cell('YCSB-' + w, 'garnet', facet, star=st)} | {cell('YCSB-' + w, 'tomokv-1s', facet, star=st)} |")
out += ['', 'Loopback YCSB also exists at pipelines 4 and 8 for Garnet and TomoKV (ycsb.tsv); the network stage has pipelines 1 and 16 only.', '']
# ---- core scaling (row C06: GET:SET 1:1, 1,024 connections, pipeline 16)
def c6(src, eng, rl, c, net):
    for r in cells:
        if r['row'] == 'C06' and r['source'] == src and r['engine'] == eng and r['network'] == net and (not eng.startswith('tomokv') or r['read_local'] == rl) and r['facet'] == f'cores={c},pipeline=16':
            return f"{float(r['mops_median']):.2f}" + ('ʷ' if 'LINE' in r['limit'] else '')
    return '—'
out += ['## Core scaling, GET:SET 1:1 at pipeline 16, 1,024 connections (million operations per second)', '',
        'Network number in every cell; Garnet and TomoKV also over loopback (\\*) at every core count, because Garnet reaches the link at 64 cores.', '',
        '| Server cores | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |', '|---|---|---|---|---|---|']
for c in (1, 2, 4, 8, 16, 32, 64):
    out.append(f"| {c} | {c6('A-main', 'redis', '', c, 'nic')} | {c6('A-main', 'dragonfly', '', c, 'nic')} | {c6('A-main', 'garnet', '', c, 'nic')} / {c6('core-loopback/core-loop-garnet', 'garnet', '', c, 'loopback')}* | {c6('core-rl0-112', 'tomokv-1s', '0', c, 'nic')} / {c6('core-loopback/core-loop-tomokv', 'tomokv-1s', '0', c, 'loopback')}* | {c6('core-rl112', 'tomokv-1s', '1', c, 'nic')} / {c6('core-loopback/core-loop-tomokv-rl', 'tomokv-1s', '1', c, 'loopback')}* |")
out += ['', 'TomoKV here is 1.1.2 on both networks (the 1.1 curve of the campaign is within 2% of it without local reads). Read-heavy variant (GET:SET 9:1 at pipeline 8, loopback, TomoKV 1.1.2): see corescale91-* in core-scaling.tsv.', '']
# ---- multi-key across cores (loopback)
import subprocess, json as _json
try:
    mc = _json.loads(subprocess.run([sys.executable, T + 'results/mkcores-table.py', '--json'], capture_output=True, text=True, check=True).stdout)
    out += ['## Multi-key across server cores, pipeline 8, over loopback (thousand commands per second)', '']
    for mix in ('1:1', '9:1'):
        for k in ('2', '8'):
            arms = (mc.get(mix) or {}).get(k) or {}
            rows_ = [(n, v) for n, v in arms.items() if any(v.get(c) for c in ('4', '8', '16', '64'))]
            if not rows_: continue
            out += [f'**MGET:MSET {mix}, K = {k}**', '', '| Arm | 4 cores | 8 | 16 | 32 | 64 |', '|---|---|---|---|---|---|']
            for n, v in rows_:
                out.append(f"| {n} | " + ' | '.join(('—' if not v.get(c) else f"{v[c]['q']:,.0f}") for c in ('4', '8', '16', '32', '64')) + ' |')
            out.append('')
except Exception as e:
    out += [f'(multi-key across cores: not generated: {type(e).__name__})', '']
# ---- whole pipelines over loopback
def cap(name):
    try: return _json.load(open(f'cx-bench17/build/bench17/{name}/capacity.json'))['plain']['median'] / 1e6
    except Exception: return None
out += ['## Whole pipelines over loopback (standalone tool, 1,024 connections; million operations per second)', '',
        'These are the memtier-free depth curves; in the headline tables the memtier cells of GET at pipelines 16 and 32, 9:1 at 32 and 1:1 at 32 are shaped by its reply buffer.', '',
        '| Mix, pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |', '|---|---|---|---|---|---|']
for mix, name in (('get', 'GET'), ('91', 'GET:SET 9:1'), ('11', 'GET:SET 1:1'), ('set', 'SET')):
    for pth in (4, 8, 16, 32):
        vals = []
        for old, new in (('redis', 'redis'), ('dragonfly', 'dragonfly'), ('garnet', 'garnet'), ('tomokv', 'tomokv112'), ('tomokv-rl', 'tomokv112-rl')):
            x = cap(f'deepread-{mix}-p{pth}-{new}')
            if x is None: x = cap(f'deepread-{mix}-p{pth}-{old}')
            vals.append('—' if x is None else f'{x:.2f}' + ('‡' if (new, mix, pth) in (('garnet', 'get', 4), ('garnet', '91', 4)) else ''))
        if any(v != '—' for v in vals): out.append(f"| {name}, P{pth} | " + ' | '.join(vals) + ' |')
out += ['', '‡ not established: the three runs of this cell differ by up to 31% and the 9:1 value is below both its neighbours; the tool records no server CPU share, so the idle-server check cannot be applied. For Garnet at pipeline 4 use the memtier loopback cells of the headline tables (measured at 100% server CPU).', '',
        'Low core counts with local reads: at one or two server cores with hundreds of connections some writes starve (see the record page, 102r section 3); at four cores every cell of the control completed (no request waited longer than the tool\'s 10 seconds); whether waits there are fair was not measured.']
out.append('')
# ---- amortization and memory per key (efficiency-cells.tsv)
try:
    import csv as _csv2
    eff = list(_csv2.DictReader(open(T + 'tables/efficiency-cells.tsv'), delimiter='\t'))
    NAME2 = {'redis': 'Redis', 'dragonfly': 'Dragonfly', 'garnet': 'Garnet', 'tomokv-1s': 'TomoKV'}
    n2 = lambda v, d=0: '—' if v in ('', None) else f'{float(v):,.{d}f}'
    def epick(net, row, eng, pl):
        c = [r for r in eff if r['network'] == net and r['row'] == row and r['engine'] == eng and r['read_local'] == '0' and r['facet'] == f'value_bytes=256,pipeline={pl}' and r['cycles_per_request']
             and not r['source'].startswith('spot112')]
        c.sort(key=lambda r: r['tomokv_version']); return c[-1] if c else None
    out += ['## Amortization: what one request costs as the pipeline deepens (256-byte values, 32 server cores, 1,024 connections)', '',
            'Medians of the runs behind the headline cells: `perf stat` on the server CPUs inside the measurement window. ʷ = link-limited: the server is not saturated there, so use the loopback block below it for cycles. Packets are those the server receives.', '']
    for row, opname in (('C01', 'GET'), ('C02', 'SET')):
        for net, label in (('nic', 'network'), ('loopback', 'loopback')):
            lines = []
            for eng in NAME2:
                for pl in (1, 4, 8, 16, 32):
                    r = epick(net, row, eng, pl)
                    if not r: continue
                    lines.append(f"| {NAME2[eng]} | {pl} | {float(r['mops_median']):.2f}{'ʷ' if 'LINE' in r['limit'] else ''} | {n2(r['server_busy_pct'])}% | {n2(r['cycles_per_request_user'])} | {n2(r['cycles_per_request_kernel'])} | {n2(r['instructions_per_request'])} | "
                                 f"{n2(100 * float(r['kernel_cycles_share']))}% | {n2(r['rx_packets_per_request'], 3)} | {n2(float(r['joules_per_1000_requests']) * 1000, 1)} |")
            if lines:
                out += [f'**{opname}, {label}**', '', '| Server | Pipeline | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req | Kernel share of cycles | Packets received/req | Core energy, mJ per 1,000 req |', '|---|---|---|---|---|---|---|---|---|---|'] + lines + ['']
    sizes = [32, 64, 128, 256, 512, 1024, 4096]
    out += ['## Memory per key after loading (bytes; 4,194,304 keys; value size across)', '', '| Server | ' + ' | '.join(f'{v} B' for v in sizes) + ' |', '|---|' + '---|' * len(sizes)]
    for eng, nm in (('redis', 'Redis'), ('dragonfly', 'Dragonfly'), ('garnet', 'Garnet'), ('tomokv-1s', 'TomoKV')):
        vals = []
        for v in sizes:
            c = [float(r['bytes_per_key_after_preload']) for r in eff if r['row'] == 'C25' and r['engine'] == eng and r['network'] == 'nic' and r['bytes_per_key_after_preload'] and re.search(rf'value_bytes={v}(,|$)', r['facet'])]
            vals.append('—' if not c else f'{sorted(c)[len(c) // 2]:,.0f}')
        out.append(f'| {nm} | ' + ' | '.join(vals) + ' |')
    out += ['', 'Counters for every other cell (core scaling, multi-key, skew, value size, YCSB, latency rows) are in `efficiency-cells.tsv`, one line per cell with the same key columns as `all-cells.tsv`.', '']
except Exception as e:
    out += [f'(amortization section not generated: {type(e).__name__}: {str(e)[:100]})', '']
# ---- profiling (row PRF): counters and top functions per server
try:
    import csv as _csv
    prof = list(_csv.DictReader(open(T + 'tables/profiling.tsv'), delimiter='\t'))
    tops = list(_csv.DictReader(open(T + 'tables/profiling-top-functions.tsv'), delimiter='\t'))
    NAME = {'redis': 'Redis', 'dragonfly': 'Dragonfly', 'dragonfly-classic': 'Dragonfly, classic loop', 'garnet': 'Garnet', 'tomokv-1s': 'TomoKV fused', 'tomokv-2s': 'TomoKV split'}
    num = lambda v, d=0: '—' if v in ('', None) else f'{float(v):,.{d}f}'
    short = lambda sym: re.sub(r'\s*\[clone[^\]]*\]', '', re.sub(r'\(.*$', '', re.sub(r'^(kernel: )?(\w+ )*?((?:[\w:<>~, ]|\(anonymous namespace\))+)$', r'\1\3', sym))).replace('tomo_db0::', '').replace('dfly::', '').strip()[:60]
    out += ['## Profiling: where the cycles go (row PRF; network, 32 server cores, 1,024 connections, 256-byte values; TomoKV 1.1)', '',
            'Medians of three runs with `perf stat` on the server CPUs inside the measurement window; a request is one command (MGET and MSET carry 8 keys). ʷ = link-limited: that server is not saturated, so its cycles per request include waiting (TomoKV polls) and only its instructions per request compare. Redis runs far below 100% of the 32 CPUs by design.', '']
    for op in ('GET', 'SET', 'MGET', 'MSET'):
        for pl in ('1', '32'):
            sel = [r for r in prof if r['operation'] == op and r['pipeline'] == pl]
            if not sel: continue
            out += [f'**{op}, pipeline {pl}**', '', '| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |', '|---|---|---|---|---|---|---|---|---|']
            for r in sel:
                out.append(f"| {NAME.get(r['engine'], r['engine'])} | {float(r['mops_median']):.2f}{'ʷ' if 'LINE' in r['limit'] else ''} | {num(r['server_busy_pct'])}% | {num(r['cycles_per_request_user'])} | {num(r['cycles_per_request_kernel'])} | "
                           f"{num(r['instructions_per_request'])} ({num(r['instructions_per_request_user'])} + {num(r['instructions_per_request_kernel'])}) | {num(r['ipc'], 2)} | {num(100 * float(r['kernel_cycles_share']))}% | {num(r['context_switches_per_1000_requests'], 1)} |")
            out += ['', '| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |', '|---|---|']
            for eng in NAME:
                t5 = [t for t in tops if t['engine'] == eng and t['operation'] == op and t['pipeline'] == pl][:5]
                if t5: out.append(f"| {NAME[eng]} | " + '; '.join(f"{short(t['symbol']) or t['object']} {float(t['percent']):.1f}%" for t in t5) + ' |')
            out.append('')
    out += ['Garnet\'s own code does not resolve to function names: its JIT-compiled code and the .NET runtime appear as raw addresses, so its lists show kernel functions and addresses only. The complete lists (15 functions per server and cell) are in `profiling-top-functions.tsv`, the split by object (server binary, kernel, libc, NIC driver) in `profiling-objects.tsv`.', '']
except Exception as e:
    out += [f'(profiling section not generated: {type(e).__name__}: {str(e)[:100]})', '']
# ---- 1s against 2s (rows I01/I02; tables/split-mode.tsv and split-mode-surface.tsv, written 27 November)
try:
    import csv as _csv4, os as _os4, re as _re4
    if _os4.path.exists(T + 'tables/split-mode.tsv'):
        sm = list(_csv4.DictReader(open(T + 'tables/split-mode.tsv'), delimiter='\t'))
        sf = list(_csv4.DictReader(open(T + 'tables/split-mode-surface.tsv'), delimiter='\t'))
        out += ['## Fused (1s) against split (2s) mode (rows I01, I02; TomoKV 1.1, network, 32 server cores, 1,024 connections, 256-byte values; five runs per cell)', '',
                'Split mode at the measured best, the half-half and the measured bad IO:executor split, picked from a pilot over nine splits (three runs each). Million commands per second; in brackets relative to fused mode in the same cell; ‡ = close to the 25 Gbit/s link.', '',
                '| Mix | Pipeline | Fused (1s) | 2s best | 2s half-half | 2s bad |', '|---|---|---|---|---|---|']
        for mix in ('GET:SET 1:1', 'GET:SET 9:1'):
            for pl in ('1', '32'):
                c = {r['role']: r for r in sm if r['mix'] == mix and r['pipeline'] == pl}
                if '1s' not in c: continue
                def f4(r): return f"{float(r['mops_median']):.2f}{' ‡' if 'LINE' in r['limit'] else ''}"
                cells = [f4(c['1s'])] + [f"{f4(c[k])} at {c[k]['io_ex_split']} ({c[k]['percent_of_1s']}%)" if k in c else '—' for k in ('best', 'half-half', 'bad')]
                out.append(f'| {mix} | {pl} | ' + ' | '.join(cells) + ' |')
        out += ['', '**The pilot surface (2s, million commands per second by IO:executor split)**', '']
        splits = sorted({r['io_ex_split'] for r in sf}, key=lambda a: int(a.split(':')[0]))
        out += ['| Mix, pipeline | ' + ' | '.join(splits) + ' |', '|---|' + '---|' * len(splits)]
        for mix in ('GET:SET 1:1', 'GET:SET 9:1'):
            for pl in ('1', '32'):
                c = {r['io_ex_split']: r for r in sf if r['mix'] == mix and r['pipeline'] == pl}
                if c: out.append(f'| {mix}, P{pl} | ' + ' | '.join((f"{float(c[a]['mops_median']):.2f}" + ('‡' if 'lower bound' in c[a]['role'] else '')) if a in c else '—' for a in splits) + ' |')
        out += ['', 'At pipeline 1 the best split is the edge of the tested set (28:4); 30:2 and 31:1 were not measured. TomoKV 1.1 (single-key throughput of 1.1, 1.1.1 and 1.1.2 is level within 2%).', '']
        if _os4.path.exists(T + 'tables/batching-ablation.tsv'):
            ab4 = [r for r in _csv4.DictReader(open(T + 'tables/batching-ablation.tsv'), delimiter='\t') if r['network'] == 'loopback' and r['server_cpus'] == '32']
            def g4(op, pl, arm):
                c = [r for r in ab4 if r['operation'] == op and r['pipeline'] == pl and r['arm'] == arm]
                rep = [r for r in c if _re4.search(r'-r[0-9]+$', r['run'])]
                return (rep or c or [None])[0]
            SPL = ['s2r28', 's2r24', 's2r20', 's2r18', 's2r16', 's2r14', 's2r4']
            out += ['**TomoKV 1.1.2 over loopback (27 November evening; standalone tool, 32 server cores, whole pipelines; fused and split measured back to back)**: million requests per second, in brackets relative to fused io_uring', '',
                    '| Cell | Fused, io_uring | Fused with its features | ' + ' | '.join(f'2s {a[3:]}:{32 - int(a[3:])}' for a in SPL) + ' |', '|---|---|---|' + '---|' * len(SPL)]
            for op, pl, feat, fl in (('SET', '32', 'epoll', 'epoll'), ('GET:SET 1:1', '32', 'rl', 'local reads'), ('GET:SET 9:1', '32', 'rl', 'local reads'), ('GET:SET 1:1', '1', None, '')):
                b = g4(op, pl, 'base')
                if not b: continue
                f = g4(op, pl, feat) if feat else None
                rel = lambda r: '—' if not r else f"{float(r['mops_median']):.2f} ({100 * float(r['mops_median']) / float(b['mops_median']):.0f}%)"
                out.append(f"| {op}, P{pl} | {float(b['mops_median']):.2f} | {rel(f) + (' ' + fl if f else '')} | " + ' | '.join(rel(g4(op, pl, a)) for a in SPL) + ' |')
            out.append('')
except Exception as e:
    out += [f'(1s against 2s section not generated: {type(e).__name__}: {str(e)[:100]})', '']
# ---- batching ablation (27 November; tables/batching-ablation.tsv from batchabl/summarize.py --write)
try:
    import csv as _csv3, os as _os3
    ab = list(_csv3.DictReader(open(T + 'tables/batching-ablation.tsv'), delimiter='\t'))
    n3 = lambda v, d=0: '—' if v in ('', None) else f'{float(v):,.{d}f}'
    def acell(net, cpus, op, pipe, arm, conns='1024'):
        c = [r for r in ab if r['network'] == net and r['server_cpus'] == str(cpus) and r['operation'] == op and r['pipeline'] == str(pipe) and r['arm'] == arm and r['connections'] == conns and not r['run'].endswith('-r2')]
        return c[0] if c else None
    LAB = [('base', 'Released build'), ('wb0', 'Always push'), ('wbw16', 'Write-back width 16'), ('wbw8', 'Write-back width 8'), ('wbw4', 'Write-back width 4'), ('wbw2', 'Write-back width 2'), ('wbw1', 'Write-back width 1'),
           ('wbw1wb0', 'Write-back width 1 + always push'), ('wbw1epoll', 'Write-back width 1 on epoll'), ('wbi', 'Every reply its own send, back to back (epoll)'), ('wbizc1', 'Every reply its own send + zero copy (epoll)'), ('w16', 'Parse and execute width 16'), ('w8', 'Parse and execute width 8'), ('w4', 'Parse and execute width 4'),
           ('w2', 'Parse and execute width 2'), ('w1', 'Parse and execute width 1'), ('w1wb0', 'Parse and execute width 1 + always push'), ('if16', 'Parse width 16 alone'), ('if8', 'Parse width 8 alone'),
           ('if4', 'Parse width 4 alone'), ('if1', 'Parse width 1 alone'), ('rob16', 'In-flight window 16'), ('rob4', 'In-flight window 4'), ('rob1', 'In-flight window 1'), ('rcv1024', 'Receive size 1,024 B'),
           ('rcv256', 'Receive size 256 B'), ('rcv64', 'Receive size 64 B'), ('sb8', '8 connections served per pass'), ('sb1', '1 connection served per pass'), ('cq64', '64 completions per pass'), ('cq32', '32 completions per pass'), ('cq16', '16 completions per pass'), ('cq8', '8 completions per pass'), ('cq4', '4 completions per pass'), ('cq2', '2 completions per pass'), ('cq1', '1 completion per pass'),
           ('sq64', '64 socket operations per system call'), ('sq8', '8 socket operations per system call'), ('sq1', '1 socket operation per system call'), ('zc1', 'Zero copy for every GET value'),
           ('zc1wb0', 'Zero copy + always push'), ('wbw1zc1', 'Zero copy + write-back width 1'), ('epoll', 'epoll instead of io_uring'), ('ev8', 'epoll, 8 events per wait'), ('ev1', 'epoll, 1 event per wait'),
           ('epollwb0', 'epoll + always push'), ('w1epollwb0', 'epoll + parse and execute width 1 + always push')]
    out += ['## Batching ablation (27 November; TomoKV 1.1.2 fused, network, 8 server cores, 1,024 connections, whole pipelines, 256-byte values)', '',
            'One loop width of the request path is cut down per arm (build variants from scratch copies of the released source; `batchabl/arms.tsv` and `batchabl/diffs/`). Three closed-loop windows of 20 s per cell, medians. '
            'Instructions per request from `perf stat` on the server CPUs inside each window; replies per send from the server\'s own counters. Every cell is limited by the server.', '']
    for op in ('GET', 'SET'):
        depths = [p for p in (1, 2, 4, 8, 16, 32, 64) if acell('network', 8, op, p, 'base')]
        arms_here = [(a, n) for a, n in LAB if any(acell('network', 8, op, p, a) for p in depths) and sum(1 for p in depths if acell('network', 8, op, p, a)) >= 2]
        if not depths: continue
        out += [f'**{op}: million requests/s by pipeline depth (percent of the released build in the same cell)**', '', '| Arm | ' + ' | '.join(f'P{p}' for p in depths) + ' |', '|---|' + '---|' * len(depths)]
        for a, nm in arms_here:
            cs = [acell('network', 8, op, p, a) for p in depths]
            out.append(f'| {nm} | ' + ' | '.join('—' if c is None else (f"{float(c['mops_median']):.2f}" + ('' if a == 'base' else f" ({c['percent_of_base']}%)")) for c in cs) + ' |')
        out.append('')
    for op, pipe in (('GET', 32), ('SET', 32), ('GET', 16), ('GET', 1)):
        here = [(a, n, acell('network', 8, op, pipe, a)) for a, n in LAB]
        here = [x for x in here if x[2]]
        if len(here) < 2: continue
        out += [f'**{op}, pipeline {pipe}: what each arm costs per request**', '',
                '| Arm | M req/s | vs released | User instr/req | Kernel instr/req | Cycles/req | Replies per send | System calls/req | p99 at half of own capacity (µs) |', '|---|---|---|---|---|---|---|---|---|']
        for a, nm, c in here:
            cyc = float(c['cycles_user_per_req'] or 0) + float(c['cycles_kernel_per_req'] or 0)
            sysc = c['syscalls_per_req']; sysd = 4 if sysc and float(sysc) < 0.1 else 2
            out.append(f"| {nm} | {float(c['mops_median']):.2f} | {c['percent_of_base'] + '%' if c['percent_of_base'] else '—'} | {n3(c['instr_user_per_req'])} | {n3(c['instr_kernel_per_req'])} | {cyc:,.0f} | "
                       f"{n3(c['replies_per_send_since_boot'], 1)} | {n3(sysc, sysd)} | {n3(c['half_load_p99_us'])} |")
        out.append('')
    if _os3.path.exists(T + 'tables/batching-ablation-latency.tsv'):
        lc = list(_csv3.DictReader(open(T + 'tables/batching-ablation-latency.tsv'), delimiter='\t'))
        if lc:
            names = dict(LAB)
            out += ['**Latency at the same absolute rates (open loop, 20 s, from the intended send time; GET)**', '', '| Pipeline | Arm | Offered M req/s | p50 µs | p99 µs | p99.9 µs | Status |', '|---|---|---|---|---|---|---|']
            for c in lc:
                parts = c['cell'].split('-')
                out.append(f"| {parts[2][1:]} | {names.get(parts[-1], parts[-1])} | {float(c['offered_mops']):.2f} | {n3(c['p50_us'])} | {n3(c['p99_us'])} | {n3(c['p999_us'])} | {c['status']} |")
            out.append('')
    lo = [r for r in ab if r['network'] == 'loopback']
    if lo:
        LN = {'garnet': 'Garnet', 'base': 'TomoKV, io_uring', 'epoll': 'TomoKV, epoll', 'rl': 'TomoKV + local reads, io_uring', 'rlepoll': 'TomoKV + local reads, epoll', 'cq8rl': 'TomoKV + local reads, io_uring, 8 completions per pass'}
        out += ['**TomoKV with local reads on epoll against Garnet (loopback, 32 server cores, whole pipelines; million requests/s, min to max of three windows)**', '',
                '| Cell | ' + ' | '.join(LN.values()) + ' |', '|---|' + '---|' * len(LN)]
        for op in ('GET', 'GET:SET 9:1', 'GET:SET 1:1', 'SET'):
            for pipe in (8, 16, 32):
                cs = [acell('loopback', 32, op, pipe, a) for a in LN]
                if not any(cs): continue
                out.append(f'| {op}, P{pipe} | ' + ' | '.join('—' if c is None else f"{float(c['mops_median']):.2f} ({float(c['mops_min']):.2f} to {float(c['mops_max']):.2f})" for c in cs) + ' |')
        out.append('')
    out += ['Every cell and arm, with cycles, IPC, interrupts, the server\'s own counters and the latency at saturation, is in `batching-ablation.tsv`; the cells on 32 server cores over the network are there too.', '']
except FileNotFoundError:
    pass
except Exception as e:
    out += [f'(batching ablation section not generated: {type(e).__name__}: {str(e)[:100]})', '']
# ---- network engine: epoll against io_uring (27 November; tables/batching-ablation.tsv)
try:
    import csv as _csv5, re as _re5, os as _os5
    ab5 = list(_csv5.DictReader(open(T + 'tables/batching-ablation.tsv'), delimiter='\t'))
    def g5(net, cpus, op, pipe, arm, conns='1024', run=None):
        c = [r for r in ab5 if r['network'] == net and r['server_cpus'] == str(cpus) and r['operation'] == op and r['pipeline'] == str(pipe) and r['arm'] == arm and r['connections'] == conns]
        if run is not None: c = [r for r in c if r['run'].endswith(run)]
        else: c = [r for r in c if not _re5.search(r'-r\d+$', r['run'])]
        return c[0] if c else None
    def pair(net, cpus, op, pipe, a='base', b='epoll', conns='1024', ra=None, rb=None):
        x, y = g5(net, cpus, op, pipe, a, conns, ra), g5(net, cpus, op, pipe, b, conns, rb)
        if not x or not y: return None
        d = 100 * (float(y['mops_median']) / float(x['mops_median']) - 1)
        return f"{float(x['mops_median']):.2f} | {float(y['mops_median']):.2f} | {'level' if abs(d) < 1 else f'{d:+.1f}%'}"
    out += ['## Network engine: epoll against io_uring (27 November; TomoKV 1.1.2 fused, the same binary with `--net-io epoll`; whole pipelines, 256-byte values, 1,024 connections unless stated)', '',
            'Million requests per second, io_uring | epoll | epoll against io_uring. Each pair was measured within a few minutes (at GET pipelines 4, 16 and 32 the repeat pairs at the end of the afternoon, because the released build drifted up to +5% at depth over the afternoon and the first pairs there were up to 2 h apart).', '',
            '| Cell | io_uring | epoll | epoll against io_uring |', '|---|---|---|---|']
    rowsx = [('GET, P1, 8 cores, network', ('network', 8, 'GET', 1)), ('GET, P4, 8 cores, network (repeat pair)', ('network', 8, 'GET', 4, 'base', 'epoll', '1024', '-r2', '-r2')),
             ('GET, P16, 8 cores, network (repeat pair)', ('network', 8, 'GET', 16, 'base', 'epoll', '1024', '-r3', '-r2')), ('GET, P32, 8 cores, network (repeat pair)', ('network', 8, 'GET', 32, 'base', 'epoll', '1024', '-r3', '-r2')),
             ('SET, P1, 8 cores, network', ('network', 8, 'SET', 1)), ('SET, P4, 8 cores, network', ('network', 8, 'SET', 4)), ('SET, P16, 8 cores, network', ('network', 8, 'SET', 16)), ('SET, P32, 8 cores, network', ('network', 8, 'SET', 32)),
             ('GET:SET 9:1, P16, 8 cores, network', ('network', 8, 'GET:SET 9:1', 16)), ('GET, P16, 2 cores, network', ('network', 2, 'GET', 16)),
             ('GET, P1, 32 cores, network', ('network', 32, 'GET', 1)), ('GET, P4, 32 cores, network', ('network', 32, 'GET', 4)), ('GET, P8, 32 cores, network (both at the link)', ('network', 32, 'GET', 8)),
             ('SET, P1, 32 cores, network', ('network', 32, 'SET', 1)), ('SET, P4, 32 cores, network', ('network', 32, 'SET', 4))]
    rowsx += [(f'GET, P{p}, 32 cores, loopback', ('loopback', 32, 'GET', p)) for p in (4, 8, 16, 32)] + [(f'SET, P{p}, 32 cores, loopback', ('loopback', 32, 'SET', p)) for p in (16, 32)]
    rowsx += [(f'{op}, P{p}, 32 cores, loopback, local reads on', ('loopback', 32, op, p, 'rl', 'rlepoll')) for op, p in (('GET', 16), ('GET', 32), ('GET:SET 9:1', 16), ('GET:SET 9:1', 32), ('GET:SET 1:1', 16), ('GET:SET 1:1', 32))]
    for label, args in rowsx:
        v = pair(*args)
        if v: out.append(f'| {label} | {v} |')
    out += ['', '**By core count (GET, pipeline 1, network)**', '', '| Server cores | io_uring | epoll | epoll against io_uring |', '|---|---|---|---|']
    for c in (1, 2, 4, 8, 16, 32):
        v = pair('network', c, 'GET', 1)
        if v: out.append(f'| {c} | {v} |')
    out += ['', '**By connection count (GET, pipeline 1, network, 8 cores)**', '', '| Connections | io_uring | epoll | epoll against io_uring |', '|---|---|---|---|']
    for n in ('64', '256', '1024', '4096'):
        v = pair('network', 8, 'GET', 1, conns=n)
        if v: out.append(f'| {int(n):,} | {v} |')
    if _os5.path.exists(T + 'tables/batching-ablation-latency.tsv'):
        lc5 = {}
        for c in _csv5.DictReader(open(T + 'tables/batching-ablation-latency.tsv'), delimiter='\t'):
            parts = c['cell'].split('-'); lc5[(parts[2][1:], parts[-1], c['offered_mops'])] = c
        out += ['', '**Latency at the same rates (GET, 8 cores, network; open loop, 20 s, from the intended send time): p99 in microseconds, io_uring | epoll**', '', '| Pipeline | Offered M req/s | io_uring p50 / p99 / p99.9 | epoll p50 / p99 / p99.9 |', '|---|---|---|---|']
        for (pl, arm, off), c in sorted(lc5.items(), key=lambda kv: (int(kv[0][0]), float(kv[0][2]))):
            if arm != 'base': continue
            e = lc5.get((pl, 'epoll', off))
            if e: out.append(f"| {pl} | {float(off):.2f} | {float(c['p50_us']):.0f} / {float(c['p99_us']):.0f} / {float(c['p999_us']):.0f} | {float(e['p50_us']):.0f} / {float(e['p99_us']):.0f} / {float(e['p999_us']):.0f} |")
    out += ['', 'Mechanism and limits: record page section 102w (part B).', '']
except FileNotFoundError:
    pass
except Exception as e:
    out += [f'(epoll against io_uring section not generated: {type(e).__name__}: {str(e)[:100]})', '']
print('\n'.join(out))
