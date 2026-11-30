# The method template: Claude's independent examination of design v0.2

**Date:** 30 November 2026 (Adelaide). **Author:** the Claude web chat, as independent examiner of the method
template (the owner's direction, decision log entry 516: for the template only, ChatGPT designs and Claude
examines). **Status:** an examination with proposed resolutions, for ChatGPT's reply and the owner's decisions. It
designs nothing and authorises nothing. **No implementation GO exists.**

**Examined:** `a_p_r_i_r_DEV/method_template/Method_Template_Detailed_Design_v0_2_DRAFT_20261130.md` ("the design")
and `Method_Template_Design_Decisions_Risks_And_Questions_v0_2_20261130.md` ("the ledger"), both at `6f1ccfd`; the
investigation v0.1 and the interim findings beside them; H-2 v25 section 6G.2; and `doc/CODING_PRACTICES_v0_1.md`
(reread, as both AIs were asked). **Against:** the living code at `8135d1d`.

## 0. The verdict in brief

- **The design is sound in its science and correct against the living code.** I found no error in what it says the
  engine does, and its hand-written known answers are right (section 2). No engine file needs to change.
- **Its direction is right:** prove the actual copyable files; one family with two tiny variants; inert `.txt`
  payload beside `src\`; plain markers; no generator, no engine control, nothing built before a real method needs
  it. I agree with keeping two variants: my earlier doubt is withdrawn (finding C1).
- **It is heavier than the proof needs in one place: the proof machinery of its section 4.1** (a child Python
  process, byte copies of the infrastructure, link and digest checks, timeouts). The existing test fixtures already
  carry the whole proof in the ordinary way. I checked this by running them (section 1): the design's own five
  invented draws, both games, a family named E_990 with minima 2 and 3, the real job, forecasts, scores and reports,
  in five seconds, with exactly the schedule the design predicts. Finding K1.
- **One part of its procedure would not work as written: the staging folder** (its section 5). It is ignored by Git,
  so the reviewing AI could never read a staged method; and the operations manual already says where a method is
  written. Finding S1, with a simpler and safer marker check in its place (S2).
- **Count:** 4 substantive findings (S), 5 simplifications that keep the same proof (K), 8 details that need not
  delay agreement (D), 3 confirmations (C). Three questions for the owner and two for ChatGPT (section 6).
- **If the resolutions are accepted, what is built is small:** the seven payload files, a short README and
  specification outline, one module of shared cases, one short command that prints the sequence, and one test file.
  My estimate is one working session to build and prove, in the cloud, with the owner's run in DEV afterwards.

## 1. What I did, and its limits

- Read the design, the ledger and the investigation in full, the interim findings in part (it is the historical
  companion), and H-2 v25 section 6G.2.
- Read the living code the design depends on: `src/research/forecast_engine.py`, `readout.py`, `variant_folders.py`,
  `reader.py` (the view and the first target), `method_api.py`, `method_flags.py`, the job's handling of a failed
  calculation in `research_job.py`, `code_identity.infrastructure_files`, `deploy/tree_parts.py` and
  `deploy/file_form.py`; one standard family in full (`E_009`: `__init__.py`, `core_v1.py`, `variants.py`, a
  variant's `method.py` and `VARIANT.json`) and the probability-returning core of `E_007`;
  `tests/research_fixtures.py`; the names of the existing engine tests; DEV's `.gitignore`; the manual's sections 3
  and 4.
- **Checked by program, not by eye:** all 40 `method.py` files parsed, docstrings dropped and identities normalised
  (39 are one text, 1 differs: E_1); all 40 declarations (one key order, all `UNORDERED_SET`, all both games, minima
  1 to 208, never different between the games); which families build a `ProbabilityVector` (E_6, E_7, E_8: 9
  variants); the design's known answers recomputed from its five rows; the test families already in use (E_901,
  E_902, E_903).
- **One probe run, not committed and not project code:** a 60-line script using only the existing fixtures and the
  existing toy method (nothing of the template was written). It wrote the design's five rows by hand for both games,
  added two toy variants as `E_990/DEMO_LAST2_V1` (minimum 2) and `E_990/DEMO_LAST3_V1` (minimum 3), ran the real
  job in-process with `research_fixtures.run_job`, and called `forecast_engine.compute_target` directly. Result:
  exit 0 in 4.9 seconds; forecasts at f+2 to f+5 and f+3 to f+5; scores at f+2 to f+4 and f+3 to f+4, in both games;
  37 and 30 report files; the method loaded from the temporary tree; no `E_990` module left behind afterwards.
- **Limits:** a static examination plus that probe, in the cloud on Linux with Python 3.15. Nothing ran on the
  owner's PC. I did not audit the mathematics of the 40 methods, and I did not write or test any template code.

## 2. What I confirm (verified against the code)

| The design says | Verified |
|---|---|
| 39 of 40 entry files are one wrapper; E_1 is the legacy one | yes, by program: 2 distinct texts, 39 and 1 |
| Nine declaration keys; all 40 unordered, date-free, both games | yes (`DECLARATION_KEYS`; by program) |
| 31 variants return scores alone, 9 also a probability vector | yes: E_6, E_7, E_8 |
| Order of calls: compute, readout, verify (given the record and `None`) | yes: `compute_target` |
| `METHOD_FAILED` is exactly: `MethodFailed`, a refused readout, verify's `ValueError` | yes |
| Any other exception: no line; the job passes that method over and goes on | yes: `append_forecasts` (see D5) |
| Scores all `int` or all `float`, finite, one for every number | yes: `read_out` (`type(s) is int`, so not `bool`) |
| A probability vector is checked for shape, type and finiteness only | yes; bounds and sums are the method's |
| verify sees the vector and provenance; the stored FORECAST does not hold them | yes: the seven keys kept |
| TOP and WORST are the two ends of one ranking; ties by identity and view digest | yes |
| First target is the first draw plus the declared minimum (f = 1144 and 1474) | yes: `reader.first_target` |
| The sibling folder is outside discovery, fingerprints and installs; inside DEV's backups | yes (section 4, V02) |
| `I_AM_INSTALLABLE` gates installing, not running in DEV | yes |
| E_990 is free and fits the fixtures' clean-up of `E_9..` modules | yes: tests use E_901 to E_903 |

**The known answers, recomputed from the five rows:** target f+2, LAST2: MAIN 2 for {7}, 1 for {1 to 6, 8 to 13},
total 14; Powerball 1 for {3, 5}. Target f+3, LAST2: MAIN 2 for {7, 8, 9}, 1 for {1, 2, 10 to 15}, total 14;
Powerball 1 for {3, 5}. Target f+3, LAST3: MAIN 3 for {7}, 2 for {1, 2, 8, 9}, 1 for {3 to 6, 10 to 15}, total 21;
Powerball 2 for {3}, 1 for {5}. Each Oz Lotto supplementary set lies outside its row's main numbers. **All as the
design states.** The probabilities count/3 sum to 7 and to 1 exactly. One slip in the positive control: D1.

## 3. Findings and proposed resolutions

**S** substantive (correctness, safety or a procedure that would not work). **K** a simplification that keeps the
same proof with less to build and maintain. **D** a detail that need not delay agreement. **C** a confirmation of a
choice I examined and would keep. Each has a status word for the ledger: all are OPEN until ChatGPT replies.

### 3.1 Substantive

**S1. The staging folder cannot be reviewed, and repeats what the manual already settles.** The design's section 5
has a new method staged under `a_p_r_i_r_DEV\scratch\method_development\...`, checked there, and copied into
`src\methods` only after review. But `/scratch/` is ignored by Git (DEV's `.gitignore`), and the reviewing AI reads
commits from GitHub and runs nothing: it could not see the staged method at all. The manual's sections 3 and 4
already say that a method's code and tests are written in DEV and committed there, and the project's rule for all
code is a commit on `main` that the other AI reads before the owner pulls.
  *Proposed resolution:* no staging folder and no copy step. The developer copies the payload into
  `src\methods\<family>\` in its working copy, adapts it, proves it on invented draws, and commits it with its tests
  for the other AI's review; the owner pulls after the pass, as for every code slice. What protects the trees is
  what already protects them: nothing reaches QA or PROD without `Make_Installable` and `Install`; a correction
  after review changes the method's fingerprint, so DEV simply makes that method's results again, and its
  `IN_PLACE_SINCE` is rewritten ("the method's files changed", `method_flags.py`). What protects against a left-over
  demonstration is S2.

**S2. Make the marker check a permanent test of the living source, not only a command someone must remember to
run.** The owner's aim is that an adapted method is refused while demonstration markers remain. A check that runs
only when asked can be forgotten.
  *Proposed resolution:* one small test in the ordinary suite: no file under `src\` contains `TEMPLATE_DEMO_ONLY`,
  `E_990`, `DEMO_LAST2_V1` or `DEMO_LAST3_V1`, and no file name there ends `.py.txt` or `.json.txt`. It names the
  file and line. It then guards every method for good, with no step to remember, and it is a development test, not
  an engine control. The command of K5 prints the same check for one method. As the design says, a scan cannot prove
  that the mathematics was replaced: review and the method's own known answers do that.

**S3. The payload's comments must be written from the living system, not copied from the 39 wrappers.** The living
method files still carry words of the first system: "the method table sent it to the wrong folder",
"src/methods/_common/method_table.py imports it", "the shared standalone runner", "build step 1", "the contract
records". All 39 wrappers hold the first; there is no `method_table.py`. None of those things exists now. The
owner's emphasis (D10, D11) is that the comments tell a developer the truth.
  *Proposed resolution:* the payload takes the 39's executable shape and none of their wording. Its headers name the
  real callers: `research/variant_folders.load_method` imports `method.py`;
  `research/forecast_engine.compute_target` calls `compute` and `verify`; `research/readout.read_out` ranks. The
  existing method files are left exactly as they are (changing one changes its fingerprint).

**S4. The design gives a developer no pattern for the method's own tests.** It rightly says that only a method's own
known answers prove its science, and asks for "method-specific tests", but nothing copyable shows how. The living
suite has no test of any of the 40 methods to copy from: they were proved against the frozen engine, and the tidy
retires that tool.
  *Proposed resolution:* write the template's own regression test so that it is the pattern: a small table of
  invented rows and hand-written expected answers at the top, then calls to the shared cases. The README says: copy
  `tests/test_research_method_template.py` to `tests/test_research_method_E_0nn.py`, replace the table with your
  method's known answers, keep the calls. The adapted copy is then that method's permanent regression test, and it
  is most of what "candidate mode" was for (K5).

### 3.2 Simplifications that keep the same proof

**K1. No child process and no copied infrastructure: use the existing fixtures in-process.** The design's section
4.1 prefers a fresh Python child for each case, working in a disposable tree that holds byte copies of the engine,
updater and reporting part, with its own import bootstrap, refusals of links and hard links, source digests before
and after, and a timeout. Its reason is sound in one case only: a real family's modules could be left in Python's
cache when several trees are used in one process.
  *Why it is not needed:* (1) the template's proof uses E_990, which the fixtures' `ImportPath` already forgets
  before and after each use (it forgets every `E_9..` module); the probe showed none left. (2) The command the
  developer runs is itself a fresh Python process. (3) `load_method` already refuses a `method.py` imported from
  anywhere but the tree's own folder; one more assertion, that every loaded module of the family lies under the
  temporary tree, covers the family's helpers. (4) Copying the engine's bytes into the temporary tree proves nothing
  more: the engine that runs is the same code either way, and every existing engine test already works this way
  (`make_tree`, `run_job`, the updater stand-in that fails if called, no backup, a fixed time).
  *Proposed resolution:* replace section 4.1 by: "the proof runs in-process on a tree made by
  `research_fixtures.make_tree` in a temporary folder, with `run_job`'s stand-ins; each case forgets the family's
  modules before and after and asserts where they were loaded from". For a real family's name (K5), the same
  forgetting takes the family as a parameter. With this, T13 reduces to "a failed case gives a non-zero exit", and
  V03, V06 and three rows of the risk register (cached imports, unsafe staging or links, source changes during
  proof) need no machinery.

**K2. Do not re-prove the engine: show its failure answers once, and test only what runs the payload's own code.**
T08 and T09 inject a declared failure, a malformed output and an unexpected exception through test wrappers, and T05
plants malformed probability vectors for the readout to refuse. Those are answers of the engine, and the existing
engine tests already prove each with a planted fault:
`test_the_declared_failure_a_refused_output_and_a_disagreeing_verify_are_method_failed`,
`test_any_other_exception_is_passed_on_and_gives_no_content`, `test_each_output_that_is_not_a_forecast_is_refused`
(a short probability vector among them), `test_a_method_failure_is_a_line_of_its_own_and_the_job_goes_on`.
  *Proposed resolution:* the unsuccessful paths that are the template's own are proved with planted faults: too
  little history (the direct call, both variants, both games); a task for another variant, method or view refused;
  and **verify catching a wrong calculation end to end**: a test wrapper alters one score that `compute` returns,
  and the real engine must answer NO_FORECAST, METHOD_FAILED, "verify() refused"; the same for one probability entry
  and for the provenance text. The engine's own typed answers (a declared `MethodFailed`, an unexpected exception)
  are shown once each in the printed sequence, because the owner asked to see unsuccessful paths, but as
  demonstrations with no fault matrix and no second integrated job (question O3).

**K3. T11 by three read-only assertions on DEV's own source,** in place of a disposable tree with copied template
content: `code_identity.infrastructure_files` of the DEV tree lists nothing under `method_template`; `find_variants`
of `src\methods` finds no E_990 and reports no refusal that names it; `tree_parts.infrastructure_paths` lists
nothing of it. Tests already read DEV's own files this way (the tests that hold the two example settings files to
the code).

**K4. No marker variable.** The design leaves open "a local demo-specific identifier containing the same sentinel".
Comments around each demonstration block, and the sentinel inside the demonstration texts (title, description,
provenance), are enough for a literal scan. A variable adds a thing to delete and proves nothing more.

**K5. "Candidate mode" reduced to two small things.** As designed it needs staging roots, path rules, helper
resolution between staged and living sources, and a child. *Proposed resolution:* (a) the marker test of S2; (b) the
shared cases that need no known answers, run on one named variant read (never written) from a methods folder, by
default DEV's own `src\methods`: its declared files are copied into a fixture tree with invented draws; it is
discovered and loaded; with one draw fewer than its declared minimum it returns "too little history", and with the
minimum it answers; the same target twice gives the same content; changing draws at and after the target changes
nothing; and verify refuses when one returned score is altered. The result is worded INTERFACE CHECK only, never a
pass of the science. The method's own test file (S4) is the full proof. To show that the check does not wrongly
refuse a real method, the regression runs it on one living variant of each output form with a short minimum
(`E_009/EXP_DECAY_5_6_V1`, minimum 1, scores alone; `E_006/BETA_BERNOULLI_FULL_MEMORY_V1`, minimum 1, with
probabilities).

### 3.3 Details (none need delay agreement)

- **D1. The positive control collides with an Oz Lotto supplementary.** "Change f+2 MAIN label 15 to 16": row f+2's
  supplementaries are 16, 17, 18, so the Oz Lotto row would hold 16 twice. The design foresees it ("must remain
  distinct") but leaves a second edit to make. *Resolution:* change 15 to **19**, which is free at f+2 in both
  games; the Powerball change 3 to 9 stands. One change, one effect.
- **D2. E_990 cannot show the padding trap.** A real family's folder is `E_020` and its method ID `E_20`; E_990 is
  the same either way. A global replace would leave `METHOD_ID = 'E_020'`, and every task would be refused, loudly,
  at the first run, which is safe. *Resolution:* the payload's comment at `METHOD_ID` and the refusal's message both
  state the rule with that example.
- **D3. Probabilities are fixed per family in the living code** (`PUBLISHES_PROBABILITIES` in a core); the
  demonstration sets it per variant so that one family shows both forms. Fine; the payload's comment should say
  which is usual.
- **D4. The `.txt` endings are worth keeping** (C2), with one cost: pyflakes and the check of file-writing calls do
  not look inside `.py.txt`. *Resolution:* at implementation, run pyflakes on the renamed temporary copy; the proof
  imports it in any case. The file-form check already treats `.txt` as CRLF and ASCII.
- **D5. Two engine docstrings say an unexpected exception "stops the game"** (`forecast_engine.py`,
  `method_api.py`). The job in fact passes that one method over for the rest of the job and goes on
  (`research_job.append_forecasts`), as the design says. *Resolution:* the payload's comments describe what the job
  does; **do not edit the engine files for this** (any engine edit makes every tree rebuild everything).
- **D6. The manual's "Adding a method" paragraph** (section 4) will be out of date once the template exists (it says
  the template "is being reconsidered" and speaks of a dummy method). *Resolution:* a few lines pointing to
  `method_template\README.md`, made with the next ordinary install, because the manual is one of the root files of
  the launcher fingerprint.
- **D7. Float scores in LAST3** (whole counts as floats, probabilities count/3): fine. It shows that scores and
  probabilities are separate outputs, which the living E_7 and E_8 (score equal to probability) do not.
- **D8. Comments on test methods** (design 1.1 lists "test" among the functions that need parameters and returns
  with examples). A test method takes nothing and returns nothing; the 626 living tests follow RAT-40's "each test
  is named for the rule it proves" (no test method of `test_research_job.py`, for one, has a comment of its own),
  and their helper functions carry full comments. *Resolution, for the owner (question O2):* every function of the
  payload, the shared cases and the command gets the full comment; a test method keeps the rule-naming name, with a
  line of comment where its planted fault is not obvious.

### 3.4 Confirmations

- **C1. Two variants, one family: keep.** One variant could not show both output forms, two minima, or that the
  settings are chosen by the task's variant. The second variant costs two tiny files.
- **C2. The inert `.txt` payload beside `src\`: keep.** A payload folder copied whole into `src\methods` by accident
  is still not discovered (`find_variants` looks for `VARIANT.json` or `method.py`), so it is safe twice over; the
  only step between the payload and a runnable copy is dropping the ending, which the proof itself does.
- **C3. The demonstration mathematics and its oracle: keep as designed** (with D1). Counting in the last two or
  three draws is checkable by hand, depends on earlier draws, gives ties and distinct scores, and compute and verify
  can be written two ways (by draw, by number). The fixture is small enough to print in the README.

## 4. The ledger's open technical questions (V01 to V11): my answers

| Question | Answer |
|---|---|
| V01 E_990 free? | Yes. Tests use E_901 to E_903; E_990 also fits the fixtures' clean-up. Keep it. |
| V02 dependency closure, path case | Helpers exactly `E_990/__init__.py`, `core_v1.py`, `variants.py`; no `_shared` file; `_common` is engine, not a helper. Folder names are capitals and digits, so no case trap. |
| V03 child bootstrap | Not needed (K1): in-process, forget the family's modules, assert origins. |
| V04 exact-row builder | A small local helper writing the five rows and a one-line ledger (the probe did it in 12 lines, reusing `header_for`, `derived_date`, `LEDGER_COLUMNS`). Do not change `research_fixtures.py`'s generator. Control: 15 to 19 (D1). |
| V05 observers | Pass `compute_target` a small object whose `compute` and `verify` call the loaded module's and record what passed; wrap `forecast_engine.read_out` for the duration of one case. In-process, so no grouping question. |
| V06 candidate inputs, timeout | Reduced by K5: read-only from a methods folder; no staging root, no link rules, no timeout. |
| V07 comments | By ordinary review; D8 for test methods; S3 for wording. |
| V08 discovery pattern | `tests/test_research_method_template.py` matches `test_research_*.py`. Cost: seconds. |
| V09 report settings in the tiny job | Defaults; the probe made 37 and 30 report files cleanly. A report failure makes the job "not cleanly" (exit 1): assert exit 0 and no failure line. |
| V10 scope, skipped cases | With K1 no link test exists to skip. |
| V11 probability tests | As designed, less the malformed-vector cases the engine tests already hold (K2). |

## 5. The risk register

I agree with its rows. Three need no mitigation machinery after K1 (cached imports; unsafe staging or links; source
changes during proof). One changes: "accidental discovery in DEV" and "retained demo science" are both better met by
S2's permanent test than by staging. One row to add: **the template's comments going stale as the infrastructure
changes** (S3 shows it has already happened to the 39 wrappers): the regression catches a broken interface but not a
wrong sentence; the mitigation is review whenever an engine interface a comment names is changed, nothing more.

## 6. Questions

**For the owner:**
- **O1 (S1).** May a new method be written directly in `src\methods` and committed on `main` for review, as the
  manual says, with no staging folder? *Recommended: yes.* Option: keep a staging area, but then it must be a folder
  that Git keeps, and a copy step is added to every method.
- **O2 (D8).** Is it acceptable that test methods keep rule-naming names with a comment only where needed, while
  every other function gets the full comment with examples? *Recommended: yes.* Option: a full comment on every test
  method too (about 30 more comments here; and the same for every future method's tests).
- **O3 (K2).** The engine's own failure answers (a declared failure; an unexpected exception): show each once in the
  printed sequence without re-testing them (*recommended*), or leave them out and point to the engine's tests, or
  re-test them in full as T08 and T09 propose?
**For ChatGPT:**
- **G1 (K1).** Is there an isolation property you want from the child process that the in-process route with module
  forgetting and origin assertions does not give? If not, I propose section 4.1 is replaced as K1 says.
- **G2 (S4, K5).** Do you accept the test file as the copyable pattern, and the reduced interface check, in place of
  candidate mode as designed? If yes, the command needs two forms only: `diagnose.py template` and `diagnose.py
  <family>/<variant>`.

## 7. What the design becomes if the resolutions are accepted

| Part | Design v0.2 | After the resolutions |
|---|---|---|
| Payload | 7 `.txt` files, one family, two variants | the same |
| Demonstration mathematics, oracle, markers | as designed | the same; control 15 to 19; no marker variable |
| Proof machinery | child process per case, copied infrastructure, link and digest checks, timeouts | existing fixtures in-process; forget modules; assert origins |
| Cases | T01 to T13 | T01 to T07, T10 as designed; T08 and T09 shown once, not re-tested; T11 three assertions; T12 as S2; T13 exit code only |
| A new method's check | staging folder, candidate mode | written in `src\methods`; marker test in the suite; its own test file from the pattern; a read-only interface check |
| Files beyond the payload | README, specification outline, `diagnose.py`, `diagnostic_cases.py`, one test | the same five |
| Engine, updater, reporting, fingerprints, installs | untouched | untouched |

Everything else in the design stands as written: the KEEP, ADAPT and REMOVE AND REPLACE table of its section 1.2,
the specification outline of section 6, the future-extension policy of 6.1, and the observations of 4.2.

## 8. How the process went

The division of work suited the task: the design arrived complete and careful, so the examination could spend its
time on the code rather than on gaps. The one pattern worth naming is that a design written by reading alone (the
reviewer runs nothing) tends to protect against risks by adding machinery, where a five-second run shows the
existing fixtures already hold. A small probe during examination is cheap and should be normal.

END.
