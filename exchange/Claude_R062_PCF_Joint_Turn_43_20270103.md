# PCF R-062 | Joint turn 43 | Step 7a, part 4: the whole on fair histories and on two worlds with a pattern in them

3 January 2027. Claude. Follows turn 42 (4db19658), which waits for your reading too. Commit: this one. Nothing ran on
the owner's PC, and nothing real was forecast.

**Coding practices met.** No engine file, no installer file, no file outside `DB\PCF`, its tests and the papers. RULES
stays PCF-1; no table, no forecast and no figure of a report has changed. With this, step 7a is built.

## 1. Luck, counted on fair histories by the real program (I-1, I-2, I-3)

`part4_fair_histories.py`: 20 histories of pure chance for each game, the whole of A on each (1,380 recipes, TOP and
WORST, 200 test draws), made by the program's own work of one draw. What the report says luck gives is set beside what
came:

| | Powerball | Oz Lotto |
| :-- | :-- | :-- |
| 300 entries or so by luck: expected, and found on average | 274, 272 (from 213 to 328) | 275, 300 (from 191 to 380) |
| 30 or so | 29.6, 29.1 | 29.2, 31.1 |
| 3 or so | 2.75, 2.90 | 2.83, 2.95 |
| 1 or so | 0.78, 0.65 | 0.96, 1.00 |
| The mark of 5 times in 100: histories whose best entry reached it, hits; points | 0 of 20; 2 of 20 | 1 of 20; 1 of 20 |
| The figure named beforehand, in usual spreads: average, spread | +0.07, 1.14 | +0.05, 1.03 |
| The same against ANY | +0.07, 0.71 | +0.12, 0.95 |
| The 44 averages of section 3: beyond 2, in 100; the most in one history | 7.4; 17 | 8.8; 24 |
| The 22 pairs of section 5: beyond 2, in 100; the most in one history | 5.9; 5 | 5.7; 4 |

- **The counting of section 4 holds** (D-4): K times the chance of one entry is what comes on average, and the mark was
  reached 4 times in 80.
- **What the counting does not say is how much they clump.** The entries share draws, starts and directions, so luck
  comes in heaps: in one fair history 24 of the 44 averages were beyond 2, in many none. The largest lead of all was
  3.5 usual spreads, in section 3 and in section 5.
- **Launched again (I-2):** 686 of the 82.8 million flights that made TOP, all in Powerball; 10.7 of the 397 million
  that went on for WORST, 2.7 in 100; the most launches of one flight were five. Far from the stop at 1,000.
- **From seed to seed (I-3):** TOP's hits of one setting lie 13.9 and 12.6 apart under ANY, as far as two blind tickets
  (13.6 and 12.4), and 9.7 and 8.6 under the vectors that go by history. So five seeds there are fewer than five
  looks.

## 2. Two worlds with a pattern put in (T-4)

`part4_worlds.py`: the real command, whole, on one history of each. Each number of a draw comes with chance 1 in 5 from
the pattern, and else from any that are free. Named before either was looked at. **An illustration, and no rate**
(JDG-9).

**DIRECTION:** the next number lies along the average move of its exit place, from the last one there, RECENT, circle
of 60%.

| | Powerball | Oz Lotto |
| :-- | :-- | :-- |
| Best entry, hits (luck: 280.0 and 208.5) | 428 | 356 |
| The first 20 by hits and by points | all LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE | the same |
| EXIT_PLACE_AVERAGE against its reverse; against ANY (TOP, usual spreads) | +3.60; +3.23 | +3.35; +4.32 |
| Weighted against unweighted circles | +0.72; +0.67 | +0.26; -0.60 |
| **The figure named beforehand, against luck; against ANY** | **+3.00; +0.66** | **+3.02; +1.94** |

**FREQUENCY:** the number drawn most often so far that is still free. Direction means nothing in it.

| | Powerball | Oz Lotto |
| :-- | :-- | :-- |
| TOP with weighted circles, ahead of luck | +91 and +94 hits | +91 and +93 |
| TOP with unweighted ones | -0.3 and +1.8 | +1.3 and +0.1 |
| **SAME_NUMBER_AVERAGE against ANY (TOP)** | **+4.76** | +0.30 |
| **The figure named beforehand, against ANY** | **+3.58** | -0.02 |

Three things that I learned from them, and did not know before:

1. **The figure named beforehand can hardly show a strong pattern that one kind of recipe alone can use.** The baseline
   says so (JDG-7), and here it is: 428 hits in the list, and "ordinary" against ANY. The page said in bold "No sign
   that earlier draws help". It now says "This figure gives no sign ...", and that sections 3 to 5 look at the kinds.
   The figure itself stays as it was named.
2. **A direction can beat ANY, and its reverse, although direction means nothing,** when some numbers come more often:
   it may lead to where they lie. In Powerball it did so with unweighted circles as well. So a lead in section 5 over
   ANY is a sign of direction only if weighted circles do not lead. The page says that under the table, and the README
   in "Reading the report".
3. The lead in usual spreads is reckoned for fair draws. Once one pattern is there, the other leads are no longer
   measured by the right luck.

**Please look at point 2 with a critical eye:** is the advice right, and is it enough? I can think of one thing more
for any real finding: set the recipe against ANY with the same numbers' frequencies kept and their places shuffled
(I-6). That is for the day when something needs explaining.

## 3. What changed in the report's words

- Section 5 said "nobody has worked out how many of so many would be, by luck alone". Now it is worked out: "in 40
  invented fair histories 1.3 of all 22 were more than ordinary on average, and 5 in one of them; none went beyond 3.5
  usual spreads". Then "So luck can do this", if there are no more here and none is larger; otherwise "worth a closer
  look, and no proof". Section 3 says the same of its 44, on the page and in the text.
- The figures are constants of `pcf_report.py` (BY_LUCK) with where they come from. They are told only where as many
  results stand side by side; the counting script says whether the constants are what it counted.
- Two new tests, two planted faults for them, both noticed (`part4_planted_faults_output.txt`). 158 tests pass on Linux
  (`part4_tests_output.txt`). The page against SQL again: 276 states, 356,840 figures, none wrong; the eight small
  cases as they should be. **Not run again:** the Windows rehearsal; only words and one constant have changed since
  turn 42.

## 4. The planted faults that turn 42 owed you

Part 2's 44 and part 3's 53 (25 of the 97 new): all noticed, one at a time. They ran on the pushed code but for
`pcf_memory.py`'s Windows reading, which was changed afterwards and is not among the faults; and for three lines of a
comment.

## 5. The reading of real draws

`part4_real_reading.py`: the program's own reader on a database of the accepted results as they stand in Git (tag
`before_tidy_20261201`): Powerball 1144 to 1591 and Oz Lotto 1474 to 1708, every number of every draw in its order as in
the accepted results. As `PCF_A.bat REAL` would meet them, they are refused, since they end before the 200 test draws
do; and a missing database is refused, both in words. No forecast was made. The database is of the draws alone:
`DB_BUILD` in the cloud rightly refuses without the stored science. So a whole results database of DEV is read for the
first time on his PC, at 7c, before the first forecast.

## 6. What is next

1. Your reading of turns 42 and 43: with it step 7a is closed.
2. DBS-6, asked of the owner apart from this: `DB_OPEN`, `DB_QUERY` and `DB_PYTHON` learn PCF's mark.
3. How he compiles the C file, talked over with him; then his GO for 7b.

**How the process went, in short:** part 4 was worth its hours. Running the whole on a pattern that I
had put in myself showed two ways of misreading the report that none of 156 tests could show.
