# TomoKV 1.1.6 throughput grid

Measurements of TomoKV 1.1.6 against Garnet 2.2.8, Dragonfly 2.1 (default and classic connection loop) and Redis 8.10.3 on one AMD EPYC 9754 (128 cores, 16 eight-core L3 domains). This branch holds only this grid.

## Explorer

[rank-grid.html](rank-grid.html) has two tabs. **Ranks** ranks every server configuration in every cell of this grid, of the
client sweep (64 to 4,096 connections) and of the value-size sweep (32 B to 4 KiB), by throughput, p50 or p99 latency, cycles or
instructions per request, or IPC; pick a slice, then click a column to sort the servers by their rank there. **Perf** shows, for any
grid cell, each server's counters and where its cycles go (server code, runtime and libraries, kernel network stack, other kernel),
with its top functions from the profiled pass. Download the file and open it in a browser (GitHub shows HTML files as source). A few
TomoKV cells use 1.1.7 values, marked in the page: 1.1.6 starved some connections under capped passes there, and 1.1.7 fixed it.

## Method

- Server on cores 0 to N-1 (8, 16, 32, 48, 64); load generator on the other 64 cores and their SMT siblings: one memtier_benchmark 2.5.1 process with up to 128 threads.
- Closed loop, 1,024 connections, 4,194,304 keys, 256-byte values, uniform keys, 100% GET hits; 5 s warm-up, 15 s measured; three repeats per cell, run as three full passes.
- Network runs cross a 25 Gbit/s link between network namespaces on the same host. A run is LINE when the busier direction of the server NIC reaches 22.5 Gbit/s over the measured interval; LINE cells were run again on loopback.
- TomoKV runs fused mode (thread-mode 1s) with write-back policy 2, NIC-core placement, atomics on, reordering off; ReadLocal off or on; network engine io_uring or epoll. Competitors boot exactly as in the November 2026 paper campaign. November campaign cells are reused for the competitors at 32 cores (not in this branch).
- Latency columns are memtier closed-loop latency from send, in microseconds, per class (total, GET, SET). histograms/ holds the HDR histograms of the measured phase.
- Profiled runs (profiles/) are explanation, never throughput results.

## Completion

| Plan | Runs | Status ok | LINE |
| --- | --- | --- | --- |
| budget-r1 | 32 | 32 | 0 |
| budget-r2 | 32 | 32 | 0 |
| budget-r3 | 32 | 32 | 0 |
| conn-r1 | 64 | 64 | 0 |
| conn-r2 | 64 | 64 | 0 |
| conn-r3 | 64 | 64 | 0 |
| gap32loop | 141 | 141 | 0 |
| gridloop-fill | 495 | 494 | 0 |
| gridloop-r1 | 127 | 126 | 0 |
| gridloop-r2 | 124 | 124 | 0 |
| gridloop-r3 | 133 | 133 | 0 |
| grid-r1 | 676 | 663 | 127 |
| grid-r2 | 674 | 659 | 124 |
| grid-r3 | 674 | 660 | 133 |
| prof | 750 | 750 | 76 |
| value-1024-r1 | 16 | 16 | 0 |
| value-1024-r2 | 16 | 16 | 0 |
| value-1024-r3 | 16 | 16 | 0 |
| value-256-r1 | 16 | 16 | 0 |
| value-256-r2 | 16 | 16 | 0 |
| value-256-r3 | 16 | 16 | 0 |
| value-32-r1 | 16 | 16 | 0 |
| value-32-r2 | 16 | 16 | 0 |
| value-32-r3 | 16 | 16 | 0 |
| value-4096-r1 | 16 | 16 | 0 |
| value-4096-r2 | 16 | 16 | 0 |
| value-4096-r3 | 16 | 16 | 0 |

Exported 2026-12-05 08:02 CST.
