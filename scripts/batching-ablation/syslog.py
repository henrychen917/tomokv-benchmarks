#!/usr/bin/env python3
"""syslog.py CPULIST OUTFILE [PERIOD_S=1.0] (batching ablation, 27 Nov 2026).
Once per period, for the CPUs in CPULIST (for example 0-7): the wall clock (ns), the sum of ALL interrupt counts of
/proc/interrupts on those CPUs, and from /proc/stat their busy and total jiffies. One line per sample:
    unix_ns <tab> interrupts <tab> busy_jiffies <tab> total_jiffies
Used with a hardware count of far control transfers to separate system calls from interrupts, and for the server
CPU busy share. Runs until SIGTERM/SIGINT. Pin it away from the server and client CPUs (taskset -c 176)."""
import signal, sys, time

def expand(text):
    out = []
    for part in text.split(','):
        lo, _, hi = part.partition('-')
        out += list(range(int(lo), int(hi or lo) + 1))
    return out

cpus = expand(sys.argv[1]); out = open(sys.argv[2], 'w'); period = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
want = set(cpus)
stop = False
def bye(*_):
    global stop
    stop = True
signal.signal(signal.SIGTERM, bye); signal.signal(signal.SIGINT, bye)

def interrupts():
    total = 0
    with open('/proc/interrupts') as f:
        header = f.readline().split()
        index = [i for i, name in enumerate(header) if name.startswith('CPU') and int(name[3:]) in want]
        for line in f:
            parts = line.split()
            if len(parts) < 2:
                continue
            cells = parts[1:1 + len(header)]
            for i in index:
                if i < len(cells) and cells[i].isdigit():
                    total += int(cells[i])
    return total

def jiffies():
    busy = total = 0
    with open('/proc/stat') as f:
        for line in f:
            if not line.startswith('cpu') or line.startswith('cpu '):
                continue
            parts = line.split()
            if int(parts[0][3:]) not in want:
                continue
            v = list(map(int, parts[1:9]))          # user nice system idle iowait irq softirq steal
            total += sum(v); busy += sum(v) - v[3] - v[4]
    return busy, total

next_t = time.monotonic()
while not stop:
    t = time.time_ns(); i = interrupts(); b, tot = jiffies()
    out.write(f'{t}\t{i}\t{b}\t{tot}\n'); out.flush()
    next_t += period
    delay = next_t - time.monotonic()
    if delay > 0:
        time.sleep(delay)
    else:
        next_t = time.monotonic()
