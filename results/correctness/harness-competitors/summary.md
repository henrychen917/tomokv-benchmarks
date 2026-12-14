# Correctness matrix

Each requirement cell: operations checked / violations / verdict. R1–R3 count key-value observations; R4 counts whole MGETs; R5 counts RESP commands (including transaction envelopes); R6 counts exclusive keys read back. Warmup is checked and included. Pilot rows are labeled.

| Configuration × program (ratio, P, C, bytes, load) | mode | rl | reorder | atomic | strict | net | checked replies | verdict | Run status | R1 session order | R2 session reads never go backwards | R3 value integrity | R4 atomic visibility | R5 reply integrity | R6 no lost acknowledged write |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| redis/external × GET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 181411488 | PASS | COMPLETE | 162665944 / 0 / PASS | 159057098 / 0 / PASS | 163262922 / 0 / PASS | 0 / 0 / NOT-CHECKED | 181411488 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × GET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 140041312 | PASS | COMPLETE | 69950681 / 0 / PASS | 65822136 / 0 / PASS | 70018618 / 0 / PASS | 0 / 0 / NOT-CHECKED | 140041312 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × GET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 123307568 | PASS | COMPLETE | 12319116 / 0 / PASS | 9109552 / 0 / PASS | 12327559 / 0 / PASS | 0 / 0 / NOT-CHECKED | 123307568 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × MGET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 49621664 | PASS | COMPLETE | 352462105 / 0 / PASS | 353032539 / 0 / PASS | 357265720 / 0 / PASS | 0 / 0 / NOT-CHECKED | 49621664 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × MGET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 63596656 | PASS | COMPLETE | 253831157 / 0 / PASS | 250154493 / 0 / PASS | 254359064 / 0 / PASS | 0 / 0 / NOT-CHECKED | 63596656 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × MGET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 99350176 | PASS | COMPLETE | 79398447 / 0 / PASS | 75262200 / 0 / PASS | 79459376 / 0 / PASS | 0 / 0 / NOT-CHECKED | 99350176 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × MGET:MSET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 46034944 | PASS | COMPLETE | 110475006 / 0 / PASS | 110482154 / 0 / PASS | 331448312 / 0 / PASS | 27620398 / 0 / PASS | 46034944 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × MGET:MSET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 36355888 | PASS | COMPLETE | 48464154 / 0 / PASS | 48463656 / 0 / PASS | 145447264 / 0 / PASS | 12122632 / 0 / PASS | 36355888 / 0 / PASS | 1024 / 0 / PASS |
| redis/external × MGET:MSET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 30655984 | PASS | COMPLETE | 8169429 / 0 / PASS | 8168414 / 0 / PASS | 24543736 / 0 / PASS | 2046647 / 0 / PASS | 30655984 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × GET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 485228704 | PASS | COMPLETE | 436117085 / 0 / PASS | 432508178 / 0 / PASS | 436714063 / 0 / PASS | 0 / 0 / NOT-CHECKED | 485228704 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × GET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 538408784 | PASS | COMPLETE | 269142838 / 0 / PASS | 265012843 / 0 / PASS | 269210775 / 0 / PASS | 0 / 0 / NOT-CHECKED | 538408784 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × GET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 624412352 | PASS | COMPLETE | 62436934 / 0 / PASS | 58251334 / 0 / PASS | 62445377 / 0 / PASS | 0 / 0 / NOT-CHECKED | 624412352 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × MGET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 137440432 | PASS | COMPLETE | 984786281 / 0 / PASS | 985356248 / 0 / PASS | 989589896 / 0 / PASS | 0 / 0 / NOT-CHECKED | 137440432 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × MGET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 200260128 | PASS | COMPLETE | 800528237 / 0 / PASS | 796851527 / 0 / PASS | 801056144 / 0 / PASS | 0 / 0 / NOT-CHECKED | 200260128 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × MGET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 449773424 | PASS | COMPLETE | 359765935 / 0 / PASS | 355629044 / 0 / PASS | 359826864 / 0 / PASS | 0 / 0 / NOT-CHECKED | 449773424 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × MGET:MSET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 173858752 | FAIL | COMPLETE | 417218134 / 0 / PASS | 417225282 / 0 / PASS | 1251736576 / 0 / PASS | 104313540 / 20397 / FAIL | 173858752 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × MGET:MSET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 199355328 | FAIL | COMPLETE | 265760922 / 0 / PASS | 265760424 / 0 / PASS | 797420480 / 0 / PASS | 66457188 / 120048 / FAIL | 199355328 / 0 / PASS | 1024 / 0 / PASS |
| garnet/external × MGET:MSET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 237147248 | FAIL | COMPLETE | 63224133 / 0 / PASS | 63223118 / 0 / PASS | 189639728 / 0 / PASS | 15801808 / 101576 / FAIL | 237147248 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × GET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 298479950 | PASS | COMPLETE | 268033813 / 0 / PASS | 264424948 / 0 / PASS | 268630791 / 0 / PASS | 0 / 0 / NOT-CHECKED | 298479950 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × GET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 269053948 | PASS | COMPLETE | 134459587 / 0 / PASS | 130329580 / 0 / PASS | 134527524 / 0 / PASS | 0 / 0 / NOT-CHECKED | 269053948 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × GET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 259895368 | PASS | COMPLETE | 25984848 / 0 / PASS | 21989485 / 0 / PASS | 25993291 / 0 / PASS | 0 / 0 / NOT-CHECKED | 259895368 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × MGET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 72546842 | PASS | COMPLETE | 517512825 / 0 / PASS | 518082759 / 0 / PASS | 522316440 / 0 / PASS | 0 / 0 / NOT-CHECKED | 72546842 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × MGET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 97950473 | PASS | COMPLETE | 391242717 / 0 / PASS | 387566013 / 0 / PASS | 391770624 / 0 / PASS | 0 / 0 / NOT-CHECKED | 97950473 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × MGET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 185472727 | PASS | COMPLETE | 148345623 / 0 / PASS | 144208778 / 0 / PASS | 148406552 / 0 / PASS | 0 / 0 / NOT-CHECKED | 185472727 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × MGET:MSET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 63101256 | FAIL | COMPLETE | 151420182 / 0 / PASS | 151427330 / 0 / PASS | 454321672 / 0 / PASS | 37861421 / 10714 / FAIL | 63101256 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × MGET:MSET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 50940954 | FAIL | COMPLETE | 67902282 / 0 / PASS | 67901784 / 0 / PASS | 203792376 / 0 / PASS | 16986005 / 14382 / FAIL | 50940954 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly/external × MGET:MSET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 45647053 | FAIL | COMPLETE | 12169341 / 0 / PASS | 12168326 / 0 / PASS | 36534544 / 0 / PASS | 3045509 / 3378 / FAIL | 45647053 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × GET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 298233567 | PASS | COMPLETE | 267813437 / 0 / PASS | 264204548 / 0 / PASS | 268410415 / 0 / PASS | 0 / 0 / NOT-CHECKED | 298233567 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × GET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 269431692 | PASS | COMPLETE | 134647282 / 0 / PASS | 130517275 / 0 / PASS | 134715219 / 0 / PASS | 0 / 0 / NOT-CHECKED | 269431692 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × GET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 260426635 | PASS | COMPLETE | 26039058 / 0 / PASS | 22042677 / 0 / PASS | 26047501 / 0 / PASS | 0 / 0 / NOT-CHECKED | 260426635 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × MGET:SET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 72257637 | PASS | COMPLETE | 515432385 / 0 / PASS | 516002303 / 0 / PASS | 520236000 / 0 / PASS | 0 / 0 / NOT-CHECKED | 72257637 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × MGET:SET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 98150979 | PASS | COMPLETE | 392051325 / 0 / PASS | 388374595 / 0 / PASS | 392579232 / 0 / PASS | 0 / 0 / NOT-CHECKED | 98150979 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × MGET:SET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 186446122 | PASS | COMPLETE | 149118903 / 0 / PASS | 144982034 / 0 / PASS | 149179832 / 0 / PASS | 0 / 0 / NOT-CHECKED | 186446122 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × MGET:MSET (9:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 62932172 | FAIL | COMPLETE | 151006414 / 0 / PASS | 151013562 / 0 / PASS | 453100672 / 0 / PASS | 37760517 / 10607 / FAIL | 62932172 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × MGET:MSET (1:1, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 50677326 | FAIL | COMPLETE | 67549770 / 0 / PASS | 67549272 / 0 / PASS | 202736632 / 0 / PASS | 16898101 / 14466 / FAIL | 50677326 / 0 / PASS | 1024 / 0 / PASS |
| dragonfly-classic/external × MGET:MSET (1:9, 16, 64, 32, closed) | n/a | n/a | n/a | n/a | n/a | n/a | 45274480 | FAIL | COMPLETE | 12070477 / 0 / PASS | 12069462 / 0 / PASS | 36236408 / 0 / PASS | 3020600 / 3556 / FAIL | 45274480 / 0 / PASS | 1024 / 0 / PASS |

Total checked replies: 6503180013.

R4 CONTROL-OK applies only to cross-shard MSET with TomoKV atomic=0. Other exercised subsets remain required; their counts/verdicts and witnesses are in each run.json. External MSET tears are findings (FAIL), never tool exceptions.

R2 defaults to complete history bounded by the finite key/writer domain. A first observation establishes a baseline and is not counted checked. Explicit positive --history-entries selects an LRU subset with reported evictions; 0 disables R2. R5 cannot distinguish swaps of same-type replies whose payloads satisfy both requests (RESP has no request IDs); FIFO type/framing, fences and R1–R4 detect the remaining observable mismatches. Other-writer reads are allowed by R1. R6 requires every load connection to drain successfully.

Missing mechanism counters: balancer moves, groups committed, lane deferrals, local reads demoted, long commands held, read cuts held, read-local ring overflows, reads served locally.

Stopped TomoKV configurations: none.

Mechanism engagement (counter deltas; zero means observed zero, not unavailable):

| Run | reads served locally | local reads demoted | read-local ring overflows | lane deferrals | long commands held | groups committed | read cuts held | balancer moves |
|---|---|---|---|---|---|---|---|---|
| redis-external-GET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-GET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-GET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-MGET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-MGET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-MGET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-MGET:MSET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-MGET:MSET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| redis-external-MGET:MSET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-GET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-GET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-GET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-MGET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-MGET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-MGET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-MGET:MSET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-MGET:MSET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| garnet-external-MGET:MSET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-GET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-GET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-GET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-MGET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-MGET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-MGET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-MGET:MSET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-MGET:MSET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-external-MGET:MSET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-GET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-GET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-GET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-MGET:SET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-MGET:SET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-MGET:SET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-MGET:MSET-9to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-MGET:MSET-1to1-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
| dragonfly-classic-external-MGET:MSET-1to9-p16-c64-v32-closed | not available | not available | not available | not available | not available | not available | not available | not available |
