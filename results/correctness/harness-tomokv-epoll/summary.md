# Correctness matrix

Each requirement cell: operations checked / violations / verdict. R1–R3 count key-value observations; R4 counts whole MGETs; R5 counts RESP commands (including transaction envelopes); R6 counts exclusive keys read back. Warmup is checked and included. Pilot rows are labeled.

| Configuration × program (ratio, P, C, bytes, load) | mode | rl | reorder | atomic | strict | net | checked replies | verdict | Run status | R1 session order | R2 session reads never go backwards | R3 value integrity | R4 atomic visibility | R5 reply integrity | R6 no lost acknowledged write |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tomokv/1s-rl0-r0-a0-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 590098784 | PASS | COMPLETE | 530497728 / 0 / PASS | 526888743 / 0 / PASS | 531094706 / 0 / PASS | 0 / 0 / NOT-CHECKED | 590098784 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 565534400 | PASS | COMPLETE | 282711440 / 0 / PASS | 278581450 / 0 / PASS | 282779377 / 0 / PASS | 0 / 0 / NOT-CHECKED | 565534400 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 629616160 | PASS | COMPLETE | 62956638 / 0 / PASS | 58773083 / 0 / PASS | 62965081 / 0 / PASS | 0 / 0 / NOT-CHECKED | 629616160 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 146306941 | PASS | COMPLETE | 1048605649 / 0 / PASS | 1049176494 / 0 / PASS | 1053409264 / 0 / PASS | 0 / 0 / NOT-CHECKED | 146306941 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 214117024 | PASS | COMPLETE | 855980949 / 0 / PASS | 852304401 / 0 / PASS | 856508856 / 0 / PASS | 0 / 0 / NOT-CHECKED | 214117024 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 426920501 | PASS | COMPLETE | 341496863 / 0 / PASS | 337359974 / 0 / PASS | 341557792 / 0 / PASS | 0 / 0 / NOT-CHECKED | 426920501 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 165963703 | CONTROL-OK | COMPLETE | 398305006 / 0 / PASS | 398312154 / 0 / PASS | 1194921960 / 0 / PASS | 99575854 / 27208547 / CONTROL-OK | 165963703 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 162681255 | CONTROL-OK | COMPLETE | 216859458 / 0 / PASS | 216858960 / 0 / PASS | 650717616 / 0 / PASS | 54232013 / 22156554 / CONTROL-OK | 162681255 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a0-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 0 | 0 | epoll | 168340847 | CONTROL-OK | COMPLETE | 44887037 / 0 / PASS | 44886022 / 0 / PASS | 134661824 / 0 / PASS | 11221707 / 4379877 / CONTROL-OK | 168340847 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 613133376 | PASS | COMPLETE | 551232140 / 0 / PASS | 547623322 / 0 / PASS | 551829118 / 0 / PASS | 0 / 0 / NOT-CHECKED | 613133376 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 599470560 | PASS | COMPLETE | 299675943 / 0 / PASS | 295545931 / 0 / PASS | 299743880 / 0 / PASS | 0 / 0 / NOT-CHECKED | 599470560 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 643814176 | PASS | COMPLETE | 64374546 / 0 / PASS | 60189629 / 0 / PASS | 64382989 / 0 / PASS | 0 / 0 / NOT-CHECKED | 643814176 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 151835744 | PASS | COMPLETE | 1088398337 / 0 / PASS | 1088968804 / 0 / PASS | 1093201952 / 0 / PASS | 0 / 0 / NOT-CHECKED | 151835744 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 205785331 | PASS | COMPLETE | 822634133 / 0 / PASS | 818957561 / 0 / PASS | 823162040 / 0 / PASS | 0 / 0 / NOT-CHECKED | 205785331 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 411558287 | PASS | COMPLETE | 329207287 / 0 / PASS | 325070379 / 0 / PASS | 329268216 / 0 / PASS | 0 / 0 / NOT-CHECKED | 411558287 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 63774129 | PASS | COMPLETE | 153023014 / 0 / PASS | 153030162 / 0 / PASS | 459170920 / 0 / PASS | 38267223 / 0 / PASS | 63774129 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 11135180 | PASS | COMPLETE | 14851410 / 0 / PASS | 14850912 / 0 / PASS | 44573944 / 0 / PASS | 3715060 / 0 / PASS | 11135180 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 0 | epoll | 1946325 | PASS | COMPLETE | 519045 / 0 / PASS | 518030 / 0 / PASS | 1559440 / 0 / PASS | 129908 / 0 / PASS | 1946325 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 562722615 | PASS | COMPLETE | 505863287 / 0 / PASS | 502254503 / 0 / PASS | 506460265 / 0 / PASS | 0 / 0 / NOT-CHECKED | 562722615 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 437411910 | PASS | COMPLETE | 218645461 / 0 / PASS | 214515404 / 0 / PASS | 218713398 / 0 / PASS | 0 / 0 / NOT-CHECKED | 437411910 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 355027312 | PASS | COMPLETE | 35500953 / 0 / PASS | 31381201 / 0 / PASS | 35509396 / 0 / PASS | 0 / 0 / NOT-CHECKED | 355027312 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 63899228 | PASS | COMPLETE | 455265225 / 0 / PASS | 455835713 / 0 / PASS | 460068840 / 0 / PASS | 0 / 0 / NOT-CHECKED | 63899228 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 88037203 | PASS | COMPLETE | 351618653 / 0 / PASS | 347942215 / 0 / PASS | 352146560 / 0 / PASS | 0 / 0 / NOT-CHECKED | 88037203 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 203836189 | PASS | COMPLETE | 163016111 / 0 / PASS | 158879232 / 0 / PASS | 163077040 / 0 / PASS | 0 / 0 / NOT-CHECKED | 203836189 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 63545114 | PASS | COMPLETE | 152477862 / 0 / PASS | 152485010 / 0 / PASS | 457501768 / 0 / PASS | 38126723 / 0 / PASS | 63545114 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 29103776 | PASS | COMPLETE | 38803002 / 0 / PASS | 38802504 / 0 / PASS | 116440640 / 0 / PASS | 9704448 / 0 / PASS | 29103776 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r0-a1-s1-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 0 | 1 | 1 | epoll | 31584523 | PASS | COMPLETE | 8419893 / 0 / PASS | 8418878 / 0 / PASS | 25289456 / 0 / PASS | 2108554 / 0 / PASS | 31584523 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 550769024 | PASS | COMPLETE | 495103508 / 0 / PASS | 491494668 / 0 / PASS | 495700486 / 0 / PASS | 0 / 0 / NOT-CHECKED | 550769024 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 501834224 | PASS | COMPLETE | 250854281 / 0 / PASS | 246724256 / 0 / PASS | 250922218 / 0 / PASS | 0 / 0 / NOT-CHECKED | 501834224 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 592590656 | PASS | COMPLETE | 59252205 / 0 / PASS | 55073633 / 0 / PASS | 59260648 / 0 / PASS | 0 / 0 / NOT-CHECKED | 592590656 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 133918128 | PASS | COMPLETE | 959413113 / 0 / PASS | 959983710 / 0 / PASS | 964216728 / 0 / PASS | 0 / 0 / NOT-CHECKED | 133918128 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 195022231 | PASS | COMPLETE | 779536965 / 0 / PASS | 775860438 / 0 / PASS | 780064872 / 0 / PASS | 0 / 0 / NOT-CHECKED | 195022231 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 331250470 | PASS | COMPLETE | 264977119 / 0 / PASS | 260840238 / 0 / PASS | 265038048 / 0 / PASS | 0 / 0 / NOT-CHECKED | 331250470 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 161036644 | CONTROL-OK | COMPLETE | 386495926 / 0 / PASS | 386503074 / 0 / PASS | 1159433512 / 0 / PASS | 96615933 / 24534742 / CONTROL-OK | 161036644 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 157878965 | CONTROL-OK | COMPLETE | 210498634 / 0 / PASS | 210498136 / 0 / PASS | 631520696 / 0 / PASS | 52627501 / 21574404 / CONTROL-OK | 157878965 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a0-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 0 | 0 | epoll | 168507451 | CONTROL-OK | COMPLETE | 44926237 / 0 / PASS | 44925222 / 0 / PASS | 134782896 / 0 / PASS | 11231941 / 4166256 / CONTROL-OK | 168507451 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 604091216 | PASS | COMPLETE | 543092883 / 0 / PASS | 539483971 / 0 / PASS | 543689861 / 0 / PASS | 0 / 0 / NOT-CHECKED | 604091216 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 555688304 | PASS | COMPLETE | 277784091 / 0 / PASS | 273654093 / 0 / PASS | 277852028 / 0 / PASS | 0 / 0 / NOT-CHECKED | 555688304 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 480078352 | PASS | COMPLETE | 48007396 / 0 / PASS | 43857243 / 0 / PASS | 48015839 / 0 / PASS | 0 / 0 / NOT-CHECKED | 480078352 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 143886334 | PASS | COMPLETE | 1031173817 / 0 / PASS | 1031744290 / 0 / PASS | 1035977432 / 0 / PASS | 0 / 0 / NOT-CHECKED | 143886334 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 206740225 | PASS | COMPLETE | 826447725 / 0 / PASS | 822771144 / 0 / PASS | 826975632 / 0 / PASS | 0 / 0 / NOT-CHECKED | 206740225 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 415926041 | PASS | COMPLETE | 332687599 / 0 / PASS | 328550685 / 0 / PASS | 332748528 / 0 / PASS | 0 / 0 / NOT-CHECKED | 415926041 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 61816245 | PASS | COMPLETE | 148323190 / 0 / PASS | 148330338 / 0 / PASS | 445061096 / 0 / PASS | 37090973 / 0 / PASS | 61816245 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 4474448 | PASS | COMPLETE | 5962210 / 0 / PASS | 5961712 / 0 / PASS | 17902904 / 0 / PASS | 1492330 / 0 / PASS | 4474448 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 0 | epoll | 1281958 | PASS | COMPLETE | 342701 / 0 / PASS | 341686 / 0 / PASS | 1029560 / 0 / PASS | 85716 / 0 / PASS | 1281958 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 481285897 | PASS | COMPLETE | 432573307 / 0 / PASS | 428964369 / 0 / PASS | 433170285 / 0 / PASS | 0 / 0 / NOT-CHECKED | 481285897 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 442876956 | PASS | COMPLETE | 221378393 / 0 / PASS | 217248332 / 0 / PASS | 221446330 / 0 / PASS | 0 / 0 / NOT-CHECKED | 442876956 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 362758415 | PASS | COMPLETE | 36272633 / 0 / PASS | 32145681 / 0 / PASS | 36281076 / 0 / PASS | 0 / 0 / NOT-CHECKED | 362758415 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 60578979 | PASS | COMPLETE | 431352865 / 0 / PASS | 431923413 / 0 / PASS | 436156480 / 0 / PASS | 0 / 0 / NOT-CHECKED | 60578979 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 96441948 | PASS | COMPLETE | 385238589 / 0 / PASS | 381562039 / 0 / PASS | 385766496 / 0 / PASS | 0 / 0 / NOT-CHECKED | 96441948 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 208074927 | PASS | COMPLETE | 166405055 / 0 / PASS | 162268180 / 0 / PASS | 166465984 / 0 / PASS | 0 / 0 / NOT-CHECKED | 208074927 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 60589991 | PASS | COMPLETE | 145376454 / 0 / PASS | 145383602 / 0 / PASS | 436237464 / 0 / PASS | 36356361 / 0 / PASS | 60589991 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 30780411 | PASS | COMPLETE | 41037714 / 0 / PASS | 41037216 / 0 / PASS | 123146968 / 0 / PASS | 10263400 / 0 / PASS | 30780411 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl0-r1-a1-s1-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 0 | 1 | 1 | 1 | epoll | 33192998 | PASS | COMPLETE | 8847637 / 0 / PASS | 8846622 / 0 / PASS | 26568720 / 0 / PASS | 2214994 / 0 / PASS | 33192998 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 703658736 | PASS | COMPLETE | 632701376 / 0 / PASS | 629092518 / 0 / PASS | 633298354 / 0 / PASS | 0 / 0 / NOT-CHECKED | 703658736 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 590278816 | PASS | COMPLETE | 295071218 / 0 / PASS | 290941214 / 0 / PASS | 295139155 / 0 / PASS | 0 / 0 / NOT-CHECKED | 590278816 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 553687280 | PASS | COMPLETE | 55368316 / 0 / PASS | 51200112 / 0 / PASS | 55376759 / 0 / PASS | 0 / 0 / NOT-CHECKED | 553687280 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 77519531 | PASS | COMPLETE | 553339369 / 0 / PASS | 553911423 / 0 / PASS | 558142984 / 0 / PASS | 0 / 0 / NOT-CHECKED | 77519531 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 148627473 | PASS | COMPLETE | 593948517 / 0 / PASS | 590272072 / 0 / PASS | 594476424 / 0 / PASS | 0 / 0 / NOT-CHECKED | 148627473 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 385175654 | PASS | COMPLETE | 308079343 / 0 / PASS | 303942426 / 0 / PASS | 308140272 / 0 / PASS | 0 / 0 / NOT-CHECKED | 385175654 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 73420216 | CONTROL-OK | COMPLETE | 176156806 / 0 / PASS | 176163954 / 0 / PASS | 528606960 / 0 / PASS | 44055004 / 4047264 / CONTROL-OK | 73420216 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 104086569 | CONTROL-OK | COMPLETE | 138753730 / 0 / PASS | 138753232 / 0 / PASS | 416334152 / 0 / PASS | 34697296 / 14825947 / CONTROL-OK | 104086569 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a0-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 0 | 0 | epoll | 121739458 | CONTROL-OK | COMPLETE | 32462109 / 0 / PASS | 32461094 / 0 / PASS | 97387624 / 0 / PASS | 8115548 / 3822815 / CONTROL-OK | 121739458 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 650033744 | PASS | COMPLETE | 584438074 / 0 / PASS | 580829401 / 0 / PASS | 585035052 / 0 / PASS | 0 / 0 / NOT-CHECKED | 650033744 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 561258160 | PASS | COMPLETE | 280559999 / 0 / PASS | 276429943 / 0 / PASS | 280627936 / 0 / PASS | 0 / 0 / NOT-CHECKED | 561258160 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 618293014 | PASS | COMPLETE | 61826937 / 0 / PASS | 57642557 / 0 / PASS | 61835380 / 0 / PASS | 0 / 0 / NOT-CHECKED | 618293014 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 78486902 | PASS | COMPLETE | 560292881 / 0 / PASS | 560865203 / 0 / PASS | 565096496 / 0 / PASS | 0 / 0 / NOT-CHECKED | 78486902 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 159170507 | PASS | COMPLETE | 636188125 / 0 / PASS | 632511547 / 0 / PASS | 636716032 / 0 / PASS | 0 / 0 / NOT-CHECKED | 159170507 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 396690043 | PASS | COMPLETE | 317302255 / 0 / PASS | 313165327 / 0 / PASS | 317363184 / 0 / PASS | 0 / 0 / NOT-CHECKED | 396690043 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 66890067 | PASS | COMPLETE | 160515422 / 0 / PASS | 160522570 / 0 / PASS | 481599368 / 0 / PASS | 40134228 / 0 / PASS | 66890067 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 9680017 | PASS | COMPLETE | 12912730 / 0 / PASS | 12912232 / 0 / PASS | 38739816 / 0 / PASS | 3228129 / 0 / PASS | 9680017 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 0 | epoll | 2265515 | PASS | COMPLETE | 605029 / 0 / PASS | 604014 / 0 / PASS | 1818176 / 0 / PASS | 151502 / 0 / PASS | 2265515 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 614827826 | PASS | COMPLETE | 552753197 / 0 / PASS | 549144386 / 0 / PASS | 553350175 / 0 / PASS | 0 / 0 / NOT-CHECKED | 614827826 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 368049850 | PASS | COMPLETE | 183960957 / 0 / PASS | 179830872 / 0 / PASS | 184028894 / 0 / PASS | 0 / 0 / NOT-CHECKED | 368049850 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 348140277 | PASS | COMPLETE | 34809484 / 0 / PASS | 30694389 / 0 / PASS | 34817927 / 0 / PASS | 0 / 0 / NOT-CHECKED | 348140277 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 64251008 | PASS | COMPLETE | 457793505 / 0 / PASS | 458364181 / 0 / PASS | 462597120 / 0 / PASS | 0 / 0 / NOT-CHECKED | 64251008 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 97426763 | PASS | COMPLETE | 389157205 / 0 / PASS | 385480704 / 0 / PASS | 389685112 / 0 / PASS | 0 / 0 / NOT-CHECKED | 97426763 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 208107738 | PASS | COMPLETE | 166436719 / 0 / PASS | 162299801 / 0 / PASS | 166497648 / 0 / PASS | 0 / 0 / NOT-CHECKED | 208107738 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 54667639 | PASS | COMPLETE | 131165894 / 0 / PASS | 131173042 / 0 / PASS | 393602392 / 0 / PASS | 32803297 / 0 / PASS | 54667639 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 30962627 | PASS | COMPLETE | 41276674 / 0 / PASS | 41276176 / 0 / PASS | 123892368 / 0 / PASS | 10326705 / 0 / PASS | 30962627 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r0-a1-s1-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 0 | 1 | 1 | epoll | 30518689 | PASS | COMPLETE | 8127813 / 0 / PASS | 8126798 / 0 / PASS | 24428240 / 0 / PASS | 2037412 / 0 / PASS | 30518689 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 585019392 | PASS | COMPLETE | 525921052 / 0 / PASS | 522312469 / 0 / PASS | 526518030 / 0 / PASS | 0 / 0 / NOT-CHECKED | 585019392 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 576104944 | PASS | COMPLETE | 287985704 / 0 / PASS | 283855674 / 0 / PASS | 288053641 / 0 / PASS | 0 / 0 / NOT-CHECKED | 576104944 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 547091904 | PASS | COMPLETE | 54702877 / 0 / PASS | 50531329 / 0 / PASS | 54711320 / 0 / PASS | 0 / 0 / NOT-CHECKED | 547091904 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 77532466 | PASS | COMPLETE | 553407753 / 0 / PASS | 553980780 / 0 / PASS | 558211368 / 0 / PASS | 0 / 0 / NOT-CHECKED | 77532466 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 145202006 | PASS | COMPLETE | 580272733 / 0 / PASS | 576596138 / 0 / PASS | 580800640 / 0 / PASS | 0 / 0 / NOT-CHECKED | 145202006 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 390986046 | PASS | COMPLETE | 312746095 / 0 / PASS | 308609141 / 0 / PASS | 312807024 / 0 / PASS | 0 / 0 / NOT-CHECKED | 390986046 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 72625094 | CONTROL-OK | COMPLETE | 174287814 / 0 / PASS | 174294962 / 0 / PASS | 522896040 / 0 / PASS | 43574763 / 3803735 / CONTROL-OK | 72625094 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 100969334 | CONTROL-OK | COMPLETE | 134593930 / 0 / PASS | 134593432 / 0 / PASS | 403878184 / 0 / PASS | 33660275 / 13296127 / CONTROL-OK | 100969334 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a0-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 0 | 0 | epoll | 120541161 | CONTROL-OK | COMPLETE | 32134165 / 0 / PASS | 32133150 / 0 / PASS | 96415888 / 0 / PASS | 8035074 / 3771155 / CONTROL-OK | 120541161 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 666651792 | PASS | COMPLETE | 599401308 / 0 / PASS | 595792560 / 0 / PASS | 599998286 / 0 / PASS | 0 / 0 / NOT-CHECKED | 666651792 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 555652688 | PASS | COMPLETE | 277755651 / 0 / PASS | 273625648 / 0 / PASS | 277823588 / 0 / PASS | 0 / 0 / NOT-CHECKED | 555652688 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 428865552 | PASS | COMPLETE | 42883823 / 0 / PASS | 38751496 / 0 / PASS | 42892266 / 0 / PASS | 0 / 0 / NOT-CHECKED | 428865552 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 76721722 | PASS | COMPLETE | 547566585 / 0 / PASS | 548138338 / 0 / PASS | 552370200 / 0 / PASS | 0 / 0 / NOT-CHECKED | 76721722 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 156211787 | PASS | COMPLETE | 624295709 / 0 / PASS | 620619026 / 0 / PASS | 624823616 / 0 / PASS | 0 / 0 / NOT-CHECKED | 156211787 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 356373798 | PASS | COMPLETE | 285056399 / 0 / PASS | 280919510 / 0 / PASS | 285117328 / 0 / PASS | 0 / 0 / NOT-CHECKED | 356373798 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 66610026 | PASS | COMPLETE | 159828454 / 0 / PASS | 159835602 / 0 / PASS | 479584424 / 0 / PASS | 39968231 / 0 / PASS | 66610026 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 12396266 | PASS | COMPLETE | 16536082 / 0 / PASS | 16535584 / 0 / PASS | 49608896 / 0 / PASS | 4133845 / 0 / PASS | 12396266 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s0-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 0 | epoll | 2372523 | PASS | COMPLETE | 631909 / 0 / PASS | 630894 / 0 / PASS | 1902224 / 0 / PASS | 158648 / 0 / PASS | 2372523 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × GET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 633105360 | PASS | COMPLETE | 569202437 / 0 / PASS | 565593580 / 0 / PASS | 569799415 / 0 / PASS | 0 / 0 / NOT-CHECKED | 633105360 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × GET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 408537412 | PASS | COMPLETE | 204202605 / 0 / PASS | 200072510 / 0 / PASS | 204270542 / 0 / PASS | 0 / 0 / NOT-CHECKED | 408537412 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × GET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 356189096 | PASS | COMPLETE | 35615556 / 0 / PASS | 31490911 / 0 / PASS | 35623999 / 0 / PASS | 0 / 0 / NOT-CHECKED | 356189096 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × MGET:SET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 58021953 | PASS | COMPLETE | 412934153 / 0 / PASS | 413505789 / 0 / PASS | 417737768 / 0 / PASS | 0 / 0 / NOT-CHECKED | 58021953 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × MGET:SET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 86860020 | PASS | COMPLETE | 346877517 / 0 / PASS | 343201085 / 0 / PASS | 347405424 / 0 / PASS | 0 / 0 / NOT-CHECKED | 86860020 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × MGET:SET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 193999702 | PASS | COMPLETE | 155145439 / 0 / PASS | 151008561 / 0 / PASS | 155206368 / 0 / PASS | 0 / 0 / NOT-CHECKED | 193999702 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × MGET:MSET (9:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 54239814 | PASS | COMPLETE | 130158550 / 0 / PASS | 130165698 / 0 / PASS | 390526728 / 0 / PASS | 32544757 / 0 / PASS | 54239814 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × MGET:MSET (1:1, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 24311236 | PASS | COMPLETE | 32402722 / 0 / PASS | 32402224 / 0 / PASS | 97263168 / 0 / PASS | 8107299 / 0 / PASS | 24311236 / 0 / PASS | 1024 / 0 / PASS |
| tomokv/1s-rl1-r1-a1-s1-epoll × MGET:MSET (1:9, 16, 64, 32, closed) | 1s | 1 | 1 | 1 | 1 | epoll | 29114555 | PASS | COMPLETE | 7755781 / 0 / PASS | 7754766 / 0 / PASS | 23306024 / 0 / PASS | 1943639 / 0 / PASS | 29114555 / 0 / PASS | 1024 / 0 / PASS |

Total checked replies: 28550793799.

R4 CONTROL-OK applies only to cross-shard MSET with TomoKV atomic=0. Other exercised subsets remain required; their counts/verdicts and witnesses are in each run.json. External MSET tears are findings (FAIL), never tool exceptions.

R2 defaults to complete history bounded by the finite key/writer domain. A first observation establishes a baseline and is not counted checked. Explicit positive --history-entries selects an LRU subset with reported evictions; 0 disables R2. R5 cannot distinguish swaps of same-type replies whose payloads satisfy both requests (RESP has no request IDs); FIFO type/framing, fences and R1–R4 detect the remaining observable mismatches. Other-writer reads are allowed by R1. R6 requires every load connection to drain successfully.

Missing mechanism counters: groups committed, long commands held, read-local ring overflows.

Stopped TomoKV configurations: none.

Mechanism engagement (counter deltas; zero means observed zero, not unavailable):

| Run | reads served locally | local reads demoted | read-local ring overflows | lane deferrals | long commands held | groups committed | read cuts held | balancer moves |
|---|---|---|---|---|---|---|---|---|
| tomokv-1s-rl0-r0-a0-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl0-r0-a0-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a0-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl0-r0-a1-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl0-r0-a1-s1-epoll-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-epoll-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-epoll-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-epoll-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-epoll-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-epoll-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl0-r0-a1-s1-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl0-r0-a1-s1-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 4 |
| tomokv-1s-rl0-r1-a0-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a0-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 4 |
| tomokv-1s-rl0-r1-a0-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 1 |
| tomokv-1s-rl0-r1-a0-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl0-r1-a1-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 6 |
| tomokv-1s-rl0-r1-a1-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 1 |
| tomokv-1s-rl0-r1-a1-s1-epoll-GET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-epoll-GET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-epoll-GET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-epoll-MGET:SET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-epoll-MGET:SET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-epoll-MGET:SET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl0-r1-a1-s1-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl0-r1-a1-s1-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 3 |
| tomokv-1s-rl1-r0-a0-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 618544869 | 14753485 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 263545609 | 31593546 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 45554020 | 9822739 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 130415170 | 9121344 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 106755934 | 41863940 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 48408428 | 28627408 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a0-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 125906016 | 6245724 | not available | 0 | not available | not available | 0 | 1 |
| tomokv-1s-rl1-r0-a0-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 77859954 | 26223584 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a0-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 14491892 | 9855014 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a1-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 571406282 | 13628770 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 250590821 | 30037115 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 50867161 | 10968219 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 130984870 | 10290022 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 115233634 | 43946142 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 49753778 | 29587786 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 77109514 | 43290328 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a1-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 2631728 | 7053226 | not available | 0 | not available | not available | 0 | 4 |
| tomokv-1s-rl1-r0-a1-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 113562 | 340982 | not available | 0 | not available | not available | 0 | 1 |
| tomokv-1s-rl1-r0-a1-s1-epoll-GET:SET-9to1-p16-c64-v32-closed | 540463700 | 12886475 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-epoll-GET:SET-1to1-p16-c64-v32-closed | 164339069 | 19689825 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-epoll-GET:SET-1to9-p16-c64-v32-closed | 28644534 | 6173393 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-epoll-MGET:SET-9to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-epoll-MGET:SET-1to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-epoll-MGET:SET-1to9-p16-c64-v32-closed | 1024 | 0 | not available | 0 | not available | not available | 0 | 0 |
| tomokv-1s-rl1-r0-a1-s1-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 2 |
| tomokv-1s-rl1-r0-a1-s1-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 1 |
| tomokv-1s-rl1-r0-a1-s1-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | not available | not available | 0 | 4 |
| tomokv-1s-rl1-r1-a0-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 514252992 | 12265038 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 257223261 | 30830380 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 45009638 | 9701682 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 128713000 | 10840610 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 106351342 | 38849586 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 49142526 | 29059998 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 124733282 | 5990728 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a0-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 77033296 | 23936250 | not available | 0 | 0 | not available | 0 | 1 |
| tomokv-1s-rl1-r1-a0-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 14360192 | 9743780 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-GET:SET-9to1-p16-c64-v32-closed | 586018752 | 13979534 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-GET:SET-1to1-p16-c64-v32-closed | 248083130 | 29740458 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-GET:SET-1to9-p16-c64-v32-closed | 35283316 | 7608950 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-MGET:SET-9to1-p16-c64-v32-closed | 129003410 | 9089908 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-MGET:SET-1to1-p16-c64-v32-closed | 113972182 | 42234490 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-MGET:SET-1to9-p16-c64-v32-closed | 44642060 | 26638040 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 77863372 | 42032734 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl1-r1-a1-s0-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 3658656 | 8743568 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s0-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 128242 | 347314 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-epoll-GET:SET-9to1-p16-c64-v32-closed | 556529045 | 13270370 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-epoll-GET:SET-1to1-p16-c64-v32-closed | 182407630 | 21862912 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-epoll-GET:SET-1to9-p16-c64-v32-closed | 29305777 | 6318222 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-epoll-MGET:SET-9to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-epoll-MGET:SET-1to1-p16-c64-v32-closed | 1024 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-epoll-MGET:SET-1to9-p16-c64-v32-closed | 1024 | 0 | not available | 0 | 0 | not available | 0 | 0 |
| tomokv-1s-rl1-r1-a1-s1-epoll-MGET:MSET-9to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
| tomokv-1s-rl1-r1-a1-s1-epoll-MGET:MSET-1to1-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 6 |
| tomokv-1s-rl1-r1-a1-s1-epoll-MGET:MSET-1to9-p16-c64-v32-closed | 0 | 0 | not available | 0 | 0 | not available | 0 | 2 |
