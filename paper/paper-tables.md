# Draft tables in the paper's format

Every cell: the number over the network (25 Gbit/s link). In a row where Garnet or TomoKV is limited by the link over the network (ʷ), Garnet and TomoKV carry a second number marked \*: the same cell over loopback.

- ʷ = this network run is labelled link-limited by the harness.
- \* = over loopback, same cell, campaign CPU pools (TomoKV: 1.1.1 for the headline and YCSB, 1.1.2 for multi-key, value size and skew; 1.1.2 is level with 1.1.1 in the spot checks).
- † = a loopback run exists but ran with an idle server (under 95% CPU busy; Garnet at pipeline 1): not a capacity result, the network number stands.
- (n/m) = fewer runs completed than declared.
- — = not measured.

## Headline (million operations per second; 32 server cores; 256-byte values)

**GET**

| Pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| 1 | 1.08 | 2.07 | 1.94 | 2.69 | 2.90 |
| 4 | 2.19 | 4.17 | 6.94 | 7.30 | 8.91 |
| 8 | 2.23 | 5.27 | 10.31ʷ / 13.55* | 9.34 / 12.44* | 10.89ʷ / 16.48* |
| 16 | 2.19 | 5.58 | 10.73ʷ / 12.79* | 9.98ʷ / 13.53* | 10.90ʷ / 16.72* |
| 32 | 2.00 | 6.39 | 11.05ʷ / 20.32* | 10.98ʷ / 16.52* | 11.02ʷ / 24.03* |

**SET**

| Pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| 1 | 1.12 | 2.00 | 1.92 | 2.67 | 2.65 |
| 4 | 1.77 | 3.97 | 6.58 | 7.09 | 6.92 |
| 8 | 1.82 | 5.13 | 9.66ʷ / 13.11* | 9.22ʷ / 12.31* | 9.03ʷ / 11.80* |
| 16 | 1.88 | 6.15 | 9.65ʷ / 17.65* | 9.65ʷ / 14.51* | 9.66ʷ / 13.77* |
| 32 | 1.54 | 6.69 | 9.76ʷ / 21.71* | 9.72ʷ / 15.39* | 9.72ʷ / 14.44* |

**GET:SET 9:1**

| Pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| 1 | 1.08 | 2.07 | 1.94 | 2.71 | 2.82 |
| 4 | 1.96 | 4.05 | 6.84 | 7.21 | 8.18 |
| 8 | 2.05 | 5.09 | 10.21 | 9.19 | 10.66 |
| 16 | 2.18 | 5.97 | 12.19ʷ / 19.51* | 9.86 / 14.75* | 11.78ʷ / 16.75* |
| 32 | 1.84 | 6.13 | 12.22ʷ / 19.42* | 11.18 / 16.20* | 12.15ʷ / 20.38* |

**GET:SET 1:1**

| Pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| 1 | 1.09 | 2.01 | 1.94 | 2.66 | 2.68 |
| 4 | 1.49 | 3.88 | 6.54 | 6.92 | 7.12 |
| 8 | 1.77 | 5.30 | 10.81 | 9.64 | 10.26 |
| 16 | 1.83 | 5.81 | 13.91 | 11.04 | 11.59 |
| 32 | 1.37 | 6.07 | 15.73ʷ / 19.48* | 11.34 / 15.16* | 11.97 / 16.55* |

**GET:SET 1:9**

| Pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| 1 | 1.11 | 2.00 | 1.93 | 2.67 | 2.63 |
| 4 | 1.60 | 3.94 | 6.55 | 6.92 | 6.79 |
| 8 | 1.65 | 5.09 | 9.95ʷ / 13.14* | 9.04 / 12.01* | 8.77 / 11.60* |
| 16 | 1.74 | 6.08 | 10.61ʷ / 17.96* | 10.62ʷ / 13.91* | 10.55ʷ / 13.56* |
| 32 | 1.34 | 6.49 | 10.66ʷ / 22.09* | 10.63ʷ / 15.19* | 10.63ʷ / 14.45* |

Note: the memtier cells of GET at pipelines 16 and 32, 9:1 at 32 and 1:1 at 32 are shaped by memtier's 4,096-byte reply buffer on both networks; the whole-pipeline numbers are in deep-read.tsv (loopback only).

## Multi-key (thousand MGET + MSET commands per second; K keys per command; 256 connections)

**MGET:MSET 9:1**

| K, pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads | TomoKV, atomic off | TomoKV, atomic off, local reads |
|---|---|---|---|---|---|---|---|
| K=2, P1 | 734 | 1,591 | 2,079 | 2,075 | 2,720 | 2,159 | 2,811 |
| K=2, P8 | 1,300 | 2,694 / 2,840* | 6,065ʷ / 11,490* | 2,298 / 2,560* | 3,644 / 3,758* | 4,500 / 5,215* | 3,831 / 4,038* |
| K=8, P1 | 356 | 828 / 929* | 1,483ʷ † | 1,154 / 1,437* | 1,497ʷ / 2,050* | 1,222 / 1,500* | 1,499ʷ / 2,321* |
| K=8, P8 | 458 | 1,116 / 1,143* | 1,531ʷ / 4,454* | 1,232 / 1,463* | 1,518ʷ / 2,115* | 1,529ʷ / 2,137* | 1,519ʷ / 2,610* |
| K=32, P1 | 114 | 344 / 365* | 385ʷ / 974* | 384ʷ / 538* | 385ʷ / 731* | 384ʷ / 566* | 385ʷ / 977* |
| K=32, P8 | 111 | 356ʷ † | 385ʷ / 1,122* | 385ʷ / 523* | 385ʷ / 572* | 376ʷ / 471* | 385ʷ / 613* |

**MGET:MSET 1:1**

| K, pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads | TomoKV, atomic off | TomoKV, atomic off, local reads |
|---|---|---|---|---|---|---|---|
| K=2, P1 | 815 | 1,426 | 1,935 | 1,887 | 2,043 | 2,109 | 2,329 |
| K=2, P8 | 1,208 | 2,444 / 2,673* | 8,458ʷ / 10,747* | 2,621 / 2,911* | 3,672 / 4,050* | 4,558 / 5,321* | 4,483 / 5,005* |
| K=8, P1 | 356 | 760 | 1,515 | 1,095 | 1,170 | 1,221 | 1,409 |
| K=8, P8 | 377 | 1,032 / 1,082* | 2,289ʷ / 3,878* | 1,275 / 1,492* | 1,527 / 1,619* | 1,877 / 2,089* | 1,996 † |
| K=32, P1 | 105 (4/5) | 321 / 346* | 580ʷ / 870* | 432 / 493* | 413 / 468* | 493 / 559* | 578ʷ / 685* |
| K=32, P8 | 89 | 282 † | 586ʷ / 978* | 379 / 425* | 344 / 382* | 449 / 516* | 432 / 492* |

## Value size, SET at pipeline 32 (million SETs per second)

| Value size | Redis | Dragonfly | Garnet | TomoKV |
|---|---|---|---|---|
| 32 B | 1.19 | 8.45 | 30.15 | 23.04 |
| 64 B | 1.72 | 8.29 | 26.78ʷ / 31.31* | 21.17 / 23.73* |
| 128 B | 1.60 | 7.46 | 17.00ʷ / 28.39* | 16.82ʷ / 20.97* |
| 256 B | 1.54 | 6.70 | 9.76ʷ / 21.30* | 9.72ʷ / 15.30* |
| 512 B | 1.36 | 4.89 | 5.27ʷ / 12.49* | 5.25ʷ / 9.60* |
| 1024 B | 1.36 | 2.75ʷ | 2.74ʷ / 9.75* | 2.74ʷ / 5.61* |
| 4096 B | 0.71ʷ | 0.71ʷ | 0.71ʷ / 3.30* | 0.71ʷ / 1.66* |

GET and the 1:1 mix by value size at pipeline 32 are link-limited over the network for most sizes and have no loopback number (the load generator cannot drive them; value-size.tsv has the network cells).

## Skew, GET:SET 9:1 (million operations per second)

| Keys, pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| uniform, P1 | 1.19 | 2.30 | 1.99 | 3.14 | 3.28 |
| uniform, P16 | 2.16 | 6.07 | 12.20ʷ / 20.73* | 12.18ʷ / 15.23* | 12.10ʷ / 19.70* |
| Zipf 0.9, P1 | 1.23 | 2.39 | 1.99 | 3.15 | 3.31 |
| Zipf 0.9, P16 | 2.19 | 6.37 | 12.21ʷ / 21.09* | 12.16ʷ / 15.56* | 12.10ʷ / 19.52* |
| Zipf 1.2, P1 | 1.18 | 2.47 | 2.02 | 3.19 | 3.40 |
| Zipf 1.2, P16 | 2.43 | 2.73 | 12.21ʷ / 18.09* | 8.55 / 9.57* | 11.41ʷ † |

## YCSB (million operations per second; 1 KB records as hashes)

| Workload, pipeline | Redis | Dragonfly | Garnet | TomoKV |
|---|---|---|---|---|
| A, P1 | 0.59 | 1.79 | 1.87 | 2.67 |
| A, P16 | 0.69 | 2.74 | 4.80ʷ / 9.11* | 4.80ʷ / 6.53* |
| B, P1 | 0.50 | 1.57 | 1.90 † | 2.50ʷ / 2.74* |
| B, P16 | 0.56 | 2.03 | 2.56ʷ / 6.88* | 2.56ʷ / 4.38* |
| C, P1 | 0.51 | 1.58 | 1.90 † | 2.41ʷ / 2.76* |
| C, P16 | 0.58 | 2.04 | 2.43ʷ / 7.22* | 2.43ʷ / 4.40* |
| F, P1 | 0.40 | 1.14 | 1.27 | 1.74 |
| F, P16 | 0.40 | 1.52 | 2.38ʷ / 3.62* | 2.38ʷ / 3.38* |

Loopback YCSB also exists at pipelines 4 and 8 for Garnet and TomoKV (ycsb.tsv); the network stage has pipelines 1 and 16 only.

## Core scaling, GET:SET 1:1 at pipeline 16, 1,024 connections (million operations per second)

Network number in every cell; Garnet and TomoKV also over loopback (\*) at every core count, because Garnet reaches the link at 64 cores.

| Server cores | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| 1 | 0.76 | 0.35 | 0.29 / 0.62* | 1.07 / 1.03* | 0.32 / 0.31* |
| 2 | 0.80 | 0.60 | 1.14 / 1.38* | 1.95 / 1.85* | 1.15 / 1.14* |
| 4 | 1.50 | 1.09 | 2.63 / 2.88* | 3.26 / 3.52* | 2.67 / 2.72* |
| 8 | 1.67 | 1.95 | 5.38 / 5.87* | 5.23 / 6.04* | 4.82 / 4.62* |
| 16 | 1.78 | 3.20 | 8.64 / 10.50* | 8.03 / 10.14* | 7.86 / 9.89* |
| 32 | 1.84 | 5.77 | 13.94 / 18.89* | 11.03 / 14.59* | 11.66 / 15.99* |
| 64 | 1.87 | 8.10 | 16.13ʷ / 21.37* | 10.61 / 13.86* | 12.36 / 16.77* |

TomoKV here is 1.1.2 on both networks (the 1.1 curve of the campaign is within 2% of it without local reads). Read-heavy variant (GET:SET 9:1 at pipeline 8, loopback, TomoKV 1.1.2): see corescale91-* in core-scaling.tsv.

## Multi-key across server cores, pipeline 8, over loopback (thousand commands per second)

**MGET:MSET 1:1, K = 2**

| Arm | 4 cores | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Garnet | 1,680 | 3,427 | 6,178 | 10,747 | 12,706 |
| TomoKV, atomic on | 563 | 1,124 | 1,680 | 2,911 | 3,931 |
| TomoKV, atomic off | 1,315 | 2,450 | 3,258 | 5,321 | 5,530 |
| TomoKV, atomic off, local reads | 778 | 1,658 | 2,783 | 5,005 | 6,219 |
| Dragonfly | 678 | 1,294 | 1,648 | 2,673 | 4,174 |

**MGET:MSET 1:1, K = 8**

| Arm | 4 cores | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Garnet | 842 | 1,654 | 2,682 | 3,878 | 3,876 |
| TomoKV, atomic on | 335 | 633 | 887 | 1,492 | 1,681 |
| TomoKV, atomic off | 592 | 1,063 | 1,448 | 2,089 | 1,877 |
| TomoKV, atomic off, local reads | 425 | 764 | 1,422 | 2,334 | 2,395 |
| Dragonfly | 251 | 470 | 652 | 1,082 | 1,437 |

**MGET:MSET 9:1, K = 2**

| Arm | 4 cores | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Garnet | 1,827 | 3,798 | 6,749 | 11,490 | 13,477 |
| TomoKV, atomic on | 409 | 819 | 1,346 | 2,560 | 3,857 |
| TomoKV, atomic off | 1,295 | 2,340 | 3,183 | 5,215 | 5,733 |

**MGET:MSET 9:1, K = 8**

| Arm | 4 cores | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Garnet | 1,026 | 2,102 | 3,287 | 4,454 | 4,401 |
| TomoKV, atomic on | 275 | 548 | 819 | 1,463 | 1,647 |
| TomoKV, atomic off | 592 | 1,009 | 1,451 | 2,137 | 1,899 |

## Whole pipelines over loopback (standalone tool, 1,024 connections; million operations per second)

These are the memtier-free depth curves; in the headline tables the memtier cells of GET at pipelines 16 and 32, 9:1 at 32 and 1:1 at 32 are shaped by its reply buffer.

| Mix, pipeline | Redis | Dragonfly | Garnet | TomoKV | TomoKV, local reads |
|---|---|---|---|---|---|
| GET, P4 | 2.32 | 4.72 | 7.86‡ | 9.10 | 12.07 |
| GET, P8 | 2.52 | 5.99 | 14.76 | 13.33 | 18.36 |
| GET, P16 | 2.57 | 6.77 | 21.54 | 15.41 | 23.46 |
| GET, P32 | 2.06 | 7.16 | 26.95 | 15.64 | 24.60 |
| GET:SET 9:1, P4 | 2.12 | 4.64 | 5.28‡ | 9.62 | 11.23 |
| GET:SET 9:1, P8 | 2.34 | 5.90 | 14.55 | 13.18 | 16.66 |
| GET:SET 9:1, P16 | 2.41 | 6.62 | 20.75 | 15.19 | 20.09 |
| GET:SET 9:1, P32 | 1.72 | 7.09 | 25.82 | 15.57 | 21.46 |
| GET:SET 1:1, P4 | 2.06 | 4.65 | 8.58 | 9.53 | 10.18 |
| GET:SET 1:1, P8 | 2.18 | 5.90 | 14.35 | 13.07 | 14.42 |
| GET:SET 1:1, P16 | 2.19 | 6.62 | 19.89 | 15.33 | 15.63 |
| GET:SET 1:1, P32 | 1.40 | 7.04 | 23.98 | 15.89 | 17.77 |
| SET, P4 | 1.88 | 4.79 | 8.84 | 9.55 | — |
| SET, P8 | 1.96 | 6.03 | 14.06 | 12.90 | — |
| SET, P16 | 2.01 | 6.94 | 18.35 | 15.69 | — |
| SET, P32 | 1.57 | 7.24 | 22.40 | 15.68 | — |

‡ not established: the three runs of this cell differ by up to 31% and the 9:1 value is below both its neighbours; the tool records no server CPU share, so the idle-server check cannot be applied. For Garnet at pipeline 4 use the memtier loopback cells of the headline tables (measured at 100% server CPU).

Low core counts with local reads: at one or two server cores with hundreds of connections some writes starve (see the record page, 102r section 3); at four cores every cell of the control completed (no request waited longer than the tool's 10 seconds); whether waits there are fair was not measured.

## Amortization: what one request costs as the pipeline deepens (256-byte values, 32 server cores, 1,024 connections)

Medians of the runs behind the headline cells: `perf stat` on the server CPUs inside the measurement window. ʷ = link-limited: the server is not saturated there, so use the loopback block below it for cycles. Packets are those the server receives.

**GET, network**

| Server | Pipeline | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req | Kernel share of cycles | Packets received/req | Core energy, mJ per 1,000 req |
|---|---|---|---|---|---|---|---|---|---|
| Redis | 1 | 1.08 | 27% | 4,457 | 28,955 | 29,763 | 87% | 0.980 | 28.8 |
| Redis | 4 | 2.19 | 18% | 2,599 | 7,925 | 11,688 | 75% | 0.246 | 12.4 |
| Redis | 8 | 2.23 | 13% | 2,504 | 5,315 | 9,665 | 68% | 0.245 | 12.7 |
| Redis | 16 | 2.19 | 13% | 2,742 | 4,520 | 8,960 | 62% | 0.123 | 11.5 |
| Redis | 32 | 2.00 | 10% | 2,935 | 3,050 | 7,583 | 51% | 0.062 | 11.4 |
| Dragonfly | 1 | 2.07 | 100% | 14,680 | 33,213 | 34,594 | 69% | 0.980 | 24.1 |
| Dragonfly | 4 | 4.17 | 100% | 14,073 | 9,682 | 17,360 | 41% | 0.246 | 12.6 |
| Dragonfly | 8 | 5.27 | 100% | 12,727 | 6,073 | 14,287 | 32% | 0.249 | 9.8 |
| Dragonfly | 16 | 5.58 | 100% | 12,617 | 5,163 | 13,174 | 29% | 0.122 | 9.2 |
| Dragonfly | 32 | 6.39 | 100% | 12,290 | 3,221 | 11,393 | 21% | 0.061 | 7.8 |
| Garnet | 1 | 1.94 | 100% | 12,253 | 38,913 | 27,531 | 76% | 0.997 | 23.8 |
| Garnet | 4 | 6.94 | 100% | 4,618 | 9,655 | 7,813 | 68% | 0.249 | 6.6 |
| Garnet | 8 | 10.31ʷ | 100% | 3,475 | 6,126 | 5,348 | 64% | 0.249 | 4.7 |
| Garnet | 16 | 10.73ʷ | 99% | 3,660 | 5,497 | 4,670 | 60% | 0.125 | 4.0 |
| Garnet | 32 | 11.05ʷ | 78% | 3,825 | 3,238 | 4,526 | 46% | 0.063 | 3.8 |
| TomoKV | 1 | 2.69 | 100% | 4,494 | 32,308 | 24,968 | 88% | 0.997 | 16.7 |
| TomoKV | 4 | 7.30 | 100% | 4,095 | 9,481 | 7,684 | 70% | 0.249 | 6.2 |
| TomoKV | 8 | 9.34 | 100% | 4,160 | 6,475 | 5,555 | 61% | 0.245 | 4.8 |
| TomoKV | 16 | 9.98ʷ | 100% | 4,425 | 5,497 | 4,835 | 55% | 0.123 | 4.3 |
| TomoKV | 32 | 10.98ʷ | 100% | 5,190 | 3,844 | 3,507 | 43% | 0.070 | 3.7 |

**GET, loopback**

| Server | Pipeline | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req | Kernel share of cycles | Packets received/req | Core energy, mJ per 1,000 req |
|---|---|---|---|---|---|---|---|---|---|
| Redis | 1 | 0.79 | 24% | 4,351 | 25,572 | 28,565 | 85% | — | 23.2 |
| Redis | 4 | 2.33 | 23% | 2,593 | 7,241 | 10,789 | 74% | — | 8.8 |
| Redis | 8 | 2.48 | 16% | 2,398 | 4,277 | 8,202 | 64% | — | 7.8 |
| Redis | 16 | 2.34 | 17% | 2,675 | 4,868 | 9,893 | 64% | — | 8.7 |
| Redis | 32 | 2.26 | 13% | 2,612 | 3,104 | 7,613 | 54% | — | 7.7 |
| Dragonfly | 1 | 2.44 | 100% | 15,789 | 24,872 | 33,323 | 61% | — | 21.5 |
| Dragonfly | 4 | 4.63 | 100% | 14,234 | 7,178 | 16,788 | 34% | — | 11.7 |
| Dragonfly | 8 | 5.97 | 100% | 12,693 | 3,906 | 13,185 | 24% | — | 9.3 |
| Dragonfly | 16 | 5.80 | 100% | 12,482 | 4,600 | 14,530 | 27% | — | 9.9 |
| Dragonfly | 32 | 6.67 | 100% | 11,964 | 2,880 | 12,028 | 19% | — | 8.3 |
| Garnet | 1 | 1.34 | 57% | 12,200 | 31,957 | 27,476 | 72% | — | 26.5 |
| Garnet | 4 | 8.12 | 100% | 4,428 | 7,778 | 7,325 | 64% | — | 6.0 |
| Garnet | 8 | 13.55 | 100% | 3,267 | 4,059 | 4,337 | 55% | — | 3.6 |
| Garnet | 16 | 12.79 | 100% | 3,123 | 4,692 | 5,039 | 60% | — | 4.0 |
| Garnet | 32 | 20.32 | 99% | 2,395 | 2,428 | 3,148 | 50% | — | 2.4 |
| TomoKV | 1 | 2.74 | 100% | 4,048 | 32,107 | 24,233 | 89% | — | 16.6 |
| TomoKV | 4 | 8.56 | 100% | 3,499 | 8,085 | 7,382 | 70% | — | 5.3 |
| TomoKV | 8 | 12.44 | 100% | 3,650 | 4,322 | 4,586 | 54% | — | 3.7 |
| TomoKV | 16 | 13.53 | 100% | 3,207 | 4,116 | 6,219 | 56% | — | 4.0 |
| TomoKV | 32 | 16.52 | 100% | 3,600 | 2,404 | 3,931 | 40% | — | 3.0 |

**SET, network**

| Server | Pipeline | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req | Kernel share of cycles | Packets received/req | Core energy, mJ per 1,000 req |
|---|---|---|---|---|---|---|---|---|---|
| Redis | 1 | 1.12 | 28% | 4,870 | 28,080 | 29,906 | 85% | 0.981 | 28.1 |
| Redis | 4 | 1.77 | 16% | 3,320 | 8,092 | 12,921 | 71% | 0.246 | 15.8 |
| Redis | 8 | 1.82 | 13% | 3,520 | 5,267 | 10,981 | 60% | 0.245 | 15.2 |
| Redis | 16 | 1.88 | 11% | 3,684 | 3,149 | 9,501 | 46% | 0.245 | 12.4 |
| Redis | 32 | 1.54 | 13% | 4,491 | 4,678 | 17,876 | 51% | 0.215 | 14.0 |
| Dragonfly | 1 | 2.00 | 100% | 15,956 | 33,458 | 35,726 | 68% | 0.987 | 24.3 |
| Dragonfly | 4 | 3.97 | 100% | 14,697 | 10,278 | 19,276 | 41% | 0.245 | 13.1 |
| Dragonfly | 8 | 5.13 | 100% | 13,161 | 6,186 | 15,866 | 32% | 0.245 | 10.7 |
| Dragonfly | 16 | 6.15 | 100% | 12,581 | 3,556 | 13,510 | 22% | 0.245 | 9.1 |
| Dragonfly | 32 | 6.69 | 98% | 12,396 | 2,209 | 12,130 | 15% | 0.216 | 7.7 |
| Garnet | 1 | 1.92 | 100% | 12,289 | 38,935 | 27,615 | 76% | 0.997 | 23.7 |
| Garnet | 4 | 6.58 | 100% | 4,631 | 10,440 | 8,473 | 69% | 0.249 | 7.1 |
| Garnet | 8 | 9.66ʷ | 100% | 3,515 | 6,737 | 5,790 | 66% | 0.249 | 5.0 |
| Garnet | 16 | 9.65ʷ | 96% | 3,490 | 6,396 | 5,500 | 65% | 0.258 | 4.5 |
| Garnet | 32 | 9.76ʷ | 82% | 3,851 | 4,585 | 5,439 | 54% | 0.222 | 4.3 |
| TomoKV | 1 | 2.67 | 100% | 4,638 | 32,532 | 24,926 | 88% | 0.997 | 17.8 |
| TomoKV | 4 | 7.09 | 100% | 3,902 | 10,092 | 8,114 | 72% | 0.249 | 6.4 |
| TomoKV | 8 | 9.22ʷ | 100% | 3,943 | 6,817 | 5,741 | 63% | 0.247 | 4.8 |
| TomoKV | 16 | 9.65ʷ | 99% | 4,277 | 5,934 | 5,686 | 58% | 0.255 | 4.9 |
| TomoKV | 32 | 9.72ʷ | 97% | 4,666 | 5,268 | 5,721 | 53% | 0.234 | 4.9 |

**SET, loopback**

| Server | Pipeline | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req | Kernel share of cycles | Packets received/req | Core energy, mJ per 1,000 req |
|---|---|---|---|---|---|---|---|---|---|
| Redis | 1 | 0.80 | 24% | 4,780 | 24,977 | 28,633 | 84% | — | 27.3 |
| Redis | 4 | 1.88 | 18% | 3,375 | 6,640 | 11,873 | 66% | — | 10.8 |
| Redis | 8 | 1.95 | 14% | 3,634 | 3,807 | 9,834 | 51% | — | 9.5 |
| Redis | 16 | 1.99 | 12% | 3,750 | 2,256 | 8,771 | 38% | — | 8.6 |
| Redis | 32 | 1.58 | 6% | 2,760 | 1,456 | 7,761 | 35% | — | 9.2 |
| Dragonfly | 1 | 2.40 | 100% | 16,850 | 24,439 | 34,554 | 59% | — | 23.2 |
| Dragonfly | 4 | 4.67 | 100% | 14,237 | 6,981 | 18,372 | 33% | — | 12.5 |
| Dragonfly | 8 | 5.92 | 100% | 13,003 | 3,755 | 14,762 | 22% | — | 9.8 |
| Dragonfly | 16 | 6.88 | 100% | 12,188 | 2,216 | 12,808 | 15% | — | 8.4 |
| Dragonfly | 32 | 7.06 | 96% | 12,045 | 1,511 | 11,736 | 11% | — | 7.8 |
| Garnet | 1 | 1.50 | 65% | 12,202 | 32,374 | 27,138 | 73% | — | 27.3 |
| Garnet | 4 | 8.05 | 100% | 4,537 | 7,791 | 7,631 | 63% | — | 6.3 |
| Garnet | 8 | 13.11 | 100% | 3,396 | 4,159 | 4,701 | 55% | — | 3.8 |
| Garnet | 16 | 17.65 | 100% | 3,037 | 2,570 | 3,175 | 46% | — | 2.6 |
| Garnet | 32 | 21.71 | 99% | 2,966 | 1,574 | 2,394 | 35% | — | 2.0 |
| TomoKV | 1 | 2.73 | 100% | 3,912 | 32,462 | 24,315 | 89% | — | 17.5 |
| TomoKV | 4 | 8.61 | 100% | 3,334 | 8,173 | 7,501 | 71% | — | 5.5 |
| TomoKV | 8 | 12.31 | 100% | 3,575 | 4,488 | 4,756 | 56% | — | 3.7 |
| TomoKV | 16 | 14.51 | 100% | 3,937 | 2,901 | 3,272 | 42% | — | 2.8 |
| TomoKV | 32 | 15.39 | 100% | 4,157 | 2,287 | 2,683 | 36% | — | 2.5 |

## Memory per key after loading (bytes; 4,194,304 keys; value size across)

| Server | 32 B | 64 B | 128 B | 256 B | 512 B | 1024 B | 4096 B |
|---|---|---|---|---|---|---|---|
| Redis | 99 | 139 | 219 | 380 | 704 | 1,350 | 5,230 |
| Dragonfly | 101 | 118 | 186 | 299 | 538 | 989 | 3,881 |
| Garnet | 109 | 141 | 205 | 333 | 589 | 1,102 | 4,177 |
| TomoKV | 97 | 124 | 190 | 351 | 674 | 1,320 | 4,292 |

Counters for every other cell (core scaling, multi-key, skew, value size, YCSB, latency rows) are in `efficiency-cells.tsv`, one line per cell with the same key columns as `all-cells.tsv`.

## Profiling: where the cycles go (row PRF; network, 32 server cores, 1,024 connections, 256-byte values; TomoKV 1.1)

Medians of three runs with `perf stat` on the server CPUs inside the measurement window; a request is one command (MGET and MSET carry 8 keys). ʷ = link-limited: that server is not saturated, so its cycles per request include waiting (TomoKV polls) and only its instructions per request compare. Redis runs far below 100% of the 32 CPUs by design.

**GET, pipeline 1**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 1.08 | 28% | 4,439 | 29,019 | 29,768 (6,448 + 23,320) | 0.89 | 87% | 22.3 |
| Dragonfly | 2.07 | 100% | 14,629 | 33,189 | 34,602 (12,359 + 22,246) | 0.72 | 69% | 2.2 |
| Dragonfly, classic loop | 2.42 | 100% | 13,525 | 27,406 | 31,206 (9,654 + 21,552) | 0.76 | 67% | 4.2 |
| Garnet | 1.95 | 100% | 12,202 | 38,547 | 27,551 (5,559 + 21,990) | 0.54 | 76% | 0.2 |
| TomoKV fused | 2.70 | 100% | 4,578 | 32,144 | 25,029 (3,118 + 21,918) | 0.68 | 88% | 0.1 |
| TomoKV split | 2.65 | 100% | 4,954 | 32,325 | 26,695 (4,537 + 22,156) | 0.72 | 87% | 8.4 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | kernel: native_irq_return_iret 4.8%; kernel: __netif_receive_skb_core.constprop.0 3.8%; kernel: __bnxt_tx_int 3.1%; kernel: __netif_receive_skb_list_core 3.0%; kernel: read_tsc 2.8% |
| Dragonfly | kernel: native_irq_return_iret 3.2%; kernel: __netif_receive_skb_core.constprop.0 2.8%; kernel: __bnxt_tx_int 2.5%; kernel: __netif_receive_skb_list_core 2.5%; detail::impl::ascii_unpack_fast_scalar 2.1% |
| Dragonfly, classic loop | kernel: native_irq_return_iret 4.0%; kernel: __bnxt_tx_int 3.3%; kernel: __netif_receive_skb_core.constprop.0 2.9%; detail::impl::ascii_unpack_fast_scalar 2.5%; kernel: __netif_receive_skb_list_core 2.4% |
| Garnet | kernel: native_queued_spin_lock_slowpath 12.6%; kernel: native_irq_return_iret 3.0%; kernel: tcp_write_xmit 2.3%; kernel: __bnxt_tx_int 2.2%; kernel: __netif_receive_skb_core.constprop.0 2.0% |
| TomoKV fused | kernel: native_irq_return_iret 3.1%; kernel: tcp_write_xmit 3.0%; kernel: __netif_receive_skb_core.constprop.0 2.9%; IoLoop::DispatchResult IoLoop::parse_and_dispatch<false, 32u 2.8%; kernel: __netif_receive_skb_list_core 2.7% |
| TomoKV split | kernel: native_irq_return_iret 3.1%; kernel: tcp_write_xmit 2.9%; kernel: __netif_receive_skb_core.constprop.0 2.8%; kernel: __netif_receive_skb_list_core 2.7%; kernel: __bnxt_tx_int 2.5% |

**GET, pipeline 32**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 2.02 | 10% | 2,920 | 3,049 | 7,563 (5,146 + 2,411) | 1.27 | 51% | 1.6 |
| Dragonfly | 6.43 | 100% | 12,206 | 3,204 | 11,394 (9,532 + 1,862) | 0.74 | 21% | 1.1 |
| Dragonfly, classic loop | 6.60 | 100% | 11,951 | 3,060 | 11,367 (9,584 + 1,780) | 0.76 | 20% | 1.0 |
| Garnet | 11.05ʷ | 77% | 3,802 | 3,239 | 4,542 (1,720 + 2,821) | 0.65 | 46% | 7.5 |
| TomoKV fused | 10.97ʷ | 100% | 5,153 | 3,880 | 3,566 (1,694 + 1,866) | 0.39 | 43% | 0.1 |
| TomoKV split | 10.99ʷ | 94% | 5,137 | 3,383 | 4,899 (2,862 + 2,034) | 0.58 | 40% | 14.3 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | kernel: _copy_from_iter 12.2%; processEncodedBufferForWrite.lto_priv.0 4.1%; dictPrefetcherRun.lto_priv.0 3.4%; decrRefCount.part.0 3.0%; 0x0000000000000e7e 2.3% |
| Dragonfly | detail::impl::ascii_unpack_fast_scalar 7.5%; kernel: _copy_from_iter 4.2%; MultiCommandSquasher::TrySquash 3.9%; MultiCommandSquasher::SquashedHopCb 3.3%; CompactObj::Size 3.2% |
| Dragonfly, classic loop | detail::impl::ascii_unpack_fast_scalar 8.0%; kernel: _copy_from_iter 4.4%; MultiCommandSquasher::TrySquash 3.8%; MultiCommandSquasher::SquashedHopCb 3.5%; CompactObj::Size 3.2% |
| Garnet | 0x000000000046e102 10.3%; kernel: entry_SYSCALL_64 2.4%; kernel: __netif_receive_skb_list_core 2.3%; kernel: native_irq_return_iret 1.9%; memfd:doublemapper 1.6% |
| TomoKV fused | __memmove_avx512_unaligned_erms 12.7%; IoLoop::DispatchResult IoLoop::parse_and_dispatch<false, 32u 9.0%; FlatStore::find 7.0%; void reply_bulk<Op::Sink> 5.5%; ThreadCtx::post_task_quiet 3.5% |
| TomoKV split | __memmove_avx512_unaligned_erms 11.6%; IoLoop::DispatchResult IoLoop::parse_and_dispatch<false, 0u> 6.3%; FlatStore::find 5.8%; void reply_bulk<Op::Sink> 5.5%; ThreadCtx::post_task_quiet 4.4% |

**SET, pipeline 1**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 1.12 | 28% | 4,889 | 27,902 | 29,858 (7,363 + 22,493) | 0.91 | 85% | 9.7 |
| Dragonfly | 2.00 | 100% | 15,884 | 33,547 | 35,731 (14,126 + 21,609) | 0.72 | 68% | 2.5 |
| Dragonfly, classic loop | 2.43 | 100% | 14,287 | 26,460 | 32,260 (11,468 + 20,792) | 0.79 | 65% | 5.7 |
| Garnet | 1.92 | 100% | 12,396 | 39,225 | 27,520 (5,733 + 21,791) | 0.53 | 76% | 0.2 |
| TomoKV fused | 2.66 | 100% | 4,602 | 32,629 | 24,980 (3,343 + 21,636) | 0.67 | 88% | 0.7 |
| TomoKV split | 2.62 | 100% | 5,193 | 32,698 | 26,554 (4,689 + 21,864) | 0.70 | 86% | 8.9 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | kernel: native_irq_return_iret 5.3%; kernel: __netif_receive_skb_core.constprop.0 3.8%; kernel: __bnxt_tx_int 3.2%; kernel: __netif_receive_skb_list_core 3.1%; kernel: _copy_to_iter 3.0% |
| Dragonfly | kernel: native_irq_return_iret 3.0%; kernel: __netif_receive_skb_core.constprop.0 2.8%; kernel: _copy_to_iter 2.5%; kernel: tcp_write_xmit 2.4%; kernel: __netif_receive_skb_list_core 2.4% |
| Dragonfly, classic loop | kernel: native_irq_return_iret 3.8%; kernel: _copy_to_iter 3.1%; kernel: __netif_receive_skb_core.constprop.0 3.0%; kernel: __bnxt_tx_int 2.9%; kernel: tcp_write_xmit 2.7% |
| Garnet | kernel: native_queued_spin_lock_slowpath 11.8%; kernel: native_irq_return_iret 3.0%; kernel: _copy_to_iter 2.3%; kernel: tcp_write_xmit 2.2%; kernel: __bnxt_tx_int 2.2% |
| TomoKV fused | kernel: _copy_to_iter 3.6%; kernel: tcp_write_xmit 3.0%; kernel: native_irq_return_iret 3.0%; kernel: __netif_receive_skb_core.constprop.0 2.9%; kernel: __netif_receive_skb_list_core 2.9% |
| TomoKV split | kernel: _copy_to_iter 3.6%; kernel: __netif_receive_skb_core.constprop.0 2.9%; kernel: tcp_write_xmit 2.9%; kernel: native_irq_return_iret 2.9%; kernel: __netif_receive_skb_list_core 2.8% |

**SET, pipeline 32**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 1.53 | 17% | 5,331 | 6,036 | 23,135 (12,321 + 10,814) | 1.99 | 52% | 2.2 |
| Dragonfly | 6.70 | 98% | 12,374 | 2,206 | 12,134 (10,868 + 1,265) | 0.83 | 15% | 1.6 |
| Dragonfly, classic loop | 6.63 | 98% | 12,422 | 2,205 | 12,192 (10,924 + 1,267) | 0.83 | 15% | 2.2 |
| Garnet | 9.76ʷ | 82% | 3,853 | 4,564 | 5,437 (2,110 + 3,327) | 0.65 | 54% | 10.4 |
| TomoKV fused | 9.72ʷ | 96% | 4,673 | 5,141 | 5,999 (2,987 + 3,012) | 0.61 | 52% | 34.2 |
| TomoKV split | 9.73ʷ | 97% | 5,108 | 4,750 | 7,016 (4,072 + 2,958) | 0.71 | 48% | 12.8 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | getKeysPrepareResult 5.0%; kernel: _copy_to_iter 4.9%; dictPrefetcherRun.lto_priv.0 3.9%; kernel: read_tsc 2.8%; kernel: ep_send_events 2.7% |
| Dragonfly | DbSlice::AutoUpdater::Cancel 6.8%; DbSlice::PreUpdateBlocking 5.3%; MultiCommandSquasher::SquashedHopCb 3.5%; facade::RespSrvParser::Parse 3.4%; MultiCommandSquasher::TrySquash 3.2% |
| Dragonfly, classic loop | DbSlice::AutoUpdater::Cancel 7.1%; DbSlice::PreUpdateBlocking 5.1%; detail::ascii_pack_simd2 4.4%; MultiCommandSquasher::SquashedHopCb 3.3%; MultiCommandSquasher::TrySquash 3.2% |
| Garnet | 0x000000000046e102 6.7%; kernel: _copy_to_iter 4.6%; kernel: native_irq_return_iret 3.5%; kernel: __netif_receive_skb_list_core 2.5%; kernel: __bnxt_tx_int 1.7% |
| TomoKV fused | IoLoop::DispatchResult IoLoop::parse_and_dispatch<false, 32u 9.1%; tomokv-v1.1-3bf78478 8.7%; good_size 6.0%; kernel: _copy_to_iter 5.3%; kernel: native_irq_return_iret 2.8% |
| TomoKV split | tomokv-v1.1-3bf78478 7.2%; good_size 6.2%; 0x0000000000000997 6.0%; kernel: _copy_to_iter 5.0%; IoLoop::DispatchResult IoLoop::parse_and_dispatch<false, 0u> 4.3% |

**MGET, pipeline 1**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 0.33 | 15% | 15,408 | 42,063 | 61,990 (25,883 + 36,092) | 1.07 | 72% | 18.6 |
| Dragonfly | 0.86 | 100% | 71,359 | 37,846 | 78,449 (46,748 + 31,702) | 0.72 | 35% | 6.5 |
| Dragonfly, classic loop | 0.89 | 100% | 69,058 | 36,128 | 75,042 (44,459 + 30,577) | 0.72 | 34% | 8.3 |
| Garnet | 1.34ʷ | 88% | 21,195 | 43,978 | 50,115 (14,416 + 35,653) | 0.77 | 67% | 26.5 |
| TomoKV fused | 1.28ʷ | 100% | 38,270 | 38,656 | 55,701 (25,514 + 30,188) | 0.72 | 50% | 0.9 |
| TomoKV split | 0.55 | 38% | 29,921 | 39,895 | 58,784 (24,609 + 34,176) | 0.86 | 57% | 226.3 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | kernel: _copy_from_iter 11.0%; dictPrefetcherRun.lto_priv.0 2.8%; processEncodedBufferForWrite.lto_priv.0 2.8%; kernel: read_tsc 2.7%; kernel: mwait_idle 2.4% |
| Dragonfly | detail::impl::ascii_unpack_fast_scalar 9.8%; void 6.6%; CompactObj::StrEncoding::DecodedSize 3.3%; DbSlice::FindInternal 2.5%; unsigned char detail::Segment<CompactKey, CompactValue, deta 2.3% |
| Dragonfly, classic loop | detail::impl::ascii_unpack_fast_scalar 10.1%; void 6.7%; kernel: _copy_from_iter 5.1%; CompactObj::StrEncoding::DecodedSize 3.4%; DbSlice::FindInternal 2.5% |
| Garnet | kernel: native_queued_spin_lock_slowpath 2.8%; kernel: _copy_to_iter 2.0%; kernel: __irqentry_text_start 2.0%; kernel: _copy_from_iter 1.7%; 0x000000000046e102 1.7% |
| TomoKV fused | xshard_execute 4.5%; xshard_prepare 4.2%; bool ExLoopT<true>::execute<false, false> 4.1%; IoLoop::DispatchResult IoLoop::parse_and_dispatch<false, 32u 3.6%; __memmove_avx512_unaligned_erms 2.7% |
| TomoKV split | xshard_execute 4.8%; xshard_prepare 3.9%; __memmove_avx512_unaligned_erms 3.9%; bool ExLoopT<false>::execute<false, false> 3.4%; auto xshard_execute 2.0% |

**MGET, pipeline 32**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 0.42 | 25% | 22,054 | 38,606 | 91,658 (41,008 + 50,650) | 1.51 | 64% | 1.1 |
| Dragonfly | 1.05 | 100% | 78,489 | 11,357 | 49,545 (46,232 + 3,313) | 0.55 | 13% | 1.2 |
| Dragonfly, classic loop | 1.08 | 100% | 77,622 | 11,211 | 50,016 (46,228 + 3,787) | 0.56 | 13% | 1.1 |
| Garnet | 1.39ʷ | 38% | 16,173 | 13,105 | 26,751 (12,200 + 14,573) | 0.92 | 45% | 53.5 |
| TomoKV fused | 1.10 | 91% | 67,364 | 12,732 | 26,895 (23,071 + 3,825) | 0.34 | 16% | 30.9 |
| TomoKV split | 1.21 | 99% | 71,591 | 8,162 | 125,883 (120,161 + 5,739) | 1.58 | 10% | 5.0 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | kernel: ep_send_events 32.3%; kernel: _copy_from_iter 9.6%; kernel: tcp_poll 5.7%; processEncodedBufferForWrite.lto_priv.0 4.7%; kernel: sock_poll 4.4% |
| Dragonfly | detail::impl::ascii_unpack_fast_scalar 12.7%; kernel: _copy_from_iter 8.9%; void 8.5%; CompactObj::StrEncoding::DecodedSize 5.0%; DbSlice::FindInternal 3.5% |
| Dragonfly, classic loop | detail::impl::ascii_unpack_fast_scalar 13.9%; void 8.7%; kernel: _copy_from_iter 8.0%; CompactObj::StrEncoding::DecodedSize 4.8%; unsigned char detail::Segment<CompactKey, CompactValue, deta 3.1% |
| Garnet | 0x000000000046e102 13.0%; kernel: _copy_from_iter 3.3%; kernel: entry_SYSCALL_64 2.1%; kernel: read_tsc 1.8%; memfd:doublemapper 1.3% |
| TomoKV fused | __memmove_avx512_unaligned_erms 10.5%; bool ExLoopT<true>::execute<false, false> 10.1%; Shard::publish_size 9.2%; auto xshard_execute 6.7%; kernel: _copy_from_iter 4.9% |
| TomoKV split | unsigned int IoLoop::flush_ready<false, false, false, false, 7.3%; xshard_prepare 6.5%; xshard_execute 5.9%; bool wb_rule::defer<Client> 5.8%; 0x0000000000000997 4.8% |

**MSET, pipeline 1**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 0.33 | 16% | 20,616 | 40,393 | 64,327 (30,193 + 34,090) | 1.05 | 66% | 19.4 |
| Dragonfly | 0.76 | 100% | 87,258 | 39,863 | 96,412 (65,151 + 31,270) | 0.76 | 31% | 25.8 |
| Dragonfly, classic loop | 0.82 | 100% | 82,955 | 33,750 | 91,958 (62,011 + 29,945) | 0.79 | 29% | 26.9 |
| Garnet | 1.25ʷ | 90% | 28,881 | 41,250 | 48,023 (16,174 + 31,848) | 0.69 | 59% | 19.9 |
| TomoKV fused | 1.05 | 100% | 50,898 | 41,981 | 72,576 (41,568 + 31,015) | 0.79 | 45% | 5.1 |
| TomoKV split | 0.34 | 38% | 61,885 | 48,909 | 108,589 (66,071 + 42,565) | 0.98 | 44% | 962.1 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | kernel: _copy_to_iter 7.5%; processInputBuffer 4.5%; dictPrefetcherRun.lto_priv.0 3.2%; kernel: __tcp_transmit_skb 2.3%; kernel: __netif_receive_skb_list_core 2.1% |
| Dragonfly | DbSlice::AutoUpdater::Cancel 6.0%; DbSlice::PreUpdateBlocking 4.9%; DashTable<CompactKey, CompactValue, detail::PrimeTablePolicy 2.7%; DbSlice::FindInternal 2.4%; Transaction::DispatchHop 2.1% |
| Dragonfly, classic loop | DbSlice::AutoUpdater::Cancel 5.2%; DbSlice::PreUpdateBlocking 4.7%; facade::RespSrvParser::ConsumeBulk 3.2%; DashTable<CompactKey, CompactValue, detail::PrimeTablePolicy 2.9%; DbSlice::FindInternal 2.5% |
| Garnet | kernel: _copy_to_iter 4.1%; kernel: __irqentry_text_start 2.3%; kernel: __tcp_transmit_skb 2.0%; kernel: native_irq_return_iret 1.9%; kernel: __netif_receive_skb_list_core 1.8% |
| TomoKV fused | xshard_execute 4.8%; xshard_weave_keys_impl 4.7%; FlatStore::atomic_exchange_physical 4.6%; kernel: _copy_to_iter 3.8%; IoLoop::dispatch_atomic_scatter 2.1% |
| TomoKV split | FlatStore::atomic_collapse_preserves_tickets 5.5%; xshard_prepare 3.2%; xshard_weave_keys_impl 2.8%; xshard_execute 2.7%; FlatStore::atomic_exchange_physical 2.6% |

**MSET, pipeline 32**

| Server | M req/s | Server CPU busy | User cycles/req | Kernel cycles/req | Instructions/req (user + kernel) | IPC | Kernel share of cycles | Context switches per 1,000 req |
|---|---|---|---|---|---|---|---|---|
| Redis | 0.27 | 25% | 41,965 | 52,182 | 139,855 (64,186 + 75,668) | 1.49 | 55% | 11.2 |
| Dragonfly | 0.97 | 100% | 91,010 | 6,387 | 67,964 (65,304 + 2,659) | 0.70 | 7% | 6.0 |
| Dragonfly, classic loop | 0.98 | 100% | 91,969 | 6,477 | 67,801 (65,160 + 2,640) | 0.69 | 7% | 5.0 |
| Garnet | 1.27ʷ | 54% | 25,508 | 17,610 | 33,133 (14,882 + 18,251) | 0.77 | 41% | 66.9 |
| TomoKV fused | 0.92 | 100% | 82,922 | 21,728 | 50,992 (41,837 + 9,168) | 0.49 | 21% | 0.8 |
| TomoKV split | 0.69 | 99% | 110,465 | 29,466 | 119,259 (103,064 + 16,196) | 0.85 | 21% | 48.2 |

| Server | The five functions with most samples (share of all samples on the server CPUs, user and kernel) |
|---|---|
| Redis | kernel: ep_send_events 32.7%; aeMain 10.4%; kernel: tcp_poll 5.0%; kernel: sock_poll 4.1%; readQueryFromClient 4.0% |
| Dragonfly | DbSlice::AutoUpdater::Cancel 7.8%; DbSlice::PreUpdateBlocking 7.0%; DashTable<CompactKey, CompactValue, detail::PrimeTablePolicy 4.0%; DbSlice::FindInternal 3.7%; Transaction::DispatchHop 3.0% |
| Dragonfly, classic loop | DbSlice::AutoUpdater::Cancel 7.9%; DbSlice::PreUpdateBlocking 7.3%; DashTable<CompactKey, CompactValue, detail::PrimeTablePolicy 4.0%; DbSlice::FindInternal 3.7%; Transaction::DispatchHop 3.0% |
| Garnet | 0x000000000046e102 12.4%; kernel: _copy_to_iter 6.3%; kernel: entry_SYSCALL_64 2.0%; memfd:doublemapper 1.3%; kernel: read_tsc 1.3% |
| TomoKV fused | __memmove_avx512_unaligned_erms 12.5%; FlatStore::atomic_exchange_physical 8.0%; ParseResult resp_parse_t<false, true> 6.0%; xshard_weave_keys_impl 5.9%; kernel: _copy_to_iter 4.6% |
| TomoKV split | __memmove_avx512_unaligned_erms 9.6%; FlatStore::atomic_exchange_physical 5.7%; ParseResult resp_parse_t<false, true> 5.6%; FlatStore::atomic_collapse_preserves_tickets 4.4%; xshard_weave_keys_impl 3.8% |

Garnet's own code does not resolve to function names: its JIT-compiled code and the .NET runtime appear as raw addresses, so its lists show kernel functions and addresses only. The complete lists (15 functions per server and cell) are in `profiling-top-functions.tsv`, the split by object (server binary, kernel, libc, NIC driver) in `profiling-objects.tsv`.

## Fused (1s) against split (2s) mode (rows I01, I02; TomoKV 1.1, network, 32 server cores, 1,024 connections, 256-byte values; five runs per cell)

Split mode at the measured best, the half-half and the measured bad IO:executor split, picked from a pilot over nine splits (three runs each). Million commands per second; in brackets relative to fused mode in the same cell; ‡ = close to the 25 Gbit/s link.

| Mix | Pipeline | Fused (1s) | 2s best | 2s half-half | 2s bad |
|---|---|---|---|---|---|
| GET:SET 1:1 | 1 | 2.65 | 2.62 at 28:4 (99%) | 1.67 at 16:16 (63%) | 0.58 at 4:28 (22%) |
| GET:SET 1:1 | 32 | 11.32 | 11.39 at 18:14 (101%) | 11.25 at 16:16 (99%) | 5.69 at 4:28 (50%) |
| GET:SET 9:1 | 1 | 2.69 | 2.63 at 28:4 (98%) | 1.66 at 16:16 (62%) | 0.58 at 4:28 (22%) |
| GET:SET 9:1 | 32 | 11.14 ‡ | 11.41 ‡ at 18:14 (102%) | 11.20 ‡ at 16:16 (101%) | 4.89 at 4:28 (44%) |

**The pilot surface (2s, million commands per second by IO:executor split)**

| Mix, pipeline | 4:28 | 8:24 | 12:20 | 14:18 | 16:16 | 18:14 | 20:12 | 24:8 | 28:4 |
|---|---|---|---|---|---|---|---|---|---|
| GET:SET 1:1, P1 | 0.57 | 0.98 | 1.32 | 1.49 | 1.65 | 1.84 | 2.00 | 2.32 | 2.61 |
| GET:SET 1:1, P32 | 5.68 | 8.77 | 10.54 | 11.00 | 11.28 | 11.49 | 11.22 | 10.52 | 7.07 |
| GET:SET 9:1, P1 | 0.57 | 0.98 | 1.31 | 1.48 | 1.66 | 1.83 | 2.00 | 2.33 | 2.62 |
| GET:SET 9:1, P32 | 4.86 | 8.20 | 10.19 | 10.87 | 11.27 | 11.40‡ | 11.24‡ | 10.54 | 7.46 |

At pipeline 1 the best split is the edge of the tested set (28:4); 30:2 and 31:1 were not measured. TomoKV 1.1 (single-key throughput of 1.1, 1.1.1 and 1.1.2 is level within 2%).

**TomoKV 1.1.2 over loopback (27 November evening; standalone tool, 32 server cores, whole pipelines; fused and split measured back to back)**: million requests per second, in brackets relative to fused io_uring

| Cell | Fused, io_uring | Fused with its features | 2s 28:4 | 2s 24:8 | 2s 20:12 | 2s 18:14 | 2s 16:16 | 2s 14:18 | 2s 4:28 |
|---|---|---|---|---|---|---|---|---|---|
| SET, P32 | 15.68 | 17.84 (114%) epoll | — | 13.91 (89%) | 15.26 (97%) | 15.44 (98%) | 15.42 (98%) | 14.94 (95%) | 6.06 (39%) |
| GET:SET 1:1, P32 | 15.87 | 17.77 (112%) local reads | — | 14.33 (90%) | 15.75 (99%) | 15.87 (100%) | 16.37 (103%) | 15.55 (98%) | 6.15 (39%) |
| GET:SET 9:1, P32 | 15.30 | 21.27 (139%) local reads | — | 14.18 (93%) | 15.60 (102%) | 15.94 (104%) | 16.10 (105%) | — | — |
| GET:SET 1:1, P1 | 3.56 | — | 3.37 (95%) | 2.85 (80%) | — | — | 1.86 (52%) | — | 0.47 (13%) |

## Batching ablation (27 November; TomoKV 1.1.2 fused, network, 8 server cores, 1,024 connections, whole pipelines, 256-byte values)

One loop width of the request path is cut down per arm (build variants from scratch copies of the released source; `batchabl/arms.tsv` and `batchabl/diffs/`). Three closed-loop windows of 20 s per cell, medians. Instructions per request from `perf stat` on the server CPUs inside each window; replies per send from the server's own counters. Every cell is limited by the server.

**GET: million requests/s by pipeline depth (percent of the released build in the same cell)**

| Arm | P1 | P2 | P4 | P8 | P16 | P32 | P64 |
|---|---|---|---|---|---|---|---|
| Released build | 1.41 | 2.36 | 3.67 | 4.38 | 5.25 | 6.19 | 6.83 |
| Always push | 1.42 (100%) | — | 3.13 (85%) | — | 5.20 (99%) | 6.17 (100%) | — |
| Write-back width 4 | — | — | — | — | 4.03 (77%) | 4.39 (71%) | — |
| Write-back width 1 | — | — | — | — | 2.01 (38%) | 2.11 (34%) | — |
| Every reply its own send, back to back (epoll) | — | — | — | — | 2.53 (48%) | 2.72 (44%) | — |
| Parse and execute width 1 | 1.28 (91%) | — | 2.31 (63%) | — | 2.57 (49%) | 2.62 (42%) | — |
| Parse and execute width 1 + always push | 1.29 (91%) | 1.81 (77%) | 1.95 (53%) | 2.06 (47%) | 2.18 (41%) | 2.26 (36%) | 2.26 (33%) |
| Parse width 1 alone | 1.39 (98%) | — | — | — | 3.33 (63%) | 3.49 (56%) | — |
| 1 connection served per pass | 0.95 (67%) | — | — | — | — | 6.95 (112%) | — |
| 16 completions per pass | 1.30 (92%) | — | — | — | 6.17 (118%) | 7.86 (127%) | — |
| 8 completions per pass | 1.22 (86%) | — | 3.38 (92%) | — | 5.91 (113%) | 7.95 (128%) | — |
| 1 completion per pass | 0.77 (54%) | — | — | — | — | 6.52 (105%) | — |
| 64 socket operations per system call | 1.39 (98%) | — | — | — | — | 6.54 (106%) | — |
| 8 socket operations per system call | 1.36 (96%) | — | — | — | — | 6.58 (106%) | — |
| 1 socket operation per system call | 1.19 (85%) | — | — | — | — | 6.52 (105%) | — |
| Zero copy for every GET value | 1.28 (91%) | — | — | — | 4.04 (77%) | 4.22 (68%) | — |
| epoll instead of io_uring | 1.49 (105%) | — | 3.82 (104%) | 4.44 (101%) | 5.49 (105%) | 6.62 (107%) | — |

**SET: million requests/s by pipeline depth (percent of the released build in the same cell)**

| Arm | P1 | P4 | P16 | P32 |
|---|---|---|---|---|
| Released build | 1.34 | 3.79 | 6.09 | 6.88 |
| Always push | 1.34 (100%) | — | — | 6.38 (93%) |
| Parse and execute width 1 | 1.24 (92%) | — | — | 2.68 (39%) |
| epoll instead of io_uring | 1.45 (108%) | 4.03 (106%) | 6.01 (99%) | 7.07 (103%) |

**GET, pipeline 32: what each arm costs per request**

| Arm | M req/s | vs released | User instr/req | Kernel instr/req | Cycles/req | Replies per send | System calls/req | p99 at half of own capacity (µs) |
|---|---|---|---|---|---|---|---|---|
| Released build | 6.19 | 100% | 1,687 | 1,081 | 3,845 | 29.3 | 0.0014 | — |
| Always push | 6.17 | 100% | 1,642 | 1,226 | 4,004 | 20.9 | 0.0015 | — |
| Write-back width 16 | 5.59 | 90% | 1,671 | 1,625 | 4,110 | 15.4 | 0.0015 | — |
| Write-back width 8 | 5.03 | 81% | 1,841 | 2,685 | 4,922 | 8.0 | 0.0025 | — |
| Write-back width 4 | 4.39 | 71% | 2,044 | 3,944 | 5,663 | 4.0 | 0.0045 | — |
| Write-back width 2 | 3.25 | 53% | 2,294 | 7,320 | 7,601 | 2.0 | 0.0084 | — |
| Write-back width 1 | 2.11 | 34% | 2,637 | 14,059 | 11,755 | 1.0 | 0.0168 | — |
| Write-back width 1 + always push | 2.08 | 34% | 2,244 | 14,057 | 11,914 | 1.0 | 0.0157 | — |
| Write-back width 1 on epoll | 1.90 | 31% | 2,559 | 14,060 | 13,050 | 1.0 | 1.05 | — |
| Every reply its own send, back to back (epoll) | 2.72 | 44% | 2,428 | 8,619 | 8,828 | 1.0 | 1.05 | — |
| Every reply its own send + zero copy (epoll) | 2.07 | 33% | 5,004 | 10,950 | 11,937 | 1.0 | 1.10 | — |
| Parse and execute width 16 | 6.18 | 100% | 1,612 | 1,130 | 3,993 | 26.9 | 0.0015 | — |
| Parse and execute width 8 | 5.37 | 87% | 1,760 | 1,913 | 4,621 | 12.2 | 0.0020 | — |
| Parse and execute width 4 | 4.79 | 77% | 2,030 | 2,606 | 5,171 | 7.7 | 0.0039 | — |
| Parse and execute width 2 | 3.90 | 63% | 2,538 | 4,019 | 6,364 | 4.2 | 0.0078 | — |
| Parse and execute width 1 | 2.62 | 42% | 3,451 | 8,175 | 9,481 | 1.8 | 0.0155 | — |
| Parse and execute width 1 + always push | 2.26 | 36% | 3,481 | 10,628 | 11,000 | 1.4 | 0.0155 | — |
| Parse width 16 alone | 6.23 | 101% | 1,629 | 1,129 | 3,967 | 26.9 | 0.0015 | — |
| Parse width 8 alone | 5.47 | 88% | 1,820 | 1,921 | 4,520 | 12.2 | 0.0021 | — |
| Parse width 4 alone | 5.16 | 83% | 2,010 | 2,541 | 4,795 | 8.0 | 0.0040 | — |
| Parse width 1 alone | 3.49 | 56% | 2,503 | 6,345 | 7,078 | 2.4 | 0.0158 | — |
| In-flight window 16 | 5.85 | 94% | 1,749 | 1,665 | 4,228 | 14.9 | 0.0020 | — |
| In-flight window 4 | 4.39 | 71% | 2,108 | 3,943 | 5,618 | 4.0 | 0.0073 | — |
| In-flight window 1 | 2.22 | 36% | 2,820 | 14,049 | 11,173 | 1.0 | 0.0285 | — |
| Receive size 1,024 B | 5.87 | 95% | 1,760 | 1,394 | 4,205 | 17.4 | 0.0017 | — |
| Receive size 256 B | 5.04 | 81% | 2,147 | 2,393 | 4,916 | 8.9 | 0.0030 | — |
| Receive size 64 B | 3.73 | 60% | 2,724 | 5,005 | 6,637 | 3.6 | 0.0095 | — |
| 8 connections served per pass | 7.36 | 119% | 1,948 | 1,026 | 3,358 | 32.1 | 0.0078 | — |
| 1 connection served per pass | 6.95 | 112% | 2,122 | 1,051 | 3,557 | 32.3 | 0.0409 | — |
| 64 completions per pass | 6.75 | 109% | 1,788 | 1,086 | 3,652 | 29.1 | 0.0021 | — |
| 32 completions per pass | 7.52 | 121% | 1,920 | 1,086 | 3,277 | 29.1 | 0.0042 | — |
| 16 completions per pass | 7.86 | 127% | 1,951 | 1,087 | 3,149 | 28.9 | 0.0082 | — |
| 8 completions per pass | 7.95 | 128% | 2,019 | 1,094 | 3,105 | 28.6 | 0.0147 | — |
| 4 completions per pass | 7.74 | 125% | 2,104 | 1,115 | 3,200 | 27.9 | 0.0246 | — |
| 2 completions per pass | 7.19 | 116% | 2,234 | 1,154 | 3,444 | 27.1 | 0.0437 | — |
| 1 completion per pass | 6.52 | 105% | 2,658 | 1,193 | 3,800 | 26.7 | 0.0803 | — |
| 64 socket operations per system call | 6.54 | 106% | 1,704 | 1,081 | 3,765 | 29.4 | 0.0021 | — |
| 8 socket operations per system call | 6.58 | 106% | 1,647 | 1,082 | 3,756 | 29.5 | 0.0094 | — |
| 1 socket operation per system call | 6.52 | 105% | 1,633 | 1,108 | 3,789 | 29.6 | 0.0660 | — |
| Zero copy for every GET value | 4.22 | 68% | 2,857 | 3,446 | 5,884 | 5.5 | 0.0034 | — |
| Zero copy + always push | 4.10 | 66% | 2,848 | 3,646 | 6,049 | 5.2 | 0.0034 | — |
| Zero copy + write-back width 1 | 1.88 | 30% | 3,590 | 14,816 | 13,161 | 1.0 | 0.0165 | — |
| epoll instead of io_uring | 6.62 | 107% | 1,545 | 977 | 3,717 | 30.7 | 0.0650 | — |

**SET, pipeline 32: what each arm costs per request**

| Arm | M req/s | vs released | User instr/req | Kernel instr/req | Cycles/req | Replies per send | System calls/req | p99 at half of own capacity (µs) |
|---|---|---|---|---|---|---|---|---|
| Released build | 6.88 | 100% | 2,143 | 1,249 | 3,584 | 25.5 | 0.0016 | — |
| Always push | 6.38 | 93% | 2,073 | 1,538 | 3,868 | 17.0 | 0.0016 | — |
| Write-back width 4 | 4.61 | 67% | 2,375 | 4,202 | 5,369 | 3.9 | 0.0050 | — |
| Write-back width 1 | 2.17 | 32% | 3,077 | 14,166 | 11,378 | 1.0 | 0.0173 | — |
| Every reply its own send, back to back (epoll) | 3.05 | 44% | 2,496 | 7,929 | 8,030 | 1.0 | 1.04 | — |
| Parse and execute width 8 | 5.73 | 83% | 1,949 | 1,695 | 4,313 | 14.5 | 0.0023 | — |
| Parse and execute width 4 | 5.29 | 77% | 2,195 | 2,134 | 4,682 | 9.8 | 0.0040 | — |
| Parse and execute width 1 | 2.68 | 39% | 3,586 | 7,641 | 9,226 | 2.0 | 0.0151 | — |
| 8 completions per pass | 7.42 | 108% | 2,354 | 1,244 | 3,325 | 25.2 | 0.0170 | — |
| epoll instead of io_uring | 7.07 | 103% | 2,336 | 1,061 | 3,498 | 30.5 | 0.0727 | — |

**GET, pipeline 16: what each arm costs per request**

| Arm | M req/s | vs released | User instr/req | Kernel instr/req | Cycles/req | Replies per send | System calls/req | p99 at half of own capacity (µs) |
|---|---|---|---|---|---|---|---|---|
| Released build | 5.25 | 100% | 1,903 | 2,028 | 4,390 | 15.5 | 0.0031 | 176 |
| Always push | 5.20 | 99% | 1,859 | 2,327 | 4,770 | 10.8 | 0.0030 | 167 |
| Write-back width 4 | 4.03 | 77% | 1,994 | 4,328 | 6,146 | 4.0 | 0.0050 | — |
| Write-back width 1 | 2.01 | 38% | 2,575 | 14,453 | 12,339 | 1.0 | 0.0166 | — |
| Every reply its own send, back to back (epoll) | 2.53 | 48% | 2,552 | 9,333 | 9,651 | 1.0 | 1.08 | — |
| Parse and execute width 1 | 2.57 | 49% | 3,452 | 8,126 | 9,680 | 1.9 | 0.0153 | 242 |
| Parse and execute width 1 + always push | 2.18 | 41% | 3,484 | 10,847 | 11,387 | 1.4 | 0.0153 | — |
| Parse width 1 alone | 3.33 | 63% | 2,491 | 6,589 | 7,428 | 2.4 | 0.0156 | 295 |
| 16 completions per pass | 6.17 | 118% | 2,077 | 2,035 | 4,000 | 15.2 | 0.0157 | 185 |
| 8 completions per pass | 5.91 | 113% | 2,075 | 2,065 | 4,162 | 15.0 | 0.0256 | 181 |
| Zero copy for every GET value | 4.04 | 77% | 2,904 | 3,666 | 6,140 | 5.5 | 0.0039 | 244 |
| epoll instead of io_uring | 5.49 | 105% | 1,626 | 1,910 | 4,524 | 14.9 | 0.13 | 95 |

**GET, pipeline 1: what each arm costs per request**

| Arm | M req/s | vs released | User instr/req | Kernel instr/req | Cycles/req | Replies per send | System calls/req | p99 at half of own capacity (µs) |
|---|---|---|---|---|---|---|---|---|
| Released build | 1.41 | 100% | 3,119 | 21,992 | 17,511 | 1.1 | 0.0500 | 99 |
| Always push | 1.42 | 100% | 3,135 | 21,992 | 17,464 | 1.1 | 0.0501 | 99 |
| Parse and execute width 1 | 1.28 | 91% | 3,953 | 22,182 | 19,362 | 1.1 | 0.0499 | 95 |
| Parse and execute width 1 + always push | 1.29 | 91% | 3,947 | 22,172 | 19,280 | 1.0 | 0.0499 | 96 |
| Parse width 1 alone | 1.39 | 98% | 2,974 | 22,013 | 17,815 | 1.1 | 0.0501 | 98 |
| 1 connection served per pass | 0.95 | 67% | 15,021 | 24,033 | 26,038 | 1.2 | 1.08 | 85 |
| 16 completions per pass | 1.30 | 92% | 4,536 | 22,257 | 19,100 | 1.1 | 0.17 | 95 |
| 8 completions per pass | 1.22 | 86% | 6,491 | 22,527 | 20,329 | 1.1 | 0.31 | 89 |
| 1 completion per pass | 0.77 | 54% | 33,308 | 24,737 | 32,295 | 1.2 | 2.10 | 73 |
| 64 socket operations per system call | 1.39 | 98% | 3,138 | 22,052 | 17,809 | 1.1 | 0.0744 | 98 |
| 8 socket operations per system call | 1.36 | 96% | 3,020 | 22,246 | 18,230 | 1.1 | 0.29 | 98 |
| 1 socket operation per system call | 1.19 | 85% | 3,162 | 23,467 | 20,724 | 1.1 | 2.03 | 96 |
| Zero copy for every GET value | 1.28 | 91% | 3,748 | 22,754 | 19,298 | 1.1 | 0.0499 | 119 |
| epoll instead of io_uring | 1.49 | 105% | 3,067 | 19,575 | 16,621 | 1.1 | 2.03 | 61 |
| epoll, 8 events per wait | 1.42 | 100% | 3,732 | 19,844 | 17,428 | 1.1 | 2.17 | 59 |
| epoll, 1 event per wait | 1.21 | 85% | 5,505 | 20,888 | 20,502 | 1.1 | 3.06 | 52 |

**Latency at the same absolute rates (open loop, 20 s, from the intended send time; GET)**

| Pipeline | Arm | Offered M req/s | p50 µs | p99 µs | p99.9 µs | Status |
|---|---|---|---|---|---|---|
| 16 | Released build | 1.00 | 54 | 109 | 161 | sustained |
| 16 | Released build | 2.00 | 59 | 153 | 223 | sustained |
| 16 | Released build | 0.50 | 53 | 86 | 120 | sustained |
| 16 | Always push | 1.00 | 53 | 106 | 159 | sustained |
| 16 | Always push | 2.00 | 58 | 150 | 225 | sustained |
| 16 | Always push | 0.50 | 52 | 84 | 128 | sustained |
| 16 | Parse and execute width 1 | 1.00 | 61 | 187 | 313 | sustained |
| 16 | Parse and execute width 1 | 2.00 | 114 | 1,858 | 4,782 | not_sustained |
| 16 | Parse and execute width 1 | 0.50 | 57 | 127 | 190 | sustained |
| 16 | Write-back width 1 | 1.00 | 91 | 316 | 457 | not_sustained |
| 16 | Write-back width 1 | 2.00 | 4,461 | 749,735 | 1,051,561 | not_sustained |
| 16 | Write-back width 1 | 0.50 | 74 | 196 | 278 | not_sustained |
| 16 | epoll instead of io_uring | 1.00 | 50 | 72 | 98 | sustained |
| 16 | epoll instead of io_uring | 2.00 | 51 | 80 | 124 | sustained |
| 16 | epoll instead of io_uring | 0.50 | 52 | 73 | 100 | sustained |
| 1 | Released build | 1.00 | 56 | 151 | 221 | sustained |
| 1 | Released build | 0.30 | 32 | 64 | 118 | sustained |
| 1 | Released build | 0.60 | 36 | 91 | 159 | sustained |
| 1 | epoll instead of io_uring | 1.00 | 41 | 97 | 144 | sustained |
| 1 | epoll instead of io_uring | 0.30 | 28 | 40 | 60 | sustained |
| 1 | epoll instead of io_uring | 0.60 | 30 | 52 | 74 | sustained |
| 4 | Released build | 1.80 | 49 | 143 | 228 | sustained |
| 4 | Released build | 1.00 | 40 | 119 | 188 | sustained |
| 4 | Released build | 0.50 | 38 | 81 | 132 | sustained |
| 4 | Always push | 1.80 | 54 | 147 | 232 | sustained |
| 4 | Always push | 1.00 | 41 | 118 | 190 | sustained |
| 4 | Always push | 0.50 | 38 | 81 | 138 | sustained |
| 4 | epoll instead of io_uring | 1.80 | 40 | 73 | 114 | sustained |
| 4 | epoll instead of io_uring | 1.00 | 34 | 53 | 78 | sustained |
| 4 | epoll instead of io_uring | 0.50 | 33 | 47 | 69 | sustained |
| 16 | cb64k | 1.00 | 54 | 109 | 161 | sustained |
| 16 | cb64k | 2.00 | 58 | 153 | 223 | sustained |
| 16 | cb64k | 0.50 | 53 | 86 | 122 | sustained |
| 4 | cb64k | 1.80 | 48 | 143 | 230 | sustained |
| 4 | cb64k | 1.00 | 40 | 119 | 192 | sustained |
| 4 | cb64k | 0.50 | 38 | 80 | 133 | sustained |
| 1 | cb64k | 1.00 | 55 | 150 | 219 | sustained |
| 1 | cb64k | 0.30 | 32 | 64 | 118 | sustained |
| 1 | cb64k | 0.60 | 36 | 91 | 169 | sustained |

**TomoKV with local reads on epoll against Garnet (loopback, 32 server cores, whole pipelines; million requests/s, min to max of three windows)**

| Cell | Garnet | TomoKV, io_uring | TomoKV, epoll | TomoKV + local reads, io_uring | TomoKV + local reads, epoll | TomoKV + local reads, io_uring, 8 completions per pass |
|---|---|---|---|---|---|---|
| GET, P8 | — | 13.10 (13.09 to 13.12) | 13.71 (13.71 to 13.72) | — | — | — |
| GET, P16 | — | 15.27 (15.24 to 15.30) | 15.86 (15.84 to 15.86) | 23.77 (23.71 to 23.90) | 25.15 (25.14 to 25.50) | — |
| GET, P32 | 26.56 (26.32 to 26.98) | 15.19 (15.18 to 15.23) | 16.17 (16.16 to 16.21) | 24.61 (24.59 to 24.68) | 26.08 (25.95 to 26.11) | 26.24 (25.97 to 26.43) |
| GET:SET 9:1, P16 | 20.52 (20.25 to 20.63) | — | — | 19.88 (19.81 to 19.99) | 21.01 (20.90 to 21.09) | — |
| GET:SET 9:1, P32 | — | 15.30 (15.19 to 15.31) | — | 21.21 (21.18 to 21.30) | 22.86 (22.48 to 22.94) | — |
| GET:SET 1:1, P16 | — | — | — | 15.68 (15.65 to 15.70) | 16.87 (16.86 to 16.91) | — |
| GET:SET 1:1, P32 | — | 15.87 (15.86 to 15.90) | — | 17.86 (17.79 to 17.94) | 19.31 (19.24 to 19.31) | — |
| SET, P16 | — | 15.53 (15.52 to 15.65) | 16.91 (16.91 to 16.93) | — | — | — |
| SET, P32 | — | 15.69 (15.65 to 15.74) | 17.78 (17.76 to 17.80) | — | — | — |

Every cell and arm, with cycles, IPC, interrupts, the server's own counters and the latency at saturation, is in `batching-ablation.tsv`; the cells on 32 server cores over the network are there too.

## Network engine: epoll against io_uring (27 November; TomoKV 1.1.2 fused, the same binary with `--net-io epoll`; whole pipelines, 256-byte values, 1,024 connections unless stated)

Million requests per second, io_uring | epoll | epoll against io_uring. Each pair was measured within a few minutes (at GET pipelines 4, 16 and 32 the repeat pairs at the end of the afternoon, because the released build drifted up to +5% at depth over the afternoon and the first pairs there were up to 2 h apart).

| Cell | io_uring | epoll | epoll against io_uring |
|---|---|---|---|
| GET, P1, 8 cores, network | 1.41 | 1.49 | +5.2% |
| GET, P4, 8 cores, network (repeat pair) | 3.67 | 3.82 | +4.1% |
| GET, P16, 8 cores, network (repeat pair) | 5.50 | 5.49 | level |
| GET, P32, 8 cores, network (repeat pair) | 6.38 | 6.60 | +3.5% |
| SET, P1, 8 cores, network | 1.34 | 1.45 | +8.2% |
| SET, P4, 8 cores, network | 3.79 | 4.03 | +6.5% |
| SET, P16, 8 cores, network | 6.09 | 6.01 | -1.3% |
| SET, P32, 8 cores, network | 6.88 | 7.07 | +2.8% |
| GET:SET 9:1, P16, 8 cores, network | 5.34 | 5.41 | +1.2% |
| GET, P16, 2 cores, network | 1.93 | 1.75 | -9.3% |
| GET, P1, 32 cores, network | 3.16 | 3.55 | +12.5% |
| GET, P4, 32 cores, network | 8.67 | 9.53 | +9.8% |
| GET, P8, 32 cores, network (both at the link) | 10.89 | 10.89 | level |
| SET, P1, 32 cores, network | 3.13 | 3.56 | +13.7% |
| SET, P4, 32 cores, network | 8.35 | 9.32 | +11.6% |
| GET, P4, 32 cores, loopback | 9.60 | 9.98 | +4.0% |
| GET, P8, 32 cores, loopback | 13.10 | 13.71 | +4.7% |
| GET, P16, 32 cores, loopback | 15.27 | 15.86 | +3.9% |
| GET, P32, 32 cores, loopback | 15.19 | 16.17 | +6.4% |
| SET, P16, 32 cores, loopback | 15.53 | 16.91 | +8.9% |
| SET, P32, 32 cores, loopback | 15.69 | 17.78 | +13.3% |
| GET, P16, 32 cores, loopback, local reads on | 23.77 | 25.15 | +5.8% |
| GET, P32, 32 cores, loopback, local reads on | 24.61 | 26.08 | +6.0% |
| GET:SET 9:1, P16, 32 cores, loopback, local reads on | 19.88 | 21.01 | +5.7% |
| GET:SET 9:1, P32, 32 cores, loopback, local reads on | 21.21 | 22.86 | +7.7% |
| GET:SET 1:1, P16, 32 cores, loopback, local reads on | 15.68 | 16.87 | +7.6% |
| GET:SET 1:1, P32, 32 cores, loopback, local reads on | 17.86 | 19.31 | +8.1% |

**By core count (GET, pipeline 1, network)**

| Server cores | io_uring | epoll | epoll against io_uring |
|---|---|---|---|
| 1 | 0.19 | 0.20 | +2.5% |
| 2 | 0.36 | 0.37 | +3.3% |
| 4 | 0.70 | 0.73 | +3.9% |
| 8 | 1.41 | 1.49 | +5.2% |
| 16 | 1.83 | 2.05 | +12.0% |
| 32 | 3.16 | 3.55 | +12.5% |

**By connection count (GET, pipeline 1, network, 8 cores)**

| Connections | io_uring | epoll | epoll against io_uring |
|---|---|---|---|
| 64 | 1.27 | 1.34 | +6.2% |
| 256 | 1.47 | 1.52 | +3.5% |
| 1,024 | 1.41 | 1.49 | +5.2% |
| 4,096 | 0.98 | 1.01 | +3.4% |

**Latency at the same rates (GET, 8 cores, network; open loop, 20 s, from the intended send time): p99 in microseconds, io_uring | epoll**

| Pipeline | Offered M req/s | io_uring p50 / p99 / p99.9 | epoll p50 / p99 / p99.9 |
|---|---|---|---|
| 1 | 0.30 | 32 / 64 / 118 | 28 / 40 / 60 |
| 1 | 0.60 | 36 / 91 / 159 | 30 / 52 / 74 |
| 1 | 1.00 | 56 / 151 / 221 | 41 / 97 / 144 |
| 4 | 0.50 | 38 / 81 / 132 | 33 / 47 / 69 |
| 4 | 1.00 | 40 / 119 / 188 | 34 / 53 / 78 |
| 4 | 1.80 | 49 / 143 / 228 | 40 / 73 / 114 |
| 16 | 0.50 | 53 / 86 / 120 | 52 / 73 / 100 |
| 16 | 1.00 | 54 / 109 / 161 | 50 / 72 / 98 |
| 16 | 2.00 | 59 / 153 / 223 | 51 / 80 / 124 |

Mechanism and limits: record page section 102w (part B).

