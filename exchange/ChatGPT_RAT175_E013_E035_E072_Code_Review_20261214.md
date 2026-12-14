# RAT-175 E013/E035/E072 code review - PASS

14 December 2026. Actual source at1415014, entries1148/1149.
Ratified spec doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md
blob94eaa2094b2f10da7e079f4cc4ff9d0f0c82fc43.
Reviewed all three cores, settings, six declarations and wrappers,
combined tests, and DEV diff from6553737^. No blocking findings.

E013 core65f1e3a910adc7c7d6e4e21b08fe3f23ce5967a3:
correct first transition in _start, no duplicate predict step0,
scaled Q, common prior, own barrel q=k/n, full earlier histories,
covariance recursion, vector RHS. Independent square-root batch
route uses complete QR, exact trailing R[2:4,2:4] and RHS[2:4],
discard residual, final reduced QR and triangular solve. No
clipping, no window, no normal-equation regression. Shared _start
is fixed model construction, not shared inference. B13-01 closed.

E035 core005c6c4b35b8792aa727871182e6bdee4ef8d0af:
correct Hankel layout, sorted gesdd/eigh, separate decompositions
and branch decisions with shared pure branch criteria, inclusive
thresholds in required order; finite eigenvalues and prescribed
negative guard, clip/sqrt. Tail column first K-L+1 and anti-diagonal
indices correct for N>=104, all terms present. Route2 full explicit
double-loop averages, chronological last L-1, recurrent coefficients
correct. Fixed rank/fallback restriction as ratified; runtime
score-only, branch agreement in tests. No changes to interface.

E072 corec8a09b692e8534e871a71d90b23106fe9313d72d:
full history completed gaps and absence, exclusion initial and
unfinished interval, LAST26 by gaps, n/k fallback below6,
correct uniform cubic extended basis and endpoint u=1, second
differences, penalty100, Cholesky vs augmented lstsq, finite
before floor1, natural log overdue score. No E037 dependency.

All six declarations/settings/wrappers match RAT175 names,
minimums52/104/52, both games, unordered set, own family only.
All three compute/verify paths use N-1 view identity checks,
separate actual barrels, score-only output, finite floats, exact
ratified tolerance, route2 MethodFailed translated to ValueError.
No new dependencies. Compare6553737^..1415014 confirms exactly
21 added family files and one new test, no existing DEV file
modified. Standing rule1119 PASS; boilerplate/template, shared
helpers, infrastructure and reporting impact NONE.

Tests blob a31535dd2e8074372ed6d51bfb69dad2845e6c3d read.
26 tests cover the exact Fraction filter, counterexample, both
routes and all specified pins; SSA branches and negative eigenvalue
refusal; independent Cox-de Boor rational spline oracle, floor,
absence and gap-window boundaries; all six interfaces. The
developer random-history tests called "barrels" actually sample
Bernoulli columns independently, not fixed-cardinality draws.
Fine as per-number numerical stress (and some actual legal
barrel cases already used); label accurately. Reviewer added
separate fixed-cardinality scratch check below, not project tests.
Small explicit public min-1/min and end-to-end verify refusal
tests desirable at consolidated acceptance, as earlier batches,
not blockers. NaN checks exercise local barrel_scores or
number_score; verify translation confirmed by cold read.
Claude reported planted faults31 caught, whole cloud1386 OK/
5 skipped,81 variants,6 interface PASS, unchanged infra and
costs. Not independently rerun whole repository suite.

Actual independent Python scratch executed this review:
transcribed numerical routines from actual cores, independent
SciPy BSpline basis/augmented solution for E072, seed175,
exactly k distinct numbers per invented draw. Six barrel cases
(35,7,452),(20,1,452),(47,7,239), and each at104. Both
variants of each family, 408 score pairs per family, total1224;
all within tolerance. Worst error/tolerance ratio E013 .003509,
E035 .000659, E072 .000992. SSA all408 branch decisions agree,
398 recurrent. E013 counterexample also passes in actual scratch.
No real draws; not imported project code, native run or benchmark.
Reviewer does not claim additional numerical tests beyond these.

Disposition: PASS. Recommend owner acceptance of code and GO
for ordinary DEV pull, Backup.bat, Run_Research.bat --no-update.
At PB452/OZ239 histories, E013/E072 4 variants need52:
PB401 each, OZ188 each. E0352 variants need104: PB349 each,
OZ136 each. PB2302 forecasts/2296 scores, OZ1024/1018, exactly
Claude's predictions, 81 variants/30 families. No infrastructure
REBUILD; existing methods retained; reports/OV1 handled normally.
Owner accepts actual costs after native run, separately measured
worker-summed method calculation and total/report elapsed.
QA/PROD remain75/27 release20261214_110430. No release/install
authority; R038 and deferred acceptance tests remain as recorded.

END.
