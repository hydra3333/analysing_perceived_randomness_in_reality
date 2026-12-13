# RAT-173 E_037 code review - PASS

14 December 2026. Heightened Opus scrutiny. Reviewed actual
2c26e2b, ratified specification blob 554ba4974af07ad77f2595b638dce65d7997fc19,
owner GO1130. Core 553af67bf5347da40f8efedc248c52e28bc6c419,
settings 1cd030985126220af05e599c4935b001589fe18a, tests
a65f469564f7b96254cf935301045320c40faf1b. All six variant
declarations and entry wrappers examined.

## Scientific correctness

PASS. Trajectory counts t-12..t, full history last occurrence/age,
latest M points, integer pair consecutive deduplication, leaving
index T-13 zero-based, both feasible next points, chord accumulation,
h denominator M-1 and stationary fallback all correct. Thomas
system's lower/upper indexing and endpoint derivative correct,
SciPy derivative at final knot independent, not cubic extrapolation.
No clipping or target data. Score sign and scaling correct.
P-spline local uniform cubic basis and derivatives correct,
including last interval u=1 at exact boundary. Knot count ceil(L/13)
plus three coefficients, oldest origin, target L+1. Difference
operator second order, penalty100, Cholesky vs augmented lstsq,
matrix shared across numbers; reading END vs SLOPE, span correct.
No probabilities. Minimums38/64/104 correct in settings and all
declarations; both games/barrels separate, N-1 guard, no dates.

Independent isolated numerical check actually executed in Python:
transcribed numerical routines from core (not import of repository
or execution of its suite), separate oracle using independently
constructed histories/points, SciPy natural derivative and signed
projection. Seed173, 990 binary histories (495 each trajectory,
various T from M+12 to452, probabilities 0,.05,.15,.2,.5,.9,1),
all within spec tolerance; max absolute score difference 2.28e-13.
Compared local B-spline basis and target derivative with SciPy
BSpline for EVERY span104..452 (349 spans), every observed and
target basis position, maximum absolute difference 2.23e-16.
Three invented binary RHSs at each span, compared Cholesky
transcription and independent BSpline/augmented lstsq:
all within tolerance, max absolute score difference 1.55e-14.
Curved pins and stationary pin reproduced; latter retained23 and
score -.054022959732260935. This is numerical scratch evidence,
not a native Windows job, full suite or direct repository execution.

## Interface, tests and rule1119

PASS. Finite score check both routes, local MethodFailed translation
to ValueError in verify, finite stored float and tolerance checks
correct; confirmed actual engine contract. Do not catch unrelated
environmental exceptions. The NaN test exercises barrel_scores,
not the translation at verify itself. Reported 9 tests, ten planted
faults, six interface checks, whole cloud suite1357 OK/5 skipped
896s are Claude's evidence, not independently rerun. Tests pin
both routes, constant/curved/stationary, leaving draw, nonconsecutive
revisit, reading/span, fixed settings. Explicit min-1/min boundary
assertions and verify's end-to-end NaN refusal desirable in later
consolidated acceptance, not blockers; no extra cycle.
Minor docstring example parametric_score says 101 earlier draws
for -10202/169; actually T100 (target101). Correct at next relevant
edit, no new fingerprint solely for comment correction.
GitHub compare5704593^..2c26e2b: exactly 15 added E_037 files and
one new test file in DEV, no existing files changed. Standing rule
PASS. Template, engine, reporting, helper impacts NONE.

## Next

Owner may accept code and authorise ordinary DEV pull, backup,
Run_Research.bat --no-update. Assuming same histories PB452/OZ239
and no additional changes, six new variants' eligible calls:
PB415+389+4*349=2200 forecasts,2194 scores; OZ202+176+4*136=922,
916 scores. Expected75 variants, no infrastructure REBUILD,
existing work retained, reports remade. Native costs not yet known;
Claude's cloud estimates markedly cheaper than E33, no need
performance project for E37. No release/install GO. Owner's E33
performance pause after E37 coding/review is now due; take actual
DEV timings if owner chooses this job first. Joint assessment
before any change, no automatic optimisation GO. Entry1119.
No shared helper modification without formal owner decision.

END.
