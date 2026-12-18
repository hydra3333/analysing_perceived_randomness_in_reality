# MORPHED_SPACETIME_GEOMETRY_PROBABILITY_MAPS: Claude's independent assessment (18 December 2026)

**What this is.** My independent advice on the project owner's MORPH_SPACETIME_POLAR_A proposal, as asked in
`exchange/MORPHED_SPACETIME_GEOMETRY_PROBABILITY_MAPS_Claude_Assessment_Brief_v0_2_20261218.md` (`8130628`).
Advice only: it specifies nothing, builds nothing and authorises nothing. No E number. The existing programme
stays paused.

**What I read and ran.** The brief, the evolving discussion (all 19 sections), the subproject proposal, the
algorithm outline, and the four-draw demonstration's script, output and picture. I reran the demonstration: its
output is identical apart from the Python version line, and its picture is byte-identical. I then wrote a scratch
check on **invented draws only**: `exchange/CLAUDE_WEB_TOOLS/morph_spacetime/scratch_morph_assessment.py`, with
its printed output beside it. It rebuilds the demonstration's geometry, matchings, maps and weights, checks that
it reproduces the demonstration's printed figures, and adds the proposal's decoder. Nothing in it was tuned. Every
figure below comes from that output. It is my own execution, not yet checked by the reviewer. No real draw was
read.

## 0. In short, for the owner

- **The mechanics are sound.** Both matchings, the maps and the decoder do what the papers say. The demonstration
  reproduces exactly.
- **The idea of following a draw's points through time is new here.** No installed family links the points of
  one draw to the points of the next and asks whether they move. That part deserves a small experiment.
- **POLAR_A as drawn is not a workable instrument, and the reason is structural.** The near/far plane records
  each number's
  distances to its companions. Slide a whole draw along the number line and every point stays exactly where it
  was. So the plane shows a draw's **shape** and nothing of its **place**. A hit needs the exact number, which is
  place. The 47 maps are asked to put the place back, and they can do so only faintly.
- **Measured.** Give the maps the next draw's true points, a perfect forecast, and they return 1.24 of its 7
  numbers on average (chance is 1.04). An exact decoder that knew the whole next shape would average 1.9. In an
  invented world where nine in ten of the numbers step steadily along the line every draw, the polar arms score
  1.12 to 1.13; a plain arm that follows the sorted numbers along the line scores 4.12.
- **A geometry either keeps the number or drops it.** If it keeps it, the maps have nothing to add: the nearest
  number is the answer. If it drops it, the maps cannot get it back. The maps earn their place only where the
  geometry is truly hidden and has to be learnt, which is your separate learned-geometry lead.
- **Recommended.** Park POLAR_A's near/far plane and maps, with this reason recorded. Keep the morph idea and try
  it where the number is kept: the plain number line first, which is MATRIX_A's 1-by-47 member. A small standalone
  experiment, invented draws only at first (section 8).
- **Training.** Your retrospective training is valid as you and ChatGPT define it. It has a price and one trap
  (section 6): the mature maps contain the answer's own hills, which by itself lifted the score from 1.34 to 1.67
  in my check. Repeated passes add nothing but memory of the past. A ten-draw holdout cannot decide anything.
  Train on invented worlds, freeze, then run real history once, forwards.
- **Cost is not an issue.** A whole 240-draw history rebuilds in well under a second. No snapshots, saved maps or
  catch-up machinery are needed: rebuild from the history every time.
- **Honest expectation: chance,** for any form of this.

## 1. What the seven paths are

- **Paths are roles, not objects.** A ball keeps its number from draw to draw, so nothing physical moves from
  "17" to "27". A path joins the point playing a similar part in each draw (the isolated one, one of a close
  pair). That is a fair thing to study, but it is a series of roles.
- **Under fair draws the links are arbitrary.** Tracking means something when points move less between frames
  than the distance between neighbours. Here the matched step averages 3.0 to 3.1 units against 1.6 between
  neighbours within a draw. The two matchings chose the same seven links in 0.8 per cent of fair transitions. So
  on fair draws which path a point joins is decided by the matching rule, not by the draws.
- **Extending the paths makes the forecast worse, as theory says.** On fair draws the squared miss a point was
  13 for a path's own average position, 17 for "stay where you are", and 43 to 49 for a straight line through
  the last two points. A straight line doubles the last random step. It also put 18 to 19 per cent of projected
  points outside the half-disk.
- **Agreed with ChatGPT:** smooth-looking tracks are made by the matching and are not evidence. Under fair draws
  any seven numbers chosen from the past average 49/47 hits. Every forecasting arm in my check did on fair
  worlds: 1.03 to 1.04 against 1.043, the furthest 2.3 standard errors off, unremarkable among 36 such cells.

## 2. The near/far geometry

Four facts, each measured on 20,000 invented fair draws or exact by argument.

1. **It is blind to place** (exact). Both coordinates are differences within the draw. ChatGPT noted this
   (discussion 8.3); its consequence is larger than the papers allow, because place is what a hit needs.
2. **The angle is mostly arithmetic.** The label alone fixes 62.5 per cent of the variance of "far", because a
   draw's lowest and highest numbers usually sit near the ends of the line. Folding the line about its middle
   fixes the same 62.5 per cent: the plane cannot tell j from 48 - j at all (exact, by mirror symmetry). So the
   maps mostly relearn, slowly and with blur, a subtraction that is known exactly.
3. **Close numbers collapse onto the origin.** 24 per cent of points have near = 1 and 43 per cent have near of
   2 or less. At near = 1 the whole half turn is an arc 3 units long, and one kernel width covers 22 label steps.
   The angle is readable only for isolated numbers.
4. **The radius says almost nothing about the label** (5 per cent of its variance).

The half turn itself is fine, the unit time step changes nothing (as the papers say), and rounding costs to
1e-9 is a workable tie rule. If a polar picture is wanted later, a plain (near, far) grid would avoid fact 3
with whole-number costs, but not facts 1 and 2. I do not recommend spending on it.

## 3. The two matchings

- **Both are correct.** The prototype's competitive result is stable and its global result is the true minimum
  under its rounded costs.
- **A simplification.** When both sides rank by the same cost table, the competitive result is simply "closest
  remaining pair first": identical in 100 per cent of the transitions I checked. One short sort replaces the
  proposal queue and gives the same answer whatever the order of proposals. By the same argument the proposed
  decoder is "highest remaining score first" (not separately run). So one small shared function serves both.
- **On a line, the global matching needs no search:** for squared distance it is "lowest to lowest, next to
  next". The 5,040-way search remains a handy check.
- **No tensors.** Plain arrays are enough. Everything here is seven points at a time.

## 4. Curves

If curves are tried, keep to three rules and no more: stay put (which is the control), a straight line through
the last two points (your picture), and a least-squares line through the last four (steadier). No higher orders.

**One correction to the proposed diagnostics (proposal 5C, item 1).** Measuring a projection's miss against the
*matched* next points flatters "stay put", because the matching is chosen to make exactly that distance small.
Pair the seven projected points with the seven actual points afresh, by least total distance, for every rule
alike. My figures in section 1 are measured that way.

## 5. The maps, the frequency weight and the decoder

- **The maps are well made** as density estimates: positive everywhere, one unit of mass a label, several hills
  allowed, frequency kept apart in its own gentle weight. I have no quarrel with the construction.
- **What they can hold is small.** In this plane a label's map can show only which roles that number has tended
  to play: lonely or in company, near the middle of its draw or at an end. Under fair draws that is boundary
  arithmetic. Otherwise it is a question about which numbers keep company, which is E_57's kind (and E_23's).
- **Their ceiling does not rise with more history:** 1.40, 1.25 and 1.38 of 7 with histories of 240, 1,000 and
  4,000 fair draws (each give or take 0.05 to 0.07: no trend).
- **Self-recognition.** After a draw is read, each of its numbers has a fresh hill exactly where it sat. "Stay
  put" then queries those very spots, and the decoder partly hands back the last draw: 1.9 of its 7 numbers
  against 1.04 by chance. So the no-motion control is partly "repeat the last draw".
- **Outside the support** the proposed fallback gives the frequency weights alone. With a fifth of straight-line
  points outside, that arm is partly a frequency method. Honest, as the papers say, but worth knowing.
- **Decoder:** competitive bumping is right as the single common decoder (it is "highest score first"). A global
  decoder is not worth building: the limit is the geometry, not the decoder.

## 6. Training, refinement and evaluation

**Your scheme is valid as defined:** train on the known past, call those scores in-sample, keep them apart from
independent evidence. I agree with ChatGPT on that. Five points of advice.

1. **The trap in a mature-map replay.** Maps built from the whole archive contain each target draw's own hills.
   With perfect projection, in-sample maps scored 1.67 of 7; the same maps with the target's own hills removed
   scored 1.34. That 0.33 is pure self-recognition. The remedy is exact and nearly free for additive maps:
   subtract the target's own hills before scoring it ("leave-one-out"). Pass 2 should always do that.
2. **Repeated passes.** With additive maps, replaying the archive and adding it again only weakens the uniform
   prior; carried on, the maps become a lookup table of the past. In-sample scores rise toward perfect and say
   nothing about the next draw. A purposeful version is ordinary tuning of a few knobs (kernel width, prior
   strength, frequency weight, fit window). That is allowed, but see point 3.
3. **The price of training on real history.** There are about 240 Oz Lotto draws. Every choice made by looking at
   them turns them from evidence into training material. What is left as independent evidence is the holdout and
   future draws, one a week.
4. **Ten draws cannot decide.** To reach Z = 2 on a ten-draw holdout an arm must average 1.60 hits a draw, about
   53 per cent above chance. Keep the ten untouched if you wish, as a sanity check; no more.
5. **What I recommend instead.** Do the training where the truth is known and data is unlimited: on invented
   worlds, fair ones and ones with a planted effect. Choose and freeze every setting there. Then run the real
   history **once**, forwards, each forecast made from earlier draws only, as the installed system does. Every
   real draw then counts as unseen: about 220 scored draws in place of 10. Measuring the evolving forecasts
   along that one pass is exactly your "evolving training predictions", with nothing spent.

**Retraining after each new draw:** not needed. With frozen rules the additive update and a full rebuild give
the same state. In my check a 240-draw history with every arm took about a third of a second (600 histories
and the other checks ran in 223 seconds, cloud measure). So the simplest design is to rebuild from the canonical
history at every run and at any origin. That also answers holes,
corrections and catch-up with no extra machinery. Saved maps and numbered snapshots would add state to manage
and nothing else. I recommend none.

## 7. Novelty against the installed families

| Part | What it asks | Nearest kin | New? |
|---|---|---|---|
| Linking and following points | does the draw's arrangement move | none installed; cousin: NL-means block (C) | yes |
| Near/far plane | the draw's shape, without its place | E_28, catalogue's E_26 | another summary |
| The 47 maps | which roles each number tends to play | E_57, E_23 | another dress |
| Frequency weight | how often | E_1 | no |

The morph idea and the NL-means space-time block are two ways of asking your same "movie" question. One tracks
points (motion); the other learns a local rule. The same invented moving world would test both.

## 8. Recommendation and the simplest worthwhile scope

**A. POLAR_A as drawn (near/far plane, 47 maps):** (i) park it, with the reason recorded **(recommended)**;
(ii) build its small experiment anyway. My check already ran that experiment in miniature, and the result is
structural, not a matter of settings.

**B. The morph idea where the number is kept:** (i) a small standalone experiment, as below **(recommended)**;
(ii) not now.

**C. Before A is decided,** ask ChatGPT to rerun my scratch and check my reasoning **(recommended)**. It is one
file and takes four minutes.

The experiment for B, kept small:

- **Stage 1, invented draws only.** Geometry: the number line itself (whole-number costs, no rounding rule, the
  nearest free number as decoder, no maps). Two matchings: closest pair first (your bumping) and global. The
  three curve rules of section 4. Controls: frequency, and repeat-the-last-draw. Worlds: fair, and a moving world
  from strong to faint. One table of mean hits against 49/47.
  - It stops if a fair world shows anything but chance (a leak), or if no tracking arm beats the controls on a
    world built to move.
  - My scratch already gives a first reading for one arm: it scored 4.12, 1.72, 1.18 and 1.09 when 90, 50, 20
    and 10 per cent of numbers stepped steadily. One real-length history needs 1.16 for Z = 2, so it sees motion
    only if about a fifth of the numbers take part. Faint motion is out of reach.
- **Stage 2, only if stage 1 earns it.** One fixed two-dimensional layout from MATRIX_A, chosen beforehand for a
  stated reason, not by sweeping all 46. Same table. Does a second dimension add anything to the line?
- **Stage 3, your separate GO.** One frozen rule. You run one forward pass over the real history, each barrel on
  its own. Mean hits against chance with its Z.

Outside the installed system throughout: no engine, release or fingerprint change, no E number. Not in scope:
maps, saved state, training on real history, repeated passes.

## 9. The retained leads

- **MATRIX_A:** kept. Its 1-by-47 member is the line of stage 1, so (a) and (b) meet there. With fixed places
  the decoder is exact and needs no maps. Forty-six layouts by two matchings is a wide field to choose from
  after the fact; choose before.
- **HISTORICAL_STATE variation:** kept, and worth more than a marker. If a number's coordinates come from its
  own history (how long since it was drawn, how often), then all 47 numbers have known positions in the next
  plane before the draw, and the projected points simply pick the nearest. That is your "shoot at the next
  plane" picture with the decoding solved by construction. Its kin are the gap and age families, so its novelty
  would need testing.
- **LEARNED_RELATIONAL_GEOMETRY:** kept as your separate lead, not assessed here. Two notes for when it is
  explored. It keeps the number (each has one learnt place), so it is a sound host for the morph idea, and it is
  where probability maps could earn their keep. Under fair draws a learnt layout is noise and shifts as history
  grows, so it must be frozen or learnt from earlier draws only; and its nearest kin are E_12's spectral form
  and E_57's learnt attributes.

## 10. Uncertainties and limits

- My scratch is one author's run at the demonstration's illustrative settings. A different kernel width would
  move the maps' ceiling somewhat, but not past the exact decoder's 1.9, which no setting can exceed.
- The 1.9 assumes the plane gives the whole shape up to its mirror image. Treat it as an upper bound.
- The moving and shape-keeping worlds are my inventions. A world could be built to favour the polar plane: one
  where particular numbers truly prefer particular roles. That is the maps' own hypothesis. I did not test it; it
  would need no tracking at all, and it is E_57's kind of question.
- In the shape-keeping world, made for the polar plane, the polar arms did find something (1.30 to 1.31), but
  less than simply repeating the last draw (1.60).
- I have not checked whether installed methods would see the moving world.
- Nothing here says anything about real draws.

## 11. Where this departs from the proposal you were shown

1. The proposal starts with the polar branch; I advise parking the near/far plane and its maps.
2. The proposal keeps the 47 maps as the decoder; I advise no maps in a first experiment.
3. The proposal treats the last ten draws as the independent test; I advise that ten cannot decide, and one
   forward pass under frozen rules instead.
4. The proposal trains on the real archive; I advise training on invented worlds.
5. The proposal keeps saved maps and numbered snapshots as options; I advise none.
6. Proposal 5C's first diagnostic is replaced by pairing afresh (section 4).

## 12. How the process went

The four-draw demonstration and the papers' care over what had and had not been shown made this quick to check.
The decisive step was asking what a perfect forecast would score; that separated the decoder from the forecast
and needed no real data.
