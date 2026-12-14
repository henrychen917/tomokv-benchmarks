# Paper correctness counts

Counts only. Read-loop counts are observations; fixed directed predicates count checks, not individual wire replies. Each row names its unit. Auxiliary MGET violations are retained even when the underlying script does not report its read denominator. Expected atomic-off tears are separate from unexpected violations. No unchecked row is a pass.

| configuration | rl | reorder | atomic | strict | net | battery | variant | checked | unit | R1 | R2 | R3 | R4 | R5 | R6 | other | expected R4 | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | getmget/exec | 620747 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | getmget/mset-control | 3849 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 400 | CONTROL-OK |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | pipe/exec | 11899544 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | pipe/mset-control | 33672 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | CONTROL-OK |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | seq/exec | 1245680 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | seq/mset-control | 5672 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 251 | FAIL |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | split/exec | 814416 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | tornread | split/mset-control | 3384 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1224 | CONTROL-OK |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r0-a0-s0-uring | 0 | 0 | 0 | 0 | uring | edge |  | 8993089 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | atomic_ryow |  | 2238942 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | tornread | getmget/exec | 480068 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | tornread | getmget/mset | 241261 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | tornread | pipe/exec | 1125176 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | tornread | pipe/mset | 911768 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | tornread | seq/mset | 333248 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | tornread | split/mset | 516544 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | atomic_torn |  | 1063427 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 129182 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-uring | 0 | 0 | 1 | 0 | uring | edge |  | 8988580 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | ryow |  | 360 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | atomic_ryow |  | 2200580 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | tornread | getmget/exec | 396391 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | tornread | getmget/mset | 450551 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | tornread | pipe/exec | 1613328 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | tornread | pipe/mset | 839344 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | tornread | seq/mset | 448904 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | tornread | split/mset | 386432 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | atomic_torn |  | 2101878 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-uring | 0 | 0 | 1 | 1 | uring | edge |  | 8973327 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | getmget/exec | 3854867 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | getmget/mset-control | 14926 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | CONTROL-OK |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | pipe/exec | 29952824 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | pipe/mset-control | 106424 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5404 | CONTROL-OK |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | seq/exec | 4191512 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | seq/mset-control | 14416 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 162 | 0 | 0 | 0 | 0 | 0 | 1768 | FAIL |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | split/exec | 5897528 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | tornread | split/mset-control | 23960 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2269 | CONTROL-OK |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r1-a0-s0-uring | 0 | 1 | 0 | 0 | uring | edge |  | 8952128 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | ryow |  | 366 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | atomic_ryow |  | 2234105 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | tornread | getmget/exec | 785579 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | tornread | getmget/mset | 722696 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | tornread | pipe/exec | 1157144 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | tornread | pipe/mset | 1136312 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | tornread | seq/mset | 696816 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | tornread | split/mset | 831024 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | atomic_torn |  | 1061068 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 130306 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-uring | 0 | 1 | 1 | 0 | uring | edge |  | 8987783 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | ryow |  | 366 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | atomic_ryow |  | 2227224 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | tornread | getmget/exec | 707910 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | tornread | getmget/mset | 825061 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | tornread | pipe/exec | 1150696 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | tornread | pipe/mset | 1153360 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | tornread | seq/mset | 765640 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | tornread | split/mset | 911808 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | atomic_torn |  | 2090292 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-uring | 0 | 1 | 1 | 1 | uring | edge |  | 9338491 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | getmget/exec | 1152027 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | getmget/mset-control | 17537 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6637 | CONTROL-OK |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | pipe/exec | 12863072 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | pipe/mset-control | 237720 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9710 | CONTROL-OK |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | seq/exec | 3035896 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | seq/mset-control | 31912 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 3334 | 0 | 0 | 0 | 0 | 0 | 5480 | FAIL |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | split/exec | 2526568 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | tornread | split/mset-control | 37368 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10852 | CONTROL-OK |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r0-a0-s0-uring | 1 | 0 | 0 | 0 | uring | edge |  | 9515122 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | atomic_ryow |  | 2263584 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | tornread | getmget/exec | 256462 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | tornread | getmget/mset | 401698 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | tornread | pipe/exec | 2491400 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | tornread | pipe/mset | 1010952 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | tornread | seq/mset | 416880 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | tornread | split/mset | 351640 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | atomic_torn |  | 1073171 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127805 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-uring | 1 | 0 | 1 | 0 | uring | edge |  | 9564774 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | ryow |  | 366 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | atomic_ryow |  | 2222578 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | tornread | getmget/exec | 959485 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | tornread | getmget/mset | 306469 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | tornread | pipe/exec | 3003800 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | tornread | pipe/mset | 1065688 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | tornread | seq/mset | 292328 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | tornread | split/mset | 401568 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | atomic_torn |  | 2102533 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-uring | 1 | 0 | 1 | 1 | uring | edge |  | 9735650 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | getmget/exec | 3744502 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | getmget/mset-control | 20484 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16670 | CONTROL-OK |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | pipe/exec | 18427648 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | pipe/mset-control | 182040 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15373 | CONTROL-OK |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | seq/exec | 4617960 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | seq/mset-control | 29464 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 4765 | 0 | 0 | 0 | 0 | 0 | 15686 | FAIL |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | split/exec | 3931624 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | tornread | split/mset-control | 42384 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 962 | CONTROL-OK |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r1-a0-s0-uring | 1 | 1 | 0 | 0 | uring | edge |  | 9658456 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | atomic_ryow |  | 2247070 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | tornread | getmget/exec | 906237 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | tornread | getmget/mset | 780558 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | tornread | pipe/exec | 1155920 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | tornread | pipe/mset | 1137408 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | tornread | seq/mset | 695568 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | tornread | split/mset | 866288 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | atomic_torn |  | 1073288 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127383 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-uring | 1 | 1 | 1 | 0 | uring | edge |  | 8996921 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | ryow |  | 360 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | atomic_ryow |  | 2235210 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | tornread | getmget/exec | 759857 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | tornread | getmget/mset | 779101 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | tornread | pipe/exec | 1153240 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | tornread | pipe/mset | 1153888 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | tornread | seq/mset | 796080 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | tornread | split/mset | 825000 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | atomic_torn |  | 2111134 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-uring | 1 | 1 | 1 | 1 | uring | edge |  | 9698276 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | getmget/exec | 729991 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | getmget/mset-control | 2500 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2404 | CONTROL-OK |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | pipe/exec | 6775512 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | pipe/mset-control | 38072 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | CONTROL-OK |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | seq/exec | 1351344 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | seq/mset-control | 5264 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 5 | FAIL |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | split/exec | 1420832 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | tornread | split/mset-control | 4232 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1240 | CONTROL-OK |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r0-a0-s0-epoll | 0 | 0 | 0 | 0 | epoll | edge |  | 8912698 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | atomic_ryow |  | 2237266 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | tornread | getmget/exec | 296514 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | tornread | getmget/mset | 236706 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | tornread | pipe/exec | 1165952 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | tornread | pipe/mset | 889152 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | tornread | seq/mset | 305456 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | tornread | split/mset | 349000 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | atomic_torn |  | 1063008 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 130755 | CONTROL-MISSING |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s0-epoll | 0 | 0 | 1 | 0 | epoll | edge |  | 9047544 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | ryow |  | 360 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | atomic_ryow |  | 2210612 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | tornread | getmget/exec | 516016 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | tornread | getmget/mset | 203564 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | tornread | pipe/exec | 1035448 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | tornread | pipe/mset | 1033760 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | tornread | seq/mset | 561864 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | tornread | split/mset | 544624 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | atomic_torn |  | 2112664 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r0-a1-s1-epoll | 0 | 0 | 1 | 1 | epoll | edge |  | 8966023 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | getmget/exec | 3570959 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | getmget/mset-control | 7645 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12796 | CONTROL-OK |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | pipe/exec | 32173392 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | pipe/mset-control | 148744 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3329 | CONTROL-OK |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | seq/exec | 4463880 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | seq/mset-control | 13512 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 266 | 0 | 0 | 0 | 0 | 0 | 3823 | FAIL |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | split/exec | 5648048 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | tornread | split/mset-control | 22400 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1917 | CONTROL-OK |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl0-r1-a0-s0-epoll | 0 | 1 | 0 | 0 | epoll | edge |  | 8882254 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | atomic_ryow |  | 2219048 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | tornread | getmget/exec | 688425 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | tornread | getmget/mset | 749057 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | tornread | pipe/exec | 1159192 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | tornread | pipe/mset | 1137800 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | tornread | seq/mset | 727840 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | tornread | split/mset | 848168 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | atomic_torn |  | 1060974 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 130009 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s0-epoll | 0 | 1 | 1 | 0 | epoll | edge |  | 9224663 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | ryow |  | 366 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | atomic_ryow |  | 2201654 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | tornread | getmget/exec | 686792 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | tornread | getmget/mset | 696281 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | tornread | pipe/exec | 1161136 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | tornread | pipe/mset | 1152512 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | tornread | seq/mset | 814968 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | tornread | split/mset | 894736 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | atomic_torn |  | 2107938 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl0-r1-a1-s1-epoll | 0 | 1 | 1 | 1 | epoll | edge |  | 9441611 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | getmget/exec | 2580394 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | getmget/mset-control | 16083 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13318 | CONTROL-OK |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | pipe/exec | 19305864 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | pipe/mset-control | 221840 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11465 | CONTROL-OK |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | seq/exec | 3216464 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | seq/mset-control | 26704 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 6057 | 0 | 0 | 0 | 0 | 0 | 7957 | FAIL |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | split/exec | 1268992 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | tornread | split/mset-control | 36128 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18144 | CONTROL-OK |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r0-a0-s0-epoll | 1 | 0 | 0 | 0 | epoll | edge |  | 9562319 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | atomic_ryow |  | 2271719 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | tornread | getmget/exec | 158334 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | tornread | getmget/mset | 239647 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | tornread | pipe/exec | 3213160 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | tornread | pipe/mset | 1041976 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | tornread | seq/mset | 358008 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | tornread | split/mset | 344472 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | atomic_torn |  | 1076614 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 129076 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s0-epoll | 1 | 0 | 1 | 0 | epoll | edge |  | 9152134 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | ryow |  | 366 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | atomic_ryow |  | 2218263 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | tornread | getmget/exec | 1154745 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | tornread | getmget/mset | 235328 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | tornread | pipe/exec | 3141472 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | tornread | pipe/mset | 1010568 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | tornread | seq/mset | 453232 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | tornread | split/mset | 391632 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | atomic_torn |  | 2101744 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r0-a1-s1-epoll | 1 | 0 | 1 | 1 | epoll | edge |  | 9700948 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | atomic_ryow |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | getmget/exec | 3409923 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | getmget/mset-control | 19196 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15921 | CONTROL-OK |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | pipe/exec | 25445968 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | pipe/mset-control | 238280 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7543 | CONTROL-OK |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | seq/exec | 5098392 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | seq/mset-control | 23936 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 3376 | 0 | 0 | 0 | 0 | 0 | 16741 | FAIL |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | split/exec | 2649264 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | tornread | split/mset-control | 43848 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10312 | CONTROL-OK |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | atomic_torn |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | atomic_hazards |  | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NOT-APPLICABLE |
| 1s-rl1-r1-a0-s0-epoll | 1 | 1 | 0 | 0 | epoll | edge |  | 9795147 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | ryow |  | 372 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | atomic_ryow |  | 2287875 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | tornread | getmget/exec | 886575 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | tornread | getmget/mset | 773582 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | tornread | pipe/exec | 1152824 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | tornread | pipe/mset | 1132024 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | tornread | seq/mset | 739152 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | tornread | split/mset | 824640 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | atomic_torn |  | 1076096 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 126764 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s0-epoll | 1 | 1 | 1 | 0 | epoll | edge |  | 9563292 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | ryow |  | 366 | directed checks (aggregate reply predicates) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | atomic_ryow |  | 2191179 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | tornread | getmget/exec | 782639 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | tornread | getmget/mset | 702633 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | tornread | pipe/exec | 1161304 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | tornread | pipe/mset | 1155712 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | tornread | seq/mset | 796048 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | tornread | split/mset | 859920 | read pairs; auxiliary MGET count unavailable (violations retained) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | atomic_torn |  | 2102745 | reads checked (+1 per directed case) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | atomic_hazards |  | 90 | armed S1 windows + directed S2 checks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 1s-rl1-r1-a1-s1-epoll | 1 | 1 | 1 | 1 | epoll | edge |  | 9580029 | operations checked (edge cases) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |

| configuration | checked | R1 | R2 | R3 | R4 | R5 | R6 | other | verdict counts |
|---|---|---|---|---|---|---|---|---|---|
| 1s-rl0-r0-a0-s0-uring | 23620425 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl0-r0-a1-s0-uring | 15899476 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl0-r0-a1-s1-uring | 17411185 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl0-r1-a0-s0-uring | 53008957 | 0 | 162 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl0-r1-a1-s0-uring | 17612983 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl0-r1-a1-s1-uring | 19170938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r0-a0-s0-uring | 29417594 | 0 | 3334 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl1-r0-a1-s0-uring | 17831023 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r0-a1-s1-uring | 20090555 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r1-a0-s0-uring | 40654934 | 0 | 4765 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl1-r1-a1-s0-uring | 17859720 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r1-a1-s1-uring | 19512236 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl0-r0-a0-s0-epoll | 19240817 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl0-r0-a1-s0-epoll | 15591060 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=10, CONTROL-MISSING=1 |
| 1s-rl0-r0-a1-s1-epoll | 17185025 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl0-r1-a0-s0-epoll | 54931206 | 0 | 266 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl0-r1-a1-s0-epoll | 17815629 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl0-r1-a1-s1-epoll | 19158084 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r0-a0-s0-epoll | 36235160 | 0 | 6057 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl1-r0-a1-s0-epoll | 17856526 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r0-a1-s1-epoll | 20408388 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r1-a0-s0-epoll | 46724326 | 0 | 3376 | 0 | 0 | 0 | 0 | 0 | PASS=6, FAIL=1, CONTROL-OK=3, NOT-APPLICABLE=3 |
| 1s-rl1-r1-a1-s0-epoll | 18436522 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |
| 1s-rl1-r1-a1-s1-epoll | 19332665 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS=11 |

Totals: {"checked_by_unit": {"armed S1 windows + directed S2 checks": 1440, "directed checks (aggregate reply predicates)": 8856, "operations checked (edge cases)": 223231259, "read pairs; auxiliary MGET count unavailable (violations retained)": 310678396, "reads checked (+1 per directed case)": 61085483}, "configurations": 24, "expected_control_R4": 1251039, "operations": 595005434, "repetitions": 2212, "sanitizer_findings": 0, "schedules": 256, "verdicts": {"CONTROL-MISSING": 1, "CONTROL-OK": 24, "FAIL": 8, "NOT-APPLICABLE": 24, "NOT-CHECKED": 0, "PASS": 223}, "violations": {"R1": 0, "R2": 17962, "R3": 0, "R4": 0, "R5": 0, "R6": 0, "other": 0}, "violations_total": 17962}

- FAIL 1s-rl0-r0-a0-s0-uring tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl0-r0-a0-s0-uring/tornread__seq_mset-control.log)
- FAIL 1s-rl0-r1-a0-s0-uring tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl0-r1-a0-s0-uring/tornread__seq_mset-control.log)
- FAIL 1s-rl1-r0-a0-s0-uring tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl1-r0-a0-s0-uring/tornread__seq_mset-control.log)
- FAIL 1s-rl1-r1-a0-s0-uring tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl1-r1-a0-s0-uring/tornread__seq_mset-control.log)
- FAIL 1s-rl0-r0-a0-s0-epoll tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl0-r0-a0-s0-epoll/tornread__seq_mset-control.log)
- CONTROL-MISSING 1s-rl0-r0-a1-s0-epoll atomic_torn : internal control not exercised: OFF control exposes impossible SINTERSTORE image clean run, no mixed image in 36625 reads (kernel-timing geometry) (log logs/1s-rl0-r0-a1-s0-epoll/atomic_torn__-.log)
- FAIL 1s-rl0-r1-a0-s0-epoll tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl0-r1-a0-s0-epoll/tornread__seq_mset-control.log)
- FAIL 1s-rl1-r0-a0-s0-epoll tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl1-r0-a0-s0-epoll/tornread__seq_mset-control.log)
- FAIL 1s-rl1-r1-a0-s0-epoll tornread seq/mset-control: errors in the control run: [] (log logs/1s-rl1-r1-a0-s0-epoll/tornread__seq_mset-control.log)
