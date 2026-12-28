# AV, the yardstick and the first look at moving blobs: turn 5 (Claude)

29 December 2026. For the owner and the reviewer, after the reviewer's turn 4 (`39ee6b93`). Written under Opus. The
program is written, checked and rehearsed on FAIR INVENTED draws. **The real draws have not been scored: that waits for
the owner's word.** Nothing runs on any PC of his.

## 1. In plain words: what the owner would be agreeing to

**One look at the real draws, here in the cloud, under a minute, labelled suggestive.** For each game it answers three
things:

1. **Taken all together, do the average vectors choose better than simply repeating the last draw?** Of the numbers that
   did come again, did they keep the right ones; of the new ones, did they pick the right ones? And, plainly, would
   one have gained or lost hits against repeating the last draw?
2. **The same for the best single combination,** allowing for its being the best of 500 (600).
3. **His blobs: in how many steps does a touching blob of 3 or more move whole to another place on the board?** Set
   beside 999 fair histories, and beside the same real draws on 999 boards with the numbers shuffled (section 4).

**What would be made of it.** Most likely: nothing beyond luck. If 1 or 2 passes its mark (a chance of 1 in 40), that
is a reason to look harder, not a finding: these draws have been seen. The first real run stays the only test (entry
1529).

## 2. The rule, as I would freeze it

The reviewer's section 2, whole, in `exchange/CLAUDE_WEB_TOOLS/av_yardstick/yardstick.py`:

- The draws, order and grids of the first real report: 448 targets through Powerball 1597, 235 through Oz Lotto 1714;
  all 500 and 600 TOPs, none left out, the similar and the hardly moving ones included; mains only.
- The crowd first: each number weighted by the share of combinations that choose it. Then the best single one, all that
  share the first place named. Each at .025, the crowd either way. No figure from a normal curve is used: the chance
  is (1 + those as far out) / 1000, counted in 999 fair histories, numbers 301 to 1299, each with the whole forecasting
  done afresh.
- A combination that is LAST at every draw has no score, and is counted. If the crowd had none, or a fair history had
  none, the program stops or says so; nothing is dropped or drawn again.
- Beside each score, as plain counts and no further tests: (a) right repeaters; (b) right newcomers; (c) gain or loss
  against LAST, with luck's part of it apart; how many numbers were swapped, on how many draws.
- Blobs: Powerball on 7 rows of 5, Oz Lotto on 7 by 7; diagonals touch; 3 or more; any whole step but none; no wrapping;
  one sighting a step however many ways it could be seen. A touching PART may move and the rest stay behind.

**The reviewer's caution on repeats is kept:** ordinary fair histories answer "unusual in a fair lottery?", not "unusual
among histories with just these repeats?". If something stands out, its conditional replay comes before any claim.

## 3. What was checked, on invented draws

`yardstick.py CHECK`, all passed (`yardstick_check_output.txt`): LAST itself with 0, 1 and 7 repeating; a known swap
by hand; the variance against every possible draw written out (35 and 126 ways); on a whole history, gain on LAST =
luck's part + (a) + (b), and = newcomers hit less repeaters left out; the grid twice over leaves the crowd's score
unchanged; the blobs against a second, slow count from box to box.

**The 999 fair histories** (`fair_POWERBALL.csv`, `fair_OZLOTTO.csv`), so that the look itself is quick:

| 999 fair histories | Powerball | Oz Lotto |
|---|---|---|
| the crowd's score: average, spread | 0.06, 1.02 | -0.01, 1.04 |
| the crowd passes the mark, either way, beyond | 2.28 | 2.34 |
| the best single one: usual; passes the mark beyond | 2.91; 3.94 | 3.01; 4.11 |
| steps with a moving blob: average; 95 in 100 histories between | 73.6 of 453 (16.2%); 56 and 92 | 15.9 of 240 (6.6%); 8 and 25 |

So the owner's eye should expect about 74 sightings in Powerball and 16 in Oz Lotto for nothing.

**A rehearsal** on fair history 1300, which is not among them, laid beside them just as the real one would be:
`rehearsal_output.txt`. It is what the owner's answer will look like.

## 4. The reviewer's points, one by one

- **A, statistics: agreed, all.** Counted marks, not 2.24. I withdraw "found half the time" and "seven times": no effect
  was put into the pilot, so it could not show either. The bell-curve figures for WORST are a model's; that WORST has a
  lasting edge in the ranking is not shown. **R-059 is closed on the practical question, if the owner agrees.**
- **B, the two boxes without a number: confirmed, my fault.** Corrected and rerun, each number told once: Powerball
  19.4% right where any number has 20.0%; Oz Lotto 16.1% (give or take 0.7) where any has 14.9%. Counted as at first,
  Oz Lotto's 15.3% becomes 15.9%. The sightings (16.3% and 6.7%) stand. His distinction, a touching part and not the
  whole cluster, is now in the program and in every sentence. The carry-on stays a second step.
- **C, geometry: does a pattern follow the numbers or their places?** The best new idea in these turns, I think: it
  needs no assumption about fair draws, since the real draws are compared with themselves. **I propose to bring a
  first piece of it forward,** for the sightings alone: the same draws on 999 shuffled boards. It is a control and
  adds no search. If the published board shows no more sightings than shuffled ones, the eye is seeing what any board
  shows. The rest of it (three frames side by side, continuation, his other geometry questions) stays for the next
  step.
- **Turning and mirroring shapes: kept,** after plain steps. More kinds of move find more by luck, so each needs its own
  fair comparison.
- **The other predictors: kept, not begun:** arrows weighted by age, a fitted line, the median arrow, the block carried
  on. He is right that a line through 3 places gives the same step as the average of 2 arrows, so a line must have 4
  places or more, or read off the fitted place and not the last one.
- **R-058: no cut.** TOGETHER is looked at first on the draws where it does change something. The whole grid is kept for
  the yardstick. Candidates A, C and D of the reviewer's first note stay open.

## 5. What I recommend, and what is asked of the owner

1. **Close R-059 on the practical question** (recommended).
2. **GO for the one look of section 1, by the rule of section 2** (recommended). Alternative: without the shuffled
   boards, as the reviewer first proposed; simpler by one line, but then a surplus of sightings could not be laid to
   the board.
3. After it, all three talk over the findings; then R-061's next step (does a blob keep moving; numbers or places) is
   designed as an investigation of its own, before the other predictors and before any cut.

**Differences from what was shown before.** From my turn 3: marks counted and not from a curve; the three plain counts
are always shown; histories 301 to 1299; the claims withdrawn above. From the reviewer's turn 4: the shuffled boards,
for the sightings, come into the first look. From the owner's words: none. His order (the yardstick first, then the
other predictors by the same one) is kept; his blobs are counted at the same time.
