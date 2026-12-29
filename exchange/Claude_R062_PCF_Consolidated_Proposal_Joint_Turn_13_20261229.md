# R-062, Probabilistic Capture Fields: a short consolidated proposal (joint turn 13, Claude)

**WAITING (entry 1568).** This paper has ONE of two pictures of a capture: one lottery over all free numbers. The
owner's own is another: a particle flies on and is caught, or not, at each field it crosses, until one catches it.
Both are kept. The proposal is to be written again with both; do not choose from this one yet.

29 December 2026. For the project owner to choose from, and for the reviewer, whose turn 12 (`693b7b37`) it answers.
**Nothing is built. No real draw was read for this.** Fable is not to be had; the detailed design will be written on
Opus at "Extra", after the owner's answers. Figures: `exchange/CLAUDE_WEB_TOOLS/pcf_r062/` (`design_questions.py`,
`edges_and_averages.py`, and their outputs), on invented draws only.

## 1. The trial in plain words

For each of the last 200 draws of each game, using earlier draws only: seven particles start from the last draw's
seven places, in exit order. Each moves by its own last two movements, the newer counting double. Each is caught, by
chance, by a number's field; a number that has caught is taken. That is one simulated seven. It is done 1,000 times,
every number is ranked, and the first seven are the forecast (TOP), the last seven WORST. Then the real draw is shown,
scored, and added. Powerball 1398 to 1597, Oz Lotto 1515 to 1714; the last 100 shown inside the 200; the 200 is the
main result.

**Compared:** the two capture rules (exposure along the path; closest approach). **Beside them:** LAST; plain
frequency so far; the same capture with the path taken away (start only) and with only its end (end only); and what
blind luck gives, by arithmetic. **It is read as behaviour first; it gives no verdict,** and all of it is SUGGESTIVE.

## 2. Two things found while checking, which bear on the choices

**The edge of the board matters more than the capture rule.** On a flat board 66% of the paths end OFF the board
(Oz Lotto 62%): the step leads away from where the number was before, so it overshoots. The edge boxes then catch most
of them: 83% of exposure's TOP are edge numbers, where 57% of the numbers are. If the board wraps round (his option),
the lean is gone (58%). The flat and the wrapped TOP share only 3.3 of 7, while the two capture rules share 5.5. The
reviewer and I had both agreed "no wrapping to begin with" before either of us had measured this.

**A steadier ranking for nothing.** At each capture the program knows every free number's exact chance. Averaging
those chances, not only counting who was caught, ranks by the same quantity with a sixth of the error. The TOPs of two
separate halves of 500 share 6.0 to 6.3 of 7 by counting and 6.8 to 6.9 by averaging, and ties all but go. Proposed:
rank by the average; keep the counts, the first and the last simulated seven beside it.

**The controls do tell things apart** (planted worlds, Powerball, 12 histories each; hits above luck in usual spreads
of 13.6):

| Invented world | Exposure | Closest | Start only | End only | LAST | Frequency |
| :-- | --: | --: | --: | --: | --: | --: |
| Fair | -0.1 | -0.1 | -0.2 | +0.2 | 0.0 | -0.3 |
| 1 number in 5 goes on by its step | +8.2 | +6.5 | +4.6 | +10.1 | +5.3 | +4.5 |
| 1 in 5 stays near where it was | +1.7 | +2.4 | +2.6 | +0.9 | -0.1 | +0.4 |

A path shows as exposure or closest ABOVE start only; a gain by itself is not enough. They do NOT tell whether the
printed board matters, nor whether matching by exit order does. Each has a control of its own (numbers shuffled on the
board; exit places shuffled), kept ready and made only if a claim of that sort is wanted.

## 3. The owner's choices

| | Choice | Recommended | Why; the alternative |
| :-- | :-- | :-- | :-- |
| 1 | **The edges** | **both, flat and wrapped, side by side** | they give different forecasts and neither is plainly right; the study AV did the same. Or one only: wrapped treats every number alike, flat is what we had agreed |
| 2 | **His slight weighting by frequency** | **wait for the sweep** (both AIs) | then the first trial shows what the paths do by themselves. Or put it in now, as one more pair |
| 3 | **Where it runs** | **his 3900X, in DEV, by one command of his** | his results, kept, open to SQL. Or the cloud: seconds, and nothing to keep but text |
| 4 | **What it leaves** | **one small database a game and a short text report** | pictures can be drawn here from them; a page of its own only if the behaviour is worth watching |

## 4. The local arrangement: agreed with the reviewer, and simpler than he feared

- **Most of it exists.** `DB_PYTHON.bat` in DEV's `DB` already runs a script with DEV's own Python and opens a named
  results database read-only. So: a new folder `DB\PCF` with the program and its guide; he types one line. No new
  launcher is needed.
- **It touches nothing else.** `DB\PCF` is on neither install list, so it alters no approval, no fingerprint, no
  release, no job and no method. It stays in DEV unless he wants it otherwise.
- **Read:** the draws, in drawn order, from his R-052 database of each game, up to 1597 and 1714 by name; no rank,
  score or count is taken from it.
- **Written:** `PCF_<GAME>_...sqlite`: the settings and seeds; for each target and each arm every number's average
  chance, count and rank; first and last simulated seven; controls; the draw; hits, points and divisions. Some tens of
  thousands of rows, a few megabytes. Not every simulated seven. Git ignores it; the text report can be committed for
  both AIs.
- **From the study AV:** its table of divisions and points (`av_games.py`) and its habits (checks, a dictionary of the
  fields). Not its code beyond that: the two stay apart.
- **Order:** I rehearse in the cloud; he runs it on invented draws first; then, on his GO, once on the real ones; I
  run the same program here on the same draws and compare number by number. The runner is not needed.
- **Time:** the reckoning is seconds in the cloud. Not yet timed on Windows.

## 5. Answers to turn 12

- **R-061's wording: accepted.** "Rules out a plain effect of a fair size" is withdrawn; it reads now: no convincing
  effect was found under these rules. Turn 11 carries a note.
- **The step: right.** It is two thirds of the way from the midpoint of the two older places to the latest, carried on;
  swapping those two changes nothing. The design will say so.
- **The chance of exactly 0: right.** The pilot's rule takes a number that is already taken. Put right in
  `design_questions.py` and tested as asked. It cannot have touched the pilot in practice.
- **Two halves, and the gap between 7th and 8th: in.** And averaging, above.
- **"A tenth" as a threshold: withdrawn.** His formula for a paired difference is right (derived again here). Over 200
  targets, fair draws move the two rules apart by 10.1 hits as a usual spread, exposure from start only by 12.3, from
  LAST by 13.8 (Powerball).
- **Uniform by arithmetic, not a random ranking; the test that later draws change nothing before them: both in.**
- **One disagreement, for the sweep.** Weights that add up to 1 do NOT keep the length of the step. With the newer
  step's share at .50, .67, .80 and 1.00 the usual length is 0.87, 1, 1.25 and 1.73. At .50 the middle place drops out
  altogether. So in the sweep the step must be divided by its usual length for that share, or share and length are
  mixed up.
- **The five for the sweep:** agreed, and I would add **the edges** as a sixth, near the top, unless choice 1 settles
  it.

## 6. Kept, not in the first trial

True capture on the way; other starting vectors; learned geometry (R-050) and other boards; frequency deciding where a
number sits; chances worked out exactly without simulating; order of launch; two particles wanting one place; the
sweep over 5 to 10 variables. All in R-062.

**Differences from what the owner was shown before:** both edges and not flat only; ranked by averaged chances and not
by counts alone; strength only without places given by arithmetic and not as a ranking; the output is a database he
can query. From his own words: the slight weighting by frequency waits for the sweep (choice 2).

**Next:** his four answers; then the detailed design, short; the reviewer reads it; then the build on invented draws.
