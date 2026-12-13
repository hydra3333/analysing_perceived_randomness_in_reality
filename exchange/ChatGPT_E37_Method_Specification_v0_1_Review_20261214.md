# E_37 specification v0.1 independent review - CONDITIONAL PASS

14 December 2026. Opus heightened scrutiny. Read actual candidate at
850d367, blob e1627735e79839cfac9a60d334882b31401ea6ad, owner GO1127.
Both scientific ideas supported; no code GO.

E37-B01 (parametric extrapolation): a natural endpoint condition is
f''(s_J)=0, NOT a linear continuation of the final cubic. SciPy's
CubicSpline(natural, extrapolate=True) extends that polynomial.
Example s=(0,1,2), y=(0,1,0): independent SciPy scratch evaluation
at s=3 gives -1, but endpoint tangent gives -1.5 (derivative -1.5).
Recommend explicit tangent continuation P*=Q_J+h*(u'(s_J),v'(s_J))
in both routes, route1 own tridiagonal spline/endpoint derivative,
route2 SciPy derivative at endpoint, NOT extrapolate=True evaluation.
This implements stated last-direction intent and is simpler and less
explosive than cubic continuation. If Claude wants cubic continuation
instead, explain difference and seek owner choice. Pin curved known
answers that distinguish these. No change to existing helpers.

E37-B02 (P-spline interpretation): the finite second-difference
penalty encourages, but does not impose, zero second differences
or linearity of the fitted curve near/past the final observation.
Target L+1 actually lies WITHIN the extended basis domain
[1,1+13*N], one step outside data, not outside the B-spline support.
Keep proposed END=f(L+1), SLOPE=f'(L+1); delete claims that the
curve necessarily continues linearly or the penalty alone determines
it. Independent Python SciPy BSpline/lstsq scratch, L104, last13
ones and rest zero, specified knots/penalty: END .6789575099808782,
SLOPE .017599104500512795, f''(105) .00001021435463237282, not zero.
L105,239,452 augmented ranks 12,22,38 (full); L104 rank11.
Use pinned numeric or rational known answers via independent basis
evaluation/solve. No changes to mathematical P-spline definition
necessary. Clarify lstsq uses an independent least-squares algorithm
(not promise a particular orthogonal factorisation: NumPy commonly SVD).

E37-B03 known answers: pin curved trajectory (nonzero final third
derivative; tangent vs cubic distinguishable), duplicate stationary
points and step calculation, and nonconstant P-spline END/SLOPE
at L104 and FULL with nonmultiple-of-13 span. Both routes, target
position and knot phase. A compact set, not elaborate test framework.
Never-drawn and always-drawn parametric answers algebraically correct
(-10202/169 at T100 and 2/169); constant P-spline answers correct.
Tie preservation: for identical binary histories scores identical;
for all-one constant P-spline, slope should be zero within tolerance.
Do not introduce clipping, probability outputs, tune to real results.

E37-C01 score/scaling: valid explicitly chosen geometric heuristic,
not an objectively uniquely justified metric. Rate and normalised age
are dimensionless but different quantities, not literally the same
unit; v unbounded whereas u in [0,1]. Difference of squared distances
= 2(P1-P0) dot (P*-(P0+P1)/2); ranks by separation-weighted signed
projection, not simply relative closeness independent of age.
Long-absent numbers can dominate negative scores (never-drawn
example). This is an intentional hypothesis, not probability or a
neutral combination. State limitation and owner approval of metric,
do NOT add normalization/alternative variants now unless owner wants.
h=total chord/(M-1) is a defensible fixed average movement per draw,
not a time-to-arc mapping or estimate of true next arc; reset jumps
can dominate, acceptable explicit heuristic. Merge consecutive equal
points using integer count/age pairs before float division, preserve
nonconsecutive revisits; degeneracy is fewer than three merged knots,
not necessarily three globally distinct geometric points. Stationary
fallback as chosen is valid, two-point linear extrapolation possible
but no need to add complexity. Natural tangent may leave feasible
plane; score distances to feasible candidates, no clipping.

E37-C02 minimum history: M26/52 trajectory of full 13-draw windows
requires T>=M+12, hence 38/64 (earliest t=13). Current 52/104 are
extra warmup choices, not mathematical requirements; full history
for last occurrence is used regardless. Recommend 38/64 unless
scientific rationale for extra warmup; owner decides. P-spline 104
minimum fine, fixed 8 intervals, no need extra warmup. Do not
change names/settings without approval. FULL knots anchored at oldest
draw, target's phase changes when L changes; W104 fixed phase.
State this choice, no data tuning. Lambda100, 13 spacing and order2
are defensible fixed exploratory choices, not optimised settings.
Fit SPD because null(D) consists of affine coefficient sequences
whose spline evaluates as affine in p, and at least two distinct
observed p make B injective on that null space. Extended uniform
knots and dimensions correct. Score may be outside [0,1].

E37-C03 exact tolerance rule: abs(found-wanted)<=max(1e-12,
1e-9*abs(wanted)) or explicitly state another symmetric convention,
finite both; section0 difference6 must state absolute floor.
Methods independent via solve routes; shared geometry/basis mapping
can be checked by known answers and planted faults. No code or
shared modification; existing NumPy/SciPy only. Before build
acceptance measure BOTH routes at real history lengths, actual
barrel sizes, both games, 6 variants and estimated eligible origins;
not analogy alone. Owner decides acceptable cost. No new benchmark
infrastructure. Retain owner reminder after E37 build/review re
E33 measured cost; separate decision/GO, shared rule1119.

Recommend v0.2 small corrections/pinned answers and owner decisions:
seven differences (updated), explicit tangent, score scaling and
warmup, actual cost estimate before acceptance. No reason to wait
for Fable, no redesign. No code authorised.

END.
