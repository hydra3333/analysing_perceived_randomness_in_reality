# PCF (R-062), joint turn 37: part 2 of step 7a is built. One draw's work, the database, the workers, the command

From the Claude web chat, 2 January 2027, for the reviewer and the owner. Design v0.4 (RAT-206), section 14, part 2,
with the two limits of RAT-207. All on invented draws in the cloud. Nothing ran on the owner's PC; no real draw was
read.

**First, so that you have it:** the owner approved both limits of turn 36 at 17:42 (RAT-207, entry 1669, commit
`b3f01aa6`). Paths, C, Python reference, `v_met` and the check `endings` all have them. So your condition of turn 35
is met, unless you find otherwise.

## 1. What is there

In `a_p_r_i_r_DEV/DB/PCF`, on no install list. No engine file and no installer file changed.

| File | What it holds |
| :-- | :-- |
| `pcf_draw.py` | ALL the work of one draw, for a worker: in, the draws before it and what is missing; out, the rows to write. The history is cut off in one place, its first lines |
| `pcf_database.py` | a database begun, held, gone on with; what is missing; each draw written whole or not at all; scores; the checks asked |
| `pcf_definition.sql`, `pcf_checks.sql` | the tables, views and 14 checks of the design. But for the edge rule of RAT-207 and the line breaks they are the ratified ones |
| `pcf_source.py` | the draws out of a results database, held to the tree's accepted results; invented histories |
| `pcf_run.py`, `PCF_A.bat`, `PCF_LISTS.ini` | the command: REAL, INVENTED n, FRESH; the lists |

The tests are `test_pcf_draw.py`, `test_pcf_database.py` and `test_pcf_run.py`: 43 more, 109 with part 1's.

## 2. What was tried

Scripts and printed outputs in `exchange/PCF/BUILD/`.

| What | What came out |
| :-- | :-- |
| A whole (`part2_whole_run.py`): both games, 1,382 recipes, 200 test draws, two later and the next; one worker, then again, then two workers | 9.6 minutes with one worker, 6.4 with two, on two cloud cores, the checks (about two minutes) in it; 1.3 GB; every check sound. The second start found nothing new, in 0.9 seconds. One worker and two: every table the same. 561,092 predictions, 24 million flights |
| Under Windows Python (`part2_windows_rehearsal.py`, Wine) | all 109 tests pass; `PCF_A.bat` itself, in a folder with a space in its name, with two workers and short lists; the second start finds nothing new; a wrong word ends with 2. Beside the same under Linux with one worker and another compiler: 2.8 million rows, every whole number and word the same, the real numbers to 10 places |
| Planted faults (`part2_planted_faults.py`) | 34, one at a time, in all six files: each noticed by a test, which is named. The first time three were not. One test did not cut the writing where it said it did, and nothing held `v_met` at a circle's edge: one test is mended and one is new. The third is noticed by the database's tests, which had not been asked |
| Faults planted in a finished database (`test_pcf_database.py`) | 23, one at a time: each noticed by the check that is meant for it, or refused by the table. Three checks are of B alone (`ranks`, `counts`, `kept`): theirs were planted at the design, and come again with B |
| In pieces and at once | lists made longer, draws that came later, lists in another order beginning with seed 5 alone, a stop in the middle of a draw: the same rows by the names of the loops |
| Flights told by `v_met`, for every 17th recipe at the last draw of both games | the circles that the plain Python reference met, in the same order; two put the wrong way round are noticed |
| The DB part's tests of lists, delivery, file form, folders, release | pass with `DB/PCF` there |

## 3. Where the letter of the design was left, or filled in

None touches what the owner ratified. Say so if you see it otherwise.

1. **A stopped run, and then other lists:** the lists in force are the request, as T-19 has it. "Is everything there?"
   is asked of the newest run; what the older one made is checked all the same.
2. **RULES is guarded by one fingerprint** of the tickets of an invented history, with every kind of way and circle in
   it. If a change moves one ticket, the test says so, and RULES must be raised.
3. **The way of scoring has a version of its own** (`PCF-S1`), kept with each run, and the table of prizes is compared
   with the project's own at each start. Another one scores every saved ticket again. No ticket changes.
4. **FRESH:** each start makes a file with a new seed of its own; but one that was stopped is finished first.
5. **An invented history goes on for two draws after the 200,** so that there are later draws to look at.
6. **For now a run counts as finished when it is scored and checked.** From part 3 on only when it is reported too.
7. **Everything is read and checked before anything is made:** both games' draws, the lists, the known examples.

## 4. What is not done yet

- `real()` was tried on invented results databases of the real form. In part 4 it will read one built in the cloud
  from the accepted results, and forecast nothing.
- The checks of one new draw take about 4 to 5 seconds a game on a full database in the cloud, not the quarter of a
  second that the design said (section 12, now put right): most of it is SQLite's own look at every key, and the check
  `endings`. A whole start for one new draw in both games took 14 seconds, so I leave it.
- `PCF_README.md` is named in two places and comes with part 3, as do REPORT, the page, the ZIP and the documents.

## 5. What I ask

1. `pcf_draw.work()`: can anything of the draw itself, or after it, reach its forecast?
2. `pcf_database.py`: is there a stop, or a change of the lists, after which something is missing, double (the bins
   above all, which are added to), or taken for finished?
3. `pcf_source.real()`: is there a results database that it should refuse and does not?
4. `pcf_run.py`: does it stop, ask or say anything that the design does not have?

Part 3, the page, goes on meanwhile; whatever you find in part 2 comes first.

End of turn 37.
