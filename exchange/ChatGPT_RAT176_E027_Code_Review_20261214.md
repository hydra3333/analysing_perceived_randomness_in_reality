# RAT-176 E027 code review - scientific implementation PASS

14 December 2026. Actual ratified v0.3 spec blob
7feb2c644b8631f07e3f977fe79e7e8b6c7ae23c; source334f987,
records78b5a2f, entry1163. Core63398ec8205289eb60b5ebc18f36e51c18490747,
settings cbf6ded34a829e2a319d13ff29f4ce7d74826d44,
tests1b3630fa65b035c04dcf221174ed55e0f50aa16d.
Actual compare334f987^..78b5a2f: exactly7 added family files
and1 test, no existing DEV file modified. Rule1119 PASS.

Both routes conform: latest as query not candidate; every
eligible earlier position has known successor, including
D_T as successor of D_(T-1). Sets/sort versus integer matrix/
histogram; each computes threshold and selects all ties,
base D2..DT, aligned mask applied to X[1:], counts converted
to Python int before Fraction. Exact rational subtraction
then float once, finite check, no probability. Both variants
full history, K3/12, minimum52 both games, separate barrels.
All-zero when all candidates chosen even positive theta;
exact zero sum, no forced differentiation. Correct v0.3
single-ball limitation disclosure, no real-data tuning.
Both declarations and wrappers checked, config rejects
wrong view/identity and future rows, min check before scoring.
verify exact float equality through zero tolerance, finite
stored float type/count, probability NONE; local MethodFailed
converted ValueError. No leakage, no science changes elsewhere.

Actual independent scratch JS executed: seed176, six legal
barrel/history combinations (35/7 T52/452,47/7 T52/239,
20/1 T52/452),20 histories each including all-same, both K.
Set/sort counts compared against overlap-bin accumulated
successor counts, reduced exact integer fractions; 240
neighbourhoods,8160 scores agree, exact sum zero every case,
41 all-candidate selections. Scratch checks mathematics,
not imported project code, native job or timing benchmark.

Six new tests read: both toy pins, integration pins all
three profiles with theta/m, self exclusion/all-same/
adjacent successor, seeded fixed cardinality, float conversion,
variant constants and diagnose. Actual diagnose.py and
diagnostic_cases.check_named_variant inspected: per declared
game positive first target, repeated result, target/later
draw changes and altered-score refusal asserted. However,
one draw below minimum is REPORTED, NOT JUDGED, as the
diagnostic explicitly says. RAT176 section8 explicitly
requires 51/52 assertions. E27-C01: one small test gap,
not algorithm defect. Recommend assert the already-reported
51-draw INSUFFICIENT_HISTORY for each variant/game (or direct
fixture assertion). If owner prefers defer with existing
boundary tests, record explicit owner acceptance of deviation;
do not silently claim done. No need full suite rerun for
this isolated change. No other blocking finding.
Unused float indicator_matrix copied from boilerplate is
not used by either route; harmless, optional remove at
next relevant edit, no churn/fingerprint change requested.

Claude reports6 tests,9 mutations caught,83 discovered,
0 problems, infra unchanged; whole suite NOT rerun since
1149. Reviewer has not independently run actual Python
repository tests. RAT176 cost clause calls for measurement;
no measured cost given in relay, use native DEV first
fill and per-call method times before operational acceptance
(owner decides; no unnecessary benchmark campaign).

Disposition: scientific code PASS. C01 small test-only
completion recommended (or explicit owner deferral); no
production code correction required. Recommend owner GO
for ordinary DEV pull, backup, --no-update after decision
on C01. Expected new PB802/800, OZ376/374 (2 x 401/400
and2 x188/187),83 variants/31 families, no infra REBUILD.
QA and both PRODs81/30 release151524. R039 parked by owner
until Claude has more allowance; no design/code GO there.
No release/install authority. No new research GO.

END.
