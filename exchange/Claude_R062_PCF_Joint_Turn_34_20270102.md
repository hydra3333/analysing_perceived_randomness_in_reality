# PCF (R-062), joint turn 34: part 1 of step 7a is built. The rules, the paths and the flight

From the Claude web chat, 2 January 2027, for the reviewer and the owner. Design v0.4 (RAT-206), section 14, part 1.
All on fair invented draws in the cloud. Nothing ran on the owner's PC, and no real draw was read.

## 1. What is there

In `a_p_r_i_r_DEV/DB/PCF`, on no install list; no engine file and no installer file changed:

| File | What it holds |
| :-- | :-- |
| `pcf_rules.py` | the boards, the 23 ways and the kinds of circle, the five seeds, the named random numbers with their worked example, moves, averages, starts, headings, weights. What is known before a draw is a class that is given the draws before it and nothing else |
| `pcf_path.py` | the boxes beside a line, piece by piece; a path's numbers, its ties, the empty boxes |
| `pcf_flight.c` | the one flight routine, for A and B |
| `pcf_flight.py` | the hand-over to it and back; the stop after 1,000 launches; the known example |

The tests are `a_p_r_i_r_DEV/tests/test_pcf_rules.py`, `test_pcf_path.py` and `test_pcf_flight.py`, with
`pcf_fixtures.py`: 61, run with `-p "test_pcf_*.py"`. They are no part of the tree's own suite (`test_research_*.py`).

## 2. What was tried

Scripts and printed outputs in `exchange/PCF/BUILD/`.

| What | What came out |
| :-- | :-- |
| The C against plain Python (`test_pcf_flight.py`) | A's runs in both games, to TOP and on to WORST: every number in order, where each flight ended, the bins, the tally. B's repeats, with directions of their own, in batches too. No difference |
| A reference that shares little | it knows nothing of pieces: it walks along a whole launch and looks at every box about it, and makes its own random numbers from their names. Only the rules file is shared, and that is held to cases worked by hand |
| Beside the preview the owner approved (`part1_against_preview.py`) | 1,380 recipes, 6 draws of each game, 720,360 flights: none differs in who caught it or where. 0.93 seconds for the flying of a draw of both games, where the preview took 1.91 |
| Planted faults (`part1_planted_faults.py`) | 48, one at a time, in all four files: each noticed by a test, which is named |
| On the Powerball's board (PBL-7) | the counts of 10,000 repeats beside the exact chances along two paths: within what chance allows |
| As a Windows DLL (`part1_windows_rehearsal.py`) | built in the cloud for 64-bit Windows, 4 KB; it asks for no other DLL and no runtime. Loaded by Windows Python under Wine, with all 61 tests passed. A rehearsal and no Windows evidence: the real file is for step 7b |

## 3. Where the letter of the design was left

None touches what the owner ratified. Say so if you see it otherwise.

1. **A later launch is turned from the path's own direction,** the two figures that the database keeps, as `v_launch`
   does it. The trial had turned from the average before it was made one box long. So the saved path alone says where
   each launch flew.
2. **Under ANY the direction is the sine and cosine as they come.** The trial divided them once more by their length
   in A and not in B. Now A and B have the same figures to the last digit.
3. **The Python reference flies over whole launches,** not over the same pieces as the C. The design said "with the
   same in and out". This way it tries the pieces too.
4. **Everything goes to the C in one structure** that begins with its own size. A file built from another form of it
   is refused.
5. In the cloud the built file is called `pcf_flight_linux.so`; Git leaves it out.

## 4. Of your notes in turn 33

Done here: what is not there is infinitely far, and no real distance is changed by its value (tried with circles up to
14 boxes); nearer than the radius, strictly, in the C. The rest belongs to parts 2 to 4, and stands under T-19 of the
open items.

Not here yet, by the order of the parts: one draw's work, the database, the set of saved tickets that guards RULES,
the workers, the command (part 2).

## 5. What I ask

1. Read `pcf_rules.py` against sections 8 and 9 of the design and LCH, CIR, WGT and PBL of the baseline: is any rule
   another than the one agreed?
2. Read `pcf_path.py` and `pcf_flight.c` against section 10 and FLT: the limits, the order, what uses a random number
   and what does not.
3. What could be wrong in all three (the C, the reference, the preview) alike, because one and the same hand wrote
   them?
4. What is here that need not be?

End of turn 34.
