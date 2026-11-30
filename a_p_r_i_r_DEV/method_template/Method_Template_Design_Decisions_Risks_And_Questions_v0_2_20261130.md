# Stage 5 - Design decisions, risks and questions - v0.2

Date: 30 November 2026 (ACDT)
Author: ChatGPT, independent reviewer, at owner's request.
Status: OWNER/CHATGPT CONSENSUS; step 11 independent review and formal
ratification pending. Supersedes v0.1 (retained). No implementation GO.
Companion to Method_Template_Detailed_Design_v0_2_DRAFT_20261130.md
(design sections referenced below). Earlier investigation and interim report
remain untouched. This ledger continues original open questions O01-O14,
and preserves owner directions and new choices for discussion.

## 1. Owner directions already given

| ID | Direction | Status |
|---|---|---|
| D01 | Examine all living methods before design; old template obsolete guide only | Agreed; investigation complete |
| D02 | Prefer diagnostically proven boilerplate over separate dummy method | Agreed in principle |
| D03 | Consider DEV sibling method_template, outside src | Agreed location for documents; technical design proposes same for payload |
| D04 | Sequential interaction diagnostics, separately runnable; demonstrate real interactions | Agreed in principle |
| D05 | Very simple demonstration science, clearly bounded comments requiring removal/replacement | Agreed |
| D06 | Diagnostic refuses real method if demonstration code markers remain; consider variable in each block | Agreed objective; exact implementation proposed |
| D07 | No new runtime control, ordinary copies not links; avoid unnecessary administration | Agreed |
| D08 | GO revised investigation steps 1-5; park findings during Claude's work; resume | Completed |
| D09 | GO steps 6-9 detailed design only; document findings, risks, open questions and answers | Completed by draft and this ledger |
| D10 | Coding standards especially comments for EVERY function: clarify parameters and returns, examples for all | Explicit owner direction; design 1.1 |
| D11 | Clarify in code comments which names must change on copy and which remain fixed | Explicit owner direction; design 1.2 |
| D12 | Q1-Q3 agreed; include optional ProbabilityVector already used by nine variants | Agreed; design 2.1 |
| D13 | Other extensions documented, deferred until actual use; back-implement only if easy and useful | Agreed; design 6.1 |
| D14 | Consolidate v0.2 then pause for Claude response | Agreed |

No further GO implied. No engine/diagnostic code written. No new method allocated
or execution performed. Current reporting reviewer role unchanged.

## 2. Agreed answers and technical details (not final ratification)

A = agreed principle already, P = proposed detail for owner/other-AI discussion,
V = verify during implementation, F = defer until a real scientific need.
Do not turn these statuses into a new governance process.

| Original question | Proposed answer | Status | Design |
|---|---|---|---|
| O01 Minimal layout | Family package, core, fixed variants and two tiny variant folders, each wrapper/declaration; drop extra variant when not needed; no base class | P | 1 |
| O02 Inert naming/copy | .py.txt and .json.txt payload, manual copies/rename, stage outside live src, no links/generator; illustrative E_990 | P; check test identity collision V | 1,5 |
| O03 Maths/fixture | Last two vs last three earlier-draw counts, five invented rows per game, hand-checked full score oracles, prefix change and suffix perturbation | P | 2 |
| O04 Optional interfaces | Both current output forms, optional probabilities proved; other capabilities documented and deferred until used by actual method | A/F | 1,6 |
| O05 Demo marker | TEMPLATE_DEMO_ONLY per marked block and metadata; literal scan incl declared dependencies and old identities; optional variable marker; no runtime switch | A objective / P detail | 3 |
| O06 Proof architecture | Fresh temporary tree and isolated Python child, copies of current infra and actual payload/candidate; reuse synthetic fixtures; no live data/settings/updater/backup | P; test path/import isolation V | 4.1 |
| O07 Trace | Test-only delegated observers around actual hooks/readout, actual input/output assertions and exit codes; no instrumentation in live code | P | 4.2 |
| O08 Coverage | T01-T13 named cases, positive and negative paths, exact oracles, small end-to-end job; proportionate fault tests | P; execution V | 4.3 |
| O09 Invocation/regression | Single diagnose.py entry, shared diagnostic cases, thin unittest entry; candidate scope distinct from template proof | P | 4.2,4.4 |
| O10 Isolation/future compatibility | Sibling outside discovery/fingerprints/install paths; test actual enumerators; byte copies, no live dependency; included in DEV backup | A principle / P proof | 4,5 |
| O11 Spec and manual | Short scientific outline; code comments to RAT-40 with explicit examples and adaptation markers; concise existing manual/README update later | P; owner emphasis D10-D11 binding | 1.1,1.2,6 |
| O12 Current authority | Key interface blobs unchanged at entry 500; recheck before implementation; other-AI review then owner ratification and separate GO | V | 0,7 |
| O13 Unsupported capabilities | Record probabilities not persisted, diagnostic fields not carried, dates disabled, no present stochastic seed path; don't fix in template | F | 1,6 and earlier investigation section 5 |
| O14 Maintenance | Regression detects mismatch; prove extensions in actual method first, back-implement only if easy and useful; no retroactive updates | A | 5,7 |

## 3. Owner decisions (step 10 complete)

Owner agreed Q1, Q2 and Q3 as recommended; Q4 agreed as revised below.
Owner then approved consolidation and pause for Claude's reporting review.

Q1 - Layout and illustrative mathematics.
    Two tiny variants of ONE family, last 2 and last 3 earlier draws, demonstrate
    actual variant dispatch and different history minima. One variant would be
    smaller but would not exercise fixed-setting selection between variants.
    Recommend two. This is not separate dummy-method development or an
    additional scientific research method.

Q2 - Scope of diagnostic.
    Template proof, adapted-candidate interface check, and permanent regression
    sharing the same core mechanism. Use fresh child and copies of current
    infrastructure for arbitrary candidate identities. Existing in-process
    fixtures alone risk cached imports of real family modules; the child is
    a small additional safety step. No general-purpose sandbox/framework.
    Recommend as proposed, allowing simpler equivalent implementation if
    independently proved. Keep proof separate from live jobs.

Q3 - Copy, naming, markers.
    Inert .txt payload; manually stage outside src; explicit KEEP/ADAPT/
    REMOVE-REPLACE comments; marker scan of actual source/declarations/helpers.
    No global flag that could turn off a check or obscure retained science.
    A variable/token inside a block can supplement comments if useful.
    Recommend. Names such as compute/verify remain fixed; internal helpers
    need not be renamed with family prefix, but identity references must.
    E_002 folder vs E_2 task method_id is a particularly important example.

Q4 - Initial scope and proportion.
    Common deterministic unordered-set methods, both current output forms:
    scores alone (31 variants), optional probability vector (9 variants in
    E_6/E_7/E_8). LAST2 counts only; LAST3 counts plus count/3 empirical
    inclusion estimates. Prove both games/barrels, independent verification,
    bounds, normalization, label order, malformed output and non-persistence.
    No new engine or storage functionality. Other capabilities documented only.
    When a future method uses an extension, prove it in that method first,
    then back-implement in boilerplate/diagnostics only if easy and useful.
    No speculative extensions or retrofits. Owner AGREED revised Q4.

Owner responses: Q1 YES, Q2 YES, Q3 YES, Q4 YES as revised. No substantive
owner policy decision outstanding. Further technical detail subject to review.
Claude/other-AI response: OPEN, to be requested at step 11 after discussion.

## 4. Technical matters to confirm during implementation (not owner policy)

V01 Check final interface blobs and actual test family namespace: confirm
    E_990 is not already used; choose another unused test-only ID if needed,
    consistently update fixture, comments and expected identity. Do not
    allocate a real scientific method number.
V02 Check exact declaration dependency closure and package initialisers.
    Include all imported family/shared helpers; the template has no new
    shared dependencies. Existing common infrastructure is not a copied
    per-method helper. Check file names and all path cases on Windows.
V03 Settle child bootstrap/fixture imports with -I -B, actual module origins,
    required current infrastructure including reporting for integrated job,
    and current DEV Python/dependency availability. Copy only necessary
    regular files; no accidental live code imports. If in-process template
    proof and child candidate check share enough code and equivalent safety,
    simplify rather than build redundant runners.
V04 Use current fixture helpers or a small exact-row builder for the five
    specified rows/ledger; do not generate expected score oracle from method.
    Verify both games' dates/headers and legal nonoverlapping Oz
    supplementaries. Keep the exact same identity/fingerprint when comparing
    suffix changes. Check positive control changes real science values.
V05 Decide exact observer scope, trace formatting and grouping of child
    runs after actual proof. Wrappers delegate exactly once and are removed;
    no observable hooks in live code. Demonstrate failed case -> nonzero exit.
V06 Test candidate input scope, helper resolution and path/refusal cases;
    do not accept a living src/methods root as staging or copy unsafe links.
    Candidate code trusted and statically reviewed first, not a sandbox.
    Choose sensible diagnostic-only timeout, without production machinery.
V07 Test comment/parameter/return examples and name/adaptation comments by
    ordinary review of EVERY function. Include no-return/side-effect examples.
    Verify marker scan finds all demonstration-only sections incl independent
    verify and metadata and leaves no demo identities in accepted candidate.
V08 Confirm focused regression participates in the existing DEV test discovery
    pattern; standalone and test suite exercise shared proof. No mandatory
    diagnostic action from real research jobs. Use owner-authorised Windows
    run later; cloud execution clearly labelled. Measure overhead only if
    meaningful; no performance engineering phase brought forward.
V09 Check actual current report settings defaults in isolated tiny job.
    No copied real settings. Do not suppress/ignore a genuine report failure
    in a claimed successful integrated proof. No P2-S4/phase3 proof demanded.
V11 Confirm optional probability interface tests: LAST2 NONE, LAST3 RETURNED,
    exact preconversion marginal totals, float entries, provenance, malformed
    vector refusal, independent verify refusal, stored forecast omission.
    LAST3 float scores are a proposed minor technical choice to exercise both
    allowed score types. No persistence/calibration work.
V10 Confirm precise proof case scope and actual failures; record any skipped
    platform-specific link test and justification. No PASS based on proposed
    expected outputs. Keep existing test rules and meaningful planted faults.

## 5. Risk register and mitigation

| Risk | Consequence | Proposed mitigation / residual limit |
|---|---|---|
| Old framework contamination | Over-administration or unsupported functionality | Living code first; historical guide only; no old release/Mode H machinery |
| Template/dummy diverge | False confidence in copied code | Prove actual byte-copied payload; no separate implementation |
| Accidental discovery in DEV | Demo forecasts and scores in living results | Sibling plus inert extensions; staging outside src; no automatic copy to live; installability flag is NOT execution lock |
| Rename inconsistency | Import/identity/fingerprint refusal | Explicit fixed/adaptable names at definitions, imports, settings, JSON guidance; E_002 vs E_2 distinction |
| Retained demo science | Real method silently uses toy maths | Mark every demo block; scan all relevant staged files; independent scientific review; comments alone cannot prove semantic replacement |
| Weak comments or ambiguous examples | Developer misunderstands interface/changes correct names | RAT-40 and D10/D11; every function explains inputs, returns, example, errors, adaptation; code review not new admin |
| Cached family/helper imports | Proof of wrong code | Fresh child, explicit copied paths, verify resolved imports; current fixture's E_9xx-only purge insufficient for real family |
| Unsafe staging or links | Reads/writes outside intended tree | Fresh diagnostic-owned temp roots, regular copies, reject unsafe paths/links, synthetic settings; trusted code only, not security sandbox |
| Live updater or backups | Contact lottery site or affect owner data | no_update=True, failing updater callback and no-backup stand-in, no real launchers/settings/results, check actual proof calls |
| Identical compute/verify formula code | Both repeat same mistake | Different calculation route; independent hand oracle; altered-record test |
| Weak N-1 test | Invariant result despite leak | Observe exact actual permitted prefix, change suffix legally, positive-control eligible change, compare view digest and full content |
| Ties misunderstood | False failure or wrong readout | One engine ranking, correct end selections, compare same identity; not demand tie order same across variants |
| Unsupported legacy output types | Claim capability not present | Both used score/probability forms; see original investigation section 5; no native joint ticket or order-only path |
| Probability misuse | Artificial or unpersisted values assumed available for analysis | LAST3 empirical marginal vector, exact oracle and verification; readout transient, stored content omits separate vector; no calibration claim |
| Short history vs failure confusion | Missing targets or false result lines | Direct insufficient history proof plus first scheduled target; separate MethodFailed/readout/verify refusals and unexpected exception |
| Generic candidate oracle | PASS wrongly treated as scientific validation | Scope interface vs science explicitly; method-specific known answers and positive control; no successful forecast means positive path unproved |
| Too many tests/framework features | Delayed science and maintenance | Reuse current fixtures and engine, minimal focused proof, no repeated whole-engine validation |
| Future infra changes | Template becomes stale | Focused permanent regression, recheck actual interface, update template only as warranted |
| Source changes during proof | Mixed-version evidence | Pin actual byte-copy snapshot; verify relevant source paths/digests before/after, report version; no claims for changed snapshot |
| Staging work lost | Uncommitted science lost from scratch | Staging location explicitly chosen and preserve work; scratch ignored by Git, not source-control substitute |
| Different platform or numeric types | Inapplicable proof | Python 3.15 and file-form standard; separate actual cloud vs Windows evidence; real methods own numerical specification |

See earlier investigation section 5 for full compatibility findings and
historical traps; this table supplements it, not replaces it.

## 6. Resumption and action list

Completed now: steps 6-9 design proposal and this record.
Step 10 complete: owner consensus Q1-Q4 and revised Q4 future policy
consolidated in v0.2; pause now for P2-S4 review.
Step 11: other-AI independent design examination and owner ratification;
only then seek implementation GO at the agreed project point.
Subsequent implementation: actual minimal payload, separate proof and
regression, coding-standard review, proof results and method application
instructions. No reporting change, no engine rebuild, no new method
installed merely because this proposal exists.

No code, tests, commands or actual diagnostic outputs created/executed by
this design work. No live software or historical documents modified.
Only these two v0.2 Markdown documents are added; previous versions retained.
This is the current resume point.

END.
