# E_077 - independent code review (RAT-185)

17 December 2026. ChatGPT independent reviewer.
**FINAL CODE REVIEW PASS** on 02a2b3de35ed05b0fa79f83bbae3ccb21cadca94.
No blocking findings. Rule1119 PASS. Template impact NONE.
No new dependency. Recommend owner's separate native DEV GO.
This review authorises neither execution on owner PCs nor release.

## 1. Scope and evidence

Actual ratified specification v0.3 at f394aed:
doc/Predictive_Randomness_E77_Method_Specification_v0_3.md
blob861bda39728b591e10e37c917e1ce467d8ad7c42.
Compared its changed lines against passed v0.2 (0db5de0);
ratified-copy wording points correctly incorporated, no
algorithm, rule or variant change. RAT185 and build GO
recorded1263; actual decision log through1264 read.
Actual compare 02a2b3d^..02a2b3d: 15 added, zero modified,
zero deleted. Eleven family files, one new family test,
one mutation tool, two printed evidence files. No existing
method, shared helper, engine, evaluator, template, updater
or installer change. Only existing numpy and standard lib.
All four declaration files and wrappers checked against
frozen variants.py and public interface; family ID E_077,
method E_77. UNORDERED_SET, both games, min104 both.
core_v1.py blob9a634f5ff08f174802653e23d6d9a1f3d52743ee,
variants.py blobfd9d7ea11d478b7c37d1476c1c23fc30503afd72,
test_research_method_E_077.py blob2c7580d5a1342702a9f679bae0105bff79a9871a.
Actual source, all tests and fault tool read. Also actual
unchanged forecast_engine, readout and relevant contract
assembly inspected. This is a static code review; no new
independent execution claimed. Under1257 earlier independent
math check19750f3/e3a50e4, independently reproduced by
Claude1262, supports design, not execution of this build.
No real draws/sites accessed.

## 2. Scientific implementation - PASS

variant_values computes p, theta, eta, boosts and rho as
ratified. MOBIUS26/52, LINEAR52, BEYOND52 immutable settings.
variance_constant correct without-replacement multiplier.
Common mathematical constants and settings permitted;
no fitted state/result shared between routes.

Route1 readouts_by_recurrence starts all states0; at each
origin raw w=R*state, centred via math.fsum; only AFTER
readout consumes draw. Low-based label translation correct.
Last origin=T after exactly T draws, no further update.
sums_plain iterates exactly T drawn lists and prior feature
rows, not target; correct G and every cross-product; fsum
over numbers, ordinary oldest-first origin accumulation.
fit_plain correct c, determinant/trace rule, closed2x2 solve.
_fit_and_score_1 evaluates target row, genuine Python floats,
+0.0 normalization, finite final scores. No exact-zero
neutral rule, no random selection or grids.

Route2 readouts_by_product uses left multiplication by
[[R,a],[aR,1]], correct four entries and state ratio P01/P11.
Scale abs(new P11) checked finite/positive, entire product
rescaled; state never fed back into scalar recurrence.
Convolution uses (rho R)^lag and leading zero origin;
readout R applied exactly once to convolution output.
Independent centring, G/V via einsum, own trace/det,
numpy.linalg.solve, final matrix product, finite and +0.0.
No sharing route1 fit, residual rows or scores.

Fourth variant: both feature tables at same prior origins,
nominal52 both. residual_rows_plain: correct S_LL, S_ML
orientation and actual specified four closed numerators over
unscaled determinant. c applied to control V rule; cancels
in B. rows M - B L including target, no further centring.
residual_rows_arrays: cross=c*sum M L^T, own V_LL and
transposed solve then transpose back, correct B. Both fit
direct residual rows, never use Schur subtraction in code.
Control usability then residual usability; no V_MM fit.
B local per call, no retained state, no use target rows
in projection or fit; historical full permitted B intentional,
not a claim historical B was predictable at each origin.
No change to statistical interpretation or output.

## 3. Numerical and interface checks - PASS

Prior B01/B02 build watchpoints satisfied:
- Scalar denominator checked finite and nonzero before divide.
  Every updated state finite, Mobius modulus <=1+1e-9.
  Matrix scale checked before division; state finite/rim
  each origin including final. Linear state finite, NO
  disk constraint (see minor metadata correction below).
  No clipping, reset, shrink or fallback.
- Both own trace/shape checks as specified; G/V finite,
  B finite, output finite. _solve_2 catches LinAlgError and
  checks solution. fit_plain does not independently check
  beta finite before returning but _fit_and_score_1 checks
  every score; bounded production features and accepted
  V rule give ample tested margin. No need for extra
  arbitrary overflow/precision machinery.
- verify uses genuine float, per-label tolerance, found
  and expected finite, same status and barrel identities,
  no probability/diagnostic. MethodFailed -> ValueError.
  No production near-copy exemption or relaxed tolerance.
- compute and verify use matching task/view, no dates,
  no draws at/after target; engine builds validated views
  with game cardinality/chronology. _check_draws validates
  uniform legal sets/ranges; no need add broad input
  hardening beyond engine contract. 103 returns empty,
  104 normal. Actual readout.method_facing_record(None)
  provides empty insufficient record as verifier expects;
  engine catches MethodFailed/ValueError as METHOD_FAILED,
  no fabricated forecast. One ranking yields TOP/WORST
  through unchanged readout/tie rule; no new evaluator.
  Native run must show no unexpected method refusals.

## 4. Tests and evidence - PASS with explicit limitation

Actual family tests include A-C separate raw known answers,
D/F/G scores and B, G/V workings, short separate outcomes,
prefixes 1..120, 4096 six-draw toy histories all four
variants, required stress104/1000 and scoped3000, modulus,
floor/guard fixtures, conjugation/renaming/ties, residual
copies and near-copy handling, Schur/G/Q identities,
per-target B and no leakage, changed score/NaN rejection,
held route1 scale/sign faults through compute AND verify,
public minimum both games, interface diagnose. Test helper
checks each score finite and pointwise, not max of NaNs.
The smaller six-draw toy enumeration in build vs scratch's
seven-draw enumeration is proportionate, not loss of a
ratified numerical requirement. v0.2's broader author
evidence retained. No repeat of large synthetic campaign.

Read actual author outputs under exchange/CLAUDE_WEB_TOOLS/e77/:
test_e077_output_20261217.txt blob3279b4b2c99193a0a9af80c79ff94e5f96f70a31:
28 tests OK,30.271s.
plant_e077_faults.py blob1bad3c0a8a815cdcabf9b15508088e427652f341;
plant_e077_faults_output_20261217.txt
blob6167cae2a4f0863e3f2db7fa60cdd34d6c50eb3f:
37 compiled plants caught,0 broken, exit0. Reviewed actual
replacement pairs and recorded output; no independent rerun.
Orientation plants change named routes, correct scope;
raw known answers can catch transformations invisible to
scores. Shared final arithmetic plant changes both call sites.
Guard removed / denominator removed may cause unexpected
exception; an error in a test asserting correct refusal is
substantive. Harness counts any failing test invocation,
not necessarily a named assertion; output provides failure
counts only. Thus 37/37 is author-reported mutation evidence,
not proof of a particular failed assertion for every plant.
No need rerun whole campaign. Rescaling removal deliberately
not planted, as ratified. No claim actual source was executed
by reviewer. Discovery104/38 none refused per1264.

Full DEV suite in cloud: 1318 tests and 13 import errors in
shared fixture (_common), reported at1264. No full-suite
PASS or definitive proof of environmental diagnosis claimed.
Actual diff establishes no existing/shared code changes.
Owner accepted family-specific tests + discovery for purely
additive builds (1264); accept scope, not a waiver for future
shared changes. No further whole-suite gate now. Native
run remains separate owner authority, not guaranteed.

## 5. Nonblocking C03 - small evidence/documentation points

(a) LINEAR_MEMORY52_V1/VARIANT.json description says a
state leaving disk by more than1e-9 is guarded. Linear
control is not a disk state; code correctly tests only
finiteness. BEYOND description should likewise restrict
rim guard to Mobius state. Clarify when convenient before
release flags/docs (metadata fingerprint as normal for new
unreleased variants). No scientific code change.
(b) Spec lists "rotation applied after the move" among
examples of faults. Actual plant instead "readout read
before rotation" and separately control stepped from
unrotated state; both accurately named, not the composition
reversal. Raw known answers pin actual move order. Do not
claim the unplanted composition reversal was tested.
An alternate composition can be conjugate by fixed rotation,
hence invisible to fitted scores; raw checks suffice.
No extra mutation campaign required.
(c) Test names for F and workings promise G/V/B comparison;
F checks route2 G and scores, but not its V/beta separately
against exact fractions; workings checks residual B/rows
but not directly residual G/V across routes. This is
adequately supported by actual final scoring and separate
identities in both routes. If convenient add a small direct
assertion for route2 V/beta of F and residual G/V at ordinary
300 draws. Likewise direct control singular fixture and
mock solve failure would make error-path evidence more
explicit. No extra test gate; implementation inspected.
Build stress tests don't print shape/trace share; previously
archived scratch reports them, so don't claim fresh printed
diagnostics from build. No new output/report machinery.
These are nonblocking, no change to accepted algorithm,
no mandatory re-review or repeat full tests. If edits made,
normal focused checks and record before release.

## 6. Conclusion, next action, process

FINAL CODE REVIEW PASS; no blockers. Rule1119 PASS;
template impact NONE; no new dependency. Existing results
untouched. Four new variants, DEV discovery104/38.
Recommend owner GO for usual DEV native run, at current
PB1595/OZ1713 baseline if unchanged: four new variants only,
no REBUILD; PB1396 forecasts/1392 scores, Oz548/544.
10/10 workers verified if same owner setup; actual counts
depend on current draw history. Check normal finish,
warnings/refusals, native costs, prevailing lines and backup
as usual. Do not run or release absent owner's word.
Cloud estimate first three 0.01-0.03s, fourth0.03-0.07s,
author-reported, not native. Owner decides acceptable cost.
Release with docs after acceptance on separate owner GO.
R046 after Mobius build per owner1246/1259; latest relay
places discussion after current release. No new design
work under this review. Read live records before action
(entry1265, RAT186, EX334 Claude, T052 at cutoff).
Process: numerical caution implemented without new
infrastructure; actual separate routes and additive scope
support acceptance. New evidence practice retained.
END.
