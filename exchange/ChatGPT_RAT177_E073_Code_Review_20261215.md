# ChatGPT independent code review - RAT-177 E_073 (15 December 2026)

Verdict: PASS. No blocking findings. Recommend owner acceptance of code
and separate GO for native DEV pull, Backup.bat and Run_Research.bat
--no-update. No release/install GO implied.

## Scope and evidence

Read actual main d827ffc2f8629e6423908337abf4c7663e29ea6a,
ratified specification doc/Predictive_Randomness_E73_Method_Specification_v0_2.md
(blob6ba5739ab1e0ed0b9d64ee7a467d7bbded7aab8a), log1185-1186,
all nine E_073 files and test_research_method_E_073.py.
Core blob2fffe25ceeb6cbfbdcfc7de092f374fd62f4af8f.
Compared 5f9ed39..d827ffc: exactly ten added DEV files (nine family
files, one test); no existing DEV files changed. Other changes are
ratified specification, reviewer priorities0.11 and Claude records.
Read code commit1fa694a and test commit9233652 file lists.
Rule1119 PASS; existing public contracts used, numpy already required.
Template/boilerplate impact NONE. No new dependency, infrastructure
flag or existing-method recalculation justified by this change.

## Scientific and implementation trace

Grid and constants match RAT177: standing 9, wave 42 each; 104 minimum;
mode1..3, M4/16/64, alpha0 and thirteen declared revival times.
Route1 deposits B, opposite rotations for p and conjugate representation r,
pre-update G,V, post-update next field, orthogonal amplitude moment and
centered intensity all match specification. Route2 explicit even circulant
with 2 rho/n, independently propagates n complex values, computes G,V
from positions. Shared constants, grid, selection and final formatting
appropriate; no dependence on route1's computed state or choice.
Floor V<=1e-12, finite check, band relative1e-9, first usable tied grid,
signed G/V and finite float scores match. Degeneracy fixtures including
103 cancelling then ordinary last draw implemented.
Public config rejects wrong identity/view/dates and target-or-later
draw numbers. Uses every earlier row, separate profiles/barrels;
no file/network/clock/random access or retained state.
Minimum history and score-only public outputs match; verify independent
scores with declared tolerance, rejects failed route2 and wrong probability.
All manifests and wrapper identities align; local helper fingerprints declared.

## Tests and environmental exception

Read tests: grids, direct definition on all three barrel shapes, A/B/C,
hand A, symmetric ties within tolerance, route agreement at full lengths,
direct choice tests, D and 103+1 and mixed fixtures, minimum, verifier
alteration/refusal, variant/template checks. Proportionate coverage.
K1-K4 test uses direct definition rather than actual position matrix
(despite class docstring); route-vs-definition tests exercise the matrix,
so not blocking. Earlier-history change test is useful; its final
draws[:110] equality is tautological for a 110-row list, but actual
_config future-draw guard and pre-update trace correct. Optional local
test of that guard when convenient; no additional cycle required.
Claude reports 15 tests pass and 15 planted faults caught, pyflakes
clean, file form clean and discovery86/32. Not independently rerun.

Read actual existing test_research_job_under_lock.py
(blob462613773b31631bc60a60f760219f0a7839c409) and
test_research_worker_placement.py (blobefe8118c8b37958ac61f67635a9c451659baabfc).
First uses threading.Timer(_thread.interrupt_main), second uses
signal.raise_signal(SIGINT) and expects KeyboardInterrupt.
Independent small Python experiment: both calls produce no exception
with SIG_IGN; both raise KeyboardInterrupt with default_int_handler.
This supports Claude's explanation of background inherited SIG_IGN
and reported foreground passes. No existing code changed. Accept as
environmental, no full rerun needed. Preserve actual initial 1408 tests,
2 failures, 5 skipped and reported foreground passes; not an initial
clean full-suite PASS. No native testing by reviewer.

## Native DEV acceptance counts

With unchanged histories PB1595 (452 draws) and OZ1712 (239 draws),
104 minimum gives 349 forecasts/348 scores per variant PB, 136/135 OZ.
Three variants: PB1047/1044, OZ408/405, correct for fresh fill.
If DEV already has OZ1713 (240 draws) and none of E073 forecasts
has yet been made, fresh fill gives 137/136 per variant, OZ411/408,
not 409/408. A different incremental state could give different
counts; check actual initial state before supplying owner run sheet.
Cloud cost reported about100 worker-seconds; native timing still to
measure. Expect no INFRA rebuild; no change to existing forecasts or
scores from E073 alone. Existing report refresh normal.
No real results accessed. No independent full-suite, mutation or native
run performed; static review and signal micro-experiment only.
Owner alone authorises native run and release. R041 remains for later
release; independent cross-PC ordinary run after Oz Lotto still pending.

END.
