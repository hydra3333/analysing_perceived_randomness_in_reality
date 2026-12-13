# RAT-172 E_011 code review - conditional pass, E_033 may proceed

14 December 2026. Independent reviewer, heightened Opus scrutiny.
Reviewed E_011 at b81dbf2 (core blob 5fcdb55546ee23c79f6b93941480dd51f7ee80ca,
test blob 7eba02b676a35f4b2f3eeb41ad46b2c7905aa996), both variant entry
files/declarations, settings, package, RAT-172 specification and existing
forecast engine and diagnostic contract. Cold read; no independent native
execution or full suite run. Claude's reported cloud results are evidence,
not results of the reviewer's execution.

Mathematics PASS. Route 1 starts with certain new state before first
draw, then uses H and (1-H) times each posterior, correct suffix counts,
likelihood update and row normalisation. Every run length retained. Target
mixture includes H*q. Route 2 uses cumulative counts, ordered-sequence
betaln ratio, log F(0)=0, no H at s=1, H at other starts, correct survival
power and stable log-sum-exp. Its last-start weights and target prediction
are correct. No cap or pruning. Fixed float64 array operations, no random
or cross-call state. Same build reproducibility only, as agreed. Model
settings and metadata agree, both games, score-only, 52 minimum. Task/view
identity and N-1 check carried; barrel prior derived from declared k/n.

Standing rule PASS: GitHub compare 8afdf72^..b81dbf2 shows exactly seven
added E_011 files, one added test file and 16 added decision-log lines.
No existing running file modified. No engine/reporting change needed.

E11-B01 (small): barrel_chances raises MethodFailed for a nonfinite
second-route answer, but verify calls it uncaught. Existing
forecast_engine.compute_target catches MethodFailed only from compute,
and only ValueError from verify; MethodFailed inherits Exception, not
ValueError. Thus a mathematical nonfinite result in verify stops the
game instead of producing typed NO_FORECAST/METHOD_FAILED. Catch that
specific exception in E_011 verify and raise ValueError with its detail.
Do not change the engine, or swallow environmental exceptions. Include
a focused fault test (route 2 returning NaN). Also reject nonfinite
or out-of-range final chances locally in barrel_chances; readout already
guards finite compute scores, so no speculative extra infrastructure.
A direct verify call with a NaN stored score bypasses the comparison
(NaN > tolerance is false); engine readout prevents this in ordinary
execution, but a simple finite check on found scores closes it locally.

E11-C01: tests are useful: both routes against ten known answers, exact
12-draw enumeration, long case, jump, target mixture, prior, named
interface check for both variants. Add a few small targeted assertions
in the existing test file, not a new framework: actual minimum at 51
and 52 for each game/variant (diagnose reports rather than asserts
the short case); earlier observation mutation; priors for PB ball
and Oz main (not only PB main), a known answer or exact enumeration
for each actual fair rate and both hazards. Include exact tie for
identical histories and the finite/range refusal above. The named
interface check already proves repeatability, later-draw isolation and
finite altered-score refusal in both games. The long matrix is a
legitimate core-only invented test; after row 300 it does not always
have exactly seven ones, so label it as independent binary histories,
not a legal barrel fixture. No new reporting or broad test programme.

The two routes' final finite check is sufficient on valid input for
these formulae: nonfinite intermediate states propagate into the
final result. Do not add repeated per-array checks in hot loops or
change working numerical operation order.

CONDITIONAL PASS of E_011 at b81dbf2. No fundamental scientific defect.
E_033 coding can proceed immediately under the existing owner GO.
Resolve B01 and targeted test additions in a small additive correction
before combined acceptance. Whole suite, ordinary build timings,
combined E_033 review, documentation including retired README command
and final unchanged-existing-code check remain due. No install or
real-data run authorised. No reason for R-037 transition unless owner
decides it is needed.

END.
