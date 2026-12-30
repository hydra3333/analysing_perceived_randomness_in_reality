# Stage 5 - Diagnostically proven method boilerplate - detailed design v0.3 CANDIDATE

Date: 30 November 2026 (ACDT)
Project: hydra3333/analysing_perceived_randomness_in_reality
Author: ChatGPT, template designer for this task only.
Status: THREE-WAY CONSENSUS CONSOLIDATION for short Claude confirmation and
owner ratification. Supersedes v0.2 DRAFT (retained). Steps 1-10 complete;
step 11 independent examination, response and concurrence complete in substance;
formal ratification pending. No implementation GO.
Evidence cutoff: main ab355b08347922d945850eafb64756d5ffd66b0a, entry 519.
Owner direction entry 516; independent examination bb4cf4b (entry 517);
owner O1-O3 answers db10e3a (518); ChatGPT ledger reply and Claude concurrence
entry 519. All resolutions agreed, including K5 insufficient-history qualification.
No implementation, test execution, new method, runtime change, install or
scientific run authorised by this document. Implementation and proof require
subsequent explicit GO.

Read with:
- Method_Template_Investigation_And_Proposed_Direction_v0_1_20261130.md
  (complete investigation, original O01-O14 and compatibility findings).
- Interim_Proposal_Findings_20261130.md (historical companion).
- Method_Template_Design_Decisions_Risks_And_Questions_v0_3_20261130.md
  (consolidated decisions, resolutions, residual risks and implementation checks).
- exchange/Claude_Method_Template_Design_Examination_v0_1_20261130.md
  (bb4cf4b; examination and independently recomputed answers).
- exchange/DECISIONS/DECISION_LOG.md entries 516-519; H-2 v25 section 6G.2
  is earlier design context, superseded by this consolidation where different.

## 0. Recommendation and authority

Prove the actual copyable boilerplate, using the living infrastructure and
very simple, clearly removable demonstration mathematics. Do not develop
a separate dummy that could diverge from the template. Keep the reusable template and diagnostic a DEV-only
facility beside src, outside normal operation; its permanent regression lives
under tests. Adapted real methods are developed directly in DEV src/methods. No generator, no runtime marker
gate, no new dependency or release machinery, no retrofit to existing methods.

The investigation examined all 40 variant declarations and entry files,
and the 12 family interfaces. 39 of 40 share essentially the same wrapper.
E_1 is legacy. Derive the template from the 39, not old doc/METHOD_TEMPLATE.
The proposal covers the current common deterministic scored-ranking,
unordered-set, date-free interface, including optional probability vectors;
it is not an assertion that all future
mathematical methods fit it. Existing scientific specifications, simple scheme,
manual section 4 and coding practices govern. No revival of obsolete Mode H.

Source baseline: 97f09fbd588b7555493f31d253768d28519b83af (entry 500,
P2-S3 FINAL PASS; Claude working on P2-S4). Key interface blobs compared with
265eefaa6aa9faebc148edb95e43df5ed492eee2: forecast_engine.py, variant_folders.py,
reader.py, readout.py, research_job.py, tests/research_fixtures.py,
_common/contract_task.py, _common/game_profiles.py, infrastructure/deploy/tree_parts.py
all unchanged. Read actual interface functions and RAT-40 coding practices.
Recheck affected interfaces when implementing. Template diversion now before
phase 3 and tidy; phase 2 installed in all three trees (entry 519).
Q4 recheck at 9307202367406c679d8d23a5d248c1ee3f3ac28b (entry 501):
E_006/E_007/E_008 core_v1.py, readout.py and forecast_engine.py examined.
Nine variants return scores and ProbabilityVector; 31 return scores alone.
Both forms supported without engine change. The vector and provenance are
available to verify but omitted from stored forecast content as separate fields.
Claude examined current living interfaces at 8135d1d, recomputed the known
answers, and ran an uncommitted toy-method probe using existing fixtures in
Linux/Python 3.15: both games, minima 2/3, expected target schedules, exit 0
in 4.9 seconds, 37/30 report files, no residual E_990 modules. This is evidence
for fixture suitability, NOT proof of the not-yet-written boilerplate. ChatGPT
read the examination and relevant source, did not execute the probe.
Roles for template only: ChatGPT designs; Claude independently examines;
both resolve findings; owner ratifies; Claude implements/tests after GO;
ChatGPT independently reviews implementation; owner accepts. Later scientific
method roles separate. No other role change.

## 1. Agreed files and responsibilities

Under a_p_r_i_r_DEV/method_template/ (existing parked papers stay):

    README.md                          short use and limitations
    METHOD_SPECIFICATION_TEMPLATE.md    small copyable scientific spec outline
    payload/
        E_990/
            __init__.py.txt
            core_v1.py.txt
            variants.py.txt
            DEMO_LAST2_V1/
                VARIANT.json.txt
                method.py.txt
            DEMO_LAST3_V1/
                VARIANT.json.txt
                method.py.txt
    diagnose.py                        explicit, separate diagnostic entry
    diagnostic_cases.py                shared proof cases and independent oracle

One permanent regression entry outside this folder, also a copyable pattern
for a real method's own known-answer tests (section 5):
    a_p_r_i_r_DEV/tests/test_research_method_template.py
No other operational file proposed. These files are not yet created.
E_990 is reserved for template/test use only (not allocated to science).
Examiner found it free at the examined baseline; recheck at implementation.
The two variants have different fixed settings and output arrangements but
identical wrapper structure. LAST2 scores only; LAST3 scores plus probabilities.
One variant can be deleted when adapting to a single-variant family; no demand
that every method have two. Additional pure maths helpers may be declared where
a real method needs them. Do not add a framework/base class or new _shared code.

Payload filenames end in .txt intentionally. A human copies them and removes
only that final suffix. The diagnostic's exact byte-copy of the fixed payload
into its own temp tree is a test fixture, NOT a generator or code transformation.
No placeholder substitution is necessary to run the original proof.
A real method developer explicitly edits the copied identities, metadata and
science, not the original payload. The payload itself remains unchanged.

| File / section | Reusable infrastructure | Replace/adapt for new science |
|---|---|---|
| __init__.py | ordinary package marker/header | family name and purpose |
| VARIANT.json | exact nine keys; relative file/helper declaration structure | family, variant, title, description, supported games, minima, view, dependency list |
| method.py | require correct variant; compute/verify delegate to core | imported family, variant ID, headers/messages |
| variants.py | fixed per-variant settings structure | identities, settings, minima and science rationale |
| core_v1.py | validate task/view; get profile and earlier rows; map applicable barrels; assemble MethodOutput; verification/refusal structure | configuration shape, compute and independent verify maths, probability semantics if any |
| method spec | short scientific headings and required safeguards | all actual research content |

Each declaration has exactly family, variant, title, description, games,
minimum_earlier_draws, observation_view, files, helpers. For both demo variants:
family E_990, games POWERBALL and OZLOTTO, UNORDERED_SET, files ["method.py"],
helpers ["E_990/__init__.py","E_990/core_v1.py","E_990/variants.py"].
Minima: 2 for each game in LAST2, 3 in LAST3. Title and description conspicuously
say demonstration-only and contain the marker of section 3. A variant's own
folder has only declaration and declared files; no README, tests, or flags there.
Do not copy I_AM_INSTALLABLE, retirement or establishment files.

Core design, following existing standard family structure:
- _config(task, view): validate method and variant identity, supported game,
  expected unordered/date-free view and matching view metadata; get fixed config.
  No branching on retired run_mode/revision/product_kind; use actual task fields.
  Get profile from _common.game_profiles; use view.simple_rows() (Python ints,
  no master bytes, dates or supplementary outcomes). No filesystem, network,
  clock, RNG, global mutable state or reads of other methods' results.
- _barrel_draws(rows, barrel_id): convert permitted rows to earlier selections.
  MAIN seven integers, POWERBALL singleton, no PB for Oz. Do not pool games.
- compute_scores / verify_scores: explicitly replaceable pure mathematics
  described in section 2. Each returns complete label->finite int/float map.
  Reusable code may share profile, input extraction and settings validation,
  NOT call the same mathematical calculation as its independent check.
- compute(task, view): validate; return MethodOutput(barrels={}) if fewer than
  required earlier draws; otherwise map each barrel's complete scores to
  BarrelOutput(ScoredRanking(scores)), with optional ProbabilityVector for
  LAST3 (section 2.1); LAST2 has no probability.
- verify(task, view, forecast, diagnostic): validate; require diagnostic None
  and forecast mapping; short history requires INSUFFICIENT_HISTORY and no
  barrels; otherwise require PREDICTION_AVAILABLE, exact applicable barrels
  and expected score vector in label order. LAST2 checks probability NONE;
  LAST3 checks RETURNED, vector and provenance using independent expected
  values, exact marginal normalization before float conversion. Independently
  recompute expected scores. Check score/record shape, not
  reimplement engine ranking/tie/readout. Refuse mismatch by ValueError.
  Engine's readout owns ranking, TOP/WORST and tie resolution; diagnostic
  independently checks that contract. Return None on success.
- Declared mathematical inability: raise research.method_api.MethodFailed
  with useful message where appropriate for a real method. An unexpected
  compute exception is not converted into MethodFailed. The simple demo
  calculation has no mathematical failure branch. Test failures externally.

Prefer simple immutable settings (e.g. fixed tuple or frozen dataclass if useful)
and clear field names. Minimum history is a declaration plus a science check:
diagnostic proves agreement between declared minimum and actual computation.
Use no schema generator. A future method may accept a different supported game
set/view; specify separately, don't carry unneeded demonstration assumptions.
Scores all Python int or all Python float in each barrel, finite, all labels.
Return probabilities only when mathematically justified; not required of
real methods. Preserve meaningful exact ties. Only
method-specific scientific need justifies floating point, stochastic seeds,
complex fits, or coupled barrels.

### 1.1 Coding standards - explicit owner emphasis during this design

RAT-40, doc/CODING_PRACTICES_v0_1.md, is binding. Read it again at implementation.
The owner specifically emphasised comments clarifying parameters and return
values with examples, and comments identifying names that must change or must
not change when copying the template. O2/D8 settles the narrow exception for
self-explanatory test methods below. Both AIs reread RAT-40 for this design.

Every Python file, including payload .py.txt, diagnostics and regression entry,
must have a plain-English header: purpose, governing spec, own-project imports
and their purposes, and callers. Constants near top with reasons. Every
function (public/private, wrapper, test helper, callback, entry point and
nested function if any, except the narrowly defined test methods below) must have a docstring or clear immediately adjacent
comment explaining:
1. what it does and why it exists;
2. each parameter, type/shape and meaning, with concrete input examples;
3. returned value/type/shape and a concrete example (including None or no
   return, describing side effects instead where appropriate);
4. refusal/exception behaviour, with examples where useful;
5. for copyable code, whether its name/signature is engine-fixed, must be
   adapted, or is internal and may remain unchanged; mark call sites/imports
   that must be edited together when renaming.
Use meaningful identifiers, not opaque abbreviations. Document the interface
between each reusable part and the science being replaced. No commented-out
code; the demonstration code is real executable code only in the isolated
test copy and explicitly labelled. Comments must not contradict execution.
Errors name what, where, why and remedy. Tests named for rules and use
meaningful planted faults, proportionate to claimed proof. Python 3.15 and
living ASCII/CRLF file-form standard; use existing writers for scientific
records. Test methods themselves retain descriptive rule-naming names under RAT-40
section 6, with a comment where the planted fault or purpose is not obvious.
All ordinary functions, including test helpers, shared cases and command
functions, receive the full documentation above. This is not a general
relaxation of RAT-40. No comment linter or new administration; ordinary review.
Write comments from the living interfaces, not the obsolete first-system
words in the existing wrappers. Name actual callers: variant_folders.load_method,
forecast_engine.compute_target and readout.read_out; describe unexpected
exceptions as the job actually handles them (failed method passed over,
job continues with other methods, unsuccessful completion), not 'stops the game'.
Do not alter existing source merely to correct its comments.

Examples of expected documentation content (illustrations, not source code):
- compute(task, view): task = frozen MethodTask for E_990/DEMO_LAST2_V1,
  game POWERBALL, target 1146; view = earlier rows 1144,1145 only.
  Returns MethodOutput(barrels={'MAIN': BarrelOutput(ScoredRanking(
  {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 2, 8: 1, ...,
  35: 0})), 'POWERBALL': ...}); ellipsis illustrative only, actual map
  contains every label. Too few rows returns MethodOutput(barrels={}).
  Identity/configuration errors raise ValueError; legitimate mathematical
  failure may raise MethodFailed. Engine calls this exact name/signature.
- verify(task, view, forecast, diagnostic): forecast is method_facing_record,
  e.g. {'record_status':'INSUFFICIENT_HISTORY','barrels':{}} at short
  history; diagnostic None. Returns None when accepted, raises ValueError
  when the record disagrees. Engine calls this exact name/signature.
- _barrel_draws(rows, barrel_id): rows e.g. [{'draw':1144,
  'main':[1,2,3,4,5,6,7],'powerball':3}], barrel_id='POWERBALL';
  returns [[3]], not [3]; unsupported barrel refused. Family-local name
  may stay or change if callers updated.
- compute_scores(selections, low, high, window): selections e.g.
  [[3],[5]], low=1, high=20, window=2; returns {1:0,2:0,3:1,
  4:0,5:1,...,20:0}; no partial map. State exactly which conditions are
  checked here and which the caller has validated. REMOVE/REPLACE DEMO.

### 1.2 Names when copying - explicit owner emphasis

| Name | Action on adaptation |
|---|---|
| method.py / VARIANT.json | KEEP filenames and declaration keys; engine discovers these |
| compute(task, view) and verify(task, view, forecast, diagnostic) in method.py | KEEP callable names and parameter order; engine imports/calls these |
| E_990 package and DEMO_LAST2_V1/DEMO_LAST3_V1 directories | CHANGE to actual allocated family/variant IDs |
| VARIANT.json family and variant | CHANGE to exactly match folders |
| METHOD_ID / VARIANT_ID values, settings keys and imports | CHANGE consistently; task method_id is unpadded |
| E_002 package vs E_2 method_id (example) | KEEP distinction; Variant.method_id removes zero padding |
| core_v1.py, variants.py, family-local compute/verify, _config, _barrel_draws, science helper names | may KEEP names; package namespace isolates families; rename if helpful, updating every reference and declaration |
| _common imports, MethodOutput, BarrelOutput, ScoredRanking, get_profile, status and barrel identifiers | KEEP existing infrastructure names; do not invent method-specific duplicates |
| title, description, docstrings, example IDs, error text, maths settings and marker tokens | CHANGE/REMOVE to reflect actual method, not demo |

No need to prefix every local function name with the family number. Family
package and variant module qualify the names; two different families can use
the same helper name without collision. Never rename engine-required entry
points, or change signatures without separately agreeing a change to the
interface. If an internal helper module/name is renamed, update imports,
helper paths in each affected declaration, call sites, tests and documentation.
Do not alias a new family to the template or use sys.path tricks to find it.
At METHOD_ID and the identity refusal message, explicitly explain E_020
folder versus E_20 method_id. Check actual imports and resolved paths. Every function definition in the
payload gets a short KEEP / ADAPT / REMOVE-REPLACE comment appropriate to it,
not a blanket instruction to rename everything. Identity references also
annotated at constants, imports and configuration. JSON cannot contain
comments; explain its change points in adjacent README/spec and code.
The original template remains untouched and executable when copied as-is
into an invented test tree.

## 2. Deliberately minimal demonstration mathematics and oracle

Proposal: count appearances of each label in the last w earlier draws,
where w=2 or w=3. For label j, score s(j)=sum of indicator(j in earlier row)
over the last w rows. This is illustrative mathematics ONLY, not a new
scientific research lead, not a promised advantage, and not a replacement
implementation of E_1 or E_9. Counts are integers and produce ties; LAST3 represents count scores as floats.
The two fixed windows test settings dispatch without confusing scales and
rankings. Compute loops over earlier selections and increments per label.
Verify independently loops over labels and counts rows containing that label.
Use hand-written oracle below; do not derive expected answers by either
implementation. Reuse input extraction but not the calculation.

Invented five-row fixture for each game, f=game profile's first_draw:
PB f=1144; Oz f=1474. Dates from profile. The following values are invented
and are NOT historical results. Oz supplementary choices are outside MAIN.

| Draw | MAIN (both games) | PB | Oz supplementary |
|---|---|---|---|
| f | 1,2,3,4,5,6,7 | 3 | 15,16,17 |
| f+1 | 7,8,9,10,11,12,13 | 5 | 15,16,17 |
| f+2 | 1,2,7,8,9,14,15 | 3 | 16,17,18 |
| f+3 | 3,4,5,10,11,12,16 | 7 | 17,18,19 |
| f+4 | 1,6,8,13,14,17,18 | 5 | 19,20,21 |

At target f+2 LAST2: MAIN score2={7}; score1={1..6,8..13};
all other labels zero. PB score1={3,5}; all others zero.
At target f+3:
LAST2 MAIN score2={7,8,9}; score1={1,2,10,11,12,13,14,15};
all remaining labels zero. PB score1={3,5}, zero elsewhere.
LAST3 MAIN score3={7}; score2={1,2,8,9}; score1={3,4,5,6,10,11,12,13,14,15};
zero elsewhere. PB score2={3}, score1={5}, zero elsewhere.
These fully specify every score, including zeros, for both profiles.
Check total MAIN scores 14/21 and PB 2/3 at same target.

### 2.1 Optional probability output (agreed revised Q4)

LAST2 returns integer counts only. LAST3 returns the same integer-valued
counts represented as Python floats (agreed D7, to exercise the
float-score path) and empirical marginal inclusion estimates count/3, in
ascending label order, via ProbabilityVector(vector, provenance). These are
illustrative empirical estimates, not calibrated forecasts or joint ticket
probabilities. Compute uses exact counts; verify independently counts per
label, checks rational probabilities in [0,1], exact totals 7 for either
MAIN and 1 for PB, and compares each float value after one conversion.
Do not demand bit-exact sums of rounded floats equal integer totals.
At f+3 LAST3 MAIN: p=1 for {7}; 2/3 for {1,2,8,9}; 1/3 for
{3,4,5,6,10,11,12,13,14,15}; zero otherwise. PB: 2/3 for {3}, 1/3
for {5}, zero otherwise. The oracle is the hand-written fixture, not either
calculation. Probability publishing is usually a family choice in the living code; here
it is fixed per variant to prove both output forms (D3). Mark probability formula,
settings and demonstration provenance
with TEMPLATE_DEMO_ONLY (e.g. 'TEMPLATE_DEMO_ONLY empirical inclusion frequency').
Readout checks vector shape/type/finiteness, not probability bounds or
normalization; these remain method responsibilities. Observe the actual
vector and provenance entering verify; assert separate vector/provenance
are absent from stored FORECAST. No storage or downstream probability
analysis change. Prove LAST2 NONE and LAST3 RETURNED for both games.
For actual methods use their own probability semantics and scientific oracle,
not count/3 or the demo provenance. Preserve scores-only as a valid option.
Note overlap
and ordering differ by variant; never compare tied permutations across
different identities as if they must be identical.

For both games target f+1, direct compute_target for LAST2 and LAST3:
NO_FORECAST/INSUFFICIENT_HISTORY, verify called and accepts empty record.
For LAST3 target f+2 also insufficient. Job's scheduled first targets
are f+2 and f+3 respectively; normally no lines before these, so the
direct diagnostic is essential to exercise the short-history return.
At target f+3 replace only f+3 and f+4 (legally different rows);
same prefix -> same view digest, content, scores, full ranking and tickets.
Change f+2 MAIN label 15 to 19 and PB from 3 to 9, leaving other data valid;
positive control changes the relevant scores and view digest for both variants.
19 is free in the Oz row (supplementaries 16,17,18); no supplementary edit needed.
A separate supplementary-only change must leave method-facing view/forecast
unchanged; scoring may differ. Never depend on whole-master digest in method.
Compare exact scientifically relevant content, not execution timestamps.

A successful real job on five rows produces LAST2 forecasts at f+2,f+3,f+4,f+5
and scores at f+2,f+3,f+4; LAST3 forecasts at f+3,f+4,f+5 and scores at
f+3,f+4. Last target f+5 has no result on file; no score. Check both games,
same separately. Expected score hits are set intersections of actual stored
ticket and known invented outcome, computed independently of scoring engine.
For tied ranks, check complete permutation, nonincreasing scores, repeat
identity stability, ticket ends, disjointness and cardinality; do not pretend
we know a particular tie permutation without using its actual tie specification.
Existing engine tie tests remain the authoritative known tie-rule tests.
No new reporting-measure or OV-1 validation suite. Tiny job proves publication,
scoring and downstream consumption as existing infrastructure provides.

## 3. Marking and removing demo-only material

Use one unmistakable ASCII sentinel TEMPLATE_DEMO_ONLY in every demonstration
block and each demonstration-only identity/configuration (including JSON title
or description). Suggested pattern:

    # BEGIN TEMPLATE_DEMO_ONLY - REMOVE AND REPLACE FOR REAL METHOD
    # This block exists only to prove the copyable infrastructure interface.
    # Replace it, its demo settings, and its independent verification.
    # ...
    # END TEMPLATE_DEMO_ONLY

Both compute and verification science blocks, example window settings,
demo identity references and demo-only examples in copyable files marked.
No marker variable, unused flag or artificial runtime conditional.
Removal must be real (K4).
Keep the fixed infrastructure hooks outside these boundaries. Comments on
the adjacent reusable code explain the input/output contract the replacement
must satisfy. A function can retain its reusable name and signature while
its demonstration body is replaced, or be renamed with all internal callers.

Original-template proof expects markers to exist and verifies known required
blocks in the payload. One permanent ordinary suite test checks actual DEV
src/ source text and relevant filenames for residual TEMPLATE_DEMO_ONLY,
E_990, DEMO_LAST2_V1, DEMO_LAST3_V1 and names ending .py.txt or .json.txt.
Include declared method-specific helpers; exclude generated Python caches
and compiled files. Report file and line/token (filename when applicable).
The named-variant diagnostic uses the same literal check for its selected
source and declared dependencies before importing. No parser/framework.
Do not scan the original template, design, instructions or test diagnostic
as if they were adapted source; they deliberately name the markers.
Demonstration metadata, settings, examples and compute/verify maths all
require removal/replacement in the real method. Static review and the
method's own known-answer tests also ensure its tests use its own science.
No real I_AM_INSTALLABLE flags in the payload. Marker test failure is
development evidence, not an engine gate; deleting comments cannot prove
semantic replacement. Owner pulls/runs the adapted code only after review.

## 4. Proof architecture and sequential diagnostic

### 4.1 Isolation - use the existing fixtures in-process

Use research_fixtures.make_tree in a diagnostic-owned TemporaryDirectory.
Reuse its synthetic settings, fixed time, invented results/ledger helpers,
record readers and run_job with no_update=True, never_the_real_updater and
no-backup stand-in. A small local helper writes the five specified rows and
one-line ledger using header_for, derived_date and LEDGER_COLUMNS. Do not
change the fixture's invented-row generator. No real data/settings/.venv,
backup or updater execution; no real-tree launcher or deployment command.
The actual DEV infrastructure modules are used in-process, just as existing
engine tests do. No child process, copied infrastructure, special link/digest
checks or timeout machinery. The fixture's invented engine fingerprint is
not a real-tree fingerprint proof. T11 uses actual read-only enumerators.

Before and after each case forget the selected family's modules, including
exceptional exit; invalidate import caches and restore temporary import paths.
Existing ImportPath already forgets E_9xx; use the same small approach for
other selected families. Assert origins of loaded family modules and declared
method-specific helpers (including outside the family, e.g. _shared) under the
intended temporary copies BEFORE cleanup. Prevent cached helper contamination;
keep handling narrowly scoped to the declared dependencies, restoring any
prior state where necessary. Common infrastructure modules remain the actual
DEV modules. A fresh command process and the existing test suite can both
use the same cases. No duplicated engine or custom general sandbox.
Trust reviewed code; this is not an OS security boundary. Only read the
selected DEV sources and write ordinary copies under the owned fixture root.
Use exact declared relative paths; no arbitrary source/output tree argument,
no live writes, no link creation or deletion of user directories. Clean up
owned temporary roots. No source mutation or concurrent edits during proof;
report tested version and scope, without extra digest campaigns.

### 4.2 Actual observations, not canned trace

Two command forms, from DEV (after implementation):
    .venv\Scripts\python.exe -I -B method_template\diagnose.py template
    .venv\Scripts\python.exe -I -B method_template\diagnose.py E_009/EXP_DECAY_5_6_V1

The named argument is one family/variant identity from DEV src/methods only,
read-only. Validate with existing discovery/declaration checks; copy only
the selected variant's declared files and helpers into the fixture tree.
No staging folder or user-supplied methods root. For a family with multiple
variants run each intended variant separately; state the scope.
The regression calls shared proof cases, not a duplicate suite. Print
mode, identity, games, temp root and scope; actual per-case observations
and PASS/FAIL, final summary. Return 0 only for successful required scope;
nonzero on failure or refusal (1 execution/assertion, 2 input refusal if
useful). No persistent diagnostic history or live per-target printing.

Positive sequence for template proof:
1. Copy the seven exact inert files, removing only the final .txt suffix.
2. Discover actual variant declarations, dependency closure and fingerprint;
   assert both expected variants and no refusals.
3. Load actual hooks; assert family/helper origins.
4. Call actual forecast_engine.compute_target with invented ResultsOnFile.
   Use a small test-only observer object whose compute and verify delegate
   exactly once to the loaded module and record actual inputs and outputs.
   Wrap forecast_engine.read_out for the duration of a case if needed to
   observe actual sequence. Restore on all exits; no production hooks.
5. Assert task/view identity and permitted prefix, correct game, date-free,
   no Oz supplementaries, applicable barrels. Observe compute output,
   readout and verify in their actual order; verify receives assembled record
   and diagnostic None.
6. Compare with independent hand-written score/probability oracle; verify
   accepts the actual record. Check probability bounds, exact marginal
   normalization before float conversion, label order and provenance.
7. Check status, complete ranking, TOP/WORST correct disjoint ends of ONE
   ranking; repeat same target and prefix gives same content.
8. Print actual observations, including e.g. identity, loaded path, target
   and prefix, score/barrel counts, record status, verify result. A failed
   assertion says what was expected and found; no canned PASS trace.
9. Run an uninstrumented real job in a fresh invented fixture tree, using
   both variants and both games. Assert exit 0 and no failure line, expected
   forecasts/scores and no score at future target, correct hit intersections
   independently computed from invented outcomes. Check stored probability
   non-persistence; successful downstream reporting consumption with
   default settings. No repeat proof of reporting or OV-1.
10. Compare repeat, suffix and sensitive prefix control. Label expected
    unsuccessful paths separately from genuine failure. Observe one actual
    declared MethodFailed response, one malformed-output refusal, and one
    unexpected exception using test-only wrappers. These illustrate existing
    engine behaviour already regression-tested; no repeated fault matrix
    or second integrated job merely to reprove the engine.

### 4.3 Proof cases and proportionate planted faults

| ID | Required observation | Focused check or counterexample |
|---|---|---|
| T01 | Exact payload copy, declarations, helper closure, discovery/fingerprint | Missing helper/wrong identity/unlisted file as appropriate to copied payload; existing engine tests cover general refusal matrix |
| T02 | Correct loaded origins and callable hooks | Wrong family/helper origin or absent required hook; no live fallback |
| T03 | Identity, fixed settings, correct minima, both games | Wrong task identity or view, wrong setting fails known answer |
| T04 | Actual N-1 prefix, suffix invariance, positive control | Legal target/later perturbation, earlier control 15->19 and PB 3->9; Oz supplementary-only check |
| T05 | Complete scores, known answers, optional probabilities and independent verify | Alter a returned score, probability entry or provenance through actual engine; require NO_FORECAST/METHOD_FAILED, verify refusal |
| T06 | Complete permutation, stable ties, TOP/WORST disjoint correct ends | Check independent oracle/ticket/ranking assertions; existing engine tie tests authoritative |
| T07 | Template short history, correct scheduling and future target | Direct insufficient-history path for both variants/games; wrong short record refused |
| T08 | Actual engine declared failure and malformed-output responses | Show each once in printed sequence, existing engine tests prove their fault cases |
| T09 | Actual unexpected exception | Show once, not scientific METHOD_FAILED; existing job tests prove no line and other methods continue |
| T10 | Successful integrated job, independent score intersections and downstream consumption | Assert expected targets/hits, clean exit and no real updater/backup |
| T11 | Template outside discovery, infrastructure identity and install selection | Three actual read-only DEV enumerator checks below |
| T12 | Permanent residual-marker guard and named check | Exercise retained sentinel/identity/name including helper; no demo files in live src |
| T13 | Failed required case produces nonzero exit | Deliberate failed assertion, no child/path/link/timeout tests |

For T05 mutate a valid compute result through test-only wrappers before
the actual readout/verify sequence: one score, one probability entry and
one provenance string, separately, keeping output acceptable to readout
so the intended independent verify refusal is exercised. LAST2 probability
NONE and LAST3 RETURNED tested positively for both games. Existing engine
tests cover malformed vector shape/type/finiteness and other invalid outputs;
do not repeat that fault matrix. Template-specific wrong identity and short
history tested, not just a generic engine refusal. Verify independently
checks its own expected calculation, including provenance. Keep actual
demonstration markers in both maths paths, settings and metadata.

T11: code_identity.infrastructure_files of DEV names no method_template
file; find_variants of DEV src/methods finds no E_990 or refusal naming it;
tree_parts.infrastructure_paths names nothing under method_template.
These are read-only assertions on actual source, not a copied infrastructure
test or a real installation. Template beside src is included in DEV backups;
do not make a backup merely to prove it. T12 uses the section 3 permanent
scan and a small planted residual-marker example in owned temporary files.
Use existing fixtures and actual shared cases. No production fault hooks.
Tests named for rules with meaningful planted faults in the payload's own
code; no duplicate engine regression campaign. Record actual cloud/Windows
evidence; probe counts 37/30 are observations, not permanent required
scientific constants. Check the renamed temporary Python payload with
pyflakes; .txt file-form checks alone do not cover its executable content.

### 4.4 Named-variant interface check (K5, agreed qualification)

Read selected actual source and declared dependencies only. Marker check
before import; copy into fixture tree, discover/load with origin assertions.
Generate sufficient invented legal history for the declared minimum in
each supported game to be checked; do not assume five rows suffice.
Compute and verify at an eligible target, repeat for deterministic content,
perturb legal target/later draws without affecting the prefix, check actual
accepted forecast and that verify refuses an altered returned score.
This is INTERFACE CHECK only, not scientific proof or a generic oracle.

A declared minimum schedules forecasts; it is NOT a universal obligation
to return INSUFFICIENT_HISTORY below it. permitted_view requires target
strictly after the first draw: minimum 1 has no legal below-minimum target
through this reader. E_006 always returns an estimate, even for short
history. Show insufficient history only when a legal below-minimum view
exists AND the method's own specification requires that behaviour. Where
not applicable, say so, not FAIL. The template's explicit LAST2/LAST3
short-history cases remain mandatory.

An accepted forecast is essential for a positive interface PASS; legitimate
mathematical inability on invented history does not prove that path.
Report NOT PROVED and use suitable method-specific fixtures if necessary.
Distinguish legitimate scientific refusal from unexpected exception.
Never require generic scientific score changes on every earlier perturbation,
ties, template probabilities or template oracle. Method-specific known
answers, positive control and independent scientific review supply that
proof. Identify unsupported views, stochastic methods or other capabilities
rather than build speculative machinery. A named check must disclose scope
and limitations; no PASS for omitted required positive checks. Regression
exercises a living score-only variant E_009/EXP_DECAY_5_6_V1 and probability
variant E_006/BETA_BERNOULLI_FULL_MEMORY_V1, both minima 1, with no invented
below-minimum requirement. No arbitrary generic plugin/oracle protocol.

## 5. Manual copying, direct DEV adaptation and review

1. Read coding practices, actual interfaces and chosen scientific design;
   obtain owner-assigned real family/variant identities.
2. Manually copy payload directly into the developer's DEV src/methods
   working copy, removing only final .txt, renaming folders/identities.
   No scratch staging folder, second copy step, generator or links.
   Keep only needed variants; apply naming table 1.2 and declarations.
3. Replace all marked mathematics, settings, identity, examples and
   independent verification, and adapt metadata/dependencies as needed.
   Do not leave demonstration names or sentinel in living source.
4. Copy the regression test pattern tests/test_research_method_template.py
   to tests/test_research_method_E_0nn.py (actual family). Write it so a
   small table of invented inputs and independently expected answers at
   the top and calls to reusable shared cases can be adapted. Clearly
   distinguish reusable cases from demonstration-specific fixture/oracle,
   identities and whole-template-only tests; replace the demo material,
   do not make a real method's tests depend on the demo science.
   The method's own permanent regression proves its scientific spec,
   independent verify, N-1 and appropriate refusals/planted faults.
5. Run named-variant diagnostic and method-specific tests on invented data
   in fixture trees; fix any failures. Permanent suite includes marker
   check. No real accepted-data run required for the proof.
6. Commit adapted source and tests on main for the other AI's independent
   review, following normal procedure. Owner pulls following acceptance.
   I_AM_INSTALLABLE gates installation, NOT execution in DEV: do not pull
   and run unfinished method source. No new runtime control. Existing
   Make_Installable/Install, owner-directed research and scoring unchanged.
   Owner confirmed no new 'only this method' option wanted; existing
   --rebuild <family>/<variant> and diagnostic suffice (entry 519).
7. Evolve original template only if practical experience warrants; no
   retrofit of installed variants. Permanent regression maintains
   compatibility. Template README gives current guidance. Update manual
   section 4 (and measured backup estimate) at next ordinary install;
   do not change root manual/launcher fingerprint for template alone.

The original template itself remains beside src, outside discovery and
normal fingerprint/install scope, included in DEV backups. No engine,
updater, reporting, deployment or existing-method edits; no INFRA flag,
rebuild, install or real research run for template implementation alone.
Review source and actual test evidence, then owner accepts. No new approval
process beyond existing authority.

## 6. Specification template content and scope

One short document, preferably headings rather than a long questionnaire:
- identity/version, scientific question and rationale; distinction between
  established maths and speculative hypothesis; relationship to prior methods;
- explicit equations, input view, history, settings/variants, game/barrel
  scope, output score interpretation and tie/numerical treatment;
- N-1 boundary, deterministic or separately designed seed policy;
- independent verification approach and small known answers, short-history
  and mathematical refusal conditions, computational feasibility;
- planned relevant tests, null/planted-effect work if scientifically useful,
  limitations and disclosure of historical design selection;
- ordinary dependencies and expected output; no extra registry/release forms.
No invented probabilities, no claim that method's success on historical
draws proves future advantage. Scientific specification, not another
administrative template. Both AIs reread coding practices before coding
new methods. The actual science may diverge from default template as
scientifically needed; agree it and independently review it.

### 6.1 Future extensions - agreed owner policy

Document but do not implement unused capabilities speculatively:

| Capability | Present support and remaining work |
|---|---|
| Operator-drawn order | Reader and declarations recognise OPERATOR_DRAWN_ORDER; prove actual method use and N-1 when needed |
| Paired ordered/unordered views | PAIRED_DIAGNOSTIC recognised; method-specific proof needed |
| Cross-barrel mathematics | Both PB inputs available; separate score outputs suffice for many coupled calculations; actual science method-specific |
| Stochastic calculation | Current stored seed None; agree reproducible seed and verification policy when needed |
| Dates | Reader option exists; current engine uses include_dates=False; needs explicit engine/science decision |
| Native joint selection or order-only ranking | Living readout refuses these; substantive readout contract changes needed |
| Persistent probabilities | Transient interface works; separate vector/provenance not stored; storage/evaluation design needed |
| Persistent method diagnostics | Legacy fields exist; verify receives None; design separately if needed |

When a future real method needs an extension, first design, implement and
prove it in that method and infrastructure as necessary, under ordinary
review and owner authority. Back-implement it into boilerplate and diagnostics
only if easy and useful. Otherwise leave it method-specific. No retrospective
rewrite of installed variants. Evolve through practical experience, not
speculation. This list is not exhaustive or an obligation to develop features.

## 7. Deliverables and boundary

After separate implementation GO: Claude builds the seven inert payload
files, README, scientific spec outline, diagnostic command and shared cases,
one permanent regression/copyable test pattern. Use actual existing fixture
facilities, meaningful tests and planted faults as agreed, check file-form
and coding practices (D8 exception). No engine/updater/reporting/deployment
changes, new dependencies, INFRA, install, full science rebuild or changes
to QA/PROD. No demo in living method catalogue. No alteration of old
template or historical papers. Comments and documentation truthful to
living interfaces. Manual update deferred to next ordinary install.

Implementation evidence must distinguish cloud Linux/Python 3.15 tests,
owner Windows execution, and independent static/implementation review.
The examiner's toy-method probe is not executed proof of this payload.
ChatGPT independently reviews actual files and evidence after implementation;
owner accepts. No promise of PASS before evidence.

All S1-S4, K1-K5, D1-D8, C1-C3, V01-V11, O1-O3 and G1-G2 settled in
substance; companion v0.3 ledger records exact resolutions and residual
implementation checks. Claude short confirmation of this consolidation,
owner ratification, then separate implementation GO. No code created or
tested by this consolidation.

END.
