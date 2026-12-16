# ChatGPT independent code review - RAT-182 E_056

16 December 2026. FINAL PASS of build38405fc.
All four variants scientifically and technically PASS.
Rule1119 PASS. No blocking findings. Recommend owner acceptance
and separate native DEV run GO; release under ordinary gates.
This review does not authorise a PC run or release.

## 1. Sources and scope

Actual ratified specification
doc/Predictive_Randomness_E56_Method_Specification_v0_4.md
21e4180555e8e1055b1be0f9c3073cb76102f42b
blob5cabae842dd2603b1ff41f14397b94a18c0f6f2b,
reported SHA256 c5d33eb8a31b38a29ce22ed6b06c0ad30361daa997cb76422aee9afed97e6302.
Compared actual v0.4 text with confirmed v0.3 at9120766;
status lines and agreed wording only. Read actual named
replacement tool make_e56_v0_4.py blob3c32d09ce0531d848efe81b5c06d817d6a714a96.
No changed scientific formula or test requirement.

Actual build38405fc, read entire core
a_p_r_i_r_DEV/src/methods/E_056/core_v1.py
blob7e4d0c81f739758c0922f56c77449150e69c8fc8,
variants.py blob17e68c32f6edac67708d32376847b889ba71098c,
__init__.py blobf5c7a6eadb20596d4fa3d1cdebfe705adbec63d5,
all four method.py and VARIANT.json files, entire test
a_p_r_i_r_DEV/tests/test_research_method_E_056.py
blobf93b4eb48a0a37ce8f3ff64f3e83f165c4e4f43d,
actual exchange/CLAUDE_WEB_TOOLS/e56/plant_e056_faults.py
blob36fa4fd958cebe1d30c1d1953fab314937df9dba.
Read unchanged common game/profile/output contract and engine
compute_target and readout.method_facing_record, method_api.
Actual log1235-1236 blobfd82601299e3b5d1b32218ecfba4798888ee8349.
Owner17:27 ratified RAT182/build GO, Claude concurred.
H1v115 cff266a blob95b698ea13932cb9a7260da2f997e22533f35155.
H2v104 at39d77a8 and blurb91279be. H1v115 names v103;
please record current v104 pointer in next ordinary update.
DEV source97/36; owner PC trees still93/35 at cutoff.
Next1237, RAT183, EX334 Claude, T052.

This is a static source/test review and assessment of author
reported checks, not independent execution of the production
package, suite or mutation campaign. Earlier mathematical
review9106b40 and final spec confirmationf3ec5ef stand.
No real draw data or lottery site accessed, no code changed.
No native timings or predictive results inferred.

## 2. Additive boundary and identities - PASS

Actual compare21e4180..38405fc: ahead1, behind0, exactly
12 added files, zero modifications/deletions. Eleven family
files (three shared within family, eight variant files) and
one test, precisely specified. No common, engine, updater,
reporting, installer, template, root change or dependency.
Rule1119 PASS. Frozen VariantSettings, MappingProxyType,
memory settings0,12/13,1, DIRECT unused0.0. All min104.
Each manifest both games, UNORDERED_SET, correct family,
variant ID, files and three family helpers. Wrapper checks
own variant before forwarding compute/verify, correct IDs.
Same-route family-local helper reuse; no global helper edit.
No clock/random/network/file data read by scientific routes.
No state retained across calls.

## 3. Science and independence - PASS

Route1 _Spans.rules and move_on give strict pre-origin
LAST t-1, RECENT previous12 excluding last, LONG older.
At zero-based t=13 RECENT draws0..11; after origin13 move
draw12 in, draw0 out; origin14 LONG0, RECENT1..12,
LAST13. First speaking origins2/3/15 in one-based notation.
Integer centred values n*r-R, Q and sqrt(cQ); exact silent
zeros. Feature formed before outcome; break at target before
any success update. G drawn feature sum, V squared feature
norm times fair c, then L_next=memory*L+a. Trace only for
tests; no change to forecast. Signed G/V, no loss of negative
sign, V<=0 refusal, positive zero normalized. No arbitrary
epsilon. Fixed settings not selected from historical outcomes.
Direct uses pre-origin success totals/active counts, adds
count even for success0, not for silent rule. Correct break
at target, no extra G/V. Direct score raw feature, +0.0;
refusal only no earlier active rule.

Route2 independent cumulative incidence recount at each
origin, mean centring, explicit all-equal row zero, own
sqrt(c*norm2); independent of rolling route1. Strict lower
discount matrix powers, 0^0=1, no same-origin success.
G from quadratic forms on historical rows only, V from full
3x3 Gram incl cross terms, target last row. Required square
identity for lambda>0, agreed tolerance
abs(G_sq-G)<=1e-9*max(1,sum successes^2). No identity lambda0.
Independent _scores_by_strength, separate refusal and
positive zero. No call to route1 final scoring.
Direct route2 active row count from table[:T], sum table
times incidence, divide by count, independent target arithmetic
and refusal, no fortunefit. Equal raw values produce equal
components and scores within each route. Relabelling mathematical
equivariance within specified rounding. No exact cross-platform
floating rank equality asserted.

This matches all four ratified algorithms. Full memory remains
nonfading second-order comparator; direct is first-order
marginal panel control, not a joint covariance fit. No change
to scientific interpretation. Negative strength is a fitted
direction, not negative prospective performance. TOP/WORST
from same frozen scores by unchanged engine.

## 4. Engine and refusal checks - PASS

_config checks method, variant, unordered view without dates,
identity match and every draw strictly before target.
Public minimum104 returns empty MethodOutput; rows separated
by game's actual barrels, main and PB only, no supplementary
predictor or cross-game pooling. Float ScoredRanking for all
labels, probability=None. Engine readout converts scores to
one ranking and TOP/WORST, validates finite scores. Method-facing
record shape for insufficient and available matches verify.
Verify finite float, count, barrel IDs, record status, no
probability, diagnostic None, pointwise specified tolerance;
MethodFailed from second route translated to ValueError,
correct engine treatment. Existing reader/contract already
validate legal input and shapes. No new general validator
or defensive infrastructure needed. No action on hypothetical
invalid future game profiles. No run authority here.

## 5. Tests and reported evidence - PASS

Actual26 tests read, including known exact A/G, persistent
same and alternating histories C/D, square identity E,
short-history F, real-size every prefix and reversals.
Full-length invented route agreement reported1.4e-14
fortunes and7.7e-15 direct relative to largest score;
route1 vs scratch6.2e-15. These are author reported, not
independent rerun. Exact A/G fraction checks and early
origin span, scaling enumeration, independent route
comparison, strict prefix leakage tests. Actual G summed
drawn feature as spec, scratch L*a mathematically equivalent;
changed bit-equality to tolerance correctly. No false
requirement that different floating operation orders match bits.

Identity test modifies only final discount row, last success
rather than inert first success. G from earlier rows unchanged;
checks exact refusal cause at both positive lambdas and
verify MethodFailed->ValueError, clean accepted before and after.
Memory1 shift matrix equals lower diagonal identity. Held
wrong final scoring x1.5 and sign through compute AND verify,
all four forms; actual shared-scoring plants correctly call
wrong route1 helpers and are discriminated by those tests.
This satisfies E75-B01 lesson. +/-0 neutral arithmetic with
positive V, V=0 refused, direct n4 k2 [{0,1},{0,2}] active
count1 success0 and all +0, not refused. Active count vs
silent tested (LONG26/40); 103/104 both games all variants.
Renaming, structural ties, signed weights, changed score
refusal, generic diagnose and malformed draws covered.
Test helper comparison uses largest score scale for route
agreement, not exactly per-label verify criterion; actual
verify uses specified per-label tolerance and has public
acceptance tests. No numerical concern from reported margins.
No separate target-zero-only fixture demanded; code directly
multiplies finite fitted strength by zero, or returns direct
zero feature. No new testing campaign requested.

Actual mutation tool25 entries, copies test tree excluding
data/cache folders; exact-once text match, compiles altered
file, runs family tests, distinguishes broken compile from
caught. Read actual plants and tests, not independently run.
Reported25/25 caught,0 broken; suite1512 reported OK,5 skips
(1249 discovery +263 source-path modules); pyflakes/file
form clean; discovery97 variants/36 families. Treat these
as author test records, no independent full suite claim.

Nonblocking evidence precision, not a production defect:
plant labelled "direct: a fitted strength multiplied on
(the variant scored as a fortune variant)" changes variant
settings to FORTUNES memory1.0. It tests wrong dispatch,
not an isolated extra fitted multiplier of the direct
feature. The held wrong-scale test and independent known
answer direct scores already test wrong scaling. Similarly
premature fortune and direct weight plants insert an early
update without removing the later update; they test
premature AND duplicate update. Correct descriptions when
recording next; do not describe them as isolated faults.
No extra mutation infrastructure, no mandatory rerun and
no hold on acceptance on that account. If an isolated
extra direct multiplier is later useful, plant that literal
fault in direct scoring. Do not claim already executed.
Nothing in this qualification undermines the correct
calculation or independent score verification.

## 6. Process and next

Process went well. Author addressed two meaningful test
issues before submission (rounding comparison and inert
first-success fault), incorporated the held-scoring and
neutral fixture lessons, kept direct variant simple and
all code additive. No over-engineering found.
Minor fault-description precision as above. No outstanding
blocking finding. No design reopening, no more variants,
no optimisation now. Reported cloud cost under.02s/call,
not independently timed or owner native measurement.
Normal native acceptance and release gates remain separate.
RAT182 build static FINAL PASS; recommend owner acceptance
and separate DEV no-update run GO, then usual release
with Appendix B and README updates.97/36 after installations.
Thursday cross-PC comparison use actual installed count.
Smith chart discussion still held until E56 completion,
owner to relay turn2; no new method/spec/order authority.
No real data access. No production source changed by reviewer.

END.
