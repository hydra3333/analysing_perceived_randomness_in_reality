# ChatGPT - independent RAT-181 E_075 code review

16 December 2026. CONDITIONAL PASS ed686c1: science PASS,
E75-B01 (independent final scores), E75-C01 (neutral fixtures),
E75-C02 (floating test assertions). All small local corrections.
No design reopening, no PC run/release authority.

## 1. Sources, scope and authority

Actual code commit ed686c1b5ea45522634f6d23b8719c7abfb2d457;
ratified spec doc/Predictive_Randomness_E75_Method_Specification_v0_5.md
at7f755cb blob6f36304dd77234346b7d7dc7b191a6ab0420fc5c.
Compared status changes with approved v0.4; no substantive change.
Actual log1224: owner RAT181 and build GO14:11; next1225,
RAT182, T052, EX334 Claude. No owner PC run authorised.
Read all nine family files, complete core5ae7065ad3fd3a7762e820176dd15dda3a34ab86,
variants dbe0796e2c3e5cb8da0187bf2027c3d23ab914c9,
test994eae9adcd8397fa4130fac75e309f910928a8d,
actual fault script fa82706fd97fb24f315b755c4900faef59558ca9,
actual E074 comparable final scoring and common contract/engine.
Compare7f755cb..ed686c1: ahead1 behind0, exactly10 added files,
zero modifications/deletions, nine E075 and one test.
Rule1119 PASS; no common/helper/template/engine/root changes,
no new dependency. No real draws/sites accessed.
Author reports31 tests,27 faults caught (snap re-planted after
syntax error),1483 suite in two parts1220+263,5 skips, pyflakes,
file form,93/35 discovery,12 full-length route checks,
vortex relative2.4e-14. These are author-reported, not an
independent repeat of entire suite/fault campaign. Fault script
counts any nonzero exit as caught; syntax error caveat accepted
because author specifically corrected and reran it. Preserve
distinction between import error and discriminating test failure.

## 2. Scientific code read: PASS

VariantSettings frozen, mapping proxy, three correct lines,
104 both games, correct IDs/view/metadata/entry wrappers.
Raw count route correct ordering and end correction, table snapshots
before update for omitted form. Each draw counted once. Historical
moments only t<T, last probe score uses fitted earlier evidence.
Centred route updates u outer products in proper order;
C=nM, a=n b; E2=nE, W2=n^2 W. Identity uses all transitions
including last, singles and adjacent computed apart from stored
table via centred dot products. Correct 4 n^2 E2, adjacent only
omitted variant. Python int squared/energy accumulation;
int64 intermediates safe at actual barrel sizes and histories.
Both identities independently checked (section3).
No cross-barrel/game pooling, date or target access; _config guards
view/task correspondence and future draw numbers. Existing engine
supplies validated ordered legal draws and forecast record;
no additional defensive framework requested.
Vortex: float cast before Gram, eigenvalue pairs / SVD pairs,
correct ramp, exact equal-row grouping then snap relative to
whole flow; separately written moments centred after guard,
target uses raw guarded flow. No epsilon strength suppression,
no unwanted near-tie grouping. Zero spread refusal; exact zero
score normalisation. Two routes' final formulas mathematically
right but implementation independence issue B01 below.
Engine-facing status, finite stored float check, correct tolerance,
probability NONE, MethodFailed->ValueError. No change to
engine contract, score scale or ranking. Verify assumes validated
record structure as existing E074; not requesting new malformed
record machinery. Shared input validation/config not scientific
calculation and not a problem.

## 3. Actual new independent execution

Local container Python/NumPy 2.3.5. Wrote independent centred
outer-product oracle using direct Frobenius energy sums, and
transcribed the committed raw-count loop and numerical projection/
guard/moment expressions for targeted checks. Not imported actual
repository package bytes; no full project/native suite here.
This distinction matters; static read actual committed files,
execution of independently written oracle/transcribed arithmetic.
Seed75181 invented histories 35/7/452,20/1/452,47/7/239,
each original and reversed, both variants: 4572 prefix identity
assertions and per-prefix exact raw/centred flow comparisons
passed. Original E,W:
35/7 omitted11452,1294227592; included8659,1392189764.
20/1 omitted910,3694838; included834,3874958.
47/7 omitted5620,621418240; included5942,734075400.
Exact K Fraction enumeration all ten 2/5 sets: sum centred
evidence0, W9.92e-23, variance2.976e-23 (3/10 W).
Independent oracle tables with transcribed numerical routines:
B route1 E224 W8960, (0,0,3.0000000000000027 twice,
-3.0000000000000027 twice); route2 E1344 W322560,
(0,0,3,3,-3,-3). Exact pair ties and structural zeroes.
Seed7507 prefix numerical comparison of the three 60-draw
histories showed no zero-pattern disagreement on this environment.
Additional legal short history DOES demonstrate the generic
zero-pattern assertion is not valid (C02). Not claiming an
actual failure of the committed 31-test suite on owner's PC.

## 4. Findings

E75-B01 - independence of final score arithmetic
(section5 literal ratified requirement "They share no part of
the calculation"; core module introduction "They share only
the constants"). Both circulation routes call _exact_scores,
both vortex routes call _vortex_scores. Shared refusal and
final numerator/denominator, sign, mapping and floating factor
are science calculation, not just common interface. A shared
erroneous score factor or sign can pass verify even though
E/W and energy identities agree (identities do not check scores).
Existing A/J/B and sign tests catch some shared mistakes; not
a substitute for independent route2 check. No current score
error alleged. E074's final score arithmetic is separately
written. Minimal remedy: leave route1 helpers; separately
write route2 final score arithmetic (same exact int division
for circulation; equivalent float expression for vortex,
positive zero), local W refusal. Do not duplicate common
input validation, metadata, wrapper, etc. Within-route sharing
between the two exact circulation variants is fine. No new
dependency/framework or spec change. A small mutation of only
route1 final scoring factor or sign on a clean record should
be rejected by route2's verify (both circulation and vortex).
Do not merely show a constant test caught it. This is required
before code PASS to meet ratified independence.

E75-C01 - explicit neutral evidence fixture
Section7 case3, section8 explicitly E=0 with unequal flows.
Existing H/C/F cover target flow zero with W positive and
often E nonzero; tests do not explicitly assert E=0, W>0,
nonzero unequal target flow. Actual oracle found:
n5 k1 numbers0..4
omitted draws [0,1,1,1] (one ball per draw),
included draws [0,0,1,1].
Both E=0 W=12 target[-3,0,1,1,1].
Route2 E=0 W=300 target[-15,0,5,5,5].
Expected all scores positive0.0, not MethodFailed.
Add one short fixture for both circulation routes/variants.
Vortex exact E=0 case can directly test zero evidence given
positive W and nonzero guarded flow, with independent score
arithmetic or a known history; do not manufacture a strength
snap or require floating cancellation to land exactly0.
Optional small improvement in existing actual wrong-state
identity test: clean record per LEFT_OUT and INCLUDED,
assert specific energy MethodFailed cause through verify in
both, not just direct core both plus generic mocked failure.
No large new test suite.

E75-C02 - floating numerical test assertions too strict
both_vortices helper currently asserts score==0 on route1 iff
score==0 on route2, even when E rounds exactly0 on only one.
This exceeds v0.5 2.4/5 and conflicts with explicit absolute
floor used immediately above. Actual targeted local execution
using exact oracle tables and transcribed committed arithmetic,
n5 k1 history [[3],[2],[1],[0]], route1 E6.661338147750939e-17,
W1.999999999999998, scores [0,-1.6653345369377385e-16,0,
1.6653345369377373e-16,0]; route2 E0, W49.999999999999986,
all scores0. Both pass verify; target guarded zero positions
agree, but helper's equality of SCORE zero positions fails.
This is a valid toy history, not a claim this is one of the
existing seeded tests or that native will fail. Keep numerical
tolerance for generic scores, require exact zero for actual
guard-imposed zero in each route (and exact structural ties);
specific B/C/F/G neutral fixtures should remain strict.
Also B test self.assertEqual(values[2], -values[4]) demands
exact opposite magnitudes, not required by guards. Values
within rounding of +3/-3 and exact pair ties are the spec.
Actual B with relabel permutation(0,1,2,4,3,5) gave route1
3.0 versus -3.0000000000000018 despite exact structural ties.
Use tolerance for opposite magnitudes; do not weaken exact
pair ties or snap zero tests. Existing unpermuted B passed
in this local calculation. No production change to fix a test.
For this tiny short-history regression, test tolerance/guard
properties rather than demand these particular roundoff bits
on another platform. Existing 1e-12 largest or absolute
floor is fine. Keep original known answer H fixtures exact.

## 5. Process and verdict

Science-to-code translation good: clean additive family,
two genuinely distinct table/projection/moment routes,
all ratified choices represented. Owner's third variant is
simple and useful. Author's own tests/mutations valuable,
especially B03 and H. Review found a small common-mode
verification gap and two avoidable test issues; none requires
redesign. Correct these, run focused tests and appropriate
mutations, report results, then focused recheck only. No
unnecessary re-run of synthetic sensitivity worlds.
Actual full suite not independently executed. No owner PC
run or release until separate GO after acceptance.
93/35 is DEV discovery in build copy, not installed trees.
Next entry1225, RAT182, T052, EX334 Claude.
Only reviewer paper written; no code or Claude record edits.

END.
