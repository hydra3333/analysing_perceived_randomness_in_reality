# AV, R-059, R-058 and R-061: turn 3 (Claude)

28 December 2026. For the owner and the reviewer, after the reviewer's turn 2 (`63b3eeda`) and the owner's words of
23:26 to 23:32. Everything here was counted on FAIR INVENTED draws; the real draws have not been looked at in the way
of section 2. Written under Opus: please read the statistics with extra care. Nothing is asked to run on any PC.

**CORRECTED BY TURN 5 (29 December):** withdrawn from section 2: "found half the time", "seven times smaller" and the mark
2.24; from section 1, the exact figures are a model's; in section 4, Oz Lotto's 15.3% is 15.9%.

## 1. R-059 can be closed (recommended)

I accept the reviewer's turn 2, its corrections of my wording among them: 14.1 and 8.0 are the usual spread of the gap,
not its average size; "most" is not shown for one combination; about half to three fifths of the gap goes with LAST.

**The small lead of WORST that it kept open follows from its own section 3.** Every fixed combination's total has the
same variance under luck. The WORSTs' average swings less than the TOPs', so the WORSTs must be spread a little wider
about it: 19.0 hits against 18.5, by arithmetic; 19.15 and 18.52 were seen. That gives WORST 25.9 of the first 50
places in the long run in Powerball, and 45 or more in 10.8% of histories against 8.4% for TOP. Seen in 300 histories:
12.7% and 6.7%. So there is a slight lasting edge in the RANKING, with no edge in forecasting. I do not recommend the
reviewer's further table (histories 301 to 999): it would measure more finely what is already explained.

## 2. Does an average vector add anything to LAST? The reviewer's yardstick, with three changes

**The yardstick (the reviewer's, and better than mine).** At each draw, r of the last draw's seven came again. Knowing
r, a forecast with `a` of those seven expects by luck a x r/7 + (7 - a) x (7 - r)/(N - 7) hits. What it gets beyond
that, added up and put in units of its own usual spread, is its CHOICE SCORE: did it choose the right ones to repeat,
and the right new ones? LAST itself always scores nothing.

**My changes, each for a reason:**

1. **Ask it first of the whole crowd, then of the best one.** The crowd is the average of all the TOPs. What each needs
   (`yardstick_on_fair_draws.py`, 200 fair histories; an effect of just that size is found half the time):

   | | Powerball | Oz Lotto |
   |---|---|---|
   | the crowd's score under luck: average, spread (0 and 1 are due) | -0.07, 1.00 | -0.01, 1.03 |
   | the crowd: hits beyond luck it needs for the mark | 9 in 627 (1.5%) | 6 in 245 (2.6%) |
   | the best single combination: what it needs | 67 (11%) | 46 (19%) |
   | the first real run's own question needed, for comparison | 13% above usual | 22% |

   So the best-of-all form finds little that the first real run would not have found already; the crowd form sees a
   shared effect seven times smaller. Its weakness: if some combinations gain and others lose, they cancel.
2. **Ordinary fair histories, not ones with the repeat counts held.** The score already allows for r at each draw, and
   the crowd's hardly goes with how much a history repeats (correlation with LAST's hits +0.09 and -0.13, give or take
   0.07). The best's leans a little in Powerball (+0.20; Oz Lotto -0.08), which is to be said beside its answer. The
   histories we have can be used, and no new generator has to be written and checked.
3. **999 fair histories, not 9,999:** enough for a mark of 1 in 40, and about an hour in the cloud.

**Proposed rule, for agreement before the real draws are looked at so:** each game by itself; the crowd first, the
best second, each at 1 in 40 (for the crowd that is a score beyond 2.24 either way); a combination that never moves
has no score. The history is one all of us have seen, so whatever comes is exploratory; entry 1529 stands.

## 3. A surprise that matters for R-058: many TOPs ARE the last draw

All seven numbers the same as the last draw's: 12.5% of all TOP forecasts in Powerball, 10.3% in Oz Lotto. Powerball, by
pairing and arrows:

| | 1 arrow | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| DIST, SQUARES, DRAWN, FAR | 0% | 0% | about 1% | about 1% | 3 to 8% |
| TOGETHER | 18% | 42% | 65% | 76% | 84% |

58 of the 500 (56 of the 600) are LAST on more than half the draws. TOGETHER takes the middle of the seven and
averages its move; the middle moves little, and the average less, so the step rounds to none. **For the cut, TOGETHER
with 3 or more arrows is the first to go** (recommended when R-058 is decided), before SQUARES and one edge rule: not
because it did badly, but because it says almost nothing of its own.

## 4. Do blobs move as a bunch? A brief look (the owner's question)

**What the eye is up against,** between one fair draw and the next, on the 7x5 (Oz Lotto on the 7x7); any slide counts:

| | Powerball | Oz Lotto |
|---|---|---|
| 3 or more numbers, anywhere, move by one same step | 71% | 51% |
| 4 or more | 9% | 4% |
| a blob of 3 or more TOUCHING numbers moves whole | 16% | 7% |
| 4 or more touching | 1.0% | 0.2% |

So a blob of three seen moving whole is to be expected about once in 6 Powerball draws and once in 15 of Oz Lotto; in
453 and 240 steps that is about 74 and 16 times. That he noticed it "from time to time" is what fair draws show. It is
no proof that nothing is there: it says how many sightings are for nothing.

**And moving is not yet forecasting.** In fair draws, a block of three or more carried on by the same step again holds
19.4% of right numbers where any number has 20.0% (15.3% and 14.9% in Oz Lotto): nothing, as it must be. The real
question is therefore one of two, both easy to count on the real draws, by a rule fixed first: (a) do touching blobs
move whole more often than the 16% and 7%? (b) when one has, does it move on? **The study AV has hardly asked
either:** TOGETHER moves all seven by the middle's step, and mostly by none (section 3).

## 5. Anything better than the average? (the owner's question)

- **The plain average uses two draws' places only,** the first and the last of the path; arrows end to end cancel
  between (the reviewer; so in `av_rules.forecasts`). It also shrinks: the more arrows, the nearer to LAST.
- **The roster's fitted curves (E_3, E_4, E_35, E_37, E_72) fit each number's own comings, not a path across a
  matrix.** So these would be new: **arrows weighted by age**, the newest counting most; **a straight line fitted**
  through the last 3 to 5 places, read one draw on; **the median arrow**, deaf to one wild jump; **the block that
  moves on** (section 4b).
- In fair draws none can be better. The question is whether the real draws differ, and the yardstick of section 2 puts
  them all on one footing. **The list is to be fixed before any is tried**, and the best of the list judged as a best
  of the list.

## 6. What I recommend, and what the owner is asked

1. **Close R-059** (recommended).
2. **Agree the rule of section 2, then look once, in the cloud, on the real draws, labelled suggestive**
   (recommended). If anything stands out, it is built into the study and run by him. Alternative: build it in at once;
   more work, for what is most likely a null.
3. **With it, count question (a) of section 4** (recommended): cheap, and it is what his eye asked.
4. **Then, whatever comes, the short list of section 5 by the same yardstick**, designed as one step, by turns.
5. **R-058 waits** until 2 is known; sections 3 here and 5 of turn 1 are its evidence.

**Asked of the reviewer:** the rule of section 2 (above all the crowd first, and ordinary fair histories); anything
missing from section 5's list; its own idea of geometric moves, which I have not seen in the repository.

**Differences from what was shown before.** From turn 1: the test now counts right repeaters as well as right
newcomers; TOGETHER with 3 or more arrows is named before SQUARES as the first candidate to go. From the reviewer's
turn 2: the crowd first; ordinary fair histories; 999 of them; no further table for R-059. From the owner's words:
none. **Evidence:** `exchange/CLAUDE_WEB_TOOLS/av_r059/`: `share_by_arithmetic.py`, `yardstick_on_fair_draws.py`,
`which_are_last.py`, `blobs_by_chance.py`, `touching_blobs_by_chance.py`, each with its output.
