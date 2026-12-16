FORBID: strict-table forbidden outcomes / checks. ALLOW: observed allowed outcomes / checks.
A zero with SHORT or NOT-ARMED coverage is not a completed negative result.

| Row | redis | garnet | dragonfly |
|---|---|---|---|
| MP [FORBID] | 0 / 1,076,323 | 0 / 1,469,402 | 709 / 1,074,924 |
| MP-xconn [FORBID] | 0 / 1,005,924 | 0 / 1,455,046 | 732 / 1,025,575 |
| MGET-b-a [FORBID] | 0 / 1,061,733 | 0 / 1,168,505 | 43,489 / 1,770,460 |
| MP-pipelined [ALLOW] | 0 / 1,052,591 | 0 / 1,176,480 | 585 / 815,288 (SHORT) |
| ISA2 [FORBID] | 0 / 1,038,938 | 0 / 1,463,968 | 0 / 1,101,784 |
| WRC [FORBID] | 0 / 1,036,882 | 0 / 1,309,710 | 0 / 1,454,540 |
| out-of-band [FORBID] | 0 / 1,124,096 | 0 / 1,238,443 | 0 / 1,576,566 |
| xconn-RYOW [FORBID] | 0 / 1,043,248 | 0 / 1,481,160 | 0 / 1,341,820 |
| same-conn-RYOW [FORBID] | 0 / 1,112,484 | 0 / 1,351,860 | 0 / 1,593,596 |
| xconn-CoRR [FORBID] | 0 / 1,098,150 | 0 / 1,696,596 | 0 / 1,132,962 |
| INCR-reveal [FORBID] | 0 / 1,082,550 | 0 / 1,490,805 | 1,630 / 1,075,154 |
| torn-MSET [FORBID] | 0 / 1,237,630 | 83 / 1,165,650 | 63 / 1,005,704 |
| MGET-one-instant-gap [FORBID] | 0 / 1,076,388 | 0 / 1,709,608 | 0 / 1,316,900 |
| SB-waits [FORBID] | 0 / 1,113,221 | 0 / 1,012,633 | 0 / 1,220,441 |
| SB-pipelined [ALLOW] | 0 / 1,065,740 | 0 / 1,744,808 | 402 / 1,188,400 |
| LB-pipelined [ALLOW] | 0 / 1,070,713 | 0 / 1,748,257 | 112 / 1,208,796 |
| IRIW-waits [FORBID] | 0 / 1,020,404 | 0 / 1,013,231 | 0 / 1,082,417 |
| 2+2W [FORBID] | 0 / 1,279,424 | 0 / 1,335,584 | 0 / 1,066,880 |
| INCR-2+2W [FORBID] | 0 / 1,349,568 | 0 / 1,807,616 | 32 / 1,461,280 |
| R [FORBID] | 0 / 1,071,008 | 0 / 1,020,320 | 0 / 1,003,392 |
| S [FORBID] | 0 / 1,073,248 | 0 / 1,021,920 | 0 / 1,011,232 |
| MP+overwrite [FORBID] | 0 / 1,073,856 | 0 / 1,019,136 | 0 / 1,010,400 |
