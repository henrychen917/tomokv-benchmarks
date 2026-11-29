# TomoKV benchmarks: data appendix

This repository is the data appendix of the TomoKV paper. It holds the processed results of the benchmark campaign of November 2026, in which [TomoKV](https://github.com/henrychen917/tomokv), a Redis-compatible key-value server, was measured against Redis, Garnet and Dragonfly on one 128-core AMD EPYC 9754 machine: 1,709 cells from 6,293 runs, profiles, a batching ablation, comparisons of network engines and threading modes, latency and correctness results, the scripts that made the tables, and Figures A1 to A10 and Tables A1 to A3 below.

**Version.** The paper cites the tag [`v1.0`](https://github.com/henrychen917/tomokv-benchmarks/tree/v1.0). Later commits may add data; the tagged files do not change.

## How to cite

```bibtex
@misc{tomokv_benchmarks_2026,
  title        = {{TomoKV} benchmarks: data appendix},
  author       = {{The TomoKV authors}},
  year         = {2026},
  howpublished = {\url{https://github.com/henrychen917/tomokv-benchmarks}},
  note         = {Version v1.0}
}
```

GitHub's "Cite this repository" button gives the same reference from [`CITATION.cff`](CITATION.cff).

## Contents

1. [Throughput](#1-throughput): Figures A1 to A3
2. [Cost per request](#2-cost-per-request): Figure A4
3. [Batching ablation](#3-batching-ablation): Figures A5 and A6
4. [Network engine: epoll and io_uring](#4-network-engine-epoll-and-io_uring): Figures A7 and A8
5. [Threading: fused and split](#5-threading-fused-and-split): Figures A9 and A10
6. [Correctness](#6-correctness): Table A1
7. [Memory per key](#7-memory-per-key): Table A2
8. [The data](#8-the-data): Table A3
9. [How it was measured](#9-how-it-was-measured)
10. [Reproducing the figures](#10-reproducing-the-figures)

## 1. Throughput

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/throughput-network-dark.svg">
  <img alt="Figure A1: throughput by pipeline depth over the network, GET and SET, for TomoKV, Garnet, Dragonfly with both loops, and Redis" src="figures/throughput-network-light.svg" width="100%">
</picture>

**Figure A1. Throughput by pipeline depth, over the network** (32 server cores). At pipeline 1 TomoKV serves 2.70 million GET/s, against 2.43 for Dragonfly's classic loop, 2.04 for Dragonfly, 1.94 for Garnet and 1.08 for Redis. From pipeline 16 on, TomoKV and Garnet both reach the 25 Gbit/s link (hollow markers: about 11 million GET/s); Dragonfly reaches 6.4 to 6.7 and Redis 2.0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/throughput-loopback-dark.svg">
  <img alt="Figure A2: whole-pipeline throughput over loopback for four mixes" src="figures/throughput-loopback-light.svg" width="100%">
</picture>

**Figure A2. Server capacity without the network** (whole pipelines over loopback, 32 server cores). With local reads on, TomoKV leads in read-heavy work up to pipeline 16 (GET at pipeline 4: 12.1 against Garnet's 7.9 million/s; at 16: 23.5 against 21.5). Garnet leads at pipeline 32 (GET 27.0 against 24.6) and in the write-heavy mixes (SET at pipeline 32: 22.4 against 15.7).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/core-scaling-dark.svg">
  <img alt="Figure A3: throughput by server core count over the network and over loopback" src="figures/core-scaling-light.svg" width="100%">
</picture>

**Figure A3. Scaling with server cores** (GET:SET 1:1, pipeline 16). TomoKV leads from 1 to 4 cores (1 core: 1.08 against Garnet's 0.29 million/s) and is level at 8; from 16 cores on Garnet scales further (32 cores, network: 13.9 against 10.8 million/s; 64 cores, loopback: 21.4 against 13.9, or 16.8 with local reads).

## 2. Cost per request

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/cost-per-request-dark.svg">
  <img alt="Figure A4: user and kernel instructions per GET by pipeline depth for each server" src="figures/cost-per-request-light.svg" width="100%">
</picture>

**Figure A4. What one GET costs the server.** Kernel instructions per GET fall the same way for every server, from about 22,000 at pipeline 1 to between 1,900 and 2,800 at pipeline 32: the kernel amortizes what the client batches. The difference is in user space: TomoKV goes from 3,118 to 1,703 user instructions per GET, Garnet from 5,554 to 1,719, Redis from 6,449 to 5,152 and Dragonfly from 12,353 to 9,530. TomoKV and Garnet are link-limited at pipelines 16 and 32 there, so their figures include idle polling and are upper bounds.

## 3. Batching ablation

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/ablation-widths-dark.svg">
  <img alt="Figure A5: rate relative to the released build when one loop width is cut to 1, 2, 4, 8 or 16" src="figures/ablation-widths-light.svg" width="100%">
</picture>

**Figure A5. Cut one loop width, keep the rest.** Each arm cuts one loop width of TomoKV's request path (37 build variants, each a one-to-three-line change to the released source, listed in `data/batching-ablation/diffs/`). Cut to 1, the replies sent per write-back service leave 34% of the released build's rate at GET pipeline 32, one request in flight per connection 36%, the parse and execute width 42%, and the parse width alone 56%.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/ablation-send-cost-dark.svg">
  <img alt="Figure A6: kernel instructions per GET against replies per send, with a fitted curve" src="figures/ablation-send-cost-light.svg" width="100%">
</picture>

**Figure A6. The send is the cost that batching amortizes.** Kernel instructions per GET follow about 750 + 13,300 / (replies per send): 14,059 with one reply per send, 1,080 in the released build, which sends 29 replies per send at pipeline 32.

## 4. Network engine: epoll and io_uring

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/epoll-vs-io-uring-dark.svg">
  <img alt="Figure A7: epoll against io_uring, rate difference by core count and by pipeline depth" src="figures/epoll-vs-io-uring-light.svg" width="100%">
</picture>

**Figure A7. epoll against io_uring, the same binary.** epoll's lead grows with the number of server cores (GET at pipeline 1: +2.5% on 1 core, +12.5% on 32) and shrinks with pipeline depth (level at pipeline 16 on 8 cores). io_uring wins where each thread has a large batch to submit (2 cores with 512 connections per thread at pipeline 16: 10% ahead) and when every reply needs its own send (11% ahead).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/latency-epoll-vs-io-uring-dark.svg">
  <img alt="Figure A8: p99 latency against offered rate for io_uring and epoll at pipelines 1, 4 and 16" src="figures/latency-epoll-vs-io-uring-light.svg" width="100%">
</picture>

**Figure A8. Tail latency at the same request rates.** epoll's p99 is about half of io_uring's at every rate and depth measured (pipeline 4 at 1 million GET/s: 53 against 119 microseconds).

## 5. Threading: fused and split

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/split-ratio-dark.svg">
  <img alt="Figure A9: split-mode throughput by IO to executor thread split, against fused mode" src="figures/split-ratio-light.svg" width="100%">
</picture>

**Figure A9. Split mode needs the right split; fused mode needs none.** In split mode TomoKV dedicates some threads to network I/O and the rest to execution; in fused mode every thread does both. Split mode at its best split matches fused mode within 2%, but the best split moves with the workload (28:4 at pipeline 1, 18:14 at pipeline 32), and a fixed split costs up to about 40% somewhere.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/split-vs-fused-112-dark.svg">
  <img alt="Figure A10: fused against split mode on TomoKV 1.1.2 over loopback" src="figures/split-vs-fused-112-light.svg" width="100%">
</picture>

**Figure A10. Fused against split mode on TomoKV 1.1.2, over loopback.** Like for like, split mode at its best split is 3 to 5% ahead of fused mode for mixes with reads at pipeline 32, 1.5% behind for SET and 5% behind at pipeline 1. Fused mode with its own features, local reads or epoll, is ahead of every split.

## 6. Correctness

**Table A1. Correctness checks.**

| Check | Result |
|---|---|
| Cross-shard reads during atomic multi-key writes, TomoKV 1.1.2, atomicity on | 118,990,265 GET pairs, 0 torn, 0 seen going backwards |
| The same probes with atomicity off (negative control) | 254,821 pairs, 76,119 torn: the probes do detect tearing |
| Reply checker, TomoKV 1.1.2 (read-your-writes, ordering, write-group atomicity, values) | 63 runs, 7.3 billion replies checked, every check passed (the six runs with atomicity off flagged tearing, as controls should) |
| Reply checker, other servers | Redis passes every check; the write-group check (R4) fails for Garnet, whose MSET is documented as non-atomic, and for Dragonfly with both loops |
| Forced read-order schedule (two GETs on one connection around an atomic cross-shard MSET, 1,840 interleavings) | 0 violations on 1.1.2; removing the read hold, the cleanup floor or the parse-time read cut produces 192 |

## 7. Memory per key

**Table A2. Memory per key after loading** (4,194,304 keys of 256 bytes).

| Server | Bytes per key |
|---|---|
| Dragonfly | 299 |
| Garnet | 333 |
| TomoKV | 351 |
| Redis | 380 |

## 8. The data

**Table A3. Files in this repository.**

| Path | What it holds |
|---|---|
| [`data/cells/all-cells.tsv`](data/cells/all-cells.tsv) | Every measured cell (1,709): the campaign row, server, version, settings, rate (median, min, max over the runs), the limit that applied (server, link or client), and per request class the p50, p99 and p99.9 latency |
| [`data/cells/efficiency-cells.tsv`](data/cells/efficiency-cells.tsv) | The same cells with what the server spent per request: cycles and instructions (user and kernel), IPC, cache misses, context switches, energy, interrupts, packets and bytes, and memory per key |
| `data/cells/*.tsv` | The cells cut by paper section: headline, core scaling, multi-key, value size, skew, YCSB, latency, other workloads; [`README.txt`](data/cells/README.txt) describes each file |
| [`data/runs/runs.tsv.gz`](data/runs/runs.tsv.gz) | One line per run and request class (6,293 runs): rate, latency percentiles and counters, keyed by run id |
| [`data/campaign/rows.tsv`](data/campaign/rows.tsv) | What each campaign row (C01, C02, ... I07, PRF) measures: commands, mix, pipeline, connections, cores, load regime |
| `data/profiling/` | Counters and the functions that take most CPU, per server, for GET, SET, MGET and MSET at pipelines 1 and 32 |
| `data/whole-pipeline/` | Whole-pipeline capacity over loopback (`deep-read.tsv`), the reorder workload (`reorder.tsv`), and every standalone-tool run's figure, capacity and arguments |
| `data/batching-ablation/` | The ablation: one line per cell and arm (`batching-ablation.tsv`), per window (`windows.tsv`), latency at fixed rates, what every arm is (`arms.tsv`) and the exact source change of every build variant (`diffs/`) |
| `data/split-mode/` | Fused against split mode in the campaign, and the nine-split pilot surface |
| `data/correctness/` | Torn-read probes and reply-checker results, TomoKV and the other servers |
| [`paper/paper-tables.md`](paper/paper-tables.md) | Draft tables for the paper, generated from the files above |
| `scripts/` | The scripts that made the tables (`scripts/tables/`), ran the ablation (`scripts/batching-ablation/`) and draw the figures (`scripts/make_figures.py`) |

## 9. How it was measured

- **Machine.** AMD EPYC 9754, 128 cores in 16 L3 domains of 8 cores. Server and load generators on separate cores: the server on cores 0 to 31 unless a row says otherwise, the load generators on 64 to 127 and their SMT siblings. Network cells go over 25 GbE between two network namespaces on one dual-port NIC; loopback cells use the kernel loopback.
- **Servers.** TomoKV 1.1 (campaign phase B), 1.1.1 and 1.1.2 for the later rows; Redis 8.10.3; Garnet 2.2.8; Dragonfly 2.1 with its default loop and its classic loop. Single-key throughput of TomoKV 1.1, 1.1.1 and 1.1.2 is level within 2%.
- **Load.** memtier_benchmark 2.5.1 and respgen, the campaign's own RESP generator; 1,024 connections and 256-byte values unless stated; closed loop for capacity, open loop at fixed rates for latency, with latency measured from the intended send time.
- **Counters.** `perf stat` on the server cores, strictly inside each measurement window. System calls in the ablation come from a hardware counter (far control transfers / 2 - interrupts - page faults), not from tracing.
- **Repetitions.** Three runs per cell (five for the fused-against-split campaign rows); tables give the median with the minimum and maximum.

Rules for quoting a number:

1. Prefer the network number. Use a loopback number only where the network cell is limited by the link (`limit` = `LINE`) and the server was busy.
2. Compare like with like: Garnet's MSET is not atomic, so compare it with TomoKV with atomicity off.
3. Differences under about 3% between cells are within the noise (the standard deviation of a single run at pipeline 32 is about 1.9%). In the ablation the released build drifted up to 5% at depth over one afternoon, so compare cells measured close together; the epoll pairs were measured within minutes of each other.
4. memtier splits a pipeline when a batch of replies passes 4,096 bytes; the whole-pipeline tables (`data/whole-pipeline/`) come from the generator that keeps pipelines whole.

The full run records (about 187 GB, with every latency histogram and per-second series) and the perf captures stay on the benchmark machine; `data/runs/runs.tsv.gz` keeps their summary.

## 10. Reproducing the figures

```sh
python3 -m pip install matplotlib
python3 scripts/make_figures.py
```

The figures are drawn only from the files under `data/`.
