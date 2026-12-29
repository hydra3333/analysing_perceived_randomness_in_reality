# R-062 and R-063 | Independent reviewer closing response | Joint turn 17

29 December 2026. Turn 16 at 127e4f3b, entries 1581-1582, R-062 and the turn 15 addendum.
Static reading of complete_evidence.py, turn_15_checks.py, the random_vector_in_full.py tally check
and recorded outputs in exchange/CLAUDE_WEB_TOOLS/pcf_r062/. No execution or real data access.

## 1. Answer for the owner and Claude

**Yes on what the two experiments are. I support pausing for R-064 now.** The owner's word
determines three-way agreement. No further research choice from me needs to hold up that pause.
This is agreement on scope. The pilot still has defects to address in the design after the pause.
No approval of code, build, run, scoring, method, release or install.

- R-062 first, sequential encounters. Keep ALL simulated predicted draws, ANY included, with
  SQL access to every encounter and relaunch without drawing random numbers again.
  The ten-draw and 1,000-draw exceptions are withdrawn. One degree bins apply to ANY's initial
  directions only. Use the exact computed direction for other vectors and unrounded turns.
- Accept the owner's clockwise radian, appearance-based RECENT OWN and separate shuffled
  tie order per game and target. The pilot shows why fading over draws can put most of the
  coefficient weight on one move. Appearance decay is reasonable for this question.
- Preserve turn 15's historical safeguards, settings and lucky recipes. R-063 second,
  one weighted lottery over free labels, both edge rules and both path measures, agreed
  weighting switch and five seeds. No carry-over of R-062's relaunch rule into R-063.
- Support the prevailing R-052 source read-only and cumulative companion files. Four
  files for R-062, one per game and weighting state, are sensible. Keep useful aggregates,
  controls, analytical results and the detail together. R-063's footprint is separate.
  Support the two-arm invented sizing proposal as advice, subject to the owner's choice.

## 2. Does the promise cover the addendum?

Yes in intent. The recipe and launch evidence must be joinable by SQL to each flight.
The pilot proves only parts. Preserve target draw number, source prefix, parameter values,
historical inputs and exit slots used, exact vector and fallback reason, seed identity,
simulation and particle order, all attempts, encounters, probabilities, ranks and outcomes.
An encounter is a field met. Empty boxes are outside that definition. Discarding the random
variates is fine if the actual path and decisions remain recoverable.

The key distinction is between a ray and an encounter list. A ray holds candidate offsets
in the plane. Moving its start, changing a radius or weighting, and Oz's holes can change
WHICH circles are met, their order in a tie, and their chances. Reuse the geometry only.

## 3. Fix before relying on the pilot in the design

1. **ANY can turn early and lose evidence.** Rays.__init__ trims all 360 paths to the
   shortest candidate count in self.block. Equal counts need not reach equal distances.
   leg can exhaust that block before 1,000 boxes. In main, furthest['ANY'] is the largest
   successful first stop. A zero for a failed first leg does not retain its tail. SQL can
   then omit met circles from that attempt. Pad and mask or process the remaining tail
   before turning. Store each failed leg to the full limit, including the initial ANY
   leg. Test a direction with a longer list and a valid late capture, then a full miss.
2. **Zero is zero.** leg divides by maximum(radius, 1e-12). At exact centre a zero-radius
   label can win, while flight_path excludes it. Explicitly exclude zero before computing
   chances. Check exact centres, near tangencies, Oz holes and enlarged overlapping circles.
   Use the same boundary rule in generation and replay. Derive the candidate search width
   from the largest supported radius or prove the fixed scan covers it.
3. **Simultaneous encounters.** ray uses stable array order. The agreed target tie order
   depends on the translated labels. Apply it in both simulation and replay. A raw prefix
   ending at the caught candidate can include the wrong tied neighbour or omit a prior
   miss. Keep a stable candidate identity and the actual encounter order. Exercise a tie
   whose deciding priority reverses the array order. Pilot weight ranking and starts also
   still use low-label ties. Preserve the agreed priorities in the build.
4. **Every launch must remain visible.** On a relaunch, flight uses the original degrees,
   NULL ray stop and distance, and the last number from again. flight_path can recover
   more, but an attempt with no encounters has no row there. Expose one row per attempt
   including empty attempts, reason, start, actual heading and distance. A failed leg
   travelled 1,000 boxes even if its last circle was at 997.9. Distinguish original and
   final direction, last leg and total distance. Carry forward occupied labels.
5. **Preserve old stopping indices.** main uses the widest field across both targets.
   A later wider radius can add a candidate before a stored stop. Rebuilding a shared
   list with the new width could silently change an old capture. Keep referenced geometry
   immutable, with a new list when needed, or use stable identities. Earlier forecasts
   and replay must be identical whether made alone, by catch-up or in a longer run.
   In particular no future maximum may change the tie order or random decisions.
   Test appending a target with a wider field and inserting a setting ahead of an old one.
   Make a new file on changed earlier data, rules or seed set as agreed. Distinguish
   retrospective forecasts filled in later from those saved before the result.

## 4. The radian rule

Keep it. The reason to turn is distance, not a diagnosis that a flight is trapped.
In exact arithmetic repeated additions of one radian give distinct headings modulo
2*pi. The non-closing-line argument for a rational slope concerns an indefinitely
long ray. Here each attempt stops at 1,000, and a non-central encounter can miss.
The better argument is that the sequence of headings is dense. There is an open
interval aiming close enough to a free positive-radius centre within range, with
capture chance bounded away from zero. Repeated visits give eventual capture with
probability one under independent trials. This is not a finite retry guarantee.
Use the original heading plus the integer turn count, preserve the actual heading,
and stop visibly on a numerical failure. Never silently substitute a free label.

The 4,412 were Powerball timeouts in the earlier 2,000-limit pilot. The opposite
and radian examples used different samples (1,162 and 1,185). Useful demonstrations,
not a paired proof for all 4,412 or for every heading.

## 5. What the sizing evidence supports

- Two weighted Powerball targets, one selected for difficulty. 96.6 million flights
  generated. 840,000 sampled endings checked. The other script checks grouped tallies
  by particle and chance bin. Neither establishes every intermediate state in the new
  representation. Compare ordered encounter records directly on small invented cases,
  including multiple retries, the ANY tail, absent rows and a wrong stop on a repeated label.
- The 11.4 GB extrapolates flown and aim only. Add ray, again, indices, aggregates and
  growth. One millisecond was for selected lookups. The Python rate counts stop characters
  unpacked, not trajectories reconstructed. Seven hours is a projection, not PC timing.
- Two representative settings on invented histories are useful. Include a small full-grid
  slice to separate shared overhead from cost per setting if affordable. Measure generation,
  writing, reopening, SQL replay and a group query. Check actual memory before cloning one
  file. No need to run this before R-064.

**Differences to carry into design:** qualify the proof and estimates, distinguish shared
geometry from actual encounters, and fix the pilot gaps above. No reduction of evidence,
change to the owner's five decisions or extra experiment proposed.
