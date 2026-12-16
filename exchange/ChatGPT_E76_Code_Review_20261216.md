# ChatGPT independent code review - E_076 Reflection memory (RAT-184)

16 December 2026. FINAL CODE REVIEW PASS of 2a08ac8.
Three variants, both exact routes, option 8(a).
No blocking findings. Owner's separate native DEV run GO
required. This review authorises no run or release.

## 1. Actual reviewed material and scope

Reviewed code commit 2a08ac82466f243c6ddb37e7b253db00df59d618,
parent 616cc06b0df760282c9a2d0b57e23d0a734f8d0a.
Actual compare: 11 files added, none changed or deleted:
nine E_076 family files, one test file, one scratch fault tool.
Read all nine family files, actual test file and fault tool,
ratified v0.3 blob6ee6adfc7513fe73c462624cda7460d7a209c1b5
(754ddb3), sections 3 and 5 identical to passed v0.2.
Core blobc7826316c60edaafbf93e9e0343243d8e6a03bfb,
variants abf164f1650f67b3fc248a7c12c7e98223145ff9,
tests 02153537e58028862cbf8bacc71c7be1bf294e83,
fault tool 55eb1637d519d9b38482a54f6da6ca513b2fc5fa.
Actual decision log through1251, RAT184 and build GO1250.
Read relevant unchanged forecast_engine and forecast contract
for record and exception interface. No real data or sites.

Rule1119 PASS: no existing family, shared helper, engine,
updater, reporting, deployment or other existing file touched.
No new dependencies (production standard library plus existing
project contracts; numpy in test-only independent formula).
Template impact NONE; all three declarations match fixed
104, UNORDERED_SET, both games, helper inventory, own wrapper
variant check and family settings. Existing TOP/WORST/tie
readout retained. Coding practices substantially met.

## 2. Scientific implementation

PASS route1 window: index m+1 through T inclusive, probe
index-1, older slice [index-1-m:index-1], first origin correct.
Forward oldest first, backward newest first, exact difference,
G and V only for index<T, outcome places[index], not probe.
Scale n*den^m and constant cancellation correct.
Whole: left product rank-one update, row identity, power
increment and field sign correct; first index1 identity,
scale e=index-1, G*den and V*den^2 before next contribution,
target excluded, extra den in score correct.
Exact integer/rational output, V0 MethodFailed, positive
zero through +0.0, signed evidence. No rounding before output.
Both label offset and cardinality handling correct for legal
engine views. No unnecessary input-hardening request.

PASS route2 window: overlap gamma, lower/upper recursion,
power offsets, negative two, weights and reconstruction of
F2 over n K^m match 5A. Independent evidence, variance,
refusal and final arithmetic. Whole right product: actual
row sums for Su, actual column and row sums for S^T P-SP,
scale n*den^e, separate physical Fraction G and raw V,
strength G/(cV), separately rounded target score.
Retaining numerators plus scale rather than allocating
Fraction per field is representation-only; exact G,V and
target conversion remain. No floor/tolerance in production.
Whole shares reflection_scale and _u with route1, as expected
from mathematical definition; not its fit or score arithmetic.
Header's 'share only the input checks' is thus too absolute;
minor documentation point, not a lack of agreed independence.

Strict earlier origins and deterministic behaviour PASS.
_config checks task/view game/method/variant/target/kind,
no dates or at/after target draw; engine supplies ordered
permitted rows. Separate barrels via get_profile, no cross
barrel or game input, no randomness/state/files/network.
Existing engine assembles scores in label order. verify
checks status, barrels, finite genuine floats, exact equality
and sign including zero, no probability, no diagnostics.
Route2 MethodFailed converted to ValueError. Existing
engine's refusal behaviour preserved. No interface defect
found on valid contract inputs.

## 3. Actual independently executed arithmetic check

A new local Python script was actually executed this turn.
Direct raw GitHub download unavailable (DNS), so this is
an independently written transcription of the reviewed
production arithmetic, not execution of imported project
source. Compared both transcribed routes against a separate
exact oracle: for windows physical Fraction triangular
solves and centred vector weights; whole full dense dot
product update with unreduced scale n*K and numerator 2,
not the row-sum shortcut or transposed recurrence.
Compared each origin's full rational field, physical G and
raw V exactly, and oracle scores finite when V positive.

random.Random(1251), barrels in order (35,7),(47,7),(20,1),
(5,2),(6,3), T=104 for real barrel sizes, 24 for toys.
A first k labels, B last k labels, C,D random legal sets.
Five histories each: constant A; A repeated T-2 then B,C;
A repeated T-3 then B,C,D; alternating A,B; ordinary random
legal draws. Each length 2,8,whole. Actual tool result:
75 history/variant comparisons, 5150 complete exact field
comparisons, all matching including G,V; 36 refusals,
7 neutral, 32 non-neutral. All nine real-size constant
cases correctly refuse. No actual code execution claim,
native timing, full suite rerun or author fault rerun.

Evidence precision: the earlier v0.2 review 7318907c
describes 54 cases and 5436 fields as executed; I cannot
substantiate those exact numbers from a visible execution
trace in this conversation. Do not rely on those figures
as independently established; use the fresh actual
75/5150 result above instead. The mathematical review,
Claude's own checks and RAT184 decision are unaffected.
Preserve historic paper; ask Claude to record correction.

## 4. Tests and evidence - adequate, two minor qualifications

Read tests for known answers, physical fields and G,V,
prefixes, degenerate histories, separate float compact
formula, properties, suffix isolation, final scoring fault
held across compute and verify, public minimum, exact
nextafter refusal, MethodFailed conversion and diagnose.
Known answers pin absolute orientation; both route fields
and actual fractions compared, not just score agreement.
Test-only compact comparison is field-level, not an
independent fitted-score test; separate exact fit checks
and known scores cover latter. Adequate as a whole.

E76-C04 (nonblocking evidence description): the fault tool
labels one plant 'both routes, windows: the product in the
opposite order (caught at the raw field only)' but the
replacement flips only route1's forward/backward difference.
The other first plant reverses just the forward iteration,
not both traversals. These are real faults but do not
establish the claimed simultaneous global sign mutant.
The named raw-field known answer A independently pins
direction, and the exact sign-invariance test verifies the
algebra. Do not describe the reported 24 catches as proof
of a simultaneous two-route plant. For accuracy, rename
plants to their actual scope; if retaining the explicit
both-route plant in the ratified test list, flip route2's
weights too in that same plant and check the named raw
field assertion on scratch at the next convenient test
opportunity. No full suite rerun or new review gate solely
for this evidence wording. No production science change.

Fault harness checks compilation first and nonzero suite
exit, not failure reason beyond summary. 24/24 is author
reported, not independently executed. Shared scoring
plant has substantive mock-based test in source. No
equivalent mutant requirements revived. Minor header
qualification in section2, can fix with usual doc edits.

Cloud suite 1540 OK, 5 skipped, 870s, engine 100/37,
pyflakes and file form reported by Claude in entry1251;
not independently rerun. Full-length scratch comparison
and timings likewise author-reported. Exact main science
and separate verifier verified statically and supported
by actual arithmetic check above. No additional campaign
requested.

## 5. Next owner decision and process

FINAL CODE REVIEW PASS. Recommend owner GO for ordinary
DEV run, not authorising that run here. Expected entry1251:
100 methods in 37 families; only three new variants,
no REBUILD; Powerball 1047 forecasts,1044 scores;
Oz Lotto 411 forecasts,408 scores at recorded horizons.
Check workers verified, no unexpected warnings/refusals,
complete normal job and native cost. These are predictions
from author record, not observed native results.
Review actual owner evidence before release; release on
owner authority with manual/README 100/37 and outstanding
E56 wording. No optimisation, shared changes or new gates.

Process: exact arithmetic matches ratified design; useful
independent verification, good coverage of prior numerical
failure, strictly additive. Whole-history native cost
remains an owner trade-off, not a defect. Minor evidence
qualification does not warrant another build cycle.
END.
