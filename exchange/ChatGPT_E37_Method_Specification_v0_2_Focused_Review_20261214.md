# E_37 v0.2 focused independent review - scientific PASS

14 December 2026, Opus heightened scrutiny.
Actual candidate 97ad5bf, blob 76e6a8898dd65ad9bd9de6162cfd3874724d2495.
Previous review 094dc84d; decision log1129. No coding GO.

B01 CLOSED: explicit endpoint tangent in both routes is correct.
For a natural cubic on the last interval of length d, the right
derivative is secant + d*(M_left+2*M_right)/6; M_right=0.
The independent SciPy derivative route is appropriate. Do not use
cubic continuation or renormalise the tangent vector.

B02 CLOSED mathematically: target evaluation of the extended cubic
B-spline basis and its derivative is correct; finite difference
penalty does not guarantee a straight continuation. Editorial
corrections before publishing the ratified specification:
- Section 8 still says "a P-spline extrapolates linearly"; remove.
  Section 2 "nearly straight" is a tendency, not a guarantee.
  Say penalty regularises coefficients; target is inside extended
  basis domain, one draw beyond observed data; no linearity guarantee.
- Section 3A step6 has stale P*=(u(s*),v(s*)); use the explicit
  tangent expression in step4. Step7 "distinct points" means
  consecutive-deduplicated knots, not globally distinct locations.
  Likewise section6's 26/52 distinct points mean retained knots.
- Section0 difference6 include the absolute tolerance floor 1e-12.
  Section5 lstsq is an independent least-squares solution, not
  necessarily a specified orthogonal factorisation.
- Rate and scaled age are different dimensionless quantities.
  State the chosen relative scaling and the unbounded age axis;
  difference of squared distances is a separation-weighted signed
  projection, not a probability or age-neutral distance comparison.
  Long absence can dominate. h is a fixed exploratory step, not a
  true time-to-arc map. These qualifications do not change settings.

B03 CLOSED for specification. Actual independent Python execution
in the reviewer's isolated container, no project imports or data:
parametric oracle used a dense natural Hermite first-derivative
system (not moments), checked endpoint derivative against SciPy.
Invented t mod7 histories:
 T60 M26 = -0.19244861839899166, retained26, h=.1276643947015814
 T90 M52 = -0.32227513240886413, retained52, h=.13558528840282397.
Never drawn T100 M26 -60.366863905325445; always drawn .011834319526627212.
Additional stationary-step pin, to include during build:
 x(t)=1 iff t mod9 in {0,1,2,3,4}, t=1..60; M26;
 23 retained knots, h=.10926600769410441,
 score=-.05402295973226091. Counts original 25 intervals in h.
Preserve nonconsecutive revisits; merge consecutive equal integer
count/age pairs. Add this simple case rather than a further spec cycle.

P-spline independent exact Fraction Cox-de Boor recurrence,
Gauss-Jordan solution of rational normal equations, derivative
from degree-two basis differences (uniform spacing).
 L104 last13 ones: END .6789575099808797, SLOPE .017599104500512816;
 f''(105)=1.0214354632371789e-5 (not zero).
 L110 p mod5=0: END .22730236264018744, SLOPE .0008178122647595338;
 f''(111)=4.6769714787652785e-6.
All six nontrivial pinned scores reproduced; constant cases correct.
This is independent oracle execution, not a run of forthcoming
project code or full suite. No real results used.

C01 geometry accepted as explicitly exploratory, owner approves
scale, h and score. No new variants/normalisation/clipping.
C02 recommended minima38/64 (earliest full rate window t=13),
owner decides; P-spline104. FULL knot origin oldest draw and
target phase varies with T; W104 fixed. Fixed lambda100/spacing13
are defensible hypotheses, not tuned.
C03 tolerance max(1e-9*abs(wanted),1e-12), finite both, correct.
Cost estimates only: at current PB452/OZ239 there are 1182
parametric and 1940 P-spline game/variant calls incl next target;
PB has two barrels. Measure both routes and actual barrel sizes
on invented histories, distinguish game vs barrel, CPU sum vs
elapsed, do not extrapolate from E33 alone. Owner decides.
No additional framework. Matrix reuse across numbers is good.

Recommend owner ratify v0.2 with nine differences (editorial
clarifications above), choose minima38/64 and names, and give
separate build GO if desired. No further spec review cycle for
wording corrections only. Build tests should cover stationary
pin, actual minimum boundaries, both target phases, known answers,
generic interface and numerical refusals. Entry1119 additive rule;
no existing helper/engine/reporting changes. After coding/review
E37, owner-directed joint E33 cost pause; no optimisation GO.

END.
