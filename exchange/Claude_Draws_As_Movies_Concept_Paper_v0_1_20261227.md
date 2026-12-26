# Draws as movies of blobs: the owner's image-diffusion idea, defined, with Claude's ideas (v0.1, 27 December 2026)

**Status: a concept paper for discussion, for the reviewer to consider and the project owner to decide. It is not a
specification or a study design. No real draw was read for it; every figure is arithmetic or from INVENTED draws.
Nothing is authorised.** Written by Claude under **Opus 5.6**: the Fable allowance has run out, and the owner asks
the reviewer "to be a tad extra vigilant". The places that most need it are listed in section 9.

Sections 1 to 4 are the owner's idea (entries 1490 to 1494), with the gaps he left filled and marked **[Claude]**.
Sections 5 to 8 are Claude's answers and ideas.

## 0. In short

- **The idea:** lay each draw out as a small picture, as circles in a grid of boxes; put a blob round each group of
  touching circles; play the draws as a movie; ask whether the movie shows anything, and whether it hints at the
  next frame. Powerball's own ball is left out.
- **All of it can be calculated exactly** (section 3), the tight blob included, with nothing fitted by trial.
- **What the picture can add, and only this:** every frame is made from the seven numbers and the layout alone, so it
  holds no new information. It brings one new ASSUMPTION: that boxes near each other in the layout behave alike.
- **q1, morphing:** the in-between frames are made from the two real ones, so they add nothing to learn from; but the
  LENGTH of the morph is a fair measurement. A simpler count does the same job better (6.1).
- **q2, diffusion as in VOVR: no.** With about 450 or 240 frames, a perfectly trained model only gives the training
  frames back. **q3, NL-means: that is what diffusion shrinks to here,** and a form of it was tried on 18 December.
- **Much of the forecasting side was already run for Oz Lotto** as MATRIX_A (HEAT, LOCAL4, LOCAL8, CENTRE, CURVE): all
  within chance (section 5). Powerball was not run.
- **Claude's proposal: one new study, MV,** in three small parts (section 7): is the frame ORDER special; are the blob
  SHAPES as fair draws make them; and can the owner's EYE pick the real movie out of twenty. No new ranking method.

## 1. What it is for (the owner's words, 26 December)

"We are looking for patterns." "each group can be seen as a movies's set of frames 0..N." "Some of this proposal may
not be applicable where either dimension is 1, and probably moreso where both dimensions are 3 or more." "Perhaps it
shows a probability density distribition evolving/morphing over time, perhaps not. Almost certainly not." "There may
be other ideas which could be applied to the matrix groups so see if anything unexpected arises."

## 2. The frame

### 2.1 Layouts

The numbers 1 to n fill a rectangle row by row, left to right; the rectangle is the smallest that holds them
(MATRIX_A's definition; `matrix_layouts/`). Rows x columns.

| Barrel | n | Layouts with both sides 3 or more (the owner's lean) | The rest |
|---|---|---|---|
| Powerball, main | 35 | 3x12, 4x9, 5x7, 6x6, 7x5, 9x4, 12x3 (seven) | 1x35, 2x18, 18x2, 35x1 |
| Oz Lotto, main | 47 | 3x16, 4x12, 5x10, 6x8, 7x7, 8x6, 10x5, 12x4, 16x3 (nine) | 1x47, 2x24, 24x2, 47x1 |

A frame is one draw in one layout; a movie is every draw of one game in one layout, in draw-number order, frame 0
first. The games are never pooled. An empty cell of a layout (6x6 has one) can never be occupied. **[Claude]** It
counts as frame, not as outside: a hole may contain it, and it is never named in a forecast.

### 2.2 Parameters

Lengths are given as shares of p, so that one setting serves any p **[Claude]**; the third column is for p = 10.

| Parameter | Default | At p = 10 | Range | Whose |
|---|---|---|---|---|
| p, sub-pixels across a box | 10 | 10 | whole numbers, 10 to 100 | the owner |
| PERCENT_FILL, black at a circle's edge | 50 | 50 | 0 to 100 | the owner |
| Radius of (a), the inner circle | 0.5 p | 5 | fixed by its definition | the owner |
| Radius of (b), the outer circle | p x sqrt(2) / 2 = 0.7071 p | 7.07 | fixed by its definition | the owner; the figure Claude's |
| Partly contained sub-pixels | included | | included or excluded | the owner's lean |
| Where two circles cover a sub-pixel | the darker wins (picture); add (probability, 4) | | | [Claude] |
| Circles beyond the frame's edge | drawn, not cut | | | [Claude] |
| Touching | across a side or a corner, by box | | | the owner |
| Holes | kept: the empty box is outside the blob | | | the owner, 23:28 |
| B1 margin | 0.16 p | 1.6 | above 0 | [Claude], accepted in the picture |
| B1 blending K | (a) 0.15 p; (b) 0.07 p | 1.5; 0.7 | above 0 | [Claude] |
| B2 rolling radius r | (a) 0.4 p; (b) 0.2 p | 4; 2 | (a) 0.25 p to 0.5 p; (b) 0 to 0.293 p | [Claude] |

**One line for the owner to confirm:** his text of 26 December quotes K = 1.5 from before entry 1493. (b).B1 needs
0.7, or it closes the hole he chose to keep.

**A larger p** gives a smoother picture and costs p squared; it adds no information. Every line and area below has an
exact form that needs no sub-pixels, so a study should use the exact form and leave p to the pictures.

### 2.3 The shade

A sub-pixel whose centre is d from the circle's centre (radius R) is black by

    100 - (100 - PERCENT_FILL) x min(d / R, 1)   per cent

flat within the sub-pixel. A sub-pixel is included when any part of it lies inside the circle. At p = 10 that is 88
sub-pixels for (a), all in its own box, and 180 for (b), 80 of them beyond it.

## 3. Groups and blobs

**Groups.** Two occupied boxes touch when their rows and their columns differ by at most one. A group is every box
reached by steps of touching. Decided by box, so it is the same for (a) and (b). (The circles themselves are not
enough: in (a), circles across a corner are 0.414 p apart.)

**Holes.** An unoccupied region, joined across sides, that cannot reach the frame's edge. By box again.

### 3.1 B1, the loose blob: a level line of a smooth least distance

For a point, d_i = its distance to the centre of circle i of the group, less R. Then

    f = -K x ln( sum over i of exp(-d_i / K) )        and the blob's line is   f = margin

f is never more than the least d_i, so the line is always at least the margin outside every circle; it bends in where
two circles meet. Each group uses its own circles only.

### 3.2 B2, the tight blob: roll a disc round the outside [Claude's definition of the owner's concept]

The owner: "a tightly fitted blob of curves matching the external outline of the external circles which form a group
of circles; inner circles may not have outlines touching the exterior blob curve."

Roll a disc of radius r round the outside of the group. The blob is all that the disc can never cover. Its outline:

- lies exactly ON the outer circles;
- bridges two neighbouring circles with a hollow arc of radius r, touching both;
- leaves out any circle the disc cannot reach (box 13 inside a 3 x 3 block);
- never enters a circle, and is made of circular arcs only, so its length and area are exact.

In image processing this is a morphological closing; it is also close to an alpha shape. A spline was considered
(the owner allows one): it needs points chosen to fit through, can cut into a circle, and matches the circles only
nearly. The rolling disc has none of those faults and one parameter.

**The limits on r are arithmetic.** One blob across a corner needs r above 0.25 p in (a); the hole of a ring of four
needs r below 0.5 p in (a) and 0.293 p in (b). Checked on five patterns at p = 10 and 20 (`tight_blob.py`): one
blob each, the ring's hole kept, no circle cut. **One visible effect:** the line lies on the circle, so included
sub-pixels that are only partly inside it stick out a little. That goes as p grows.

### 3.3 The four blob spaces

(a).B1, (a).B2, (b).B1, (b).B2: four movies of the same draws. Picture: `four_blob_spaces.html` (invented boxes).
**They differ in outline, length and area, and in nothing else:** the number of blobs, which boxes are in which, and
the holes are the same in all four. So four spaces are not four chances of finding something, and must not be
counted as such; nor as four confirmations.

## 4. "could be considered as a probability density distribition"? Yes, with one change and one caution

Divide a circle's shade by its total, pi R^2 (1 + 2 f) / 3 with f = PERCENT_FILL / 100, and it is a proper density:
a cone, highest at the middle. Seven of them ADDED (not "darker wins"), divided by 7, are a density over the frame.
Statistics calls this a kernel density estimate.

**The caution:** the spread is chosen by us, not found in the draws. The ball was box 13, not "box 13 and a little of
14". It becomes a claim about the draws only if the spread is LEARNT: which radius makes past frames best foretell the
next? For fair draws the best spread is endless: a flat grey frame. That is a real question, and nearly MATRIX_A's
HEAT arm.

## 5. What was already done (so that nobody repeats it unknowing)

MORPH_SPACETIME_MATRIX_A, 18 December (`exchange/MORPH_SPACETIME_Subproject_Status_Paper_20261218.md`, section 5): Oz
Lotto only, the same layouts, 189 forecasts, 99 arms. All within chance; HALTED by the owner.

| This idea | MATRIX_A's arm | Its result (mean hits; fair 1.043) |
|---|---|---|
| Shade spreading out and fading over the frames (diffusion in the physical sense) | HEAT, 12 arms | 1.026 to 1.111; best +1.0 spreads |
| NL-means on the frames | LOCAL4, LOCAL8, 23 arms | 0.905 to 1.148; best +1.7 |
| Carry the last movement on to frame N+1 | CENTRE, 12 arms | 0.963 to 1.122; best +1.1 |
| Follow each blob's path and extend it | CURVE, 48 arms | 0.915 to 1.233; best +3.0 |
| All 99 together | | best +2.96; 12 fair histories in 100 do as well |

The arms did see planted memory. **A correction to Claude's own lists paper:** its line on priorities C (the NL-means
space-time block) called it "never decided" and did not say that LOCAL4 and LOCAL8 had already tried a simple form
of it on Oz Lotto. **Not done by MATRIX_A:** Powerball; blobs; shapes; the order test of 6.1; the eye test.

## 6. The owner's questions

### 6.1 q1: morph between real frames; learn from it; project frame N+1

- **Learning from the in-between frames: no.** i0 to i9 are worked out from f0 and f1, so whatever they show is
  already in f0 and f1. They can help the EYE follow movement, and they can also make chance look like movement: a
  smooth morph turns any two unrelated frames into a flowing motion. That is their danger.
- **Video interpolation programs (RIFE and the like): not suitable.** They look for the same object, slightly moved,
  in both frames, and large movement is their known weakness. Seven balls drawn afresh are not moved objects. If a
  morph is wanted, use the exact one: pair the seven boxes of one frame with the seven of the next so that the total
  distance is least, and slide each circle straight. (Mathematics calls it optimal transport.)
- **The length of that morph is worth measuring,** and has an honest yardstick: play the SAME frames in shuffled
  order. If the real order's morphs are shorter than nearly all shuffles', the order carries something.
- **Sized on invented draws** (`movie_sizing.py`, `simple_rival.py`). The planted world: each of the seven moves to a
  touching box with chance q, and is otherwise drawn afresh. Caught at 1 in 20:

| q | Powerball 7x5, 452 frames: morph | touch | Oz Lotto 7x7, 240 frames: morph | touch |
|---|---|---|---|---|
| 0 (fair) | 0 of 60 | 2 of 60 | 1 of 60 | 3 of 60 |
| 0.05 | 19 of 60 | 34 of 60 | 17 of 60 | 31 of 60 |
| 0.10 | 48 of 60 | 59 of 60 | 42 of 60 | 59 of 60 |
| 0.15 | 59 of 60 | 60 of 60 | 58 of 60 | 60 of 60 |

  TOUCH is a plain count: how many pairs, a box of this frame and a box of the last, touch or are the same box. **It
  beats the morph.** Two cautions: the planted world is made of touching moves, which is what TOUCH counts, so it
  flatters it; and the layout is taken as known. Counting repeats of the same number alone saw nothing of this world.
- **The owner's outer circle turns out to have a use here.** Lay two consecutive frames over each other. With (a),
  shade meets shade only where the same box is occupied twice. With (b), it also meets where the boxes are
  neighbours. So the overlap of two (b) frames is TOUCH, weighted by nearness; the overlap of two (a) frames is not.
- **Projecting frame N+1.** Any rule can be tried; under fair draws every rule averages 1.4 hits (7 x 7 / 35) for
  Powerball and 1.04 (7 x 7 / 47) for Oz Lotto. Carrying movement on is CENTRE and CURVE of section 5. Only if the
  order test shows something is there movement to carry on. That is a reason of order, not a gate.

### 6.2 q2: diffusion, as in VOVR? No

`Selur/VOVR` was read in full (its README, commit `f6ea340`). It is a filter that restores and enlarges real video: a
3.0 GB model turns noise into clean frames in one step, guided by the blurred input and by features of it, in blocks
of 48 frames with 8 more on each side. Why it does not carry over:

- **It repairs a picture that was damaged. Ours are not:** a draw is known exactly. There is no blur to remove.
- **It knows what real things look like** from a great deal of video. No such knowledge exists for draws, and its own
  page warns: "Generated detail is not faithful to the original and must not be treated as evidence."
- **Training our own does not help.** For a finite set of frames, the perfect denoiser has an exact formula: a
  weighted average of the training frames, the weights falling with distance. Run to the end it returns training
  frames. At 452 frames that is what would be learnt; anything beyond it would come from the network's build.
- **It looks ahead 8 frames.** Ours may never (N-1).

**Two of its ideas are worth keeping:** a warm-up (frames seen before the block and not judged; our methods do this),
and a new stream at a scene change (if the owner ever learns the draw at which a ball set or machine changed, a
movie should be cut there; no such record is held, and none is to be fetched).

### 6.3 q3: NL-means? Yes in form, and it is the same thing as q2

That exact formula IS NL-means over whole frames: compare, weight by likeness, average. So q2 and q3 are one
question here, and three forms of its answer exist already:

- **Whole frames:** "find past moments like now, average what followed": E_45, E_46, E_27, all installed.
- **Small patches:** the space-time block, priorities C; LOCAL4 and LOCAL8 of MATRIX_A were a simple form of it.
- **What makes patches different** is known from the study of trained diffusion models: their new pictures come
  largely from working in small patches and treating every place alike. Here that means assuming that boxes 7 and 23
  obey one rule. That is the one real extra assumption, it is what priorities C adds, and it is testable.

## 7. q4: how this could be investigated. Claude's ideas

**One study, MV ("the movie"), three parts, each with its yardstick. Proposed for the list of studies; not designed.**

### 7.1 MV1: is the order of the frames special?

TOUCH between consecutive frames, against the same frames shuffled. The yardstick is exact for its question and needs
no model: hot numbers, odd shapes and the layout are the same in every shuffle; only the order differs. Across the
layouts of 2.1, take the most extreme and let each shuffle do the same, so the search is paid for. Both ends: more
touching than chance, or less (avoiding). A second line gives the real figure under other labellings (CG1).
**Overlap, said plainly:** S1 already asks whether numbers move together from one draw to the next. MV1 is one sharp,
directed piece of that, for neighbours in a layout. It could live inside S1 as a line.

### 7.2 MV2: are the blobs shaped as fair draws make them?

For each frame: the number of blobs, the size of the largest, and holes. Fair values, 60,000 invented frames:

| | Powerball 7x5 | Oz Lotto 7x7 |
|---|---|---|
| Blobs in a frame, mean | 3.77 | 4.39 |
| Boxes in the largest blob, commonest | 3 (35 in 100) | 2 (37 in 100) |
| Frames with a hole | 0.93 in 100; about 4 in the history | 0.46 in 100; about 1 |

Too few blobs means clumping, too many means avoiding. **Holes are too rare to test:** about 4 and 1 expected. Keep
them in the picture and count them, and promise nothing. Blob area and outline length follow almost wholly from
which boxes touch, so they are not separate tests. **Nearest:** S3 (the shape of the cloud of all draws, not of each
draw); S1 and S4 (pairs), of which "touching pairs in a layout" is again one directed piece. New here: size and
number of whole clusters, which pairs alone do not fix.

### 7.3 MV3: the line-up (for the owner's eye)

This answers "learn anything from that visually" fairly. Twenty movies side by side in a random order: one is the real
order of the draws, nineteen are the same frames shuffled. The owner picks the one that looks different. By chance he
is right 1 time in 20, so a right pick is a finding at that level, and a wrong one says that the eye sees nothing.
Rules: a program holds the key until he has written his pick; one pick for each game and layout, declared first; he
has not watched the real movie before. Statisticians call it the line-up protocol. **It must come before he plays the
real movie for fun: once seen, that game's test is spent.** It needs a small player on his PC, reading the database.

### 7.4 What Claude would not do

- Train a neural model, of any kind, on 452 or 240 frames.
- Judge by the four blob spaces, by p, or by PERCENT_FILL, as if they were separate evidence (3.3).
- Watch the real movie first and look for a test afterwards.
- Build a ranking method now: the four natural ones are section 5's arms, or installed.

### 7.5 One wilder idea, kept in one line

**Learn the layout instead of choosing it:** which arrangement of the numbers makes the movie smoothest? That is R-050,
learned geometry, already on "to be developed"; the smoothness of a movie (TOUCH) is a natural thing for it to learn
from. Under fair draws it would always find one that looks smooth in the past, so it is judged on later draws only.

## 8. Proposed places, for the owner after the reviewer's turn

| Item | Claude's proposal | Why |
|---|---|---|
| MV1, MV2, MV3 | **One study, MV, on "studies to perform"** (recommended) | Cheap, exact yardsticks, new for both games. MV1 may instead go inside S1 |
| Priorities C (held) | Discard as a method (a lean; recommended after the reviewer's word) | A simple form was within chance on Oz Lotto; whole frames are E_45's kind. Forgone: the block on Powerball, never tried |
| Diffusion as in VOVR | Discard | 6.2. Forgone: nothing known |
| Video interpolation programs | Discard; the exact morph is kept for pictures | 6.1 |

**What a null would mean:** no gross neighbour effect in THESE layouts. It would say nothing about numbers related in
some other arrangement.

## 9. For the reviewer: where to look hardest

1. **7.1's yardstick.** Shuffling assumes only that fair frames are exchangeable. Does taking the most extreme layout
   within each shuffle keep it honest at both ends?
2. **6.1's sizing.** Planted worlds that favour TOUCH. Is the comparison with the morph fair enough to prefer TOUCH?
3. **6.3's claim** that q2 and q3 are one question at this length. It is the hinge of the paper.
4. **7.2:** is cluster size and number really beyond what S1 and S4 will read, or only a restatement?
5. **3.2:** is the rolling disc what the owner means by a tight blob, or do you read him otherwise?
6. **Section 5:** is it fair to say MATRIX_A covered those forms, given Oz Lotto only and those settings?
7. **Your own ideas for q4,** before reading 7 if you can.

## 10. Where this differs from what the owner said or was shown

1. **(b).B1 uses K = 0.7,** not the 1.5 in his text (2.2; entry 1493).
2. **Lengths are shares of p,** so that p can change; at p = 10 they are the figures he saw.
3. **"The darker wins" is kept for pictures; for a probability the shades are added** (4).
4. **Oz Lotto is included** with Powerball's main barrel; he names Powerball's layouts and "xlotto".
5. **B2 is Claude's definition** (a rolling disc, not a spline); he allowed either.
6. **Priorities C:** held by him at 22:08; section 8 now leans to discard, and corrects how it was described.

## 11. Files and sources

In `exchange/CLAUDE_WEB_TOOLS/diffusion_idea/`: `four_blob_spaces.html` (the picture); `tight_blob.py`,
`movie_sizing.py`, `simple_rival.py`, `check_holes.py`, `subpixels_iteration_2.py`, each with its output; entries 1490
to 1494 hold the owner's words. In `exchange/CLAUDE_WEB_TOOLS/matrix_layouts/`: the layouts.

Read or found on 27 December 2026: VOVR as a VapourSynth filter, https://github.com/Selur/VOVR (cloned and read); the
exact best denoiser for a finite set, and that it returns training data: https://arxiv.org/abs/2310.02664 and
https://arxiv.org/abs/2602.17846; patches and new pictures, Kamb and Ganguli, "An Analytic Theory of Creativity in
Convolutional Diffusion Models" (ICML 2025), https://icml.cc/media/icml-2025/Slides/44336.pdf; frame interpolation,
RIFE, https://arxiv.org/abs/2011.06294, and its trouble with large motion, https://arxiv.org/abs/2512.18241. Search
extracts were read for these papers, not the whole papers.

From Claude's own knowledge, NOT fetched: Buades, Coll and Morel (2005, NL-means); Buja and others (2009, the line-up
protocol); Edelsbrunner (alpha shapes); morphological closing (Serra); optimal transport (Monge, Kantorovich).

## 12. Addendum, 27 December 2026, 00:20: the owner on the morph and the eye (entry 1496)

**The owner, 00:13:** "yes nothing new ... yes look like that ... but thta is what we want to find out, whether a human
eye can spot anything anomalous (unsure if you can do that) since evolution hard wired our brains to spot things which
potentially don't look good."

**Claude agrees, and 6.1 and 7.3 are changed by this.** 6.1 judged the morph as a source of information; he means it
as an aid to the eye. Its danger, that it makes chance flow, goes away when EVERY movie of the line-up is morphed in
the same way: then flow alone gives nothing away.

1. **MV3's movies are morphed,** by the exact morph of 6.1 (each circle slides straight; blobs redrawn at each step),
   the same for all twenty. In-between frames are for the eye only and are never counted as draws.
2. **"Anything anomalous" is wider than the frames' order,** so there are two line-ups:
   - **L1, the order:** the real movie among nineteen shuffles of its own frames.
   - **L2, anything at all:** the real movie among nineteen movies of invented fair draws. L1 cannot show odd SHAPES,
     because its shuffles hold the same frames; L2 can.
   He picks in both before either answer is shown. Two picks for a game are two chances, and are counted so.
3. **Practice first, on invented movies with a pattern planted in some.** It teaches the eye what movement looks like,
   and it measures what his eye can catch; without that, "I saw nothing" could not be read. It spends nothing.
4. **Length.** 452 frames with ten between each pair, at 10 a second, run for about 8 minutes a movie; twenty take
   nearly three hours. Faster play, fewer in-betweens or a stretch of the draws is a choice for the practice to settle.
5. **Can Claude do it? Not as he can.** It can look at still pictures and sheets of frames, not watch motion, and it
   has no such instinct to offer. It can build the movies and keep the key.

**For the reviewer, an eighth question:** are L1 and L2 as put here fair tests, and is the practice round sound?

### 12.1 The owner, 00:16: a study; 20 frames a second; a range of draws

"you are right. looks like a study to me. 20fps (tunable), probably selectable draw number range too for focussing on
something."

- **His view: the movie work is a study** (not a ranking method). It goes on the list when the reviewer has answered.
- **Two parameters added to 2.2, both his:** frames a second, default 20, tunable; and a range of draw numbers, first
  and last, default all. In-between frames stay at ten, his figure.
- **Length at 20 a second (seconds = (draws - 1) x 11 / 20):** all 452 Powerball draws about 4 minutes, all 240 Oz
  Lotto draws about 2; a range of 50 draws 27 seconds, so twenty movies of it take 9 minutes.
- **[Claude] One rule for the range in a line-up:** it is chosen before anything is watched, and all twenty movies
  use the same length: L1 shuffles the frames of that range only. Each range looked at is one more chance, and is
  counted. A range chosen BECAUSE something was seen in the real movie is a lead, not evidence, and needs later
  draws. In practice, and after the picks are made, he may roam freely.

### 12.2 DECIDED BY THE OWNER, 00:24: explore freely, then check what is found. The line-ups are dropped

**This replaces MV3 (7.3) and items 2 to 4 of section 12, and the range rule of 12.1.** They had drifted into
measuring the owner. His words:

- 00:20: "our objective is to see if we can spot something in the data shown in this form, rather than measure my
  accuracy/luck in finding anything - at one level if I find something to clarify then so be it and if i miss
  something knowing my accuracy would not help ?"
- 00:24: "Faces in the clouds may very well be what we are looking for, some sort of pattern even if not there ... But
  we're only looking for a pattern whether real or not as then good maths can then look at it." And: "OK to "Hold
  back some draws."", OK to watching a few random movies first, and yes to "explore freely, then check what you find".

**MV3 is now a viewer and a way of working:**

1. **The viewer** plays a movie of one game, layout and blob space, morphed; frames a second (default 20) and first
   and last draw are his to set. It plays invented fair draws too, plainly marked as such. No picks and no scores.
2. **A few invented movies first,** so that he knows what ordinary chance looks like in this form.
3. **Then the real draws, freely:** any range, speed, layout or blob space, as often as he likes, EXCEPT the last
   third of each game's draws, which are held back: about 150 Powerball and 80 Oz Lotto draws, and every new draw
   after them. The exact draw numbers are fixed in the study's design, before he first watches.
4. **What he spots is written down in his words,** real or not. Seeing a face in the clouds is a result of this step,
   not a mistake.
5. **Then the maths:** the sighting is turned into a rule a program can count, and is counted in the held-back draws
   and in many invented fair histories. In the draws he watched it will look good whether real or not, so those do
   not test it. Several sightings checked are several chances, and are counted.
6. **If nothing is seen,** the record says "nothing spotted", not "nothing there".

**The warning of 7.3 changes with it:** he may watch real movies once the viewer and the held-back draw numbers exist;
what nobody plays is the HELD-BACK draws. MV1 and MV2 use counts, not the eye; whether they too keep to the watched
draws, so that the held-back ones stay fresh, is a question for the design (Claude: yes). **For the reviewer, question
eight now reads:** is this way of working sound, and is a third the right share to hold back?

### 12.3 The owner, 00:26: start with (b).B1

"I think to start with perhaps use the loosely fitted outer circle blob set." So the viewer starts with (b).B1: outer
circles, loose blob, K = 0.07 p, margin 0.16 p. The other three spaces stay defined, for later.

**[Claude] It is also the one that morphs best.** Between two real frames the circles are not on boxes, so "touching, by
box" has no meaning there. (b).B1 does not need it: draw the line from all seven circles in one field, and on real
frames the blobs and holes come out as the rule by box has them (1,500 invented frames of each game, 7x5 and 7x7, all
the same in number: `one_field.py`), while between frames blobs merge and split by themselves as circles slide.
**[Claude] Start with one layout:** 7x5 for Powerball, an exact fit; 7x7 for Oz Lotto, the squarest (two empty cells).
