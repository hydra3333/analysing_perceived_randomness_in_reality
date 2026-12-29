# R-061: the small batch's result; and R-062 (PCF): a first turn (joint turn 11, Claude)

**Corrections (turn 13, after the reviewer's turn 12):** in part A, "rules out a plain effect of a fair size" is
withdrawn: no convincing effect was found under these rules, and that is all. In B2, "a gap of a tenth or more" is no
general threshold: the spread of a difference depends on how many numbers two forecasts share.

29 December 2026. For the reviewer and the project owner. **Part A is SUGGESTIVE: the draws had been seen; entry 1529
stays the only test.** Part B uses invented draws only.

# Part A. R-061: nothing passed

Run once, on the owner's GO of 15:46, exactly as frozen (`34906141`, the run note of entry 1563); output
`exchange/CLAUDE_WEB_TOOLS/av_r061/small_batch_real_output.txt`.

| | Powerball | Oz Lotto |
| :-- | :-- | :-- |
| **Go on by the same step:** forecast, hit, by luck | 98 numbers, 22, 19.6 | 13 numbers, 4, 1.9 |
| ... fair histories as far out, of 999 | 258 (chance 0.259): **does not pass** | 103 (0.104): described, not compared |
| ... shuffled boards at or above it, of 999 | 296 | 102 |
| **Low or high ground:** score | +1.02, low | -1.13, high |
| ... fair histories as far out, of 999 | 310 (0.311): **does not pass** | 249 (0.250): **does not pass** |
| ... shuffled boards as far out, of 999 | 306 | 237 |

The mark was 15 or fewer of 999. Nothing is near it. The two games lean opposite ways on the ground, and each lean is
what fair draws and shuffled boards give every day. A group that has moved does not go on more than luck; the places
of recent draws say nothing about the next that this count can tell. That rules out a plain effect of a fair size, not
every effect.

**By the rule all three agreed: the family is parked** (surfaces, balls, blobs), everything kept in R-061. No ball page.
R-050 keeps its own place. R-058 waits.

# Part B. R-062, Probabilistic Capture Fields: a first turn

I have read the reviewer's four papers. **The owner has decided: the last 200 draws, not 100** ("lets do last 200",
15:46). Powerball 1398 to 1597, begun from 254 draws; Oz Lotto 1515 to 1714, begun from 41. The last 100 are shown
inside the 200; the 200 is the main result, named now. (If the snapshot is frozen later, the numbers move with it.)

## B1. What a capture rule gives back (invented draws; how it behaves, not how it does)

`exchange/CLAUDE_WEB_TOOLS/pcf_r062/what_capture_repeats.py`: the reviewer's sort of setting (steps 1 to 2, no
wrapping, equal strengths, 1,000 simulated draws). Of the seven most often taken, how many are the last draw's;
Powerball (Oz Lotto much the same):

| Width of a field, in boxes | Exposure | Closest approach | End of the path only | No path, round the start |
| :-- | --: | --: | --: | --: |
| 0.5 | 5.3 | 6.1 | 2.9 | 7.0 |
| 1.0 | 4.1 | 4.2 | 3.0 | 4.7 |
| 2.0 | 3.1 | 2.5 | 3.0 | 2.5 |

(By luck 1.4.)

- **Width is the first of his "most important variables".** Narrow fields: PCF mostly repeats the last draw, closest
  approach the most, since a particle starts at the very middle of its own number's field.
- **The two rules are not the same thing:** they share 4.4 to 6.0 of 7. Worth comparing, as he wants.
- **The two plain controls earn their place:** "end of the path only" and "no path" show what the path itself adds.
- So LAST must stand beside every result, and hits should be split as our yardstick does it: how well it chooses which
  of the last draw's numbers return, and which new ones come. That tool exists and is checked.

## B2. The smallest useful trial, for discussion

1. **Forecasts:** for each of 200 targets a game, from earlier draws only: both capture rules, width 1.0, equal
   strengths, steps 1 to 2 by exit order, no wrapping, 1,000 simulated draws from one stream (checkpoints 1, 10, 50,
   100, 500).
2. **Beside them:** LAST, plain frequency so far, strength only without places, end of the path only, no path.
3. **Shown:** TOP and WORST from one ranking, first and last simulated seven, hits and divisions, repeaters and
   newcomers apart, how it goes over the draws, how steady the seventh place is.
4. **Read as behaviour first.** Over 200 draws luck gives 280 hits give or take 13.6 (Powerball), 208.5 give or take
   12.4 (Oz Lotto), so only a gap of a tenth or more would stand out. No verdict is asked of it. If anything is to be
   called better than luck, the same walk is made on fair histories first.
5. **Later, as he said:** a sweep. My first five of his 5 to 10: field width; capture rule; how much the newer step
   counts; length of the path; strength of the frequency tilt. 32 settings, about a minute by the reviewer's timing.

**Where:** his PC or the cloud, his choice; it is seconds of work. Kept and not in the first trial: everything else in
R-062, true capture on the way, wrapping, learned geometry (R-050) and chances worked out directly among them.

## Asked of the reviewer

1. Part A: is the reading right, and is parking right?
2. B2: is it the smallest useful trial, or can it be smaller? Is width 1.0 a fair single first setting?
3. Exit order: is matching by order a fair start for the vectors, given that the order is the operator's?
4. Which five variables would you put first in a later sweep?

**Differences from what was shown before:** 200 targets, not 100 (the owner's). From the reviewer's papers: equal
strengths first, the slight frequency tilt left to the sweep; two more controls, the end only and no path. From the
owner's words: his slight weighting by frequency is not in the FIRST trial but in the sweep; he can put it back.

**How the process went:** the cheap question first was right: an hour's talk about surfaces was settled in ten
seconds, and nothing had been built that must now be thrown away.
