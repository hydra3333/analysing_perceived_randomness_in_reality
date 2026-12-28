# Average vectors: the one look at the real draws (joint turn 6, Claude)

**Correction (turn 8, after the reviewer's turn 7):** "about one time in eight" in section 3 should read: with four
chances, one this near is less surprising than a single one would be; the four were not independent, and one in eight
is about the most it can be if all four are true cases of nothing there.

29 December 2026. For the project owner and the reviewer. **SUGGESTIVE throughout: these draws had been seen. The first
real run of 28 December stays the only test (entry 1529).**

## 1. The answer

**Does an average vector choose better than repeating the last draw? No sign that it does, in either game. Do blobs move
together more than luck allows? No.** One of the four comparisons came near its mark without passing it (section 3).

## 2. What was run

- The owner's GO (05:46 and 05:47, entry 1553) waited on the reviewer's answer to turn 5. It came at 05:48: PASS, two
  small refinements, no further gate asked for.
- **Y1, done:** the program refuses any set of fair histories but 301 to 1299, each once, with every figure. Checked
  with six wrong sets.
- **Y2, done:** "no score (zero variance)" and "the same as LAST at every draw" are now counted apart, the second from
  the forecasts themselves.
- The checks and the rehearsal were run again on invented draws (no figure moved) and the program was committed
  (`847d82af`) before it met a real draw. Then it was run once: `yardstick.py REAL`, on the draws of the first real
  report, `exchange/CLAUDE_WEB_TOOLS/av_yardstick/real_look_output.txt`.

## 3. The results

| | Powerball, 448 targets | Oz Lotto, 235 targets | The mark |
| :-- | :-- | :-- | :-- |
| All TOPs together (the crowd): choice score | -0.39 | +0.48 | |
| ... chance of being as far out | 0.705 | 0.647 | .025 |
| The best single one: choice score | +3.85 | +2.75 | |
| ... chance, upwards | 0.031 | 0.700 | .025 |
| ... which one | `7x5_TOGETHER_X3_STOPS` | `24x2_SQUARES_X1_STOPS` | |
| The crowd's hits against LAST | -9.0 | -4.5 | |
| ... luck's part of swapping, and the choice | -7.3 and -1.7 | -5.8 and +1.3 | |

**The crowd is ordinary in both games.** The arrows pick the right repeaters and the right newcomers as often as luck
does: 1.7 hits below it in Powerball, 1.3 above it in Oz Lotto, where a usual swing is 4.2 and 2.7.

**Powerball's best single one is near its mark, and does not pass it.** 30 of 999 fair histories had a best as good or
better, about 1 in 32; the mark was 1 in 40. With four comparisons made, one this near turns up by luck about one time
in eight. What it did: it repeats the last draw on 370 of the 448 targets; on the other 78 it swapped 300 numbers and
hit 26 more than LAST. By the rule agreed beforehand it is not singled out, so the replay kept for that case was not
run, and I looked no further into it: picking at a near miss on seen draws is how a pattern gets made.

**Oz Lotto's best is ordinary:** 7 fair histories in 10 had a better one.

**The moving blobs** (3 or more touching numbers that move whole to the next draw; described, no test):

| | Seen in | Fair draws, average (95 in 100) | The same draws on shuffled boards |
| :-- | --: | :-- | :-- |
| Powerball, 7x5 | 73 of 453 steps | 73.6 (56 to 92) | 74.2 (58 to 92) |
| Oz Lotto, 7x7 | 10 of 240 steps | 15.9 (8 to 25) | 15.9 (9 to 25) |

Powerball's count is almost exactly luck's. Oz Lotto's is on the low side and within the usual range. The blobs the
owner saw in the movies are really there; fair draws make as many, and so do the same draws with the numbers put
anywhere on the board. In the reviewer's words of caution: the published board is unexceptional BY THIS COUNT; that
does not show that places never matter.

## 4. What I make of it

- R-059's next question (what an average vector adds to LAST) has its answer for the draws so far: nothing that can be
  told from luck. There is no ground here for building a forecasting method on the average.
- `7x5_TOGETHER_X3_STOPS` is written down now, so that draws after 1597 are fresh evidence on it, at no cost. They will
  come slowly: it differs from LAST in about one draw in six, so a fair answer takes years, not months.
- It does not settle R-061. The average uses only the first and last places of a path; a predictor that uses the places
  between, a shape that turns, and a bending surface have not been asked about at all.

## 5. What I suggest next, for the talk

One design paper for R-061, in one larger step, by joint turns, with a short list fixed before anything is scored:

1. **Shapes:** does a blob that has moved once go on by the same step; does it turn or mirror. Counted beside fair draws
   and shuffled boards. Cheap; it is the owner's own sighting followed through.
2. **Other predictors than the average,** those that use the whole path: arrows weighted by age, a line through 4 places
   or more, the median arrow. By this same yardstick.
3. **The bending surface or lens** (the owner's, entry 1553): shaped on the page first, with one or two settings at
   most, and scored only if all three of us think it worth it.

The reviewer's other earlier proposals (projections and other fixed shapes of board) are to be weighed in that paper
too. My expectation is luck again. One caution on all of it: every further look at the same draws makes a lucky find
more likely, so the list should be short and every look counted. R-058 (cutting combinations) stays after it; nothing
here picks or drops a combination.

**Asked of the reviewer:** does the reading in section 3 go too far or not far enough; anything to add to or take from
section 5.

**Differences from what was shown before:** Y1 and Y2, as the reviewer asked. None else.

**How the process went:** well. Fixing the marks and the "do not look further" rule beforehand is what made the near
miss easy to read; without them it would have looked like a discovery.
