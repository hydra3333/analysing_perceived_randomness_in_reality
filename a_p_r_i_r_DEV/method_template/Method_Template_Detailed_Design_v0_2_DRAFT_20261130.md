# Stage 5 - Diagnostically proven method boilerplate - detailed design v0.2 DRAFT

Date: 30 November 2026 (ACDT)
Project: hydra3333/analysing_perceived_randomness_in_reality
Author: ChatGPT, independent reviewer, at owner's request.
Status: DRAFT - OWNER/CHATGPT CONSENSUS. Steps 6-9 complete; step 10 consensus
reached, Q1-Q3 agreed as proposed, Q4 agreed as revised. Supersedes v0.1 DRAFT
(retained). Step 11 independent review and formal owner ratification pending.
Owner directs consolidation and pause for Claude's reporting review.
No implementation, test execution, new method, runtime change, install or
scientific run authorised. Implementation and proof require a subsequent GO.

Read with:
- Method_Template_Investigation_And_Proposed_Direction_v0_1_20261130.md
  (the complete investigation, original O01-O14 and compatibility findings).
- Interim_Proposal_Findings_20261130.md (historical companion).
- Method_Template_Design_Decisions_Risks_And_Questions_v0_2_20261130.md
  (agreed answers, residual risks and technical questions).

## 0. Recommendation and authority

Prove the actual copyable boilerplate, using the living infrastructure and
very simple, clearly removable demonstration mathematics. Do not develop
a separate dummy that could diverge from the template. Keep it a DEV-only
facility, outside src and normal operation. No generator, no runtime marker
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
Recheck affected blobs when implementing, after reporting/tidy work.
Q4 recheck at 9307202367406c679d8d23a5d248c1ee3f3ac28b (entry 501):
E_006/E_007/E_008 core_v1.py, readout.py and forecast_engine.py examined.
Nine variants return scores and ProbabilityVector; 31 return scores alone.
Both forms supported without engine change. The vector and provenance are
available to verify but omitted from stored forecast content as separate fields.
This design is static reasoning, not a prototype or executed diagnostic.

## 1. Step 6 - proposed files and responsibilities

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

One thin future regression entry outside this folder:
    a_p_r_i_r_DEV/tests/test_research_method_template.py
No other operational file proposed. Exact filenames are proposed, not created.
E_990 is an illustrative test-only family identifier (not allocated to science).
Check that it does not conflict with another test before implementation.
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
values with examples for EVERY function, and comments identifying names that
must change or must not change when copying the template.

Every Python file, including payload .py.txt, diagnostics and regression entry,
must have a plain-English header: purpose, governing spec, own-project imports
and their purposes, and callers. Constants near top with reasons. Every
function (public/private, wrapper, helper, test, callback, entry point and
nested function if any) must have a docstring or clear immediately adjacent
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
records. No new comment linter or mandatory administration; ordinary review.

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
Check actual imports and resolved paths. Every function definition in the
payload gets a short KEEP / ADAPT / REMOVE-REPLACE comment appropriate to it,
not a blanket instruction to rename everything. Identity references also
annotated at constants, imports and configuration. JSON cannot contain
comments; explain its change points in adjacent README/spec and code.
The original template remains untouched and executable when copied as-is
into an invented test tree.

## 2. Step 7 - deliberately minimal demonstration mathematics and oracle

Proposal: count appearances of each label in the last w earlier draws,
where w=2 or w=3. For label j, score s(j)=sum of indicator(j in earlier row)
over the last w rows. This is illustrative mathematics ONLY, not a new
scientific research lead, not a promised advantage, and not a replacement
implementation of E_1 or E_9. Counts are Python integers and produce ties.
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
counts represented as Python floats (proposed detail to also exercise the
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
calculation. Mark probability formula, settings and demonstration provenance
with TEMPLATE_DEMO_ONLY (e.g. 'TEMPLATE_DEMO_ONLY empirical inclusion frequency').
Readout checks vector shape/type/finiteness, not probability bounds or
normalization; these remain method responsibilities. Observe the actual
vector and provenance entering verify; assert separate vector/provenance
are absent from stored FORECAST. No storage or downstream probability
analysis change. LAST2 NONE and LAST3 RETURNED both proved for both games.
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
Change f+2 MAIN label 15 to 16 and PB from 3 to 9, leaving other data valid;
positive control changes the relevant scores and view digest for both variants.
For Oz, revised supplementary choices must remain distinct from MAIN.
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

## 3. Step 9 (part) - marking and removing demo-only material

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
If useful, a local demo-specific identifier containing the same sentinel
may supplement the comments, but no unused flag or artificial runtime
conditional. Do not rely on a single False variable: removal must be real.
Keep the fixed infrastructure hooks outside these boundaries. Comments on
the adjacent reusable code explain the input/output contract the replacement
must satisfy. A function can retain its reusable name and signature while
its demonstration body is replaced, or be renamed with all internal callers.

Original-template proof expects markers to exist and verifies known required
blocks in the payload. Real candidate check searches actual staged source
and declaration bytes, including all declared non-infrastructure helper
dependencies, for the sentinel, demo family/variant identifiers and leftover
.txt payload filenames. Check per file before import; show offending file
and line/token. The scan also includes family-level files the candidate imports
or declares and any accompanying method-specific tests offered for approval
where appropriate; avoid false positives by not scanning this design,
template instructions or diagnostic program as if they were candidate code.
Use ordinary literal matching, no new parser/framework. Explain examples that
must be replaced, including comments and docstrings. Inert template copies
must not have real I_AM_INSTALLABLE flags. A diagnostic failure is not an engine
runtime gate and does not claim to stop deliberate bypass. Static review
and method-specific scientific oracles still necessary: deleted comments
alone cannot prove actual mathematics changed.

## 4. Step 8 - proof architecture and sequential diagnostic

### 4.1 Choice of isolation

Reuse existing research_fixtures.py for invented tree settings, fixed time,
input/ledger writing, no-update and no-backup callbacks and record readers
where useful. Existing run_job uses ImportPath and only purges E_9xx modules.
That is adequate for many toy tests, not for arbitrary real family identity
in a shared Python process. It also starts with an invented engine file.
Preferred stronger but still small approach: one fresh child process per
independent case (or a few grouped cases with unchanged import identities)
using a disposable tree containing byte copies of current infrastructure
and the actual template/candidate source. No duplicate maths engine and no
new general sandbox. One helper to create the temporary tree and enumerate
copies, reuse existing infrastructure_files/updater_files/reporting_files
or infrastructure_paths as appropriate, and existing read_variant/method_paths
for candidate dependencies. Copy only what is needed for the actual engine
job, not all live methods. No real source_data/results/settings/.venv copied.
Actual reporting code may be copied for the small integrated job; not
necessary to reprove it. Leave updater off and explicitly fail if the job
attempts it. Never invoke a real-tree Run_Research.bat or deployment command.
No external web/lottery access. Use no_update=True and explicit
never_the_real_updater callback, fixed time and no-backup stand-in. No
QA/PROD or actual backup activity. Child executes from isolated working
directory, current DEV Python executable (not a copied .venv), -I -B,
and explicitly set import paths to copied src and src/methods plus the
needed diagnostic/fixture code. No live project src/methods or inherited
PYTHONPATH. Use direct research_job.run as existing tests do; do not use
normal launcher venv checks as a substitute for fixture isolation. Check
resolved module paths, including family helpers, before treating results as
evidence. Keep fixture imports from accidentally pulling live engine modules
into child before paths are set. Copy fixture helper file if needed.
Do not claim OS-level sandbox or safety against deliberately malicious code.
Trusted, reviewed candidate code only. Do not run arbitrary user programs.

The parent only reads known DEV code and candidate files. TemporaryDirectory
made by diagnostic; no --tree, --output-root, --update, --install, --rebuild or
arbitrary destination argument. Require regular nonlinked source files,
refuse symlinks/junctions and hardlinks where relevant, destination fresh
ordinary copies, paths resolved within expected source/temporary roots,
no path traversal. Never delete a user-supplied directory. All synthetic
ENVIRONMENT.ini tree/backup paths must be within the allocated temp root,
no real settings file used. Use standard tempfile and existing tree protections,
not a filesystem monitoring subsystem. Refuse path or import inconsistencies.
Clean up only owned temp roots after child exits (on failure still explain).
Before and after compare relevant source bytes/fingerprints for copied
infrastructure/template and test fixtures where practical; no exhaustive live
tree scan, which could race ordinary work. Confirm original payload bytes
unchanged. If source changes during copy, refuse to qualify snapshot.
No dependence on developer drive letters, role path settings or locale.
Subprocess timeout for diagnostics only, chosen generously and documented;
no normal production timeout or job-killing feature. If timeout/failure,
state result was not proved. Implementation choice of precise child entry
and count of child runs may be simplified if equivalent isolation proved.

### 4.2 Actual observations, not canned trace

One explicit diagnostic entry with subcommands proposed:

    cd a_p_r_i_r_DEV
    .venv\Scripts\python.exe -I -B method_template\diagnose.py template
    .venv\Scripts\python.exe -I -B method_template\diagnose.py candidate <staged-methods-root> E_123/REAL_VARIANT_V1

The latter is an illustrative prospective interface, not an executable
command today. Input staged-methods-root must not be the living
src/methods or a QA/PROD tree; use owned staging as section 5 specifies.
Read-only candidate scanning first; only copy the declared candidate
and allowed dependencies into the child. No arbitrary destination paths.
If shared helpers are needed, resolve explicitly from staged or current
DEV sources, copy by exact declared paths, reject ambiguous different
bytes; no silent fall-through to live imports. For multi-variant family
run each declared candidate variant, not just one; allow explicit one
variant during development, clearly state scope.
Test entry imports/calls the same proof function, no duplicate case suite.
Use subprocess.run(..., check=False, capture_output=True, timeout=...)
or equivalent simple standard library code, not shell execution.
Return 0 only if all required cases passed; 1 if test assertion or
execution failed; 2 for refusal before proof. Report diagnostic mode,
source identity/fingerprints, games, scope and temp location at start;
per-case PASS/FAIL with observed actual data; final summary. Failed/omitted
required case cannot produce overall PASS. No result database or persistent
diagnostic history. Optional readable stdout captured by owner as desired.
No default per-target prints in method or living engine.

Proposed observations for one positive interaction:
1. Copy exact payload files; compare bytes and ordinary file identity.
2. Actual find_variants returns expected identities and no refusals; read
   declaration and actual fingerprint_lines.
3. Actual load_method returns module and callable hooks from copied path.
4. Call actual forecast_engine.compute_target on invented ResultsOnFile.
   Test-only observer wrappers around the loaded module's compute and verify
   delegate to the original hooks exactly once, record task/view arguments,
   returned MethodOutput and verification record, return original result.
   Observe readout by wrapping forecast_engine.read_out with test-only
   delegation, if required for actual sequence; do not reimplement it.
   Context-managed temporary instrumentation in child only. Record
   events after successful observations, not ahead of them. Actual execution
   order compute -> readout -> verify; verify sees record and None diagnostic.
5. Assert frozen task/view identity and actual prefix rows, no dates, no
   Oz supplementaries, expected applicable barrel labels.
6. Expected outputs from independent fixture oracles, correct setting
   distinction, numeric scores; verify accepted actual assembled record.
7. Assert result status, complete rank, TOP/WORST from ONE rank; same
   target and prefix repeat produces same content.
8. Print meaningful rows e.g. (illustrative, not an executed trace):
       PASS discovery: E_990/DEMO_LAST2_V1, fingerprint <actual>
       PASS load: <actual temporary path>/method.py
       PASS compute input: POWERBALL target 1147; prefix 1144..1146
       PASS compute output: MAIN 35 scores; POWERBALL 20 scores
       PASS readout: full ranking, TOP/WORST 7/7 and 1/1
       PASS verify: PREDICTION_AVAILABLE; diagnostic None; returned None
   A failed assertion identifies case, expected/actual, path and remedy.
9. Run uninstrumented actual job in fresh invented tree; assert expected
   scheduled forecasts and scores, no score for future target, no real updater
   or backup. Check exact matching of stored score hits to independently
   calculated intersections. Inspect small downstream output only enough
   to establish successful consumption, no revalidation of reporting.
10. Compare repeat, suffix and positive-control results. Negative cases
    separately labelled expected refusal/failure, not actual defect in
    original boilerplate. Restore wrappers in child; never modify live code.

### 4.3 Proposed proof cases and planted faults

| ID | Required observation | Focused negative or planted counterexample |
|---|---|---|
| T01 | exact payload copy; discovery, declaration, helpers, fingerprint | missing listed helper; wrong family/variant; unlisted file |
| T02 | imports from intended tree, callable hooks | wrong module path or missing verify; no fallback to live family |
| T03 | identity, settings dispatch, correct minima and both games | swap window config; wrong task identity/view; known oracle differs |
| T04 | exact N-1 input, suffix invariance and sensitive positive control | target/future perturbation or faulty suffix-dependent result, observer checks prefix |
| T05 | complete finite integer/float scores, known answers, optional probabilities and independent verify | modify a score, probability entry or provenance in valid assembled record; verify must raise; LAST2 NONE |
| T06 | one frozen ranking, ties stable for same identity, TOP/WORST disjoint and correct sizes | corrupt one ticket/ranking or missing label, check refuses |
| T07 | short history typed, correct first target, no score at future target | wrong minimum/early forecast; false accepted short record |
| T08 | declared MethodFailed, invalid output, verify refusal -> METHOD_FAILED | test-only wrappers injecting each; assert returned type/reason and detail |
| T09 | unexpected compute exception propagates, not typed scientific result | RuntimeError or compute ValueError at selected target; integration job no line for that target; other variant continues |
| T10 | integrated successful both-game job, known score intersections, actual forecasts/scores | compare wrong hit/count/target; no update and no-backup spies |
| T11 | outside discovery/fingerprinting/install selection; actual ordinary copies | marker folder/payload bytes beside src; hypothetical mistakenly copied candidate; do not copy it to live src |
| T12 | marker scan rejects residual demo in staged candidate before import | remove one marker only, retain another in helper; flip Boolean without removing code; unrenamed demo ID |
| T13 | child isolation and failure exit; repeatable evidence | unsafe input path, mismatched imports; required case fails -> nonzero |

Test negative cases via isolated copies or test-only wrappers in child,
not production fault-injection hooks in boilerplate or engine. A planted
fault must exercise the claimed assertion, not merely crash setup.
For T04 demonstrate observer sees exact allowed prefix and scientific content
unchanged on legal target/suffix changes; mutation sensitivity may be checked
by perturbing fixture inputs or a controlled test-only corruption, not trying
to make the engine decode forbidden future rows in a real method.
For T05 also plant malformed probability length/type/nonfinite entry and
observe readout refusal; plant wrong finite probability or provenance and
observe verify refusal. Assert probability bounds, exact preconversion
normalization, label order and transient rather than persistent output.
For T08 test readout refusing missing label/nonfinite or mixed score types;
verify refusal distinct from declared math inability; direct forecast_engine
returns NO_FORECAST and detail. For T09 existing job tests show the job
reports environmental fault, no line and other methods continue; do not
incorrectly say all science halts. Inspect actual job behaviour.
For T11 create disposable tree with copied sibling template content and
compare actual infrastructure fingerprint, discovered variants and
tree_parts.infrastructure_paths before/after; check selected method_paths
never reference template. No real Install/Create_Tree/Make_Installable
run. Existing deployment tests prove selection mechanics. Check backup
inclusion by enumerator only, not archive creation.
For T12 demonstrate markers in both template compute and verify plus config,
and in copied helper. Never infer absence of arbitrary demo semantics
from a text scan. Candidate acceptance remains scientific-review responsibility.
The diagnostic and regression share cases; do not run duplicate exhaustive
mutation suites. Record actual implementation evidence and platform later.

### 4.4 Candidate diagnostic limits

For real-method candidate mode, use same staging, discovery/load, actual
compute/verify, output shape, N-1 perturbation and repeatability machinery.
Use an invented history sufficient for the method's declared minimum; real
method may need more rows, special valid inputs or mathematical conditions.
Do not require its scores to match the template oracle, to change for every
prefix perturbation, or even to have ties. Require a method-specific positive
control and known-answer tests derived from its scientific specification.
If no such oracle is supplied, call result INTERFACE CHECK PASS only;
never certify scientific correctness. The diagnostic may refuse unsupported
views, stochastic methods, game combinations or an impractically large
history pending their own proof design. Do not force the template assumptions
onto a novel method. Distinguish eligible insufficient-history, legitimate
mathematical NO_FORECAST and unexpected failure. A smoke check that never
makes an accepted forecast is not a complete positive-path pass; report
not proved and use suitable method-specific fixtures. Prefer no generic
plugin/oracle protocol: existing method-specific tests can call shared
diagnostic helpers or provide their own test cases. No new manifest beyond
VARIANT.json or separate release requirement. Report exact scope and
limitations.

## 5. Step 9 - manual copying, staging, adaptation and review

1. Read current coding practices, method spec, existing engine interface and
   chosen scientific design. Obtain owner-assigned real method/variant names.
2. Create a fresh working/staging folder outside living src, proposed under
   DEV/scratch/method_development/<family>/src/methods (already ignored in Git
   by DEV .gitignore); or another explicitly chosen ordinary development
   workspace outside operational trees. This is source staging, not a working
   research tree; no live settings/results. Preserve uncommitted work
   appropriately; scratch is not a substitute for version control.
3. Manually copy actual payload files, remove .txt suffix and rename
   directories/IDs. Do not link. Do not use a generator. Keep only needed
   variants. See naming rules 1.2. Update dependencies and metadata.
4. Replace all marked science, settings and examples, including independent
   verification. Adapt only necessary interface choices. Update documentation
   and method-specific tests. Scan for all leftover demo markers and IDs.
5. Run standalone candidate diagnostic on staged source, not live tree.
   Use actual family identity; copy its declared helpers into disposable
   tree. Fix any failure. Run method-specific known-answer, N-1, numerical,
   planted-fault and other appropriate tests. Record actual evidence.
6. Ordinary design/coding review by the other AI and owner approval; only
   then copy accepted real method files to src/methods with normal declarations.
   No demonstration files, diagnostics, staging settings or generated data
   transferred. Existing Make_Installable/Install, owner-directed research
   and scoring processes unchanged; this proposal authorises none.
7. Improve original template only if practical experience warrants; do not
   propagate edits to existing installed variants. Permanent regression keeps
   original template compatible with evolving infrastructure. Update living
   README/manual at appropriate agreed time with short use instructions;
   no new process documents beyond what is useful.

Important: even a valid staged file without I_AM_INSTALLABLE can run if
copied to live src/methods; flag does NOT protect DEV. Correct separation
and disciplined copy review are the protection. Template outside engine
fingerprint/discovery; included in DEV backups, not normal QA/PROD installs.
No change to source data, scientific software or fingerprints to add these
design papers. No new gate in engine; diagnostic check of residual markers
is external development evidence.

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

## 7. Deliverables and boundary of this design

Implementation deliverables after owner GO: minimal payload, short instructions
and spec outline, explicit diagnostic, shared cases, one thin regression
entry, execution evidence in the agreed environment (distinguish cloud
from owner's Windows), plus any justified concise documentation changes.
File-form and coding practices checked, actual tests and meaningful planted
faults reported; no promise of PASS before execution. No engine or updater
change, no new dependencies, no full scientific rebuild, no duplicate
infrastructure, no change to QA/PROD. No alteration of old template during
this design. Do not add actual demo to living method catalogue.

All four substantive owner/ChatGPT choices agreed, including revised Q4 and
future-extension policy. Technical questions remain in companion v0.2 ledger.
Step 10 complete; step 11 independent review and formal ratification pending.
Pause for Claude's current reporting review. No implementation authority.
No implementation performed by this document.

END.
