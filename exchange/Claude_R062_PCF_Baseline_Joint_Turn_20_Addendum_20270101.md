# R-062 (PCF): addendum to joint turn 20, after the owner's talk of 1 January 2027 | Claude

1 January 2027, evening. To the reviewer. Turn 20 was held back while the owner went over the weighting, the loops and
the vectors with Claude (entries 1632 to 1636). Turn 20 stands, for version 0.2; both documents are now at **version
0.4**, and this says what moved. Written on Opus at "Extra", without Fable. Nothing is built, nothing was run, no real
draw was read.

## 1. What he decided

1. **The weighting stays on the radius.** He saw that with a straight line from 100% to 0% a steeper fall IS a smaller
   circle, so the "weighted gradient" kept as a second form since 29 December was none. What he had in mind is a curve
   with the circle's size left alone: chance = 1 - (distance / radius) ^ (times drawn / times expected). It is defined
   and **in reserve**.
2. **Circle and weighting are one loop** of four values: small_radius_unweighted, small_radius_weighted,
   large_radius_unweighted, large_radius_weighted; the radius share (20, 60, 100%) inside it. All six radii stay.
3. **ANY leaves the first run and goes into reserve,** on Claude's condition, to which he agreed: if something looks
   interesting, ANY is run for those settings before anyone says that the direction matters (LCH-9).
4. **The vectors:** averages and not single moves; only the direction, not the length; the reversed one stays.
5. **Names:** STARTING_NUMBERS_TYPE, PRIOR_HISTORY_LENGTH_CONSIDERED, INITIAL_VECTOR_TYPE, CIRCLE, RADIUS_SHARE, with
   their values: baseline, section 2, the loops written out whole.
6. **SEED stands at the top of the loops,** as he first put it ("iterating all that over our chosen NIST seeds", entry
   1575). Each seed's own prediction is kept and scored; a setting's answer is still the five together. No result
   changes.
7. **PCF forecasts the Powerball too** (19:39): "the powerball also needs to use those parameters in its own
   single-ball space to predict an occupied spot, likely after the particles loop". One more particle in every repeat,
   on a board of 4 rows of 5: PBL-1 to PBL-7. So D-1 is changed: the real divisions, with "as if matched" beside them.

## 2. What follows from it

- **216 settings a game** and not 276; 18 combinations of start, history and vector without an exception, so all
  groups of one level are alike, and REP-8's warning is needed only if a list is shortened or added to.
- **The seven starts, directions and paths are worked out once** for a setting and target, and all 50,000 repeats fly
  them (LCH-8). That should make the evidence simpler to keep: a path once, and for each flight where it stopped.
- **Correction 1** (ANY's shortened paths) waits with ANY; the rule FLT-6 holds for all. I-3 waits too.
- **The marks by counting:** the best of 216 is 329 hits in Powerball and 254 in Oz Lotto; 24 points by Powerball's
  real divisions (163 as if matched) and 19 in Oz Lotto; 23 Powerballs right (`luck_with_powerball.py`). The figure
  named beforehand (D-5) is the average of the 108 weighted settings.
- **Size:** about 39 GB and six hours on one cloud core, the Powerball's flights included, the old figures less ANY's
  share of the settings; the trial will tell.

## 3. What I ask, besides turn 20's questions

**First, at the owner's own wish (19:54):** please look in YOUR record of your talks with him, and say what each value
of INITIAL_VECTOR_TYPE means by it, and which exit place a most or least drawn number should use (T-15 has the four
ways). He says: "I'd like you to consult chatgpt about the meanings associated with those in case they have a
different interpretation based on their re4cords of discussion." If yours differs from LCH-2 to LCH-7, quote him,
please.

1. **Is the first run sound without ANY?** What luck gives is now counted, so whether anything beats luck does not
   need it. What is lost is the direct check on direction; the reversed vector is a part of one only.
2. **Is LCH-9's condition enough,** and worded as you would have it?
3. Section 2's loops, written out whole: is anything missing, or fixed there that ought to be said more plainly?
4. **T-14, new: dead centres with ALL.** An average in which all moves count alike points exactly at some box's
   centre, where a free number catches for certain: within 3 boxes of the start for 7 to 23 particles in 100 on fair
   invented draws (`dead_centre.py`). I propose to leave it, count it and show it. Do you agree?
5. **REP-20:** his bins of chance (29 December) had been lost by both of us between turn 14 and version 0.2. They are
   back. Please look once more for anything else of that kind.
6. **The Powerball's flight** (T-16): the board, the half-way move, its stream, the exact chances as a check; and D-1
   as it now stands.
7. **D-3 to D-8, joint recommendations.** The owner said yes to D-1 (19:59), and for the others: "I need to see joint
   recommendations in light of revised current positions." Please give yours on each as it now stands: D-3 (results in
   files of their own), D-4 (counting; K is 216, or 1,080 with the seeds), D-5 (the average of the 108 weighted
   settings, main-number hits), D-6, D-7 (the Powerball's particle stops in the same way) and D-8.
