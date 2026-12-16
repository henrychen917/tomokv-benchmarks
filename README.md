# TomoKV 1.2 measurements

Measurements of the published TomoKV 1.2 (release binary sha256 c51c0f75…, tag v1.2 of the TomoKV repository) against Garnet 2.2.8, Dragonfly 2.1 (default and classic connection loop) and Redis 8.10.3 on one AMD EPYC 9754 (128 cores, 16 eight-core L3 domains). Results are added as they come in; the completion table below says what is here.

## Explorer

[rank-grid.html](rank-grid.html) ranks every server configuration in every cell. **Ranks**: the throughput grid (network, with strict-mode twins), the client sweep (64 to 4,096 connections at 8, 16 and 32 cores) and value sizes (32 B to 4 KiB), plus the paper sections as they are added; **Perf**: counters and profiles per grid cell. Download the file and open it in a browser (GitHub shows HTML files as source).

## What is measured

- TomoKV values are from the published 1.2 binary. "Strict" rows are the same configuration with `--strict-order 1` (store order and multi-copy atomicity; requires atomics). Competitor cells were not re-run: the grid, client and value cells are those of branch grid-1.1.6, the section cells those of the 4-7 December campaign (in results/reference/; TomoKV 1.1.7 rows remain there only where 1.2 has not yet run the same configuration).
- Closed-loop rows (grid, sweeps, multi-key, skew, YCSB, data structures, ablation) report throughput and memtier latency from send. Open-loop rows (latency curves, reorder) report latency from the intended send time; their generator accounting columns say whether the offered rate was completed.
- Network runs cross a 25 Gbit/s link between network namespaces on the same host (LINE = the busier NIC direction reached 22.5 Gbit/s). Loopback runs use the same host without the NIC.

## Validity

- `status` is the harness verdict. Runs whose only warning is the CPU-accounting cross-check (the server's own CPU time against its CPU set's) count as valid in the explorer when at most 8% of the server's CPU time fell outside its pinned cores (accounting noise stays below about 5%; Garnet's YCSB runs at 32 cores, depth 1 ran 11-12% off their cores and are excluded). Open-loop runs whose load generator fell behind its schedule are invalid; where the server still completed the offered rate (completed_within_window_ops_s, generator_unsent 0) the explorer marks the latency as generator-limited, otherwise as saturated.
- Atomic-visibility rows carry the oracle counts (checked reads, torn reads).
- results/correctness/ holds the correctness campaign of 14 December, counts only (no performance): the client-side checker (requirements R1 session order, R2 reads never go backwards, R3 value integrity, R4 atomic visibility, R5 reply integrity, R6 no lost acknowledged write; GET:SET, MGET:SET and MGET:MSET at 9:1, 1:1 and 1:9) for the 24 TomoKV 1.2 configurations and the four competitors, TomoKV's paper battery, and the adversarial torn-read probes. Each cell: checked / violations / verdict; CONTROL-OK marks the expected atomics-off tears.
- results/correctness/litmus-tomokv/ and litmus-all-servers/ (16 December) hold the cross-client memory-consistency litmus tests of docs/ARCHITECTURE.md ("Strict order"): per row, checks and outcomes that strict order forbids. litmus-tomokv: all 34 rows on the 8 TomoKV 1.2 configurations, strict and default; litmus-all-servers: the rows that use plain commands on Redis, Garnet, Dragonfly (both loops) and TomoKV. paper-relabeled/: the battery with its controls relabeled on 16 December, and the three reruns of its one untriggered control.
- results/release-check-16dec/ (16 December): the release check's own cells (tests/abbagate.py) on 1.1.7 (arm A) against 1.2 (arm B), three sessions plus a null session with 1.2 in both arms, as per-cell assessments and per-run values, and prof-m47/: perf stat and flat profiles of the m47 MSET cell on both versions.

## Completion

| Group | Run | Runs | ok | CPU-accounting flag only | Other invalid | LINE |
| --- | --- | --- | --- | --- | --- | --- |
| Grid | g12-grid-d | 1050 | 1050 | 0 | 0 | 330 |
| Grid, strict | g12-grid-s | 1050 | 1050 | 0 | 0 | 310 |
| Client sweep | cs12-conn | 576 | 576 | 0 | 0 | 0 |
| Value sizes | value12-32-r1 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-32-r2 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-32-r3 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-256-r1 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-256-r2 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-256-r3 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-1024-r1 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-1024-r2 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-1024-r3 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-4096-r1 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-4096-r2 | 16 | 16 | 0 | 0 | 0 |
| Value sizes | value12-4096-r3 | 16 | 16 | 0 | 0 | 0 |
| YCSB | y12-ycsb-so0 | 192 | 192 | 0 | 0 | 0 |
| YCSB, strict | y12-ycsb-so1 | 192 | 192 | 0 | 0 | 0 |
| ReadLocal reruns | rlint-atomic | 28 | 28 | 0 | 0 | 0 |
| ReadLocal reruns | rlint-multikey | 144 | 144 | 0 | 0 | 0 |
| ReadLocal reruns | rlint-skew | 96 | 96 | 0 | 0 | 0 |
| Reorder | sro12 | 144 | 144 | 0 | 0 | 0 |
| Reorder | sro212 | 144 | 120 | 0 | 24 | 0 |
| Latency curves | lc12 | 144 | 76 | 0 | 68 | 0 |
| Latency curves | lc212 | 72 | 33 | 0 | 39 | 0 |
| Key skew | ssk12 | 288 | 288 | 0 | 0 | 0 |
| Multi-key | smk12 | 576 | 576 | 0 | 0 | 0 |
| Atomic visibility | sa12 | 66 | 66 | 0 | 0 | 0 |
| Data structures | sds12 | 48 | 48 | 0 | 0 | 0 |
| Ablation | ab12 | 486 | 486 | 0 | 0 | 0 |
| Batch-size ablation | bs12 | 288 | 288 | 0 | 0 | 0 |
| Reorder on ordinary workloads | abro12 | 216 | 216 | 0 | 0 | 0 |
| Key skew, 32 cores | ssk32 | 384 | 384 | 0 | 0 | 0 |
| Key skew, 8 cores | ssk8 | 384 | 384 | 0 | 0 | 0 |
| Multi-key, 32 cores | smk32 | 144 | 144 | 0 | 0 | 0 |
| Multi-key, 8 cores | smk8 | 144 | 144 | 0 | 0 | 0 |
| Ablation, 32 cores | ab32 | 162 | 162 | 0 | 0 | 0 |
| Reorder, competitors | sroc12 | 288 | 141 | 0 | 147 | 0 |
| Reorder, closed-loop throughput | srt12 | 576 | 527 | 0 | 49 | 0 |
| Reorder around LPOS | srl12 | 576 | 395 | 0 | 181 | 0 |
| Profiles | pf12 | 450 | 450 | 0 | 0 | 75 |
| Investigation 16 Dec: INCR counters, 1.2 vs 1.1.7 | ce16 | 20 | 20 | 0 | 0 | 0 |
| Investigation 16 Dec: reorder scheduler counters | hc16 | 42 | 37 | 0 | 5 | 0 |
| Investigation 16 Dec: bounded executor drain | db16 | 72 | 67 | 0 | 5 | 0 |
| Investigation 16 Dec: bounded executor drain, batched version | db17 | 138 | 133 | 0 | 5 | 0 |
| Investigation 16 Dec: counters refresh | sds16 | 6 | 6 | 0 | 0 | 0 |
| Reference (4-7 Dec) | sec-ycsb (reference) | 384 | 359 | 25 | 0 | 0 |
| Reference (4-7 Dec) | sec-skew (reference) | 384 | 369 | 15 | 0 | 0 |
| Reference (4-7 Dec) | sec-multikey (reference) | 576 | 562 | 11 | 3 | 0 |
| Reference (4-7 Dec) | sec-atomic (reference) | 56 | 41 | 3 | 12 | 0 |
| Reference (4-7 Dec) | sec-structures (reference) | 96 | 96 | 0 | 0 | 0 |
| Reference (4-7 Dec) | sec-reorder (reference) | 0 | 0 | 0 | 0 | 0 |
| Reference (4-7 Dec) | sec-reorder2 (reference) | 0 | 0 | 0 | 0 | 0 |
| Reference (4-7 Dec) | latency (reference) | 288 | 97 | 0 | 191 | 0 |
| Reference (4-7 Dec) | latency2 (reference) | 144 | 44 | 0 | 100 | 0 |
| Reference (4-7 Dec) | ablation (reference) | 0 | 0 | 0 | 0 | 0 |

`results/<run>.csv` columns: configuration and flags, harness status and warnings, `mops` (millions of operations per second), CPU cycles and instructions per request, NIC rates, and for every command class `<class>_ops_s`, `<class>_p50_us`, `<class>_p99_us`, `<class>_p999_us`.

Exported 2026-12-16 20:09 CST.
