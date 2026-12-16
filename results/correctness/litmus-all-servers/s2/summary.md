FORBID: strict-table forbidden outcomes / checks. ALLOW: observed allowed outcomes / checks.
A zero with SHORT or NOT-ARMED coverage is not a completed negative result.

| Row | dragonfly-classic | tomokv-default | tomokv-strict |
|---|---|---|---|
| MP [FORBID] | 2,880 / 1,378,094 | 3,078 / 323,949 (SHORT) | 0 / 1,194,018 |
| MP-xconn [FORBID] | 3,502 / 1,229,409 | 3,752 / 352,777 (SHORT) | 0 / 1,140,840 |
| MGET-b-a [FORBID] | 39,396 / 1,551,011 | 25,936 / 431,868 (SHORT) | 0 / 1,336,659 |
| MP-pipelined [ALLOW] | 982 / 746,975 (SHORT) | 20,151 / 657,749 (SHORT) | 459 / 474,628 (SHORT) |
| ISA2 [FORBID] | 1 / 1,491,318 | 12 / 344,941 (SHORT) | 0 / 1,222,407 |
| WRC [FORBID] | 0 / 1,355,008 | 0 / 1,203,428 | 0 / 1,206,699 |
| out-of-band [FORBID] | 0 / 1,689,649 | 0 / 1,267,099 | 0 / 1,293,374 |
| xconn-RYOW [FORBID] | 0 / 1,347,592 | 0 / 1,065,620 | 0 / 1,059,312 |
| same-conn-RYOW [FORBID] | 0 / 1,547,208 | 0 / 1,153,608 | 0 / 1,197,800 |
| xconn-CoRR [FORBID] | 0 / 1,148,378 | 0 / 1,127,611 | 0 / 1,101,509 |
| INCR-reveal [FORBID] | 680 / 1,033,570 | 775 / 412,886 (SHORT) | 0 / 1,262,899 |
| torn-MSET [FORBID] | 343 / 1,693,846 | 0 / 1,188,698 | 0 / 1,342,435 |
| MGET-one-instant-gap [FORBID] | 0 / 1,081,012 | 1,026 / 360,656 (SHORT) | 0 / 1,230,228 |
| SB-waits [FORBID] | 0 / 1,403,173 | 0 / 1,042,139 | 0 / 1,099,885 |
| SB-pipelined [ALLOW] | 1,378 / 987,149 (SHORT) | 53,280 / 724,834 (SHORT) | 20,780 / 911,296 (SHORT) |
| LB-pipelined [ALLOW] | 594 / 1,066,963 | 51,810 / 830,051 (SHORT) | 59,324 / 758,653 (SHORT) |
| IRIW-waits [FORBID] | 0 / 1,100,176 | 0 / 1,187,530 | 0 / 1,190,077 |
| 2+2W [FORBID] | 2 / 1,465,984 | 146 / 588,896 (SHORT) | 0 / 1,240,864 |
| INCR-2+2W [FORBID] | 0 / 1,424,672 | 0 / 1,435,328 | 0 / 1,128,448 |
| R [FORBID] | 0 / 1,093,888 | 1,122 / 124,096 (SHORT) | 0 / 1,064,416 |
| S [FORBID] | 0 / 1,041,248 | 0 / 589,760 (SHORT) | 0 / 1,006,144 |
| MP+overwrite [FORBID] | 0 / 1,107,616 | 57 / 332,736 (SHORT) | 0 / 1,088,416 |
