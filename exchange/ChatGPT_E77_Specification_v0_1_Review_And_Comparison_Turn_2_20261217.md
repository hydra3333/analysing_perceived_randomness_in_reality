# E_77 Mobius memory - independent specification review and comparison turn 2

17 December 2026. ChatGPT independent reviewer. Part A CONDITIONAL PASS;
Part B recommend option (a), subject to owner decision and specification
below. No code authorised. One v0.2 and focused recheck; no redesign.

## 1. Actual sources and evidence scope

Read actual v0.1 at 0f2aea2 blob42832251975aa1619c4da1c96a4689ec5926d2e3,
comparison turn1 at55582ad blob8af63d4986504a44f77416f10ed6793a8f0739d0,
both scratch scripts and printed outputs under exchange/CLAUDE_WEB_TOOLS/e77/
(mobius f7f1a0bc/019f3bb5; beyond 413cc51a/79b0fc97).
Read final Smith joint6f2ca5a, actual log through1261, reminderR046,
and Smith seed1243 check script. Did not locate its separate output by
the attempted filename; fading numbers accepted as author evidence
recorded1244 and in v0.1, not rerun here. No real data/sites.
Independent actual check below, script/output committed under rule1257.
No claim to have executed Claude's full simulations.

## 2. Part A: seven differences

1 identity E_77/E_077 and three names: support.
2 min104 both games and every separate barrel: support.
3 float64, scalar vs rescaled matrix and lag convolution, independent
fit and pointwise max(1e-9 relative,1e-12): support. B01 below.
4 E040 trace and shape refusals: support for base variants. No exact
zero division/neutral branch, so E76-B01's particular failure avoided.
5 no clipping/reset/shrink: support; qualify the rim claim and define
failure guard as B01. No alteration of valid computed states.
6 fsum per barrel at each origin, ordinary oldest-first accumulation:
support. Qualify "exactly rounded" and bit equality as intended/tested
on supported runtime; no universal libm or platform guarantee.
7 disclosed overlap, repeat/avoid sensitivity, conjugate rotation:
support with C01 below. Preserve all three variants.

Mathematical PASS on original model: p, R, boost, scalar move and
linear rho recurrence; origin1 zero, score before update, last readout
after T observations, no target outcome. c is correct finite-population
covariance multiplier for centred f. One Newton step at fair origin,
not full MLE. Matrix [[R,a],[aR,1]] acts on z, left update correct;
normalisation by abs(P11) leaves ratio unchanged in exact arithmetic.
Linear convolution index t-1-s correct for zero-based s. Own G/V,
own solve and score route2. No leakage, no grid, no shared changes.
Known answers in author output match spec; raw W in C/D is before
centring (label as such). Strict earlier histories, both signs,
same one ranking for TOP/WORST. Minimum/status interface as usual.

E77-B01 (numerical claims and agreement test, blocking spec closure,
not new mathematical model):
- Disk identity preserves the sign of 1-|z|^2 but its multiplier
  need not be <1. At w=-1 and positive a, multiplier=(1+a)/(1-a);
  with the largest stated a about5.53. An outside perturbation
  near that point CAN grow locally, as can an inside perturbation
  away from the rim. This is a local counterexample to the asserted
  unconditional claim, not a legal-history observed failure.
  Delete "an excursion does not grow" and related universal
  "draws it back" claim. Typical drift and measured small overshoot
  remain. Keep every valid point as computed; no clipping, reset
  or shrink. For an explicit rounding-aware rule use the already
  proposed test bound: tolerate |z|<=1+1e-9, refuse a nonfinite
  state, zero/nonfinite product scale or denominator, or material
  excursion above bound (MethodFailed, verifier ValueError).
  Check at each update in both routes, including final readout
  finiteness; no precision escalation, no new dependency.
  This is a numerical failure guard, not a modification of model.
  If Claude prefers no runtime rim guard, give reason why existing
  finite checks/route mismatch suffice; do not claim proof of
  unconditional stability. Recommend simple guard.
- Section5's "rounding moves shape by about1e-15 ... only if"
  is too universal, especially near singularity or state error.
  Empirical margin is ample in tested legal histories; retain
  E040 rule. No exact-zero criterion and independent refusal
  reduce specific E76 risk, not a proof no rounding failure can
  occur. Check both trace AND shape, finite quantities/scores.
  Apply agreement tolerance to every label; no silent NaN.
- Actual scratch run_routes catches MethodFailed around BOTH
  computations in one try, skipping comparison if either fails.
  It does not establish matching refusals at all prefixes.
  Correct test helper to obtain each outcome separately, assert
  both refused or both finite and within tolerance; retain
  expected refusals at short histories. No need repeat large
  fair/planted campaign. Include direct field/G/V comparison,
  stress cases (long constant/alternating, long constant then
  switch, periodic and ordinary; no exhaustive adversarial search)
  and floor fixtures at/around thresholds. For finite valid
  public histories ordinary score mismatch is not acceptable.
  Long 3000 random tests good evidence, not uniform guarantee.

E77-C01 (nonblocking scientific wording):
- Section2.4 overlap is share of feature variance, not share
  of predictive information. Scratch kinship Mobius26 from52
  specifically in-phase coordinate, unlike both coordinate
  regressions against linear. Name that scope.
- E41 kinship at strong moves, not demonstration that proposed
  m26/52 states fixed by last dozen draws; typical fading only.
  E9 no rotation gives exponentially decayed rates in the
  STATE; the two-coordinate fit then singular, not literal
  equivalence of the forecast procedure. E040 rim phase-map
  analogy not equivalence to coupled/reset clocks.
- Repeat/avoid sensitivity, hot-number and cross-detection
  conclusions restricted to tested worlds and strengths.
  Fixed hot numbers not ruled out in all histories. A null
  means no detected advantage at tested scales/rhythm, not
  proof absence of rhythm or interaction. Fair Q approximate
  chi-square in samples, no exact finite law.
- Smith seed1243 summaries average within-history medians;
  describe as such, not a pooled median. No new evidence need.
- Rotation conjugation exact algebraic score invariance;
  tested bit equality for scalar route, tolerances for
  independent route. E77-C02: fault classes: common or
  one-route conjugation equivalent for scores, NOT for raw
  state. Pin each route's orientation with raw-state known
  answers as planned; no need force score mutant kill.
  Product rescaling equivalent mathematically for nonzero
  factors only; removal not equivalent for long numerical
  runs (under/overflow). Do not assert equivalence at all
  lengths. No need plant no-rescale solely to get a kill;
  assert stable long route and finite product. Mutation
  harness compile first, meaningful failure, scope named;
  scoring sign/scale held through compute AND verify.
  If "G scored on last draw" mutant ambiguous specify actual
  wrong origin. No new mutation framework.

## 3. Part B: prefer option (a) - fourth residual variant

Owner question is about comparing results, not just forecasts.
Keep separate two questions: comparative observed performance
of original variants (existing reports side by side), and
whether an incremental feature direction itself predicts
(new residual forecast). The latter is scientifically valuable
and can use existing engine/evaluator unchanged. It is NOT a
formal paired comparison report of original prediction sets.
Recommend MOBIUS_BEYOND_LINEAR52_V1 as named; four variants,
104 methods in38 families once installed. Same nominal52
pair exactly as RAT183 control. Do not add 26 residual or
extra linear26 now; retain later possibilities.

Algebra accepted. For stacked historical rows M,L (centred
per barrel per origin), common c, G_M,G_L, V blocks:
B=V_ML V_LL^-1; R=M-L B^T in row notation,
G_b=G_M-B G_L, V_b=V_MM-B V_LM=c R^T R,
and c R^T L=0. beta_b=solve(V_b,G_b),
score=beta_b^T(f_M-B f_L) at target. B fitted from strictly
earlier origins for each target, no target features in
projection fit, no outcome at target. Prior historical G
may be evaluated after projecting using whole allowed
history; that is fit not leakage at target. Recompute B
for each target; never cache a final-history B for earlier
forecasts. Same 104 minimum, separate barrels, no probability.
Schur identity Q_b=Q_joint-Q_L exact in algebra. Joint
forecast decomposes as beta_L(single)^T f_L + beta_b^T
(f_M-B f_L). Joint variant asks about combined predictive
power and includes linear signal; does not isolate beyond.
Difference of two separately fitted final scores is not
orthogonalised; arbitrary scale and correlation; no.
Same at m26 with only linear52 mismatched nominal scale;
not first choice. Leave extra variants for later.

E77-B02 (required for option a specification):
(a) Statistical interpretation: residualisation removes
linear span in the historical fair-law covariance metric,
not necessarily all linear effects at target, under other
laws or outside that sample. G_b is a projected score
at FAIR point; Q_b difference of two one-step quadratic
improvements, not a likelihood ratio or efficient score
test at a fitted nonzero linear model. Approx chi-square
on2 under suitable asymptotic fair-null regularity,
not exact finite-history calibration or new report.
The first-order conditional gain for a fixed small linear
tilt delta is V_t,ML delta or V_t,LL delta respectively.
Summed leading drift cancels pathwise in G_M-B G_L:
V_ML delta - B V_LL delta=0. But B is estimated from the
same entire earlier history and is not predictable at
each historical origin; the residual random noise depends
on B. Thus finite E[G_b]=0 does NOT follow even under fair
draws. Nor exact blindness to every nonzero linear law
or repeat/avoid. Use "projects out the first-order linear
drift in the historical fair-law information metric".
The actual independent toy enumeration below illustrates
nonzero finite mean. No demand to correct finite bias or
fit a full nuisance model. For future target B is fixed by
past, so fair conditional mean of any selected TOP/WORST
hit count remains k^2/n. Positive residual walk-forward
performance informative beyond this specific span, not
isolated causality; chance is no detected advantage, not
proof interaction adds nothing. No formal significance
claim using ranking gaps. Existing OV1 semantics unchanged.

(b) Numerical implementation: two E040-style refusals
LL and residual V_b (finite, trace, shape). No need invert
V_MM for residual or require original Mobius fit to pass.
Solve for B instead of explicit inverse where appropriate.
Recommend route1 fsum blocks, own closed2x2 solve and Schur;
route2 independent matrix/convolution feature routes,
own B solve and direct residual rows, own G_b=sum drawn r,
V_b=c sum r r^T; its own solve/scoring. Direct residual
Gram avoids subtraction of nearly equal covariances,
independent check of Schur. If Schur subtraction becomes
materially ill-conditioned in focused evidence, use direct
residual accumulation in route1 too (own arithmetic)
rather than inventing a floor. No ridge/clipping or
unratified regularisation. Assess tr(V_b)/tr(V_MM) as
well as shape in tests; trace/shape alone don't bound
cancellation in Schur. No extra threshold unless evidence
shows need. Ensure both route refusals agree on tested
fixtures; exact linear span and deliberately near-collinear
toy features, regular full rank, zero evidence, target
orthogonality NOT demanded. With exact duplicated feature
columns residual should refuse, including scaled copies.
Check per-origin rows, projection, cross Gram approx0,
G,V, final scores, Q identity on adequately conditioned
histories with scaled tolerance (not fixed12 decimal at
all scales), suffix isolation and bit renaming route1
including residual accumulation. Pin at least one independent
known-answer toy for B, G_b, V_b, scores. Plant transpose/
wrong block, target included, omitted residualisation,
shared final fit, wrong sign/scale; no equivalent basis
change or global conjugation kill at scores.
Focus on ordinary and degenerate legal histories plus
simple matrix fixtures. No additional full null/power
campaign. Same test-only Q, no new output/diagnostic/report.
Cost expected small; measure focused scratch and native
after build, owner decides.

## 4. Option (d), actual result comparison (later or manual)

Useful additional way to answer the literal question:
on the SAME future scored draws and same barrel compare
paired hits for two forecast sets A_t,B_t:
D_t=|A_t intersect draw|-|B_t intersect draw|.
For equal sizes k, r_t=|A_t minus B_t|=|B_t minus A_t|.
Under fair law conditional on earlier draws:
E[D_t|past]=0, Var[D_t|past]=2*c*r_t,
where c=k(n-k)/(n(n-1)).
The common selections cancel; when lists identical no
difference or comparison information. Summing actual
paired differences with predictable variance is a useful
descriptive contrast; formal inference needs its own
specified method and assumptions, not a naive independent
two-sample test or exact normal p-value. Same idea for WORST.
A small future offline study or general paired comparison
report could serve other families including E56; keep
as later lead, no real results examined or new shared
reporting now. Owner may already compare ordinary measures
over common horizons, not interpret gaps as independent
significance. This is complementary not superior to (a)
for present hypothesis. Recommend (a) now, (d) retained,
(b) not preferred, (c) not now; no extra variant beyond
the single residual.

## 5. Fresh actual independent executable evidence

Rule1257: the script and actual output published and
read back exactly. Both under exchange/CHATGPT_WEB_TOOLS/e77/:
check_e77_review_1262.js
commit19750f3a9718f7c7e7c15be9826a48062c766486
blob40a50aeaeac047c040d0d27cee85638e0f5c9b0a
check_e77_review_1262_output.txt
commite3a50e498e91bb5ccd6d32ca1d5f83643ca9b5f4
bloba21510acc419fd74deaf1b6b8ef77f12451ea98e.
Run node check_e77_review_1262.js. Function executed by
JS tool, identical function archived with console.log.
Invented histories only, independent JS double complex
scalar vs full rescaled 2x2 matrix; direct lag sum for
linear control, ordinary sums and Gaussian elimination.
Not executing imported Python or measuring native time.
LCG seed1262, barrels35/7/452,20/1/452,47/7/239.
Five histories each: constant, alternating, late switch
(20 last B), periodic five-cycle and generated draws,
cuts104/full length. 90 base cases; max tolerance fraction
0.0002046974. 30 beyond cases Schur vs direct residual
Gram using independently constructed state routes:
0 refused, max tolerance fraction0.006577524;
min residual shape0.0590102, min residual trace fraction
0.02636999, max absolute Q identity error7.96263e-10
(not a violation of exact algebra, large fitted Q cases).
Largest Mobius modulus excess4.44089e-16. No discrepancies.
This supports numerical feasibility in tested cases,
not a universal conditioning proof or all-prefix campaign.
Base test uses elimination on both and checks final scores;
not a test of fsum, closed-form fit, exact refusal logic
or Python cross-PC determinism. Author tests complement it.

Independent exhaustive toy illustration of statistical
qualification: n3 k1 T6, quarter turn, Mobius boosts
1/2,-1/4, linear rho3/4, centred readouts, 3^6 equally
weighted histories, public minimum set aside. All729
usable, fair finite mean G_b=(0.0016463063395269107,
-0.013539636394590408). No simulation sampling uncertainty
for this enumeration; floating approximation only.
A counterexample to a universal finite expectation claim,
not a numerical estimate for production settings.
Rim local expansion factor5.5273 at rounded largest boost.
No real data, new power requirement or additional gate.

## 6. Owner decision and process

CONDITIONAL PASS v0.1: support all seven differences
subject B01, C01/C02. Strongly support fourth option(a),
retain (d), B02 if selected. One v0.2 combining focused
amendments with owner decision; no build until ratified and
separate GO. Rule1119 PASS at design level, template NONE,
no new dependency (existing numpy), 104 variants/38 families
if a approved; otherwise103/38. No shared reporting or
evaluator change. No diagnostic or separate report needed.
R046 widened by owner1259 (phase/Hilbert plus snapshot
pattern matching); after Mobius built, not now. At that
discussion qualify "whole draws never recur" as rare rather
than impossible. No change to current order.
Process: well-motivated control and residual, meaningful
independent arithmetic evidence now reproducible. Keep
scope tight, no new infrastructure. Next owner decide(a)
and GO v0.2; RAT185 and build GO after focused review.
END.
