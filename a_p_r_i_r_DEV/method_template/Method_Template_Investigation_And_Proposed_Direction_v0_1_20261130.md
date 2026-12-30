# Stage 5 - Method template investigation and proposed direction, v0.1

Date: 30 November 2026, 12:51:22 ACDT (+10:30), Adelaide
Project: hydra3333/analysing_perceived_randomness_in_reality
Author: ChatGPT, independent reviewer, at the owner's request.
Status: PARKED INVESTIGATION AND PROPOSAL DISCUSSION. No implementation or final
design ratification. The owner has endorsed the direction and authorised the
read-only investigation, and now directs that its position be preserved here
while the reviewer returns to Claude's reporting work. Resume by owner direction.
This file records the state of the enquiry, not a new engine or installation rule.

Companion: Interim_Proposal_Findings_20261130.md (the last substantive interim
reviewer response, preserved in ASCII Markdown, with diagrams rendered as text).
The two files are intentionally the only material needed in this new directory
for now. No runnable template, dummy, test or launcher has been created.

## 1. Objective, authority and work order

The owner's objective is scientific research, not perfecting supporting software.
The aim is to make adding new methods easy and scientifically safe by providing
a proven, small, COPYABLE starting point for the actual living method-to-engine
interface. The developer should be able to concentrate on the new science.
Do not invent an elaborate generic development framework, generator, release
system, duplicate engine, runtime permission mechanism or new administration.

ROADMAP stages 5-7, entry 398 and exchange/OWNER_REMINDERS.md remain relevant.
The four discussions before new scientific methods remain: future priorities
(entry 289), AI roles (292), coding practices (299), and template/boilerplate
(398). Both AIs are to reread doc/CODING_PRACTICES_v0_1.md and propose only
minimal changes. The owner has brought forward the investigation while Claude
was busy with P2-S3, not the implementation. The agreed stage order and existing
roles remain. The future collaborative workflow proposal is a separate paper:
doc/ChatGPT_Proposed_Collaborative_New_Method_Workflow_v0_1_20261130.md.
Discuss it at stage 6, not as part of this work. Any temporary role-transfer
contingency is also separate and is not authorised by this proposal.

Owner explicitly requested:
- First investigate all current methods and their infrastructure interactions.
- Treat doc/METHOD_TEMPLATE/ (draft 5 of the first system) as an obsolete guide
  that may contain useful lessons. Do not let its concepts pollute this design.
- Assess location alongside src, in a_p_r_i_r_DEV/method_template/.
- Prefer diagnostically proven boilerplate over building an unrelated dummy
  method that might later be copied into a template.
- Prove the interactions, with diagnostics showing sequential interaction flows.
- If needed, use very very simple demonstration science in the actual boilerplate,
  extremely clearly bounded by comments saying REMOVE AND REPLACE for real methods.
- A simple diagnostic check must refuse to approve a real method with demonstration
  markers remaining. Consider a distinctive variable set in each block or similar.
  Reviewer qualification accepted in the discussion: a single Boolean switched
  off cannot prove removal; prefer a distinctive block marker plus a static scan.
  No new runtime control in the engine.
- Copy, not link. Test outside ordinary live method execution; separately runnable.
- Stop before detailed design/implementation; now park the findings and return
  to independent review of Claude's current work.

The original seven-step investigation proposed by the reviewer:
1. Read old template, discussions, coding practices and current methods.
2. Assess practicality and recommend GO/NO-GO.
3. Choose minimum useful boilerplate from living methods.
4. Design an independently known-answer dummy.
5. Design a separate diagnostic/test arrangement using invented draws.
6. Design placement, copying, adaptation and isolation.
7. Consolidate proposal for owner and Claude.
Owner authorised only steps 1-2 initially. They were completed provisionally
(read-only, representative methods). Owner then redirected: examine EVERY current
method before going further; compare separate dummy design against directly
proved boilerplate, not proceed through the old steps 4 onward.

Revised investigation authorised and completed to the static-review extent:
1. Examine every current variant and the family-core infrastructure interfaces.
2. Reassess practicality and scope on living-code evidence.
3. Examine the proposed method_template/ location.
4. Compare a separate dummy with the actual boilerplate carrying clearly marked,
   minimal demonstration science.
5. Return findings for discussion, before detailed design.

Current position: strong GO recommendation for detailed design of the latter
approach; not a GO to code it or an owner ratification of a detailed design.
The owner endorsed the preferred approach, location examination, diagnostic
flows, bounded mathematics and demonstration-removal diagnostic in principle.
The exact detailed design remains open. No action required of Claude now.

## 2. Evidence and limits of investigation

Initial examination: main 1e6ed08a552e71e2fc25077ed514d2197bf201e8, entry 498.
RAT-95 (reporting amendment A1) and RAT-96 (H-2 v24) recorded.
Revised examination pinned to main 265eefaa6aa9faebc148edb95e43df5ed492eee2,
entry 499, P2-S3 committed for independent review at 862c1c6.
The latter is the evidence cutoff for this document, not a review of P2-S3.

Read all 40 living variant method.py files and all 40 VARIANT.json declarations,
using the manual's Appendix C roster. Compared their actual executable entry
point bodies after normalising variant identity and omitting comments/docstrings
for comparison. Read the infrastructure-facing portions of all 11 family cores,
plus the E_1 legacy adapter and inspected the interface/dependency structure of
its own counting files. Read relevant living discovery, readout, task construction,
reader, job, test-fixture, backup, fingerprint, launch and deployment code.
This is interface investigation, NOT an exhaustive audit of scientific algorithms,
all helper implementations, all tests, all declared dependency closures, or a
new proof that the 40 methods are scientifically correct. No tests executed,
no prototype, no Windows or Linux run, no owner data read and no live tree touched.
The earlier attempt to fetch the 80 variant files in one connector script exceeded
the call limit; it was replaced by four successful batches of ten variants each,
reading the two files of every listed variant. Missing guessed deployment filenames
were resolved via the actual launchers and their dev_command.py imports.

Primary reference paths, relative to a_p_r_i_r_DEV/ unless otherwise stated:
- OPERATIONS_MANUAL.md, section 4, Appendix C (roster), and README.md.
- src/methods/E_<nnn>/<variant>/method.py and VARIANT.json (all 40).
- src/methods/E_001/multigame_e1.py and e1_historical_appearance_frequency.py.
- src/methods/E_<nnn>/core_v1.py for 002,003,004,006,007,008,009,010,017,018,019.
- src/research/variant_folders.py, forecast_engine.py, reader.py, readout.py,
  method_api.py, research_job.py, variant_lists.py, code_identity.py, backup.py.
- src/methods/_common/contract_task.py, contract_forecast.py, game_profiles.py
  (profile usage traced; not a fresh full review of every common module).
- tests/research_fixtures.py, test_research_job.py (existing test mechanisms).
- src/research_command.py, Run_Research.bat, Make_Installable.bat, Install.bat,
  Create_Tree.bat, Copy_From_PROD.bat.
- infrastructure/deploy/dev_command.py, dev_tools.py, install_tools.py, tree_parts.py, tree_tools.py.
- Repository-level exchange/Claude_The_Simple_Scheme_v0_2_20261126.md;
  doc/CODING_PRACTICES_v0_1.md (RAT-40), doc/FILE_FORM_STANDARD_v0_2.md (RAT-49
  as amended by simple scheme), doc/ROADMAP.md, exchange/OWNER_REMINDERS.md.
- Old doc/METHOD_TEMPLATE/README.md, METHOD_SPECIFICATION_TEMPLATE.md,
  method_folder/model.py.txt, method_folder/contract.py.txt,
  test_template.py.txt and make_contract_data.py.txt. Historical only.

At resumption, check current main and current authority; verify whether any
method-facing or deployment interfaces have changed since this pinned snapshot.
Do not automatically repeat the entire cold read if the relevant blobs are unchanged.

## 3. All-current-method inventory and interface commonality

| Family | Variants | Entry structure | Outputs | Family/helper pattern |
|---|---:|---|---|---|
| E_1 | 1 | legacy adapter | scores | multigame_e1 and historical frequency |
| E_2 | 3 | standard | scores | core_v1, variants, recurrence gaps |
| E_3 | 6 | standard | scores | core_v1, variants, polynomial fits |
| E_4 | 6 | standard | scores | core_v1, variants, polynomial fits |
| E_6 | 3 | standard | scores + probability | core_v1, beta_bernoulli |
| E_7 | 3 | standard | scores + probability | core_v1, variants, occurrence counts |
| E_8 | 3 | standard | scores + probability | core_v1, variants, occurrence counts |
| E_9 | 3 | standard | scores | core_v1, variants, occurrence counts |
| E_10 | 3 | standard | scores | core_v1, variants, occurrence counts |
| E_17 | 3 | standard | scores | core_v1, variants, recurrence gaps |
| E_18 | 3 | standard | scores | core_v1, variants, recurrence gaps |
| E_19 | 3 | standard | scores | core_v1, variants, recurrence gaps |
| Total | 40 | 39 standard, 1 legacy | 31 score-only, 9 also probabilities | |

All 40 declarations use the same essential keys: family, variant, title,
description, games, minimum_earlier_draws, observation_view, files, helpers.
All support POWERBALL and OZLOTTO; all use UNORDERED_SET. All variant-local
files lists contain method.py, with family/shared helper files named explicitly.
All 39 standard entry points have the same basic executable structure:
require_this_variant(task), compute(task, view) delegating to family core,
verify(task, view, forecast, diagnostic) delegating to family core.
The differences in method/variant identifiers are intentional. E_1 alone is
an old compatibility adapter and verifies against its own original computation.
Do not copy its same-underlying-function verification or historical tie machinery
as the preferred new-method design.

The 11 standard family cores all validate method/variant identity and observation
view (no dates), obtain fixed variant settings, use the permitted earlier rows
and game profile to compute outputs, and verify the assembled forecast.
E_3/E_4 use a fitting route and a score extraction; E_6 uses two posterior
calculation routines; E_7/E_8 also return probability vectors; the remaining
families broadly use an _exact(..., second) pattern, with differing mathematics
and minimum histories. Not every verification route is wholly independent of
all shared helpers; distinguish independent mathematical checks from duplicated
or shared code. E_3/E_4 verify scores, while score-only E_2/E_9/E_10/E_17/E_18/E_19
also check no probability was returned. E_6/E_7/E_8 compare probability vectors
and check the exact expected normalisation. These are observations of existing
code, not requirements to reproduce every difference in a template.

The striking result is commonality across every current family, not the suitability
of one arbitrarily selected exemplar. Initial assessment preferred E_9 structure,
E_2 for minimum history, E_1-like simple mathematics; revised conclusion is to
derive common infrastructure-facing boilerplate collectively from the living
methods and retain method-specific choices as explicit examples, not blindly
copy E_9 or the old template. Do not force unnecessary family/core/variants
indirection on a single genuinely simple method if a simpler arrangement is
equally compatible; settle exact layout in design.

For audit/resumption, all 40 inspected variant folders (prefix src/methods/):
E_001/FULL_HISTORY_RAW_COUNTS_V1
E_002/RECUR_MEAN_ALL_V1
E_002/RECUR_MEDIAN_ALL_V1
E_002/RECUR_MEAN_LAST8_V1
E_003/POLY_LS_W52_D2_V1
E_003/POLY_LS_W52_D3_V1
E_003/POLY_LS_W104_D3_V1
E_003/POLY_INTERP_W52_D4_H4_V1
E_003/POLY_MINIMAX_W52_D2_H4_V1
E_003/POLY_MINIMAX_W52_D3_H4_V1
E_004/POLY_LS_W52_D2_V1
E_004/POLY_LS_W52_D3_V1
E_004/POLY_LS_W104_D3_V1
E_004/POLY_INTERP_W52_D4_H4_V1
E_004/POLY_MINIMAX_W52_D2_H4_V1
E_004/POLY_MINIMAX_W52_D3_H4_V1
E_006/BETA_BERNOULLI_FULL_MEMORY_V1
E_006/BETA_BERNOULLI_DECAY_74_75_V1
E_006/BETA_BERNOULLI_DECAY_149_150_V1
E_007/BETA_SHRINK_W52_C52_V1
E_007/BETA_SHRINK_W104_C52_V1
E_007/BETA_SHRINK_FULL_C52_V1
E_008/HIER_PERIODS_P13_V1
E_008/HIER_PERIODS_P26_V1
E_008/HIER_PERIODS_P52_V1
E_009/EXP_DECAY_5_6_V1
E_009/EXP_DECAY_18_19_V1
E_009/EXP_DECAY_37_38_V1
E_010/CONTRAST_S13_L104_V1
E_010/CONTRAST_S26_L208_V1
E_010/CONTRAST_S52_FULL_V1
E_017/HAZARD_BINS_C100_V1
E_017/HAZARD_BINS_W208_C100_V1
E_017/HAZARD_LOGAGE_SIGN_V1
E_018/MIX4_ALL_C10_V1
E_018/MIX4_W104_C10_V1
E_018/MIX4_W208_C10_V1
E_019/PERIODIC_T2_V1
E_019/PERIODIC_T3_V1
E_019/PERIODIC_T4_V1

## 4. The actual living interaction sequence

Successful normal forecast path (not a trace of an executed diagnostic):

INFRA: find_variants -> read_variant -> validate declaration and files/helpers
       -> calculate variant fingerprint -> load_method (check module's own path
       and presence of callable compute/verify).
INFRA: forecast_engine.make_task -> reader.permitted_view -> prefix-only
       DrawView with copies of eligible rows -> permitted-view digest.
METHOD: compute(task, view) -> identity, variant, view and configuration checks
        -> applicable game barrels -> earlier rows -> method mathematics
        -> MethodOutput with BarrelOutput and ScoredRanking for each barrel.
INFRA: readout.read_out -> validate returned scores/barrels -> group equal scores
       -> deterministic tie resolution -> one best-to-worst ranking -> TOP
       first k and WORST reversed last k -> method_facing_record.
METHOD: verify(task, view, assembled_forecast, None) -> check calculation against
        independently obtained expected output -> accept or refuse.
INFRA: compute_target returns FORECAST content, job stores forecast, scores
       only known outcomes, makes OV-1 and applicable reports from stored records.

Keep the division of responsibility. Do not give a method raw source data,
filesystem/network access, later draws, or the responsibility for ranking or
scoring. Existing engine determines TOP/WORST from ONE frozen ranking, not two
models. Preserve game separation. Powerball MAIN 1..35 select 7 and POWERBALL
1..20 select 1; Oz Lotto MAIN 1..47 select 7, no PB barrel (supplementaries are
for scoring, not another prediction barrel). Complete score map for every
applicable label; consistent integer or float type within a barrel, finite.

Alternative paths to demonstrate:
- Declared minimum history controls first target in the job. Direct computation
  below the minimum can return MethodOutput(barrels={}); readout creates no
  record and verify receives INSUFFICIENT_HISTORY with no barrels; accepted
  result is typed NO_FORECAST. Need deliberately test this direct path as well
  as first scheduled target, rather than expect the normal job to call before
  its declared minimum. Reader itself requires target after the first draw.
- compute raising research.method_api.MethodFailed: declared mathematical
  failure for a target -> typed NO_FORECAST/METHOD_FAILED.
- ReadoutRefused: malformed output (missing label/barrel, nonfinite/mixed scores,
  unsupported selection etc.) -> typed METHOD_FAILED.
- verify raising ValueError: typed METHOD_FAILED.
- Other exceptions, including an unexpected compute ValueError, propagate as
  code/environment faults; no successful target line is fabricated. Job handles
  failure as current implementation prescribes. Do not swallow them or convert
  every bug into a declared mathematical failure.
- Fixed identity, declaration/variant consistency, wrong imports and helper
  fingerprints are part of the interface, not a new registry or release gate.
- A changed source draw before the target may legitimately change the scientific
  result. Changes at or after the target must not change it (including view
  digest, scientific content and tie order for the same identity).

## 5. Compatibility traps and risks - important findings

Do NOT infer functionality merely from classes or fields left by the first system.

| Apparent feature | Actual living behaviour at evidence cutoff |
|---|---|
| Run mode, revision, product-kind fields | legacy fixed compatibility values; no new method branching on them |
| OrderOnlyRanking / NoRanking | classes exist; living read_out requires ScoredRanking |
| MAP_SET / joint native selection | living readout refuses a returned map_set |
| Method diagnostic records | compute_target calls verify(..., None); not a living general diagnostic-record interface |
| ProbabilityVector | accepted by readout, available to method verify; not retained in current stored FORECAST barrel content |
| Seeds | deterministic installed methods; stored seed None; stochastic method needs separate agreed design and recorded explicit seed |
| Dates | living make_task/permitted_view call include_dates=False |
| Ordered/paired views | declaration/reader recognise them, all 40 methods currently unordered; not yet proved by these methods |
| TOP/WORST | engine makes them centrally from one ranking |
| I_AM_INSTALLABLE | installation eligibility, NOT a DEV execution barrier |

Probability nuance: current readout checks vector length/type/finiteness; the
method is responsible for justified probability semantics/normalisation. Do not
assume probabilities persist for MR6/MR14 or silently change storage. That is
a distinct question for future reporting/scientific design when relevant.
MethodOutput also has legacy warnings/diagnostic fields; do not promise they
are carried through the living record. Development diagnostics in this proposal
are external test evidence, not the old MethodOutput diagnostic facility.

Other pitfalls:
- A valid method copied into living src/methods is discoverable and can run in DEV
  even without I_AM_INSTALLABLE. Do not rely on that flag as an execution lock.
- A template linked at runtime into living code would make later template edits
  change existing methods or their effective behaviour; use ordinary copies.
- Helpers used by a variant must be declared/fingerprinted; a changed shared
  helper can make multiple variants' science out of date. Do not place template
  code in _common or _shared or modify infrastructure merely for convenience.
- Incorrectly placing files under src can alter infrastructure fingerprints,
  trigger rebuilds, or enter installation scope. No engine change needed for
  common current interface.
- Test-only mathematics must not survive in real code. A global False variable
  is not proof of removal; marker scans can themselves be defeated by deleting
  comments while retaining code, so combine with review and real-method tests.
- Existing toy fixture's compute and verify share the same _counts/_scores
  implementation. Suitable for testing engine mechanics, not an independent
  oracle for template demonstration science.
- A separate successful dummy is not proof the actual copyable template works.
- A passing smoke/interaction diagnostic is not a scientific validity proof of
  arbitrary new maths. Known-answer tests and independent review remain necessary.
- Test fixtures with all equal inputs or checks that can only pass cannot prove
  N-1 isolation, settings selection or correct ties. Include meaningful prefix
  changes and suffix-only perturbations, nontrivial known answers, planted faults.
- A test may compare science content rather than envelopes containing runtime
  metadata. Tied rankings depend on the identity and view digest; do not expect
  two different method identities to order ties identically.
- Do not assume future ordered observations, stochastic models, coupled barrels,
  probabilities or complex numerical algorithms are already supported by the
  minimal initial boilerplate. Add capability only as required by real science.
- Reproducibility and finite, correctly typed scores matter; do not force every
  future numerical method to adopt Fraction arithmetic merely because many
  existing methods do. Agree numerical treatment and stopping conditions per method.
- Avoid over-administration, duplicate test systems, hard-coded drive paths,
  external data access, platform-specific test assumptions, generators and new
  runtime controls. Follow the living coding/file-form standards.

## 6. Location, isolation, copying and application

Proposed DEV-only location (now created with these discussion documents only):

    a_p_r_i_r_DEV/
        src/                 living engine, methods and reporting
        method_template/     inert reference material and future diagnostic facility
        tests/               existing tests; eventual permanent regression entry
        deploy/              existing deployment commands

Static code findings:
- variant_folders.find_variants searches src/methods/E_<three digits>/<variant>;
  normal launchers add src and src/methods, DEV commands also add deploy.
  The proposed sibling is outside discovery and those import paths.
- code_identity.infrastructure_files walks src, with explicit exclusions.
  Template sibling is outside infrastructure, updater and reporting fingerprints.
  Variant fingerprints include declared files/helpers, not unrelated siblings.
  Ensure no copied real method declares a template-directory dependency.
- Make_Installable ALL uses the same discovery root; the template is not a variant.
- Install and Create_Tree use enumerated infrastructure, launcher and method paths;
  no template folder selected. Copy_From_PROD software uses the operational source
  tree and specified root files, not arbitrary DEV sibling directories.
- Backup walks the whole tree with exclusions such as .venv and lock/cache files;
  ordinary DEV template documents are included in DEV backup. Full project backup
  includes them as well. QA/PROD do not need this facility.
- No existing file or mechanism needs modification merely to create this sibling.

Prefer ordinary copy-and-adapt into an isolated working area first, never a
symlink/junction or runtime import from template. Copy actual method files to
the living tree only as an owner-authorised reviewed real method. Do not copy
demonstration identities, install/retirement/establishment flags, test data,
test settings, generated records or diagnostic files into the live roster.

The precise inert storage naming (e.g. .py.txt, VARIANT.json.txt, or safe
non-discoverable structure), template layout, destination working area and
copy instructions are OPEN. A plain diagnostic program can be explicitly
runnable outside src, while its copyable payload is inert; no generator.
Prefer a fixed test-only family identity in the existing toy E_9xx convention
within disposable trees only, but no identifier is allocated by this paper.
Tests must never add that identity to a real catalogue/results/league/OV-1.
Do not infer that sibling placement alone is a universal security sandbox.
Actual isolation needs to be proved using the designed diagnostic and existing
tree/path protections; guard against wrong-tree inputs, links, cached imports,
real updater access and accidentally writing living results or backups.

## 7. Diagnostics and demonstration science - preferred concept

Comparison:
- Separate dummy: proves the dummy; risks drift/divergence from what is copied.
- Diagnostically proven boilerplate: proves the actual payload to be copied;
  risk of retained demonstration code controlled by marked replaceable blocks,
  diagnostic removal check and reviewer inspection.
Owner and reviewer favour the second. No separate dummy development project.

A. Prove original boilerplate: take ordinary copies of the actual template
   payload into a disposable invented tree. Run real current engine interaction
   code; trace observed sequence, identity, inputs/outputs and PASS/FAIL. No
   invented evidence and no mock engine replacing the interaction being proved.
B. Check an adapted real method: use same diagnostic mechanism where feasible,
   but check no demo marker remains anywhere in the method's copied payload and
   relevant declared dependencies. Method-specific expected values come from its
   own specification/oracle, not from the template's former demonstration.
   Do not import an untrusted candidate merely to search for a marker.
C. Permanent regression: same proof callable separately and as a focused test
   in the normal synthetic DEV suite, to expose future engine/template mismatch.
   No three duplicate implementations. The diagnostic should be useful directly
   to future developers, not a new release administration burden.

Existing tests/research_fixtures.py already supplies:
- make_tree / JobCase temporary trees and toy method placement;
- invented_row/results_bytes/write_results with seeds and suffix reseeding;
- game profile headers and valid invented PB/Oz data, including Oz supplementary
  numbers separate from MAIN;
- run_job with fixed time, ImportPath cleanup of E_9xx modules, no_update=True,
  never_the_real_updater and no-backup stand-in by default;
- list_lines, ledger_lines, files_under and other inspection helpers.
test_research_job.py exercises typed insufficient history, declared failure,
verification refusal, environment fault and many other engine behaviours.
Reuse these mechanisms proportionately; do not simply use TOY_METHOD as the
template oracle. Note that make_tree creates a toy infrastructure file and
run_job imports the actual DEV engine; decide whether additional isolated
copy/subprocess proof is justified. Never present this as a full real-tree
installation test if it is an in-process test of the actual engine.

Illustrative sequential output (NOT an executed run or exact required layout):
    PASS 01 template payload copied to isolated invented tree
    PASS 02 declaration discovered and identity checked
    PASS 03 files/helpers checked and fingerprint observed
    PASS 04 method loaded from intended temporary path
    PASS 05 frozen task and permitted earlier-draw view received
    PASS 06 correct fixed variant settings selected
    PASS 07 marked demonstration computation executed
    PASS 08 complete score map for each applicable barrel
    PASS 09 engine assembled ranking and deterministic tie order
    PASS 10 TOP/WORST read from that same ranking
    PASS 11 verify received assembled record and independently accepted
    PASS 12 accepted forecast/known-result score and records checked
    PASS ... repeatability, suffix isolation, negative paths, no live writes
    TEMPLATE DIAGNOSTIC PASS
Show actual observations and assertion results; do not print a canned trace
which could pass without running the actual engine interactions. Consider an
optional concise detailed trace separate from ordinary scientific output. Use
plain English, explicit exit status and useful errors. Exact logging mechanism,
trace placement and output detail remain OPEN; avoid runtime trace changes to
living engine. A single diagnostic may have multiple assertions/cases.

Very simple demonstration maths should depend on earlier draws, produce ties
and distinct scores, support both games and all applicable barrels, have known
answers and a differently written verification calculation. A small exact
count or weighted count is a candidate, not a decided formula. Ensure a prefix
change affects scores for the chosen fixture, and target/later changes do not.
Use fixed small settings; if more than one variant is used, make their expected
results distinct to exercise dispatch and settings. Demonstration-only sections
must be tiny, clearly delimited and labelled, e.g.:

    # =====================================================
    # BEGIN TEMPORARY DEMONSTRATION SCIENCE
    # This exists only to prove template/engine interactions.
    # REMOVE AND REPLACE for an actual scientific method.
    # =====================================================
    # ... very simple, marked demonstration calculation ...
    # =====================================================
    # END TEMPORARY DEMONSTRATION SCIENCE
    # =====================================================

No executable example is supplied here. Owner suggested a distinctive variable
set in every block or similar. Reviewer favours distinctive markers for every
demonstration-only block and scan of actual copied files, including settings
and both calculation paths; variable convention may supplement the scan.
The exact marker/token, check scope and location remain to be designed. Template
proof expects markers to exist; real-method check refuses if they remain.
No new engine runtime switch/gate. Refusing the diagnostic is not enough to
protect against a user deliberately copying an unreviewed payload into live src;
retain ordinary review and authorisation discipline.

## 8. Proof coverage to settle in detailed design

Minimum prospective coverage, based on entry 398 and revised discussion:
- discovery, declaration keys/identity, helper declarations and fingerprints,
  callable entry points and actual import path;
- both games and correct barrel shapes, settings, history minimum and legal
  score data; wrong identity/configuration refusal;
- N-1 scientifically meaningful suffix invariance, view/digest and repeatability;
  positive control that an eligible change alters expected scores;
- compute and independently written verify; known answers rather than using
  the same code as its oracle; catch a deliberately corrupted result;
- tied scores, stable tie order for the same identity, TOP/WORST from one ranking,
  correct cardinality and disjointness; no invented PB barrel for Oz;
- typed insufficient history including direct boundary and scheduled first target;
- invalid output, verification refusal, declared mathematical failure and
  unexpected exception paths; no false success line;
- ordinary engine run on invented data, forecast for next draw and scoring only
  known outcomes, optional inspect applicable reports/OV-1 in temporary tree;
- template not discovered or included in install/fingerprint scope; no live
  data, settings, backups, roster, catalogue, results, reports or OV-1 affected;
- actual copy isolation and marker-removal failure, including planted defect
  where a demo block remains; no claim a scan guarantees semantic replacement;
- meaningful planted faults for rules claimed, consistent with coding practices,
  no repeated general engine proof or gratuitous fault campaign;
- separately invokable diagnostic and permanent regression using same machinery,
  Windows-compatible, Python 3.15, CRLF/ASCII file-form rules as amended.

Exact scope and proportionate tests to agree, not an implementation checklist
ratified by this file. Optional probability interface demonstration may be
valuable, given nine existing variants; do not add a probability claim or
require every future method to return one. If exercised, distinguish transient
verification output from stored content. Ordered/paired observations and other
future capabilities are not part of the universally proved current pattern.

## 9. Lessons from the historical template, secondary only

Old draft 5 was ratified in the old DOC-13 setting but said its authority was
none; current scheme supersedes its obsolete procedures. Preserve it through
tidy as owner directed, not as the living template. Useful lessons:
- Plain-English question, mathematical formula, score/probability interpretation,
  fixed settings, minimum history, applicable games/barrels, dependencies and
  known-answer examples in a substantially simplified method specification.
- Clearly marked replacement points; pure computation; no reading later draws;
  independent verify/check; finite, reproducible scores; meaningful exact ties.
- Variant-setting tests independently compute expected values; do not merely
  check the implementation's own setting lookup. Known-answer examples, planted
  defects, meaningful varied invented inputs, avoid fixed counts of installed
  methods and Windows-only/POSIX-only assumptions.
- Distinguish genuine probabilities from arbitrary scores; no invented
  transformation just to publish probability. Explain overlap with existing
  methods (monotone count transformations can have same ranking; ties can differ
  by identity), don't exclude overlap automatically. Retain useful scientific
  ideas, not repeated bureaucracy.
- Termination and computational feasibility for nontrivial methods; disclose
  stochastic/numerical assumptions and test relevant reproducibility.
- Do not carry over E2R registry chains, declaration generator, old runner
  registration, IN_DEVELOPMENT flag, switch/allowlist gates, release-record
  machinery, Mode H/holdout, NIST-beacon policy or old package/rehearsal workflow.
  Existing living manual and governing specifications are the authority.

## 10. Open design questions and decisions at resumption

O01 Exact minimal file layout: common variant wrapper/core/settings/pure maths
    boundaries, single-variant vs multiple variants; what is genuine boilerplate
    and what is method-specific? Derive from living 39/40 pattern without needless
    indirection. No copy of legacy E_1 adapter wholesale.
O02 Inert naming, safe working/copy destinations, illustrative family/variant
    identities, settings placeholders and manual copy instructions. No generator.
O03 Exact demonstration formula and fixtures, minimum history, one vs two variants,
    deliberately tied/distinct scores, independently known expected answers.
O04 Whether/how to exercise optional probability output as an example without
    implying persistence or general calibration; other views/coupled or stochastic
    capabilities deferred unless a real method needs them.
O05 Marker convention and scan scope: comments plus distinctive block variable/
    token if useful; include all relevant copied files, shared-dependency checks,
    no false approval when a Boolean is toggled or a block forgotten. Method review
    must still check the replaced mathematics. No new engine runtime gate.
O06 Diagnostic architecture: reuse actual research_fixtures.py versus additional
    small isolated copy/subprocess where needed, control imports/paths, fixed
    time, no updater, no live reads/writes, no backups outside temporary area.
    Prove actual template files, not a different reconstructed dummy.
O07 Sequential observation mechanism: where to observe interface calls and
    inputs/outputs without changing engine or cluttering real-method code,
    how concise/detailed trace is presented, which planted faults demonstrate
    that the trace is meaningful. Exact PASS/FAIL reporting and invocation.
O08 Scope of normal and alternative path tests; first-target vs insufficient-history
    distinction, correct typed mathematical failure vs unexpected code fault,
    determinism, both barrels, one frozen ranking, known scores, suffix isolation,
    fingerprint and accidental discovery protection; avoid redundant engine tests.
O09 Standalone diagnostic invocation and focused permanent regression entry;
    reusable check for new methods vs scientific method-specific tests. Do not
    duplicate test implementation. Windows 3.15 and file-form compliance.
O10 How to keep template outside operational scope as infra evolves; confirm
    no dependencies on template, no marker files in real roster, no accidental
    install; prove relevant boundaries once in a proportionate test.
O11 How to simplify method specification template and relate to living manual
    section 4; whether any wording of manual/roadmap needs updating once agreed.
    No extra gate. Existing old draft preserved as historical guide.
O12 Reconcile exact prospective design with current code and recent RATs at
    resumption; review by the other AI and owner ratification before implementation.
    No blanket redesign of existing methods, no engine rebuild, no new data run.
O13 Follow-up capability gaps (especially probability persistence, diagnostic
    fields, dates/seeds) to be considered in their own scientific/reporting work,
    not silently fixed by boilerplate. No mandatory new work created by this list.
O14 Retain useful template maintenance feedback from each real method, only
    change proven template when experience warrants; no requirement to rewrite
    already implemented methods or build a generalized framework.

## 11. Resume point and practicality recommendation

GO for the concept: unusually strong commonality (39 of 40 standard wrappers),
small interface, existing infrastructure and reusable synthetic fixtures make
the effort attractive across dozens of future methods. Initial cost low to
moderate, potentially substantial per-method savings and consistency, no new
dependencies or engine change anticipated, low ongoing overhead if kept small.
This is a qualitative judgement, not measured workload or an executed proof.

The owner's preferred approach is now stronger than the first dummy proposal:
prove the actual boilerplate, with very simple clearly replaceable science.
Proposed placement is supported by static code inspection, not yet a test.
No need to interrupt reporting work.

NEXT WHEN OWNER REACTIVATES: recheck current code/authority, discuss exact
scope and resolve the open design questions proportionately, prepare a small
consolidated design for owner and Claude to examine. Only after agreement and
owner GO implement and prove the actual template, separately runnable
diagnostic and permanent regression. Then use on the first authorised real
method, refine only on practical experience.

PARKED NOW: do not implement, do not run a diagnostic, do not perform an engine
or reporting rebuild, do not modify the original doc/METHOD_TEMPLATE/, living
src/tests/deploy, decision log, roadmap or handovers as part of this record.
Return to independent review of Claude's current reporting deliverable.

END.
