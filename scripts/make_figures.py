#!/usr/bin/env python3
"""make_figures.py [--png]: draws every figure of the README from the files under data/ and writes them to figures/
as SVG, once for a light and once for a dark background (NAME-light.svg, NAME-dark.svg). Needs matplotlib.
--png also writes PNG copies (for a quick look; not part of the repository)."""
import csv, gzip, math, re, statistics, sys
from collections import defaultdict
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, FixedLocator, NullLocator

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / 'data'; F = ROOT / 'figures'
F.mkdir(exist_ok=True)
PNG = '--png' in sys.argv

THEMES = {
    'light': dict(surface='#fcfcfb', text='#0b0b0b', text2='#52514e', grid='#e4e3de', axis='#b9b7af',
                  series=['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4']),
    'dark': dict(surface='#1a1a19', text='#f0efec', text2='#c3c2b7', grid='#33322f', axis='#5c5b56',
                 series=['#3987e5', '#d95926', '#199e70', '#c98500', '#d55181']),
}
# identity follows the server, in a fixed order
SERVERS = [('tomokv-1s', 'TomoKV', 'o'), ('garnet', 'Garnet', 's'), ('dragonfly', 'Dragonfly', '^'), ('dragonfly-classic', 'Dragonfly (classic loop)', 'v'), ('redis', 'Redis', 'D')]
SLOT = {e: i for i, (e, _, _) in enumerate(SERVERS)}

def tsv(path):
    opener = gzip.open if str(path).endswith('.gz') else open
    with opener(path, 'rt') as f:
        return list(csv.DictReader(f, delimiter='\t'))
def num(v):
    try: return float(v)
    except (TypeError, ValueError): return None
def pipe_of(facet):
    m = re.search(r'pipeline=(\d+)', facet); return int(m.group(1)) if m else None
def cores_of(facet):
    m = re.search(r'cores=(\d+)', facet); return int(m.group(1)) if m else None

def style(fig, axes, th):
    fig.patch.set_facecolor(th['surface'])
    for ax in axes:
        ax.set_facecolor(th['surface'])
        for side in ('top', 'right'): ax.spines[side].set_visible(False)
        for side in ('left', 'bottom'): ax.spines[side].set_color(th['axis'])
        ax.tick_params(colors=th['text2'], labelsize=9, length=3)
        ax.grid(True, axis='y', color=th['grid'], linewidth=0.8)
        ax.set_axisbelow(True)
        ax.xaxis.label.set_color(th['text2']); ax.yaxis.label.set_color(th['text2'])
        ax.title.set_color(th['text'])
FIGNUM = {'Throughput by pipeline depth, over the network': 'A1', 'Server capacity without the network, whole pipelines over loopback': 'A2',
          'Scaling with server cores': 'A3', 'What one GET costs the server, by pipeline depth': 'A4', 'Batching ablation: cut one loop width, keep the rest': 'A5',
          'The send is the cost that batching amortizes': 'A6', 'epoll against io_uring, the same binary': 'A7', 'Tail latency at the same request rates, io_uring and epoll': 'A8',
          'Split mode needs the right split; fused mode needs none': 'A9', 'Fused against split mode on TomoKV 1.1.2, over loopback': 'A10'}
def header(fig, th, title, subtitle):
    title = f'Figure {FIGNUM[title]}.  {title}' if title in FIGNUM else title
    fig.text(0.012, 0.975, title, ha='left', va='top', fontsize=13, fontweight='bold', color=th['text'])
    fig.text(0.012, 0.915, subtitle, ha='left', va='top', fontsize=9.5, color=th['text2'])
def save(fig, name, theme):
    fig.savefig(F / f'{name}-{theme}.svg', format='svg', facecolor=fig.get_facecolor(), metadata={'Date': None})
    if PNG: fig.savefig(F / f'{name}-{theme}.png', format='png', dpi=110, facecolor=fig.get_facecolor())
    plt.close(fig)
def endlabels(ax, items, th, xpad=1.08, min_gap=None):
    """items: list of (x, y, text). Labels right of the last point, nudged apart vertically; text in text ink."""
    if not items: return
    lo, hi = ax.get_ylim(); gap = min_gap or (hi - lo) * 0.055
    items = sorted(((x, y, t.replace(' (classic loop)', ' classic')) for x, y, t in items), key=lambda t: t[1]); placed = []
    for x, y, txt in items:
        yy = max(y, placed[-1] + gap) if placed else y
        placed.append(yy)
        ax.annotate(txt, xy=(x, y), xytext=(x * xpad if ax.get_xscale() == 'log' else x, yy), textcoords='data', fontsize=8.5,
                    color=th['text2'], va='center', ha='left', annotation_clip=False)
def log2_axis(ax, ticks, label):
    ax.set_xscale('log', base=2)
    ax.xaxis.set_major_locator(FixedLocator(ticks)); ax.xaxis.set_minor_locator(NullLocator())
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}'))
    ax.set_xlabel(label, fontsize=9.5)

cells = [r for r in tsv(D / 'cells/all-cells.tsv') if r['class'] == 'ALL']
eff = tsv(D / 'cells/efficiency-cells.tsv')
ab = tsv(D / 'batching-ablation/batching-ablation.tsv')
lat = tsv(D / 'batching-ablation/batching-ablation-latency.tsv')
deep = tsv(D / 'whole-pipeline/deep-read.tsv')
surf = tsv(D / 'split-mode/split-mode-surface.tsv')
camp = tsv(D / 'split-mode/split-mode.tsv')

def campaign_cell(row, engine, facet, network='nic'):
    """The campaign's main stages only (A-main: other servers, B-main: TomoKV 1.1), local reads off."""
    c = [r for r in cells if r['row'] == row and r['engine'] == engine and r['facet'] == facet and r['network'] == network
         and r['source'] in ('A-main', 'B-main') and r['read_local'] in ('0', '') and r['reorder'] in ('0', '')]
    return c[0] if c else None

# 1. throughput over the network by pipeline depth --------------------------------------------------------------
def fig_throughput_network(theme):
    th = THEMES[theme]; fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6)); fig.subplots_adjust(left=0.07, right=0.88, top=0.80, bottom=0.13, wspace=0.62)
    style(fig, axes, th)
    header(fig, th, 'Throughput by pipeline depth, over the network',
           '32 server cores, 1,024 connections, 256-byte values; median of 3 runs. Hollow markers: limited by the 25 Gbit/s link, not by the server.')
    for ax, (row, op) in zip(axes, (('C01', 'GET'), ('C02', 'SET'))):
        labels = []
        for eng, name, mk in SERVERS:
            pts = []
            for p in (1, 4, 16, 32):
                c = campaign_cell(row, eng, f'value_bytes=256,pipeline={p}')
                if c: pts.append((p, num(c['mops_median']), 'LINE' in c['limit']))
            if not pts: continue
            col = th['series'][SLOT[eng]]
            ax.plot([p for p, _, _ in pts], [v for _, v, _ in pts], color=col, linewidth=1.6, zorder=2)
            for p, v, line in pts:
                ax.plot([p], [v], marker=mk, markersize=6.5, color=col, markerfacecolor=th['surface'] if line else col, markeredgewidth=1.4, zorder=3)
            labels.append((pts[-1][0], pts[-1][1], name.replace(' (classic loop)', ' classic')))
        log2_axis(ax, [1, 4, 16, 32], 'Pipeline depth (requests in flight per connection)')
        ax.set_ylim(0, 12.5); ax.set_ylabel('Million requests per second', fontsize=9.5)
        ax.set_title(op, loc='left', fontsize=11, fontweight='bold')
        endlabels(ax, labels, th)
    save(fig, 'throughput-network', theme)

# 2. whole pipelines over loopback --------------------------------------------------------------------------------
def fig_throughput_loopback(theme):
    th = THEMES[theme]; fig, axes = plt.subplots(1, 4, figsize=(12.5, 4.4), sharey=True); fig.subplots_adjust(left=0.06, right=0.985, top=0.70, bottom=0.14, wspace=0.12)
    style(fig, axes, th)
    header(fig, th, 'Server capacity without the network, whole pipelines over loopback',
           '32 server cores, 1,024 connections, 256-byte values; closed loop, median of 3 runs. TomoKV 1.1.2 (1.1.1 where 1.1.2 was not measured).')
    series = [('tomokv', '0', 'TomoKV', SLOT['tomokv-1s'], 'o', '-'), ('tomokv', '1', 'TomoKV + local reads', SLOT['tomokv-1s'], 'o', '--'),
              ('garnet', '', 'Garnet', SLOT['garnet'], 's', '-'), ('dragonfly', '', 'Dragonfly', SLOT['dragonfly'], '^', '-'), ('redis', '', 'Redis', SLOT['redis'], 'D', '-')]
    handles = []
    for ax, (mix, title) in zip(axes, (('get', 'GET'), ('91', 'GET:SET 9:1'), ('11', 'GET:SET 1:1'), ('set', 'SET'))):
        for eng, rl, name, slot, mk, ls in series:
            pts = []
            for p in (4, 8, 16, 32):
                c = [r for r in deep if r['mix'] == mix and r['pipeline'] == str(p) and r['engine'] == eng and (eng != 'tomokv' or r['read_local'] == rl)]
                if eng == 'tomokv':
                    c = sorted(c, key=lambda r: r['tomokv_version'], reverse=True)
                if c and num(c[0]['mops_median']): pts.append((p, num(c[0]['mops_median'])))
            if not pts: continue
            h, = ax.plot([p for p, _ in pts], [v for _, v in pts], color=th['series'][slot], linestyle=ls, marker=mk, markersize=6, markerfacecolor=th['series'][slot] if ls == '-' else th['surface'], markeredgewidth=1.4, linewidth=1.6, label=name)
            if ax is axes[0]: handles.append(h)
        log2_axis(ax, [4, 8, 16, 32], 'Pipeline depth'); ax.set_title(title, loc='left', fontsize=11, fontweight='bold')
    axes[0].set_ylabel('Million requests per second', fontsize=9.5); axes[0].set_ylim(0, 30)
    leg = fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(0.012, 0.84), ncol=5, frameon=False, fontsize=9)
    for t in leg.get_texts(): t.set_color(th['text2'])
    save(fig, 'throughput-loopback', theme)

# 3. core scaling -------------------------------------------------------------------------------------------------
def fig_core_scaling(theme):
    th = THEMES[theme]; fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6)); fig.subplots_adjust(left=0.07, right=0.88, top=0.80, bottom=0.13, wspace=0.55)
    style(fig, axes, th)
    header(fig, th, 'Scaling with server cores',
           'GET:SET 1:1 at pipeline 16, 1,024 connections, 256-byte values; median of 3 runs. Hollow markers: limited by the 25 Gbit/s link.')
    cs = [r for r in tsv(D / 'cells/core-scaling.tsv') if r['class'] == 'ALL']
    for ax, net in zip(axes, ('nic', 'loopback')):
        labels = []
        for eng, name, mk in SERVERS:
            pts = []
            for c in (1, 2, 4, 8, 16, 32, 64):
                if net == 'nic':
                    r = campaign_cell('C06', eng, f'cores={c},pipeline=16')
                else:
                    rr = [r for r in cs if r['network'] == 'loopback' and r['engine'] == eng and r['facet'] == f'cores={c},pipeline=16' and r['read_local'] in ('0', '')]
                    r = sorted(rr, key=lambda r: r['tomokv_version'], reverse=True)[0] if rr else None
                if r and num(r['mops_median']): pts.append((c, num(r['mops_median']), 'LINE' in r['limit']))
            if not pts: continue
            col = th['series'][SLOT[eng]]
            ax.plot([c for c, _, _ in pts], [v for _, v, _ in pts], color=col, linewidth=1.6, zorder=2)
            for c, v, line in pts:
                ax.plot([c], [v], marker=mk, markersize=6, color=col, markerfacecolor=th['surface'] if line else col, markeredgewidth=1.4, zorder=3)
            labels.append((pts[-1][0], pts[-1][1], name + (' 1.1.2' if (net == 'loopback' and eng == 'tomokv-1s') else '')))
        log2_axis(ax, [1, 2, 4, 8, 16, 32, 64], 'Server cores'); ax.set_ylabel('Million requests per second', fontsize=9.5); ax.set_ylim(bottom=0)
        ax.set_title('Over the network' if net == 'nic' else 'Over loopback (no link limit)', loc='left', fontsize=11, fontweight='bold')
        endlabels(ax, labels, th)
    save(fig, 'core-scaling', theme)

# 4. cost per request ---------------------------------------------------------------------------------------------
def fig_cost_per_request(theme):
    th = THEMES[theme]; fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6)); fig.subplots_adjust(left=0.08, right=0.87, top=0.80, bottom=0.13, wspace=0.5)
    style(fig, axes, th)
    header(fig, th, 'What one GET costs the server, by pipeline depth',
           'Instructions per request on the server cores (perf stat); network, 32 cores, 1,024 connections, 256-byte values.')
    for ax, (col_name, title) in zip(axes, (('instructions_per_request_user', 'User-space instructions per GET'), ('instructions_per_request_kernel', 'Kernel instructions per GET'))):
        labels = []
        for eng, name, mk in SERVERS:
            pts = []
            for p in (1, 4, 8, 16, 32):
                c = [r for r in eff if r['row'] == 'C01' and r['network'] == 'nic' and r['engine'] == eng and r['facet'] == f'value_bytes=256,pipeline={p}'
                     and r['read_local'] in ('0', '') and r['source'] in ('A-main', 'B-main', 'V11-presentation') and num(r[col_name])]
                c = sorted(c, key=lambda r: r['source'] != ('B-main' if eng == 'tomokv-1s' else 'A-main'))
                if c: pts.append((p, num(c[0][col_name])))
            if not pts: continue
            col = th['series'][SLOT[eng]]
            ax.plot([p for p, _ in pts], [v for _, v in pts], color=col, linewidth=1.6, marker=mk, markersize=6, markeredgewidth=1.4)
            labels.append((pts[-1][0], pts[-1][1], name))
        log2_axis(ax, [1, 4, 8, 16, 32], 'Pipeline depth'); ax.set_ylim(bottom=0)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v / 1000:g}k' if v else '0'))
        ax.set_title(title, loc='left', fontsize=11, fontweight='bold')
        endlabels(ax, labels, th)
    save(fig, 'cost-per-request', theme)

def abget(run):
    c = [r for r in ab if r['run'] == run]; return c[0] if c else None

# 5. ablation ladder ----------------------------------------------------------------------------------------------
def fig_ablation_widths(theme):
    th = THEMES[theme]; fig, ax = plt.subplots(figsize=(10.5, 4.8)); fig.subplots_adjust(left=0.07, right=0.70, top=0.80, bottom=0.13)
    style(fig, [ax], th)
    header(fig, th, 'Batching ablation: cut one loop width, keep the rest',
           'TomoKV 1.1.2, GET at pipeline 32, network, 8 server cores, 1,024 connections; rate relative to the released build in the same cell.')
    loops = [('Replies sent per write-back service', {1: 'wbw1', 2: 'wbw2', 4: 'wbw4', 8: 'wbw8', 16: 'wbw16'}, 'o'),
             ('Parse and execute width', {1: 'w1', 2: 'w2', 4: 'w4', 8: 'w8', 16: 'w16'}, 's'),
             ('Parse width alone', {1: 'if1', 4: 'if4', 8: 'if8', 16: 'if16'}, '^'),
             ('Requests in flight per connection', {1: 'rob1', 4: 'rob4', 16: 'rob16'}, 'D')]
    firsts = []
    for i, (name, arms, mk) in enumerate(loops):
        pts = [(w, num(abget(f'c8-get-p32-{a}')['percent_of_base'])) for w, a in sorted(arms.items()) if abget(f'c8-get-p32-{a}')]
        pts.append((32, 100.0))
        ax.plot([w for w, _ in pts], [v for _, v in pts], color=th['series'][i], linewidth=1.6, marker=mk, markersize=6.5, markeredgewidth=1.4, label=name)
        w1 = [v for w, v in pts if w == 1]
        if w1: firsts.append(w1[0])
    ax.axhline(100, color=th['axis'], linewidth=1, linestyle=(0, (4, 3)))
    log2_axis(ax, [1, 2, 4, 8, 16, 32], 'Width (32 = the released build; its in-flight window is 64)')
    ax.set_ylim(0, 110); ax.set_ylabel('Rate, % of the released build', fontsize=9.5)
    ax.set_xlim(0.6, 40)
    placed = []
    for v in sorted(firsts):
        y = max(v, placed[-1] + 5) if placed else v
        placed.append(y)
        ax.annotate(f'{v:.0f}%', xy=(1, v), xytext=(0.88, y), textcoords='data', ha='right', va='center', fontsize=8.5, color=th['text2'])
    leg = ax.legend(loc='upper left', bbox_to_anchor=(1.02, 1.0), frameon=False, fontsize=9)
    for t in leg.get_texts(): t.set_color(th['text2'])
    save(fig, 'ablation-widths', theme)

# 6. kernel cost against replies per send ------------------------------------------------------------------------
def fig_ablation_send_cost(theme):
    th = THEMES[theme]; fig, ax = plt.subplots(figsize=(10.5, 4.8)); fig.subplots_adjust(left=0.08, right=0.97, top=0.80, bottom=0.13)
    style(fig, [ax], th)
    pts = []
    for a in ('wbw1', 'wbw2', 'wbw4', 'wbw8', 'wbw16', 'base'):
        r = abget(f'c8-get-p32-{a}')
        if r: pts.append((num(r['replies_per_send_since_boot']), num(r['instr_kernel_per_req']), a))
    # least squares fit of k = a + b / n
    xs = [1 / n for n, _, _ in pts]; ys = [k for _, k, _ in pts]; mx, my = statistics.mean(xs), statistics.mean(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); a = my - b * mx
    header(fig, th, 'The send is the cost that batching amortizes',
           'Kernel instructions per GET against replies per send: write-back width 1 to 16 and the released build; GET, pipeline 32, 8 cores.')
    grid = [1 + i * 0.25 for i in range(0, 120)]
    ax.plot(grid, [a + b / g for g in grid], color=th['axis'], linewidth=1.2, linestyle=(0, (4, 3)), zorder=1)
    ax.annotate(f'dashed: {a:,.0f} + {b:,.0f} / replies per send', xy=(3, a + b / 3), xytext=(14, 10), textcoords='offset points', fontsize=9, color=th['text2'])
    ax.plot([n for n, _, _ in pts], [k for _, k, _ in pts], linestyle='none', marker='o', markersize=7, color=th['series'][0], zorder=3)
    names = {'wbw1': 'width 1', 'wbw2': 'width 2', 'wbw4': 'width 4', 'wbw8': 'width 8', 'wbw16': 'width 16', 'base': 'released'}
    for n, k, arm in pts:
        ax.annotate(names[arm], xy=(n, k), xytext=(6, 6), textcoords='offset points', fontsize=8.5, color=th['text2'])
    log2_axis(ax, [1, 2, 4, 8, 16, 32], 'Replies per send')
    ax.set_ylim(0, max(ys) * 1.12); ax.set_ylabel('Kernel instructions per GET', fontsize=9.5)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v / 1000:g}k' if v else '0'))
    save(fig, 'ablation-send-cost', theme)

def pairs():
    """epoll against io_uring: the same pairing rule as the data page: latest runs of both arms if epoll was repeated."""
    rep = lambda run: int(m.group(1)) if (m := re.search(r'-r(\d+)$', run)) else 1
    g = defaultdict(list)
    for r in ab:
        fam = 'plain' if r['arm'] in ('base', 'epoll') else 'rl' if r['arm'] in ('rl', 'rlepoll') else None
        if fam: g[(r['network'], r['server_cpus'], r['operation'], r['pipeline'], r['connections'], fam)].append(r)
    out = {}
    for key, rows in g.items():
        io = [r for r in rows if r['arm'] in ('base', 'rl')]; ep = [r for r in rows if r['arm'] in ('epoll', 'rlepoll')]
        if not io or not ep: continue
        latest = any(rep(r['run']) > 1 for r in ep)
        pick = (lambda arr: max(arr, key=lambda r: rep(r['run']))) if latest else (lambda arr: next((r for r in arr if rep(r['run']) == 1), arr[0]))
        x, y = pick(io), pick(ep); out[key] = (num(x['mops_median']), num(y['mops_median']))
    return out

# 7. epoll against io_uring --------------------------------------------------------------------------------------
def fig_epoll(theme):
    th = THEMES[theme]; fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6)); fig.subplots_adjust(left=0.07, right=0.98, top=0.78, bottom=0.14, wspace=0.28)
    style(fig, axes, th)
    header(fig, th, 'epoll against io_uring, the same binary',
           'Rate of epoll relative to io_uring in the same cell; above zero, epoll is faster. Network, 1,024 connections, 256-byte values; each pair measured minutes apart.')
    P = pairs()
    def bars(ax, items, xlabel, title):
        xs = list(range(len(items))); vals = [100 * (e / u - 1) for _, (u, e) in items]
        cols = [th['series'][1] if v >= 0 else th['series'][0] for v in vals]
        ax.bar(xs, vals, color=cols, width=0.62, zorder=2)
        for x, v in zip(xs, vals):
            ax.annotate(f'{v:+.1f}%', xy=(x, v), xytext=(0, 4 if v >= 0 else -12), textcoords='offset points', ha='center', fontsize=8.5, color=th['text2'])
        ax.axhline(0, color=th['axis'], linewidth=1)
        ax.set_xticks(xs); ax.set_xticklabels([k for k, _ in items], fontsize=9); ax.set_xlabel(xlabel, fontsize=9.5)
        ax.set_ylim(-12, 17); ax.set_ylabel('epoll against io_uring, %', fontsize=9.5)
        ax.set_title(title, loc='left', fontsize=11, fontweight='bold')
    cores = [(str(c), P[('network', str(c), 'GET', '1', '1024', 'plain')]) for c in (1, 2, 4, 8, 16, 32) if ('network', str(c), 'GET', '1', '1024', 'plain') in P]
    bars(axes[0], cores, 'Server cores', 'GET, pipeline 1, by core count')
    depth = [(f'P{p}', P[('network', '8', 'GET', str(p), '1024', 'plain')]) for p in (1, 4, 16, 32) if ('network', '8', 'GET', str(p), '1024', 'plain') in P]
    if ('network', '2', 'GET', '16', '1024', 'plain') in P: depth.append(('P16, 2 cores', P[('network', '2', 'GET', '16', '1024', 'plain')]))
    bars(axes[1], depth, 'Pipeline depth (8 server cores unless stated)', 'GET, by pipeline depth')
    save(fig, 'epoll-vs-io-uring', theme)

# 8. latency at fixed rates ---------------------------------------------------------------------------------------
def fig_latency(theme):
    th = THEMES[theme]; fig, axes = plt.subplots(1, 3, figsize=(11.5, 4.4)); fig.subplots_adjust(left=0.06, right=0.98, top=0.72, bottom=0.14, wspace=0.28)
    style(fig, axes, th)
    header(fig, th, 'Tail latency at the same request rates, io_uring and epoll',
           'p99 latency from the intended send time; GET, network, 8 server cores, 1,024 connections; open loop, 20 s per rate, a fresh server each.')
    handles = []
    for ax, p in zip(axes, (1, 4, 16)):
        for i, (arm, name, mk) in enumerate((('base', 'io_uring', 'o'), ('epoll', 'epoll', 's'))):
            rows = sorted([r for r in lat if r['cell'] == f'lat8-get-p{p}-{arm}'], key=lambda r: num(r['offered_mops']))
            if not rows: continue
            h, = ax.plot([num(r['offered_mops']) for r in rows], [num(r['p99_us']) for r in rows], color=th['series'][i], marker=mk, markersize=6.5, linewidth=1.6, label=name)
            if ax is axes[0]: handles.append(h)
        ax.set_xlim(left=0); ax.set_ylim(bottom=0); ax.set_xlabel('Offered million GET per second', fontsize=9.5)
        ax.set_title(f'Pipeline {p}', loc='left', fontsize=11, fontweight='bold')
    axes[0].set_ylabel('p99 latency, microseconds', fontsize=9.5)
    leg = fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(0.012, 0.85), ncol=2, frameon=False, fontsize=9)
    for t in leg.get_texts(): t.set_color(th['text2'])
    save(fig, 'latency-epoll-vs-io-uring', theme)

# 9. split ratio surface (campaign) -------------------------------------------------------------------------------
def fig_split_surface(theme):
    th = THEMES[theme]; fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.9)); fig.subplots_adjust(left=0.07, right=0.97, top=0.72, bottom=0.13, wspace=0.25)
    style(fig, axes, th)
    header(fig, th, 'Split mode needs the right split; fused mode needs none',
           'Split (2s) mode by IO:executor split against fused (1s) mode (dashed). TomoKV 1.1, network, 32 cores, 1,024 connections; pilot runs, median of 3.')
    for ax, p in zip(axes, ('1', '32')):
        labels = []
        for i, (mix, name) in enumerate((('GET:SET 1:1', 'GET:SET 1:1'), ('GET:SET 9:1', 'GET:SET 9:1'))):
            rows = sorted([r for r in surf if r['mix'] == mix and r['pipeline'] == p], key=lambda r: int(r['io_ex_split'].split(':')[0]))
            xs = [int(r['io_ex_split'].split(':')[0]) for r in rows]; ys = [num(r['mops_median']) for r in rows]
            ax.plot(xs, ys, color=th['series'][i], marker='os'[i], markersize=6, linewidth=1.6, label=name)
            one = [r for r in camp if r['mix'] == mix and r['pipeline'] == p and r['role'] == '1s']
            if one:
                v1 = num(one[0]['mops_median'])
                ax.axhline(v1, color=th['series'][i], linewidth=1.1, linestyle=(0, (4, 3)), alpha=0.9)
                labels.append(v1)
        ax.set_xticks([4, 8, 12, 16, 20, 24, 28]); ax.set_xticklabels([f'{x}:{32 - x}' for x in (4, 8, 12, 16, 20, 24, 28)], fontsize=8.5)
        ax.set_xlabel('IO threads : executor threads', fontsize=9.5); ax.set_ylim(bottom=0); ax.set_ylabel('Million commands per second', fontsize=9.5)
        ax.set_title(f'Pipeline {p}', loc='left', fontsize=11, fontweight='bold')
        top = max(labels) if labels else 0
        ax.set_ylim(0, top * 1.18 if top else None)
        ax.annotate('fused (1s), dashed, one line per mix', xy=(4, top), xytext=(0, 6), textcoords='offset points', fontsize=8.5, color=th['text2'])
    handles = [plt.Line2D([], [], color=th['series'][0], marker='o', linewidth=1.6, label='split, GET:SET 1:1'), plt.Line2D([], [], color=th['series'][1], marker='s', linewidth=1.6, label='split, GET:SET 9:1')]
    leg = fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(0.012, 0.865), ncol=2, frameon=False, fontsize=9)
    for t in leg.get_texts(): t.set_color(th['text2'])
    save(fig, 'split-ratio', theme)

# 10. fused against split on 1.1.2 over loopback ----------------------------------------------------------------
def fig_split_112(theme):
    th = THEMES[theme]; fig, ax = plt.subplots(figsize=(10.5, 4.6)); fig.subplots_adjust(left=0.07, right=0.98, top=0.76, bottom=0.12)
    style(fig, [ax], th)
    header(fig, th, 'Fused against split mode on TomoKV 1.1.2, over loopback',
           '32 server cores, whole pipelines, 1,024 connections, 256-byte values; median of 3 windows, all arms of a group measured back to back.')
    groups = [('SET, P32', 'lo32-set-p32', 'epoll', 'with epoll'), ('GET:SET 1:1, P32', 'lo32-mix11-p32', 'rl', 'with local reads'),
              ('GET:SET 9:1, P32', 'lo32-mix91-p32', 'rl', 'with local reads'), ('GET:SET 1:1, P1', 'lo32-mix11-p1', None, '')]
    def best_split(prefix):
        rs = [r for r in ab if r['run'].startswith(prefix + '-s2r') and r['arm'] != 's2r4']
        return max(rs, key=lambda r: num(r['mops_median'])) if rs else None
    def latest(prefix, arm):
        rs = [r for r in ab if r['run'] in (f'{prefix}-{arm}', f'{prefix}-{arm}-r2')]
        return sorted(rs, key=lambda r: r['run'])[-1] if rs else None
    w = 0.26; handles = {}
    for gi, (label, prefix, feat, featname) in enumerate(groups):
        base = latest(prefix, 'base'); best = best_split(prefix); f = latest(prefix, feat) if feat else None
        for j, (r, name) in enumerate(((base, 'fused, io_uring'), (best, 'split, best split'), (f, 'fused, with its features'))):
            if not r: continue
            x = gi + (j - 1) * w; v = num(r['mops_median'])
            b = ax.bar([x], [v], width=w - 0.03, color=th['series'][j], zorder=2, label=name)
            handles[name] = b
            txt = f'{v:.1f}' + (f"\n{r['arm'][3:]}:{32 - int(r['arm'][3:])}" if r['arm'].startswith('s2r') else ('\n' + featname if j == 2 else ''))
            ax.annotate(txt, xy=(x, v), xytext=(0, 3), textcoords='offset points', ha='center', va='bottom', fontsize=8, color=th['text2'])
    ax.set_xticks(range(len(groups))); ax.set_xticklabels([g[0] for g in groups], fontsize=9.5)
    ax.set_ylabel('Million requests per second', fontsize=9.5); ax.set_ylim(0, 25)
    leg = fig.legend(handles=list(handles.values()), labels=list(handles.keys()), loc='upper left', bbox_to_anchor=(0.012, 0.86), ncol=3, frameon=False, fontsize=9)
    for t in leg.get_texts(): t.set_color(th['text2'])
    save(fig, 'split-vs-fused-112', theme)

FIGS = [fig_throughput_network, fig_throughput_loopback, fig_core_scaling, fig_cost_per_request, fig_ablation_widths, fig_ablation_send_cost,
        fig_epoll, fig_latency, fig_split_surface, fig_split_112]
for fn in FIGS:
    for theme in THEMES:
        fn(theme)
print(f'{len(FIGS)} figures x {len(THEMES)} themes -> {F}')
