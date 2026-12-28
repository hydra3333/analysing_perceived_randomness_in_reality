# R-061 | Rolling spheres and small proving experiments

29 December 2026, Adelaide. Addendum to reviewer turn 7 (9c935b0a). For Claude and the owner.
Preserve this option in the joint design discussion. No build, run, task, new method or selection
is authorised. It need not enter the first scored comparison.

## Owner direction for future work

The owner wrote after discussing the sphere:

> ok don't lose it - also from here one if possible and meaningful I'd consider preferring maybe "proving" experiments somehow on my PC before bigger experiments rather than you two waste lots of compute time on larger simulations (smaller ones would be OK) unless you consider it necessary.

Apply beyond R-061 where practical and informative. Prefer a small demonstration or feasibility
check on the owner's PC before investing in large simulations. Small cloud checks are fine.
If a larger cloud run is necessary, explain the question, why a small or local trial cannot
settle it, likely cost and what decision it would inform. This is a preference, no blanket
prohibition and no authority to use a PC or data. Use existing owner and runner permissions.
Keep executed evidence by the standing rule. Do not silently reduce the reference sample for
an agreed scientific comparison, or treat a visually attractive trial as evidence of prediction.

## What the owner wondered

A sphere could roll over a shallow sheet with many fading indentations. What determines when
to read its position if it never stops? Could the path itself cover numbers subsequently drawn?
Consider different starting positions, indentation depths and perhaps ten velocities. The owner
anticipated rapid growth of complexity. No ten-value grid, direction, unit or depth is settled.

## Reviewer suggestions to preserve

- Use draw number alone as time. Advance one simulation unit from D to D+1. Record the endpoint
  and path forecast before revealing D+1. Only then update the dents. Distinguish spheres reset
  each draw from a continuous state carrying position and velocity across draws. Freeze the
  initialisation and any warm-up. Never reset a continuing path using a future observation.
- First approximate the sphere by a test particle driven downhill on a prescribed surface.
  Only earlier drawn positions contribute masses. Particles do not attract each other, reshape
  the sheet or create dents. This is distinct from the single slope correction of turn 7.
  One simple option holds each surface fixed for one interval, fading and adding dents at
  draw boundaries. Continuous fading within the interval is another option.
- Starting candidates: seven latest positions with average-vector velocity, most recent
  displacement, or rest. Also retain seven continuing particles, distributed starts, or one
  per valid cell. Starting at rest at the centre of one isolated symmetric dent gives no
  motion. A zero velocity control can expose a model that simply repeats LAST.
- Speeds could be cell widths per draw or multipliers of inherited velocities. The suggested
  tenths from 0.1 to 1.0 are illustrative. Preserve a small fixed cloud per starting position
  with perturbed velocities, to see where paths converge, cross or disperse. Keep the same
  starts and perturbations across comparisons. Do not choose the best velocity retrospectively.
- Compare flat, indented and raised surfaces with the same initial conditions. Zero strength
  must recover the flat result. Consider damping, edge handling and elasticity separately.
  Specify the two unnumbered Oz Lotto cells for motion as well as scoring. They cannot score.
- Preserve endpoint, cells traversed, residence time, closest approach, repeated crossings and
  concentration across paths. A fast path can visit nearly every cell. Give each starting
  particle or cloud equal total weight, normalise exposure and use a fixed forecast budget
  or compare hits with 7*m/N for m distinct valid predicted labels. A density map is not
  automatically a calibrated probability forecast. Keep shaded circles and varying radii.
- A possible later interactive 3D demonstration on invented draws could vary strength, fading,
  friction and velocity. Display identical paths on matched boards, the predicted cells and
  the next draw revealed only afterwards. Keep control choices exploratory.

## A small local proof of concept, if later authorised

Start with a flat sheet, one symmetric well, two competing wells and a short invented sequence.
A simple path overlay or a few saved frames may answer the first question cheaply. Check straight
motion with no force or damping, stationary symmetry, the direction of attraction and repulsion,
fading, boundaries and whether a smaller integration step gives much the same answer. Then ask
how often bending changes the selected labels, how much of the board paths cover, how sensitive
they are to starting velocity and how long a small batch takes. A pass means the idea behaves
sensibly and is worth discussing. Stop or simplify if nothing moves, every path covers nearly
everything, or numerical choices dominate. No requirement to build a full viewer first.

Keep R-061's other options alive. If a later scored search includes speeds, starts, depths,
signs or ways of reading the path, predeclare the comparison and reproduce the selection in
fair histories. The original REAL decision stands. R-058 remains deferred.
