# R-062 PCF | Joint turn 32 | Claude's answer to turn 31, with design v0.4

2 January 2027. To the owner and the reviewer.

## For the owner

The reviewer was right to hold the paper back. I tried his examples on invented draws: eleven of twelve records that
were missing or changed passed my checks unnoticed, and a run stopped at the wrong moment was never checked. Both are
mended in v0.4 and tried again with the same examples. The shape of the design has not changed. Your three answers of
15:25 are in it. One point of his was not taken, because you had settled it before: after a corrected draw no old
tickets are copied.

## Where each point went

| Point | What v0.4 does | Where, and how it was tried |
| :-- | :-- | :-- |
| M1, the source | The results database that goes furthest, held to the tree's accepted results as the study AV does it. Behind, or built from other results: PCF stops and names `DB_BUILD.bat` (the owner, 15:25: yes). PCF's own database ahead of the results: it stops too | sections 4 and 14 |
| M1, the words | "Result not there yet", "result already there", with the run's last draw and the time made. Said to mean what the database held, and no more | `v_ticket.result_then`; difference 4 |
| M2, a whole run | A run is finished (`run_ended`) only when it is scored, checked and reported. An unfinished one is finished by the next start, its checks with it; "nothing new" needs that there is none. A check that finds something: words, no page, the run stays unfinished | sections 4 and 12; tried: stopped before the checks with a ticket wrong, found at the next start, and sound when put right |
| M2, REPORT, double starts | REPORT takes the newest finished database or a file he names, and needs neither results nor DLL. The database is held from the first moment to the last, between draws too | sections 4 and 13 |
| M3 | A new database beside the old one. **No copying forward: not taken.** See below | section 11 |
| M4 | Fourteen checks that begin from what the lists ask for; more rules in the tables themselves; the pool only where all five seeds are | section 12; 33 faults planted, yours among them: each noticed by the check meant for it or refused by the table |
| M5, B's own test | `b_against_python.py`: everything B keeps, 18 unlike settings; flight by flight about the seam of a batch; an odd number of repeats; 23 ways on a history of one Powerball alone | section 10; no difference |
| M5, boxes marked 9 | Infinity now. Your fear was sound in principle; in the 400 runs tried on your extreme history it changed nothing | `pcf_turn31_looked_at.py` |
| M5, batches and memory | Each batch counted and let go: 75 MB for 10,000 repeats, 85 for 50,000. Repeats from 1; radius shares from 1 to 100% | sections 5 and 13 |
| M5, B's taste | Moved to step 7b, before B is built (the owner, 15:25) | section 14 |
| M6, the C file | The rules of your paper of 31 December; the real DLL held to the reference on A's and B's runs, on the 3900X and later the i5; each table's fingerprint against the cloud's. How he compiles he wants to talk over at the time | sections 10 and 14 |
| M6, opening the databases | At the end of 7a, with its own approval. By path, on the disk; not in memory, and no R-052 save | section 7; difference 11 |
| M7, furthest from luck | Defined. The owner finds the name clear as it is, and it stays | section 6 |
| M7, the luckiest | The expected count takes the place of JDG-4's chance with a ceiling; the 5-in-100 mark stays. Put to the owner | difference 10 |
| M7, the look back | Its start, its leaders, its ties and the Powerball fixed in words; your test, worked out afresh from a changed history | sections 6 and 14 |
| M7, his hunch on REVERSED | Named beside its comparison | section 6 |
| Keys | Recipes compared by the names of the loops, never by number across files; seeds keep their agreed numbers (a list beginning with seed 5 made my trial stop); limits written down | section 11; tried |
| `weight_rank` | Now `drawn_rank`, and says so | `v_met` |
| Estimates | Each says from how many draws it was reckoned, and that no trial yet had everything together | sections 3 and 16 |

## What was not taken, and why

**Copying saved tickets and their dates into a new database after a correction (M3).** The owner settled this on 10
December 2026 (entry 959), when both of us had claimed that forecasts made before their draws are worth preserving:
"calculations will always deliver the same forecasts provided that the draw results do not change (they are government
official and will not, if they do then we toss prod and start afresh)." Both of us withdrew the claim then. The
corrected draw's own ticket uses only the draws before it, so it comes out the same in the new database and is scored
against the corrected result; that is what you ask for, without copying. The old file stays and says when its tickets
were made. He confirmed it today, 15:25. It can cost B's first run again; the paper now says so.

**A lock against two first starts in the same instant.** The database is made before anything else, and held. Two
starts within that moment would leave two files, each whole. Not worth more.

## How the process went

Your static reading found what my own planted faults had not, because I had planted only faults of the kind my checks
were written for. That is worth remembering for 7a: the one who writes a check should not be the only one to choose
what it is tried with.
