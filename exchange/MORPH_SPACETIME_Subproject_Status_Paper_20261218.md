# MORPH_SPACETIME sub-project: where it stands (18 December 2026, evening)

**What this is.** A status paper written by the Claude web chat at the project owner's request, "in case
something breaks". It describes the whole morph spacetime exploration as it stands: the ideas, what was settled,
what was measured, where every file is, and what is open. It is a record, not a specification. It authorises
nothing. Decision log entries 1279 to 1283 are the formal record; this paper gathers them in one place.

## 0. In short

- **A separate experiment.** Outside the installed system: no E number, no engine, release or fingerprint change.
  The existing programme is paused by the owner; its priorities items A, B and C (entries 1277 to 1279) wait.
- **MORPH_SPACETIME_POLAR_A: the owner's NO** (entry 1281), recorded as a within-chance null after a full look.
- **MORPH_SPACETIME_MATRIX_A: brief limited modelling done** (entry 1283): 99 arms on 12 layouts; nothing is
  distinguishable from chance on the real draws, and the arms do see spatial memory in invented worlds that have
  it. The owner has not yet given his verdict on MATRIX_A.
- **The physical-analogue idea** (Navier-Stokes and the like): the reviewer's desk research says park it.
- **Retained, not lost:** coordinates from each number's history, LEARNED_RELATIONAL_GEOMETRY, places by rank,
  true transposes, wrap-around variants, the other barrels.
- **Everything measured has its script and printed output** in `exchange/CLAUDE_WEB_TOOLS/morph_spacetime/`
  (rule 1257). All of it is author-executed by Claude; the reviewer has not rerun any of it yet.

## 1. Standing rules of this sub-project

- The owner's own copies of the accepted results files were attached in the chat (Powerball through draw 1596,
  Oz Lotto through 1713). **They are never committed.** Anything worked out from real draws is **suggestive**.
- The provers leave the **latest ten draws unread** (Oz Lotto: 1474 to 1703 read).
- Oz Lotto main numbers only; supplementary numbers are used for the prize division alone.
- The draw number is the only time axis. No lottery website, no results search.
- Every arm is also run on **invented fair histories**, so each real figure sits beside what chance gives; and
  when many arms are tried, the best is read against the best that chance gives over that many arms.

## 2. The idea, and the mechanics the owner settled (entry 1280)

Each draw is a timeslice. Its numbers become points on a plane. Points are linked from one draw to the next;
a curve is fitted to each path and read one draw ahead; where it meets the next timeslice is translated into a
number. The owner settled, step by step:

1. Coordinates come from the actual draw.
2. Each draw's actual points are linked to the previous draw's actual points (two ways: "A", closest pair first,
   which is the owner's bumping; "B", least total squared distance).
3. Curves are fitted through actual points only and read one draw ahead.
4. Each intersection is named as a number (through probability maps with bumping, or directly where a number's
   place is known).
5. **A prediction is scored against the draw it predicted and used for nothing else.**
6. Maps and every other state are updated only from actual numbers at their actual places; the maps start flat
   and each actual draw is added once.

## 3. MORPH_SPACETIME_POLAR_A

### 3.1 The coordinate rules that were considered

- **Near/far (the original):** radius = value gap to the nearest companion; angle = value gap to the farthest
  companion. Blind to the draw's place.
- **Drawn position alone:** radius always 1; angle fixed by position. Every draw gives the same points.
- **The owner's drawn-order rule:** radius = value gap to the next number drawn (the 7th wraps to the 1st);
  angle = value gap to the opposite number in the drawn order (1st-7th, 2nd-6th, 3rd-5th); the 4th drawn takes
  its angle from its own value. The points move and it reads the order; still blind to place.
- **Own value:** radius = gap to the next drawn; angle = the number's own value. Keeps the number, but is not
  what the owner is after (he wants positions that are not the number's value).
- **History-based (Claude's):** angle = draws since the number last appeared; radius = its previous wait. Every
  number has a place before the draw; it uses timing information, as the owner noted.

The owner treated the drawn-order rule and the history-based rule as two separate experiments.

### 3.2 What was found

- **Place-blindness** (Claude's assessment, entry 1279). Coordinates made of gaps within a draw do not change
  when the whole draw slides along the number line, and a hit needs the exact number. On invented draws the maps,
  given the next draw's true points, named 1.24 of 7 (chance 1.04); an exact decoder knowing the whole next shape
  would average 1.9.
- **Maps alone are a weak translator** (real Oz Lotto draws; fair baseline beside): 1.12 of 7 under the
  history-based rule, 1.22 under the drawn-order rule. Where every number's place is known before the draw
  (history-based), naming by the known place gets 6.29 of 7.
- **Re-seeding the maps does not train them.** Starting again at the first draw with the finished maps leaves
  every hill identical (to 1e-16) and only halves the flat start's share. Re-seeded maps name more numbers
  (1.53; 2.23 under the drawn-order rule), but invented fair histories gain the same (1.49; 2.21): the maps
  recognise draws they already hold. A fading factor keeps the maps moving but names no better.
- **Flattening.** Under the drawn-order rule a number's map spreads from 9 to 17 per cent of the half-disk over
  the history; under the history-based rule it stays at 9.
- **The sea** (all maps overlaid, the leading number at each point; `sea_picture.png`): not flat under either
  rule. Under the drawn-order rule the strong rim belongs to the end numbers (1, 2, 3, 45, 46, 47), which is
  arithmetic; under the history-based rule half the plane is never used and the strong islands are rare places
  where one number once sat. The sea is strong where few points land and weak where most land.
- **The whole chain** (history-based rule; 190 predictions; 200 fair histories). The curves' intersections miss
  the actual next points by more than seven places picked at random (squared miss 80 to 241 against 68). Mean
  matches 0.99 to 1.20; worst 0; best 4 (5 once for "repeat the last draw"). The best of 14 arms sat +2.2
  spreads above its fair mean, where the best of 14 in a fair history sits +1.5 on average. Within chance.
- **Coverage.** Every number of every barrel has been drawn; all had appeared twice by the 28th (Powerball main),
  88th (Powerball barrel) and 36th (Oz Lotto) draw on file.

### 3.3 The owner's decision

"let's call a NO to MORPH_SPACETIME_POLAR_A. Well worth exploring and getting effectively the "within chance"
null results !" (17:40, entry 1281).

## 4. Chance yardsticks (Oz Lotto, one ticket of seven; exact)

Mean matches a draw 49/47 = 1.043. Matched 0: 29.6 per cent; 1: 42.7; 2: 22.0; 3: 5.1; 4: 0.55 (1 draw in 182);
5: 1 in 3,840. Any prize: 1 draw in 50 (division 7: 1 in 71; division 6: 1 in 182; higher: 1 in 4,497 and up).
A fair history's mean over about 190 draws wanders about 0.065 either side of 1.043: that is one "spread".

## 5. MORPH_SPACETIME_MATRIX_A

### 5.1 Definition (the owner's)

Numbers 1 to 47 are filled row by row, left to right, into the smallest rectangle that holds them, no row or
column removable. Thirteen shapes (rows x columns): 1x47, 2x24, 3x16, 4x12, 5x10, 6x8, 7x7, 8x6, 10x5, 12x4,
16x3, 24x2, 47x1. The two lines are the same, so **12 distinct layouts**. Filled row by row, a pair such as 2x24
and 24x2 is not a transpose. Each layout is stacked over the draws as on/off frames, seven ticked cells a draw.
A layout changes only where cells sit; an arm that uses only which numbers are ticked is the same on every
layout and is run once. No wrap-around.

### 5.2 The arms (settings fixed beforehand; the owner's choices of 19:01)

- **CURVE (48 arms):** link ticked cells frame to frame (A or B); extend each path by a line through the last
  two points (LINE2) or a least-squares line through the last four (LINE4); name the nearest free cell.
- **HEAT (12):** each tick adds heat to its cell; heat spreads to side neighbours (0.2 a step, nothing leaks at
  the edges) and fades (x 0.9) each draw; the seven hottest cells.
- **FADING (1):** the same with no spreading (the same on every layout).
- **LOCAL4 (12) and LOCAL8 (11):** the learned local rule (the NL-means block, "C"). A cell's own last three
  states are matched exactly; its side (4) or all (8) neighbours' states over those draws are matched softly
  (weight 2^-differences), only against cells with the same set of neighbours; score = the weighted share of
  look-alikes ticked next, less the plain share; the seven highest. (On 1x47 the two are the same arm.)
- **CENTRE (12):** shift the last draw's seven cells by the centre of mass's last movement; nearest free cells.
- **ANALOG (1):** whole-frame "chaos theory" analogues (the same on every layout): earlier moments weighted by
  the numbers they share with the last two frames; what followed them. A plain rule, not E_45's exact one.
- **FREQ, LAST (2):** the seven most drawn so far; repeat the last draw ("stay put" on a fixed grid is LAST).

99 arms in all. The owner chose: both LOCAL4 and LOCAL8; like-with-like at the edges; the centre-of-mass shift;
the analogue arm run anyway; one drifting world on 7x7. Claude added the reviewer's exclusion-walk world.

### 5.3 Results (`prover_matrix_a_output_20261218.txt`; 189 predictions, draws 1515 to 1703; 200 fair histories)

| Kind | Arms | Means on real draws | Best arm, in spreads | Lowest |
|---|---|---|---|---|
| CURVE LINE2 | 24 | 1.011 to 1.233 | 24x2 linking B, +3.0 | -0.4 |
| CURVE LINE4 | 24 | 0.915 to 1.106 | 4x12 linking A, +1.0 | -2.0 |
| HEAT | 12 | 1.026 to 1.111 | 10x5, +1.0 | -0.2 |
| LOCAL4 | 12 | 0.905 to 1.148 | 8x6, +1.7 | -2.2 |
| LOCAL8 | 11 | 0.931 to 1.111 | 6x8, +1.1 | -1.5 |
| CENTRE | 12 | 0.963 to 1.122 | 3x16, +1.1 | -1.3 |
| FADING, ANALOG, FREQ, LAST | 4 | 1.016, 1.037, 1.074, 1.074 | -0.4, 0.0, +0.7, +0.5 | |

- **The best of all 99 arms** sat +2.96 spreads above its fair mean. In fair histories the best of the 99 sits
  at +2.29 (middle value) and reaches +2.96 or more in 12 per cent of histories. **Within chance.**
- The lowest arm sat at -2.18; the lowest of a fair history sits at -2.29 (middle value). Also within chance.
- **The arms can see memory when it exists** (20 invented histories each, 7x7 layout; fair is 1.043):

| Arm (7x7) | Drifting world | Exclusion-walk world |
|---|---|---|
| CURVE LINE2, linking B | 2.71 | 2.37 |
| HEAT | 1.24 | 2.84 |
| CENTRE | 1.51 | 2.92 |
| LOCAL4 / LOCAL8 | 1.67 / 1.77 | 2.07 / 2.02 |
| LAST | 1.19 | 3.06 |
| FREQ | 1.28 | 1.26 |

  So the null on real draws is not because the arms are blind. (In the exclusion world the cells barely move
  between draws, so "repeat the last draw" is the best arm there; the heat map adds nothing over it.)

### 5.4 Reading

MATRIX_A keeps each number's identity (a fixed cell), so it does not have POLAR_A's translation weakness; its
arms work on invented worlds. On the real draws nothing stands out from chance, as the owner expected. The
owner's verdict on MATRIX_A is open.

## 6. The physical-analogue idea (the reviewer's desk research)

`exchange/ChatGPT_Morph_Physical_Analogue_Research_20261218.md` (`74e982c`): a Navier-Stokes cavity, a stirred
vessel, a granular tumbler and exclusion diffusion were considered. Verdict: **park physical-parameter transfer**
as a forecasting proposal; none has both known parameters and an evidenced mapping from draw to draw (the
machine's mixing is real chaos but the rack is reloaded each draw). The symmetric exclusion walk is the closest
mathematical analogue and was used here only as an invented sanity-check world.

## 7. Retained, not yet tried

- LEARNED_RELATIONAL_GEOMETRY (a learnt 2D layout of the numbers; the owner's favoured separate lead).
- Places by rank among the 47 instead of raw waits (spreads the history-based plane evenly).
- True transposes of the matrices; wrap-around variants (1x47 with wrap is the ring of "C").
- Powerball main barrel and Powerball barrel (one ball: one path).
- The physical-analogue idea, if real measurements of an apparatus ever existed.

## 8. Evidence index (`exchange/CLAUDE_WEB_TOOLS/morph_spacetime/`)

Each script has its printed output beside it, named `<script>_output_20261218.txt`:

- `scratch_morph_assessment.py`: invented draws only; the assessment's checks on POLAR_A.
- `count_coverage.py`: has every number been drawn; edge cases for history-based coordinates.
- `prover_map_evolution.py` (two outputs: the history-based rule, and `..._order_output_...` for the drawn-order
  rule): how the maps evolve; re-seeding; fading; flatness.
- `sea_picture.py` (output and `sea_picture.png`): the overlay of all maps.
- `chance_table.py`: exact chance for one Oz Lotto ticket.
- `prover_chain.py`: the whole POLAR chain on the history-based rule.
- `prover_matrix_a.py`: MATRIX_A: 99 arms, the fair baseline, two planted worlds.

To rerun a real-data prover: `python -I -B <script> <the owner's OZLOTTO_results_master.csv>` (numpy needed; the
first lines of each script give its other arguments). `count_coverage.py` takes the Powerball file, then the Oz
Lotto file. `scratch_morph_assessment.py` and `chance_table.py` need no draw file.

Papers: Claude's assessment `exchange/Claude_MORPHED_SPACETIME_GEOMETRY_PROBABILITY_MAPS_Assessment_20261218.md`;
the reviewer's `exchange/Morph_Spacetime_Evolving_Discussion_20261218.md`, its subproject proposal and algorithm
outline, `exchange/ChatGPT_MORPH_SPACETIME_MATRIX_A_Groundwork_Reply_20261218.md` (`81df7e6`) and the analogue
research above; the reviewer's demonstration under `exchange/CHATGPT_WEB_TOOLS/morph_spacetime/`.

## 9. If a chat is lost

Read, in order: this paper; decision log entries 1279 to 1283; reminder R-049 in `exchange/OWNER_REMINDERS.md`;
`exchange/CONTINUITY_NOW.md`. For the reviewer: its handover H-2 v116
(`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v116_20261218.md`). Claude's handover H-1 v118 covers entries to 1266
only; H-1 v119 is owed and this paper stands in for the morph part until it is written.

## 10. Open, for the owner

**Update, 19:49 (entry 1284):** the owner recorded MATRIX_A as a within-chance null and HALTED the morph
spacetime lines of enquiry. Learned relational geometry is on the leads list as reminder R-050. The items
below were open before that and are kept as written.


1. His verdict on MATRIX_A (Claude's recommendation: record it, like POLAR_A, as a within-chance null).
2. Whether to try any retained idea of section 7, or to return to the paused programme (A, B and C).
3. The reviewer has not yet seen the MATRIX_A results or rerun any prover.

## 11. How the process went

Working a step at a time with small provers turned each of the owner's questions into something measured within
minutes, and the invented fair histories kept every real figure honest. The one thing to watch is the number of
arms: 99 here, so only the best-of-many reading means anything.
