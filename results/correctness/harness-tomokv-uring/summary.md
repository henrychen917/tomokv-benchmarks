# Correctness matrix

Each requirement cell: operations checked / violations / verdict. R1–R3 count key-value observations; R4 counts whole MGETs; R5 counts RESP commands (including transaction envelopes); R6 counts exclusive keys read back. Warmup is checked and included. Pilot rows are labeled.

| Configuration × program (ratio, P, C, bytes, load) | mode | rl | reorder | atomic | strict | net | checked replies | verdict | Run status | R1 session order | R2 session reads never go backwards | R3 value integrity | R4 atomic visibility | R5 reply integrity | R6 no lost acknowledged write |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tomokv/1s-rl0-r0-a0-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 560276160 | PASS | COMPLETE | 503659197 / 0 / PASS | 500050413 / 0 / PASS | 504256175 / 0 / PASS | 0 / 0 / NOT-CHECKED | 560276160 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 478137088 | PASS | COMPLETE | 239005258 / 0 / PASS | 234875251 / 0 / PASS | 239073195 / 0 / PASS | 0 / 0 / NOT-CHECKED | 478137088 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 626945120 | PASS | COMPLETE | 62692559 / 0 / PASS | 58511227 / 0 / PASS | 62701002 / 0 / PASS | 0 / 0 / NOT-CHECKED | 626945120 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 143393903 | PASS | COMPLETE | 1027646729 / 0 / PASS | 1028217316 / 0 / PASS | 1032450344 / 0 / PASS | 0 / 0 / NOT-CHECKED | 143393903 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 202665560 | PASS | COMPLETE | 810153085 / 0 / PASS | 806476428 / 0 / PASS | 810680992 / 0 / PASS | 0 / 0 / NOT-CHECKED | 202665560 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 404626069 | PASS | COMPLETE | 323666367 / 0 / PASS | 319529454 / 0 / PASS | 323727296 / 0 / PASS | 0 / 0 / NOT-CHECKED | 404626069 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 156288375 | CONTROL-OK | COMPLETE | 375098422 / 0 / PASS | 375105570 / 0 / PASS | 1125259576 / 0 / PASS | 93768879 / 24759749 / CONTROL-OK | 156288375 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 159368805 | CONTROL-OK | COMPLETE | 212488762 / 0 / PASS | 212488264 / 0 / PASS | 637493680 / 0 / PASS | 53125358 / 20756640 / CONTROL-OK | 159368805 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | uring | 160335629 | CONTROL-OK | COMPLETE | 42757589 / 0 / PASS | 42756574 / 0 / PASS | 128254448 / 0 / PASS | 10686966 / 4049229 / CONTROL-OK | 160335629 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 604297776 | PASS | COMPLETE | 543277732 / 0 / PASS | 539668832 / 0 / PASS | 543874710 / 0 / PASS | 0 / 0 / NOT-CHECKED | 604297776 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 645089696 | PASS | COMPLETE | 322479550 / 0 / PASS | 318349549 / 0 / PASS | 322547487 / 0 / PASS | 0 / 0 / NOT-CHECKED | 645089696 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 598517296 | PASS | COMPLETE | 59849381 / 0 / PASS | 55670962 / 0 / PASS | 59857824 / 0 / PASS | 0 / 0 / NOT-CHECKED | 598517296 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 138655783 | PASS | COMPLETE | 993528801 / 0 / PASS | 994099361 / 0 / PASS | 998332416 / 0 / PASS | 0 / 0 / NOT-CHECKED | 138655783 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 209945668 | PASS | COMPLETE | 839251709 / 0 / PASS | 835575081 / 0 / PASS | 839779616 / 0 / PASS | 0 / 0 / NOT-CHECKED | 209945668 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 451699760 | PASS | COMPLETE | 361337183 / 0 / PASS | 357200323 / 0 / PASS | 361398112 / 0 / PASS | 0 / 0 / NOT-CHECKED | 451699760 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 63961057 | PASS | COMPLETE | 153483774 / 0 / PASS | 153490922 / 0 / PASS | 460504200 / 0 / PASS | 38376288 / 0 / PASS | 63961057 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 11815043 | PASS | COMPLETE | 15752730 / 0 / PASS | 15752232 / 0 / PASS | 47282048 / 0 / PASS | 3940908 / 0 / PASS | 11815043 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | uring | 1873591 | PASS | COMPLETE | 500165 / 0 / PASS | 499150 / 0 / PASS | 1501760 / 0 / PASS | 125058 / 0 / PASS | 1873591 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 577295068 | PASS | COMPLETE | 518974431 / 0 / PASS | 515365572 / 0 / PASS | 519571409 / 0 / PASS | 0 / 0 / NOT-CHECKED | 577295068 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 440349918 | PASS | COMPLETE | 220114667 / 0 / PASS | 215984588 / 0 / PASS | 220182604 / 0 / PASS | 0 / 0 / NOT-CHECKED | 440349918 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 348320026 | PASS | COMPLETE | 34829643 / 0 / PASS | 30714973 / 0 / PASS | 34838086 / 0 / PASS | 0 / 0 / NOT-CHECKED | 348320026 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 60592173 | PASS | COMPLETE | 431444193 / 0 / PASS | 432015138 / 0 / PASS | 436247808 / 0 / PASS | 0 / 0 / NOT-CHECKED | 60592173 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 95260811 | PASS | COMPLETE | 380494997 / 0 / PASS | 376818577 / 0 / PASS | 381022904 / 0 / PASS | 0 / 0 / NOT-CHECKED | 95260811 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 206215966 | PASS | COMPLETE | 164920887 / 0 / PASS | 160784014 / 0 / PASS | 164981816 / 0 / PASS | 0 / 0 / NOT-CHECKED | 206215966 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 64769774 | PASS | COMPLETE | 155422438 / 0 / PASS | 155429586 / 0 / PASS | 466336568 / 0 / PASS | 38863001 / 0 / PASS | 64769774 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 32848925 | PASS | COMPLETE | 43799730 / 0 / PASS | 43799232 / 0 / PASS | 131437928 / 0 / PASS | 10954518 / 0 / PASS | 32848925 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | uring | 30828010 | PASS | COMPLETE | 8216909 / 0 / PASS | 8215894 / 0 / PASS | 24682560 / 0 / PASS | 2058065 / 0 / PASS | 30828010 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 587724240 | PASS | COMPLETE | 528364166 / 0 / PASS | 524755303 / 0 / PASS | 528961144 / 0 / PASS | 0 / 0 / NOT-CHECKED | 587724240 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 575524240 | PASS | COMPLETE | 287694790 / 0 / PASS | 283564760 / 0 / PASS | 287762727 / 0 / PASS | 0 / 0 / NOT-CHECKED | 575524240 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 563867296 | PASS | COMPLETE | 56382420 / 0 / PASS | 52208515 / 0 / PASS | 56390863 / 0 / PASS | 0 / 0 / NOT-CHECKED | 563867296 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 142674616 | PASS | COMPLETE | 1022439313 / 0 / PASS | 1023009853 / 0 / PASS | 1027242928 / 0 / PASS | 0 / 0 / NOT-CHECKED | 142674616 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 207308441 | PASS | COMPLETE | 828720949 / 0 / PASS | 825044341 / 0 / PASS | 829248856 / 0 / PASS | 0 / 0 / NOT-CHECKED | 207308441 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 424933867 | PASS | COMPLETE | 339919415 / 0 / PASS | 335782539 / 0 / PASS | 339980344 / 0 / PASS | 0 / 0 / NOT-CHECKED | 424933867 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 154470945 | CONTROL-OK | COMPLETE | 370772446 / 0 / PASS | 370779594 / 0 / PASS | 1112176920 / 0 / PASS | 92674294 / 23843044 / CONTROL-OK | 154470945 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 152139383 | CONTROL-OK | COMPLETE | 202821098 / 0 / PASS | 202820600 / 0 / PASS | 608553056 / 0 / PASS | 50716238 / 20466583 / CONTROL-OK | 152139383 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | uring | 151106108 | CONTROL-OK | COMPLETE | 40291405 / 0 / PASS | 40290390 / 0 / PASS | 120862624 / 0 / PASS | 10071261 / 3977198 / CONTROL-OK | 151106108 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 587019376 | PASS | COMPLETE | 527730522 / 0 / PASS | 524121646 / 0 / PASS | 528327500 / 0 / PASS | 0 / 0 / NOT-CHECKED | 587019376 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 524777632 | PASS | COMPLETE | 262321209 / 0 / PASS | 258191223 / 0 / PASS | 262389146 / 0 / PASS | 0 / 0 / NOT-CHECKED | 524777632 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 583854032 | PASS | COMPLETE | 58381917 / 0 / PASS | 54206657 / 0 / PASS | 58390360 / 0 / PASS | 0 / 0 / NOT-CHECKED | 583854032 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 141440505 | PASS | COMPLETE | 1013575505 / 0 / PASS | 1014146070 / 0 / PASS | 1018379120 / 0 / PASS | 0 / 0 / NOT-CHECKED | 141440505 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 195987517 | PASS | COMPLETE | 783427037 / 0 / PASS | 779750397 / 0 / PASS | 783954944 / 0 / PASS | 0 / 0 / NOT-CHECKED | 195987517 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 428101111 | PASS | COMPLETE | 342439895 / 0 / PASS | 338302987 / 0 / PASS | 342500824 / 0 / PASS | 0 / 0 / NOT-CHECKED | 428101111 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 62315888 | PASS | COMPLETE | 149535974 / 0 / PASS | 149543122 / 0 / PASS | 448682160 / 0 / PASS | 37392008 / 0 / PASS | 62315888 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 4403580 | PASS | COMPLETE | 5871122 / 0 / PASS | 5870624 / 0 / PASS | 17622456 / 0 / PASS | 1468660 / 0 / PASS | 4403580 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | uring | 1086120 | PASS | COMPLETE | 290237 / 0 / PASS | 289222 / 0 / PASS | 873008 / 0 / PASS | 72705 / 0 / PASS | 1086120 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 464371580 | PASS | COMPLETE | 417342624 / 0 / PASS | 413733722 / 0 / PASS | 417939602 / 0 / PASS | 0 / 0 / NOT-CHECKED | 464371580 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 450308253 | PASS | COMPLETE | 225092229 / 0 / PASS | 220962158 / 0 / PASS | 225160166 / 0 / PASS | 0 / 0 / NOT-CHECKED | 450308253 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 373812515 | PASS | COMPLETE | 37377943 / 0 / PASS | 33240742 / 0 / PASS | 37386386 / 0 / PASS | 0 / 0 / NOT-CHECKED | 373812515 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 60280293 | PASS | COMPLETE | 429195337 / 0 / PASS | 429765812 / 0 / PASS | 433998952 / 0 / PASS | 0 / 0 / NOT-CHECKED | 60280293 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 96731496 | PASS | COMPLETE | 386377709 / 0 / PASS | 382701150 / 0 / PASS | 386905616 / 0 / PASS | 0 / 0 / NOT-CHECKED | 96731496 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 207018794 | PASS | COMPLETE | 165573607 / 0 / PASS | 161436736 / 0 / PASS | 165634536 / 0 / PASS | 0 / 0 / NOT-CHECKED | 207018794 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 59721017 | PASS | COMPLETE | 143306222 / 0 / PASS | 143313370 / 0 / PASS | 429980904 / 0 / PASS | 35833070 / 0 / PASS | 59721017 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 35370376 | PASS | COMPLETE | 47147058 / 0 / PASS | 47146560 / 0 / PASS | 141517480 / 0 / PASS | 11796046 / 0 / PASS | 35370376 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | uring | 34563756 | PASS | COMPLETE | 9210701 / 0 / PASS | 9209686 / 0 / PASS | 27663640 / 0 / PASS | 2306476 / 0 / PASS | 34563756 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 683295632 | PASS | COMPLETE | 614373229 / 0 / PASS | 610764529 / 0 / PASS | 614970207 / 0 / PASS | 0 / 0 / NOT-CHECKED | 683295632 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 544868896 | PASS | COMPLETE | 272374482 / 0 / PASS | 268244464 / 0 / PASS | 272442419 / 0 / PASS | 0 / 0 / NOT-CHECKED | 544868896 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 575848720 | PASS | COMPLETE | 57578925 / 0 / PASS | 53405471 / 0 / PASS | 57587368 / 0 / PASS | 0 / 0 / NOT-CHECKED | 575848720 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 80403909 | PASS | COMPLETE | 574084433 / 0 / PASS | 574655291 / 0 / PASS | 578888048 / 0 / PASS | 0 / 0 / NOT-CHECKED | 80403909 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 165739686 | PASS | COMPLETE | 662431805 / 0 / PASS | 658755347 / 0 / PASS | 662959712 / 0 / PASS | 0 / 0 / NOT-CHECKED | 165739686 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 406792695 | PASS | COMPLETE | 325386151 / 0 / PASS | 321249222 / 0 / PASS | 325447080 / 0 / PASS | 0 / 0 / NOT-CHECKED | 406792695 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 76976057 | CONTROL-OK | COMPLETE | 184681502 / 0 / PASS | 184688650 / 0 / PASS | 554223168 / 0 / PASS | 46191443 / 4803183 / CONTROL-OK | 76976057 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 100180322 | CONTROL-OK | COMPLETE | 133545554 / 0 / PASS | 133545056 / 0 / PASS | 400729776 / 0 / PASS | 33397771 / 14408170 / CONTROL-OK | 100180322 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | uring | 121505539 | CONTROL-OK | COMPLETE | 32392397 / 0 / PASS | 32391382 / 0 / PASS | 97180008 / 0 / PASS | 8098310 / 3791812 / CONTROL-OK | 121505539 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 660349824 | PASS | COMPLETE | 593722499 / 0 / PASS | 590113645 / 0 / PASS | 594319477 / 0 / PASS | 0 / 0 / NOT-CHECKED | 660349824 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 556143776 | PASS | COMPLETE | 278016362 / 0 / PASS | 273886330 / 0 / PASS | 278084299 / 0 / PASS | 0 / 0 / NOT-CHECKED | 556143776 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 549365216 | PASS | COMPLETE | 54934496 / 0 / PASS | 50758757 / 0 / PASS | 54942939 / 0 / PASS | 0 / 0 / NOT-CHECKED | 549365216 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 80187058 | PASS | COMPLETE | 572513825 / 0 / PASS | 573084012 / 0 / PASS | 577317440 / 0 / PASS | 0 / 0 / NOT-CHECKED | 80187058 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 165534332 | PASS | COMPLETE | 661586677 / 0 / PASS | 657909892 / 0 / PASS | 662114584 / 0 / PASS | 0 / 0 / NOT-CHECKED | 165534332 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 412774791 | PASS | COMPLETE | 330165031 / 0 / PASS | 326028110 / 0 / PASS | 330225960 / 0 / PASS | 0 / 0 / NOT-CHECKED | 412774791 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 69123563 | PASS | COMPLETE | 165863638 / 0 / PASS | 165870786 / 0 / PASS | 497689984 / 0 / PASS | 41477028 / 0 / PASS | 69123563 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 19106123 | PASS | COMPLETE | 25469026 / 0 / PASS | 25468528 / 0 / PASS | 76445608 / 0 / PASS | 6371816 / 0 / PASS | 19106123 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | uring | 2858306 | PASS | COMPLETE | 761925 / 0 / PASS | 760910 / 0 / PASS | 2291400 / 0 / PASS | 191043 / 0 / PASS | 2858306 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 662082691 | PASS | COMPLETE | 595279045 / 0 / PASS | 591670076 / 0 / PASS | 595876023 / 0 / PASS | 0 / 0 / NOT-CHECKED | 662082691 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 445492514 | PASS | COMPLETE | 222682934 / 0 / PASS | 218552842 / 0 / PASS | 222750871 / 0 / PASS | 0 / 0 / NOT-CHECKED | 445492514 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 350431870 | PASS | COMPLETE | 35041491 / 0 / PASS | 30921648 / 0 / PASS | 35049934 / 0 / PASS | 0 / 0 / NOT-CHECKED | 350431870 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 64219750 | PASS | COMPLETE | 457562289 / 0 / PASS | 458132850 / 0 / PASS | 462365904 / 0 / PASS | 0 / 0 / NOT-CHECKED | 64219750 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 78259868 | PASS | COMPLETE | 312503909 / 0 / PASS | 308827452 / 0 / PASS | 313031816 / 0 / PASS | 0 / 0 / NOT-CHECKED | 78259868 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 216103938 | PASS | COMPLETE | 172847407 / 0 / PASS | 168710512 / 0 / PASS | 172908336 / 0 / PASS | 0 / 0 / NOT-CHECKED | 216103938 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 55651635 | PASS | COMPLETE | 133525982 / 0 / PASS | 133533130 / 0 / PASS | 400686520 / 0 / PASS | 33393802 / 0 / PASS | 55651635 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 29092072 | PASS | COMPLETE | 38781330 / 0 / PASS | 38780832 / 0 / PASS | 116392336 / 0 / PASS | 9701119 / 0 / PASS | 29092072 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | uring | 31342197 | PASS | COMPLETE | 8357357 / 0 / PASS | 8356342 / 0 / PASS | 25095208 / 0 / PASS | 2092090 / 0 / PASS | 31342197 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 605493600 | PASS | COMPLETE | 544353643 / 0 / PASS | 540744956 / 0 / PASS | 544950621 / 0 / PASS | 0 / 0 / NOT-CHECKED | 605493600 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 533297168 | PASS | COMPLETE | 266581506 / 0 / PASS | 262451506 / 0 / PASS | 266649443 / 0 / PASS | 0 / 0 / NOT-CHECKED | 533297168 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 569596272 | PASS | COMPLETE | 56956311 / 0 / PASS | 52782997 / 0 / PASS | 56964754 / 0 / PASS | 0 / 0 / NOT-CHECKED | 569596272 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 79206362 | PASS | COMPLETE | 565479657 / 0 / PASS | 566050048 / 0 / PASS | 570283272 / 0 / PASS | 0 / 0 / NOT-CHECKED | 79206362 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 164634746 | PASS | COMPLETE | 658020661 / 0 / PASS | 654343882 / 0 / PASS | 658548568 / 0 / PASS | 0 / 0 / NOT-CHECKED | 164634746 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 393853642 | PASS | COMPLETE | 315018695 / 0 / PASS | 310881758 / 0 / PASS | 315079624 / 0 / PASS | 0 / 0 / NOT-CHECKED | 393853642 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 74985316 | CONTROL-OK | COMPLETE | 179919510 / 0 / PASS | 179926658 / 0 / PASS | 539878304 / 0 / PASS | 44993584 / 4278747 / CONTROL-OK | 74985316 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 102646649 | CONTROL-OK | COMPLETE | 136808490 / 0 / PASS | 136807992 / 0 / PASS | 410601448 / 0 / PASS | 34223863 / 14484470 / CONTROL-OK | 102646649 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | uring | 110654864 | CONTROL-OK | COMPLETE | 29509685 / 0 / PASS | 29508670 / 0 / PASS | 88546272 / 0 / PASS | 7379432 / 3461558 / CONTROL-OK | 110654864 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 593969440 | PASS | COMPLETE | 533983108 / 0 / PASS | 530374290 / 0 / PASS | 534580086 / 0 / PASS | 0 / 0 / NOT-CHECKED | 593969440 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 597865104 | PASS | COMPLETE | 298870627 / 0 / PASS | 294740595 / 0 / PASS | 298938564 / 0 / PASS | 0 / 0 / NOT-CHECKED | 597865104 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 591675888 | PASS | COMPLETE | 59166300 / 0 / PASS | 54986623 / 0 / PASS | 59174743 / 0 / PASS | 0 / 0 / NOT-CHECKED | 591675888 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 79312972 | PASS | COMPLETE | 566233241 / 0 / PASS | 566804520 / 0 / PASS | 571036856 / 0 / PASS | 0 / 0 / NOT-CHECKED | 79312972 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 153588296 | PASS | COMPLETE | 613868781 / 0 / PASS | 610192307 / 0 / PASS | 614396688 / 0 / PASS | 0 / 0 / NOT-CHECKED | 153588296 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 390474708 | PASS | COMPLETE | 312346087 / 0 / PASS | 308209157 / 0 / PASS | 312407016 / 0 / PASS | 0 / 0 / NOT-CHECKED | 390474708 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 69011588 | PASS | COMPLETE | 165591934 / 0 / PASS | 165599082 / 0 / PASS | 496874344 / 0 / PASS | 41409036 / 0 / PASS | 69011588 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 9314800 | PASS | COMPLETE | 12421426 / 0 / PASS | 12420928 / 0 / PASS | 37281376 / 0 / PASS | 3107237 / 0 / PASS | 9314800 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | uring | 2268639 | PASS | COMPLETE | 605277 / 0 / PASS | 604262 / 0 / PASS | 1818880 / 0 / PASS | 151559 / 0 / PASS | 2268639 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 612389733 | PASS | COMPLETE | 550555741 / 0 / PASS | 546946983 / 0 / PASS | 551152719 / 0 / PASS | 0 / 0 / NOT-CHECKED | 612389733 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 418769814 | PASS | COMPLETE | 209324052 / 0 / PASS | 205193977 / 0 / PASS | 209391989 / 0 / PASS | 0 / 0 / NOT-CHECKED | 418769814 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 352534892 | PASS | COMPLETE | 35250866 / 0 / PASS | 31134191 / 0 / PASS | 35259309 / 0 / PASS | 0 / 0 / NOT-CHECKED | 352534892 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 56499582 | PASS | COMPLETE | 401984849 / 0 / PASS | 402555043 / 0 / PASS | 406788464 / 0 / PASS | 0 / 0 / NOT-CHECKED | 56499582 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 93900780 | PASS | COMPLETE | 375064125 / 0 / PASS | 371387646 / 0 / PASS | 375592032 / 0 / PASS | 0 / 0 / NOT-CHECKED | 93900780 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 194297655 | PASS | COMPLETE | 155389303 / 0 / PASS | 151252467 / 0 / PASS | 155450232 / 0 / PASS | 0 / 0 / NOT-CHECKED | 194297655 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 54184736 | PASS | COMPLETE | 130017670 / 0 / PASS | 130024818 / 0 / PASS | 390111920 / 0 / PASS | 32510516 / 0 / PASS | 54184736 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 29637937 | PASS | COMPLETE | 39506498 / 0 / PASS | 39506000 / 0 / PASS | 118590120 / 0 / PASS | 9885196 / 0 / PASS | 29637937 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-uring × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | uring | 30432730 | PASS | COMPLETE | 8107349 / 0 / PASS | 8106334 / 0 / PASS | 24360400 / 0 / PASS | 2031490 / 0 / PASS | 30432730 / 0 / PASS | 1024 / 0 / PASS |

Total checked replies: 28913514920.

R4 CONTROL-OK applies only to cross-shard MSET with TomoKV atomic=0. Other exercised subsets remain required; their counts/verdicts and witnesses are in each run.json. External MSET tears are findings (FAIL), never tool exceptions.

R2 defaults to complete history bounded by the finite key/writer domain. A first observation establishes a baseline and is not counted checked. Explicit positive --history-entries selects an LRU subset with reported evictions; 0 disables R2. R5 cannot distinguish swaps of same-type replies whose payloads satisfy both requests (RESP has no request IDs); FIFO type/framing, fences and R1–R4 detect the remaining observable mismatches. Other-writer reads are allowed by R1. R6 requires every load connection to drain successfully.

Missing mechanism counters: groups committed, long commands held, read-local ring overflows.

Stopped TomoKV configurations: none.

Mechanism engagement (counter deltas; zero means observed zero, not unavailable):

| Run | reads served locally | local reads demoted | read-local ring overflows | lane deferrals | long commands held | groups committed | read cuts held | balancer moves |
|---|---|---|---|---|---|---|---|---|
| tomokv-1s-rl0-r0-a0-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl0-r0-a1-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 3 |
| tomokv-1s-rl0-r0-a1-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 5 |
| tomokv-1s-rl0-r0-a1-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 4 |
| tomokv-1s-rl0-r0-a1-s1-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 1 |
| tomokv-1s-rl0-r1-a0-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl0-r1-a0-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl0-r1-a1-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl0-r1-a1-s1-uring-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-uring-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-uring-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-uring-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-uring-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-uring-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl0-r1-a1-s1-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl0-r1-a1-s1-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a0-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 600642745 | 14327462 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 243278455 | 29163964 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 47374469 | 10212899 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 134823536 | 9899244 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 117843662 | 47897034 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 50575362 | 30787176 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 129602408 | 8953384 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 74253130 | 25929314 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 14485912 | 9809090 | not available | 0 | not available | not available | 0 | 4 |
| tomokv-1s-rl1-r0-a1-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 580472280 | 13847197 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 248318637 | 29765662 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 45197484 | 9745455 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 135309692 | 9020436 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 117980948 | 47548466 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 51346848 | 31210410 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 84253114 | 40169382 | not available | 0 | not available | not available | 0 | 6 |
| tomokv-1s-rl1-r0-a1-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 4454874 | 14656528 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a1-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 134362 | 438488 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a1-s1-uring-GET:SET-9to1-p16-c64-v32-closed | 581999442 | 13876581 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-uring-GET:SET-1to1-p16-c64-v32-closed | 198916712 | 23834159 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-uring-GET:SET-1to9-p16-c64-v32-closed | 28831484 | 6218450 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-uring-MGET:SET-9to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-uring-MGET:SET-1to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-uring-MGET:SET-1to9-p16-c64-v32-closed | 1024 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a1-s1-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 3 |
| tomokv-1s-rl1-r1-a0-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 532254438 | 12696183 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 238103658 | 28545785 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 46861074 | 10103680 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 133326524 | 9245062 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 117982686 | 46655224 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 49018020 | 29752654 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 127870120 | 7099456 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 75466522 | 27183840 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 12962430 | 9174138 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-GET:SET-9to1-p16-c64-v32-closed | 522125445 | 12454641 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-GET:SET-1to1-p16-c64-v32-closed | 266943909 | 31994655 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-GET:SET-1to9-p16-c64-v32-closed | 48679793 | 10494950 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-MGET:SET-9to1-p16-c64-v32-closed | 132341662 | 10418320 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-MGET:SET-1to1-p16-c64-v32-closed | 108940020 | 44659920 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-MGET:SET-1to9-p16-c64-v32-closed | 48539042 | 29563480 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-MGET:MSET-9to1-p16-c64-v32-closed | 84178394 | 40040192 | not available | 0 | 0 | not available | 0 | 7 |
| tomokv-1s-rl1-r1-a1-s0-uring-MGET:MSET-1to1-p16-c64-v32-closed | 2306112 | 7014232 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-uring-MGET:MSET-1to9-p16-c64-v32-closed | 124012 | 330708 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-GET:SET-9to1-p16-c64-v32-closed | 538316168 | 12836551 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-GET:SET-1to1-p16-c64-v32-closed | 186983701 | 22408288 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-GET:SET-1to9-p16-c64-v32-closed | 29006180 | 6253129 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-MGET:SET-9to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-MGET:SET-1to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-MGET:SET-1to9-p16-c64-v32-closed | 1024 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-uring-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
