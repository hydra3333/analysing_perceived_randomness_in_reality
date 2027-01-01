# PCF, step 2: the preview of A (R-062A, single prediction)

2 January 2027, for the owner and the reviewer. It follows the baseline v0.8 (RAT-204). **A draft to look at and
change. It is made in the cloud, on fair invented draws; nothing is built, and nothing ran on the owner's PC.**
Written on Opus, Fable not being available.

## 1. What to look at

| Look at | It is |
| :-- | :-- |
| `PCF_SAMPLE_REPORT_A_INVENTED.html` | the report, to open in a browser: both games, rankings in any order |
| `PCF_SAMPLE_REPORT_A_INVENTED.txt` | the same in short, as plain text |
| `PCF_DATABASE.md` | the diagrams with crow's feet, and every table, view and field explained |
| section 3 below | one prediction told from launch to capture |
| section 5 below | the plan of the rough trial on his PC |

The rest is for whoever wants to check it: `pcf_definition.sql` (the tables), `pcf_preview.py` (fills them),
`pcf_report.py` and `pcf_page.txt` (the report), `pcf_documents.py` (makes `PCF_DATABASE.md`), `SQL/` (two examples to
ask with).

**The sample is whole:** every one of the 276 settings with five seeds, both games, 200 draws, two draws after them
and the next one; 560,280 predictions. Since the draws are invented, every lead in it is luck.

## 2. The tables in short

Twenty-four tables and a dictionary, and twelve views that put them together; the same for A and for B. Three groups:

- **What was used and asked for:** the draws in the order drawn, the boards, the prizes, the five seeds, and the lists
  of the loops. A RECIPE is one combination of the loops, or a control (LAST; most and least drawn so far).
- **Predictions and scores:** a TARGET (a draw forecast), a PREDICTION (one recipe, one target), its two TICKETS, TOP
  and WORST, and, once the draw is known, their SCORES. A ticket never changes; only a score is added.
- **The flights:** how each particle sets out and why, its path, the boxes near that path, and where each flight
  ended. From these `v_met` tells every circle met.

`v_ticket`, `v_total`, `v_start`, `v_flight`, `v_met`, `v_launch`, `v_bins` and `v_number` are the ones to ask.
Everything was asked of the sample: a ranking of all recipes takes about a second and a half, one whole prediction a
few thousandths of a second.

## 3. One prediction, from launch to capture

Powerball (invented), draw 1500. LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%, seed 1. Asked with
`SQL/01_one_prediction_told.sql`, which needs nothing but its number.

**How they set out.** The last draw came out 2, 24, 35, 11, 15, 21, 5. Particle 1 starts at the centre of 2; the
average move at the first exit place, newer moves counting more, is 0.60 of a box down and 0.15 to the right; so it
flies at 76 degrees, clockwise from straight right.

**What the seven met:**

| Flight | After boxes | Number | Drawn before | Weight | Circle | How near | Chance | |
| :-- | --: | --: | --: | --: | --: | --: | --: | :-- |
| 1, from 2 | 0.97 | 7 | 76 | 1.07 | 0.45 | 0.24 | 48% | missed |
| | 3.15 | 18 | 69 | 0.97 | 0.41 | 0.26 | 37% | missed |
| | 4.12 | 23 | 74 | 1.04 | 0.44 | 0.02 | 95% | **caught** |
| 2, from 24 | 1.41 | 20 | 72 | 1.01 | 0.43 | 0.00 | 99% | **caught** |
| 3, from 35 | 0.99 | 5 | 70 | 0.98 | 0.42 | 0.11 | 74% | **caught** |
| 4, from 11 | 1.41 | 20 | 72 | 1.01 | 0.43 | 0.03 | 93% | taken already |
| | 2.83 | 24 | 77 | 1.08 | 0.46 | 0.06 | 86% | **caught** |
| 5, from 15 | 1.41 | 9 | 69 | 0.97 | 0.41 | 0.08 | 80% | **caught** |
| 6, from 21 | 0.98 | 26 | 61 | 0.86 | 0.36 | 0.22 | 39% | missed |
| | 2.17 | 35 | 97 | 1.36 | 0.58 | 0.53 | 8% | missed |
| | 3.15 | 5 | 70 | 0.98 | 0.42 | 0.31 | 27% | taken already |
| | 4.12 | 10 | 70 | 0.98 | 0.42 | 0.08 | 80% | **caught** |
| 7, from 5 | 1.41 | 6 | 83 | 1.17 | 0.50 | 0.04 | 93% | **caught** |
| Powerball, from 8 | 0.99 | 9 | 15 | 0.84 | 0.36 | 0.14 | 60% | **caught** |

So TOP is 5 6 9 10 20 23 24 with Powerball 9. The particles then went on, round after round, and caught 18, 11, 1, 28
and so on, 28 numbers in all. Left were 4 13 19 25 27 31 33, and 7 of the Powerballs: WORST. TOP had two right and
WORST one.

**A number never drawn.** The Oz Lotto sample was chosen so that one number, 35, had not come before its first target,
1515. What is stored is the true count, 0. Its weight is 1 / 6.11 = 0.16, the same as for the two numbers that had
come once. In a prediction with large weighted circles at 100% its circle is 0.116 of a box. A particle passed it at
0.088, a chance of 24%: missed, and on a later round caught.

## 4. What the preview taught

1. **Larger and slower than told.** Whole, in these tables, A takes 1.27 GB and 8 minutes for both games in the cloud
   (648 and 620 MB; 240 and 236 seconds), and about 2.4 seconds for a new draw in both. The baseline's 0.9 GB and 6
   minutes came from a barer pilot, without the unrolled boxes, the tickets, the scores and the bins. About half of it
   is the list of flights.
2. **A question must be asked in the right way.** `v_met` joined to a list of predictions took 74 seconds; with `WHERE
   prediction = ` one number, 0.002 for the same answer. The examples ask the fast way and say so.
3. **The flights come back.** 223 predictions, picked by a fixed rule, were told by `v_met` and set beside the run:
   268,059 circles met, every board the same (`pcf_preview_output.txt`).
4. **The bins look wrong until they are measured rightly.** All settings of a draw use the same random numbers, so a
   run of luck is counted hundreds of times. Measured from draw to draw, all 60 bins lie within 2.2 usual spreads. The
   report shows that measure.
5. **One more small rule was needed:** a path that passes a centre nearer than a thousand-millionth of a box passes
   through it. Otherwise a dead centre could miss its exact 100% by the last digit of the arithmetic.

## 5. The rough trial on his PC (step 3): the plan

To see what comes unexpected on the real machine (open items, T-10). **It needs his GO, later, when its program is
written and the reviewer has read it.** Invented draws only.

1. **His one fixed combination:** LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%, one seed; 200
   draws a game; one prediction told. Some seconds.
2. **The whole of A,** both games; stopped once in the middle with Ctrl+C and started again; one invented draw added;
   the report made. In the cloud 8 minutes and 1.3 GB.
3. **A taste of B:** three draws a game, all 276 settings with five seeds, 10,000 repeats, to reckon what the 200
   would take. Some minutes.

- **Where:** a folder of its own, `D:\DELETE_ME\PCF ROUGH TRIAL\`, with DEV's Python. It reads a few small modules of
  DEV and writes nothing in any tree. He deletes the folder after.
- **What he does:** starts one BAT for each part, and presses Ctrl+C once when it says so. It stops at the first thing
  that is not as expected.
- **What he sees:** one line every 20 draws, as in the sample: done, elapsed, remaining, size. At the end a short
  summary to paste: time, size, the most memory and disk used, and anything odd.
- **What he looks for besides:** the heat, the noise of the fans, the virus scanner, whether the PC stays usable, and
  how the report page feels with its 1.6 MB.

## 6. Where this differs from what he ratified or was told

1. A is about 1.3 GB and 8 minutes, not 0.9 GB and under 6 (section 4).
2. HISTORY has a third value, NOT_USED, for ANY from LAST_DRAW. That it uses no history was told to him; its name is
   new.
3. The page shows hits, points and divisions of every past draw, but the seven numbers themselves only for the next
   one (baseline REP-10 asks for them). For past draws SQL gives them. With them the page would be about 9 MB.
4. In the ranking by levels the lead over luck is shown for the first level alone; deeper ones show hits, points and
   divisions.
5. The rule of section 4, point 5. New, and tiny.

## 7. For the owner

1. **The report:** is this what you had in mind? What is missing, or too much? You can put the loops in any order,
   rank by hits, points or any division, and press a recipe to follow it.
2. **The seven numbers of past draws:** leave them to SQL and keep the page small? (recommended: yes)
3. **Speed:** are 8 minutes for the first 200 draws and a few seconds for each new one fast enough? (recommended: yes)
4. **The rough trial:** all three parts? (recommended: yes) The GO itself comes later.

## 8. For the reviewer

- Are the tables sound: the keys, one fact in one place, and nothing of EVD-2 missing? `ticket` is packed on purpose,
  and `tgt_draws_before` is kept though it could be counted; both say so.
- Is the order of T-1 rightly carried into `path_box`, `flight` and `v_met`, and do boxes added later leave old
  flights alone?
- The random numbers are named as in T-2: SHA-256 of a line with the use, game, barrel, target, pulse and block. In
  the preview that number starts NumPy's PCG64 and its raw output is used. Is that how it should be built?
- B has its tables (`capture_count`, `example_ticket`, `v_count`) but no sample yet. Its report differs in what is
  scored, in the counts and in the ties; I would preview it before B is built, not now.
- The trial's scope: anything to add that stays rough?
