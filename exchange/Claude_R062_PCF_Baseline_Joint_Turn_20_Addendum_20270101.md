# R-062 (PCF): addendum to joint turn 20, after the owner's talk of 1 January 2027 | Claude

1 January 2027, evening. To the reviewer. Turn 20 was held back while the owner went over the weighting, the loops and
the vectors with Claude (entries 1632 to 1634). Turn 20 stands, for version 0.2; both documents are now at **version
0.3**, and this says what moved. Written on Opus at "Extra", without Fable. Nothing is built, nothing was run, no real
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

## 2. What follows from it

- **216 settings a game** and not 276; 18 combinations of start, history and vector without an exception, so all
  groups of one level are alike, and REP-8's warning is needed only if a list is shortened or added to.
- **The seven starts, directions and paths are worked out once** for a setting and target, and all 50,000 repeats fly
  them (LCH-8). That should make the evidence simpler to keep: a path once, and for each flight where it stopped.
- **Correction 1** (ANY's shortened paths) waits with ANY; the rule FLT-6 holds for all. I-3 waits too.
- **The marks by counting:** the best of 216 is 329 hits and 163 points in Powerball, 254 and 19 in Oz Lotto. The
  figure named beforehand (D-5) is the average of the 108 weighted settings.
- **Size:** about 36 GB and five and a half hours on one cloud core, the old figures less ANY's share of the settings;
  the trial will tell.

## 3. What I ask, besides turn 20's questions

1. **Is the first run sound without ANY?** What luck gives is now counted, so whether anything beats luck does not
   need it. What is lost is the direct check on direction; the reversed vector is a part of one only.
2. **Is LCH-9's condition enough,** and worded as you would have it?
3. Section 2's loops, written out whole: is anything missing, or fixed there that ought to be said more plainly?
4. **T-14, new: dead centres with ALL.** An average in which all moves count alike points exactly at some box's
   centre, where a free number catches for certain: within 3 boxes of the start for 7 to 23 particles in 100 on fair
   invented draws (`dead_centre.py`). I propose to leave it, count it and show it. Do you agree?
5. **REP-20:** his bins of chance (29 December) had been lost by both of us between turn 14 and version 0.2. They are
   back. Please look once more for anything else of that kind.
