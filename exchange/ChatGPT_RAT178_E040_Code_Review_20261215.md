# ChatGPT independent code review - RAT-178 E_040 - 15 December 2026

Verdict: CONDITIONAL PASS (one focused test correction, no scientific
calculation change identified). Owner acceptance and native-run GO
remain separate. No release GO.

Evidence: actual ratified specification
doc/Predictive_Randomness_E40_Method_Specification_v0_2.md
blob afd99c1d201bac14fd35c3b68e7d3460e6dfee8f (bd11389);
code cab34db, tests 38bec74; all nine family files and test read.
Core blob 73deabb63fcab8e255a4f86659dc80e6f93acc71;
test blob a86ef0378d727699b5a2e5d93b65590b2128c664.
Actual compare bd11389..38bec74 exactly ten added DEV files,
no existing file changed. Entry1198 read at main62816ed8.

## 1. Implementation

PASS: variant names, 3/9/9 grid points, minimum104 both games,
fixed settings, manifests and wrappers. Exact int64 phase arithmetic
in route1, Python integers in route2; actual allowed values far
within int64. Both routes use pre-draw state, correct antisymmetric
triangle, rounding toward nearest with ties toward zero, retained
reset magnitude toward zero, antipode convention -H, common tick.
Readout/evidence from state before each draw; fitted G,V, fair
covariance c, conditioning thresholds, explicit 2x2 fit, fixed
relative band and first grid choice correct. Score-only output;
same phase exact score ties. All histories rerun from zero. No
look-forward, randomness, persistent state, labels, or dates.
Profile barrels separately. Task/view identity and >=target guard.
Verify uses separate plain recurrence and fit/choice, checks finite
scores and tolerance, converts MethodFailed to ValueError.
Shared family-only _variance_constant and _check_draws (as well
as grid/rate/constants) are appropriate simple definitions; the
reported "only constants/grid/rate" is shorthand, not literally
complete. No existing shared helper. No template or infra change.

Tests broadly strong: A-H, rounding and antipode, exact all-grid
states, choice rules, tie, relabel, age classes, minimum, interface.
H's periodic fixture includes the revised five-cycle, not a fixed
point. Claude reports 21 E040 tests, 23 planted faults caught,
1429 suite OK, 5 skipped, 812s, 627 file-form files clean.
Reviewer has not independently run the production test suite or
mutation campaign. No actual lottery results read.

## 2. E40-B01: false fixture in verifier failure test

test_verify_accepts_its_own_record_and_refuses_an_altered_score_and_a_failed_second_route
in Refusals constructs 104 identical legal draws and comments
"two groups of clocks: V singular". This is false: the rank-one
per-draw covariance can rotate in the cos/sin plane, so its sum
over draws can be positive definite. The test expects ValueError
but any ordinary score mismatch also satisfies that expectation,
and record still holds the deliberately altered score.

Actual independent Python calculation (invented draws only;
direct per-number recurrence, independent piecewise triangle
using min, NumPy matrix products and linear algebra) of 104
identical PB main draws [1..7] and PB ball 1, for all nine half
reset settings, finds every V usable. PB main shape ratios
det/(trace/2)^2 approximately:
0.837138, 0.740004, 0.722938, 0.848610, 0.712929, 0.676599,
0.892277, 0.675549, 0.006165.
PB ball:
0.722938, 0.714972, 0.010637, 0.676599, 0.006219, 0.001508,
0.006165, 0.001537, 0.000384.
All exceed 1e-9, and all fit successfully in the independent
calculation. The production equations are identical in substance.
Do not change the model or invent an unnecessary refusal.

Correct the test: keep or restore the clean record, separately
test score mismatch (assert the intended message), use
unittest.mock.patch.object(e40, 'clocks_by_definition',
side_effect=MethodFailed('planted second-route failure'))
(or equally direct controlled failure) to assert the specific
ValueError conversion and preferably __cause__. Existing
short-history tests already test genuine singular/no-fit logic.
Optionally replace the false fixture with a positive regression
showing two groups can give full-rank accumulated covariance,
and that the two routes agree. No need to hunt for a rare legal
104-draw singular history. No extra production machinery.
Run the focused E040 tests and report the correction. No full
suite rerun required if test-only. Minor nonblocking wording:
no-usable-setting message need not assert particular clock
positions, since other ill-conditioning can give the same result.

## 3. Next gates

After focused correction/recheck, recommend owner acceptance and
separate GO for native DEV pull, Backup.bat and
Run_Research.bat --no-update. If DEV still PB1595/OZ1712:
89 variants/33 families, PB1047 forecasts/1044 scores,
OZ408/405; three new variants only, no REBUILD, held reports
remade. If DEV already OZ1713, fresh fill411/408.
No existing forecasts recalculated; no INFRA flag for E040 code.
Review later documentation/release scope separately as needed.
Independent PROD new-draw comparison remains separate.
R042 repulsive clocks retained for future priorities; not built.
