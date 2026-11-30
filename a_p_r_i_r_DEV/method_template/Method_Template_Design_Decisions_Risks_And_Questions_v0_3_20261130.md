# Stage 5 - Design decisions, risks and questions - v0.3

Date: 30 November 2026 (ACDT)
Project: hydra3333/analysing_perceived_randomness_in_reality
Author: ChatGPT, template designer for this task only.
Status: THREE-WAY CONSENSUS CONSOLIDATION; Claude short confirmation and
owner ratification pending. No implementation GO. Supersedes v0.2 (retained).
Companion: Method_Template_Detailed_Design_v0_3_CANDIDATE_20261130.md
(commit 98b5047f0d1cd40ef742749e78915e9261434316,
blob 6b72c6cea8f6441c8c44886673bd579ac426b8b3).
Evidence cutoff: ab355b08347922d945850eafb64756d5ffd66b0a, entry 519.
Owner direction entry 516, examination bb4cf4b entry 517, owner answers
db10e3a entry 518, ChatGPT ledger response and Claude concurrence entry 519.
Examination: exchange/Claude_Method_Template_Design_Examination_v0_1_20261130.md.
All resolutions agreed in substance; this consolidates them, not a new round.
Historical papers and earlier design/ledger versions remain untouched.

## 1. Owner directions and earlier consensus retained

| ID | Direction | Disposition |
|---|---|---|
| D01 | Examine all living methods; old template historical guide | Completed |
| D02 | Prove actual reusable boilerplate, not separate dummy | Agreed |
| D03 | DEV sibling method_template outside src | Agreed; verified by examiner |
| D04 | Separately runnable sequential interaction diagnostic | Agreed |
| D05 | Minimal demo maths, explicitly removable | Agreed |
| D06 | Refuse adapted source with residual demo markers | Agreed; permanent test and named check; no marker variable |
| D07 | Ordinary copies, no links/generator/runtime control | Agreed |
| D08 | Investigation steps 1-5, park findings during reporting | Completed |
| D09 | Detailed design steps 6-9, risks/questions | Completed |
| D10 | Full function comments, parameters, returns, examples/refusals | Agreed with narrow owner-approved exception for self-explanatory test methods (examination D8) |
| D11 | Explicit fixed/adaptable/internal names | Agreed |
| D12 | Two demo variants and both currently used output forms | Agreed |
| D13 | Other extensions documented, deferred until actual use; back-implement only if easy/useful | Agreed |
| D14 | v0.2 consolidated and paused for examination | Completed; now superseded by v0.3 |
| D15 | Template-only roles | Owner agreed: ChatGPT design, Claude examine, both resolve, owner ratifies, Claude builds/tests on GO, ChatGPT reviews, owner accepts |
| D16 | Direct development in DEV src/methods and commit before review | Owner settled O1; no staging folder |
| D17 | Show engine failure answers once; do not duplicate engine regression | Owner O3 and both AIs concur |
| D18 | No new "only this method" execution option | Owner entry 519; existing --rebuild family/variant and diagnostic suffice |
| D19 | Manual and measured backup-size words at next ordinary install | Agreed; no root-file fingerprint change merely for template |

D01-D14 above are the earlier owner-direction IDs from v0.2, not the
examiner's separate D1-D8 below. Do not create further administrative steps.
No implementation, engine edits, installs, new scientific method allocation
or live research execution authorised.

## 2. Earlier Q1-Q4 decisions (step 10 complete)

| Question | Agreed answer |
|---|---|
| Q1 | One family, two tiny variants LAST2 and LAST3, fixed settings/minima and independent count oracles |
| Q2 | Actual template proof, adapted-variant interface check and permanent regression sharing cases; simpler in-process existing fixtures replace child approach |
| Q3 | Inert .py.txt/.json.txt payload, manual copying, KEEP/ADAPT/REMOVE AND REPLACE, residual-marker test; direct DEV adaptation instead of staging |
| Q4 | Score-only and optional ProbabilityVector forms; LAST2 integer counts, LAST3 float count scores and empirical count/3 probabilities; other capabilities deferred |

No substantive owner policy issue remains open. The declaration minimum
schedules forecasts, does not impose below-minimum behaviour on all methods.

## 3. Original O01-O14 design questions - final dispositions

These are the original investigation questions (not the examiner's O1-O3).
All settled in principle or implementation detail; no new policy round.

| ID | Agreed answer | Design |
|---|---|---|
| O01 | Seven inert files in one family/two variants; no base class | 1 |
| O02 | Manual copy to developer's DEV src/methods working copy, remove final .txt, rename/adapt; E_990 template/test only | 1,5 |
| O03 | Last 2/3 earlier counts, five invented rows/game, hand oracle; positive control 15->19, PB 3->9 | 2 |
| O04 | Both current score/probability forms, no speculative extensions | 2.1,6.1 |
| O05 | Literal sentinel and identifiers, permanent src test and named check; no variable/runtime switch | 3 |
| O06 | Existing make_tree/run_job fixtures in-process, module forgetting and origin checks, no copied infrastructure | 4.1 |
| O07 | Small test-only delegates observe actual calls; no engine instrumentation | 4.2 |
| O08 | T01-T13 as simplified; template-specific checks, engine failure demonstrations not repeated fault matrices | 4.3 |
| O09 | Two command forms; shared cases and copyable regression | 4.2,4.4,5 |
| O10 | Sibling outside discovery/identity/install; three actual read-only enumerator assertions; DEV backup inclusion | 3,4.3,5 |
| O11 | Short spec/README and truthful RAT-40 comments; manual next ordinary install | 1.1,1.2,5,6 |
| O12 | Living interfaces rechecked at implementation; current baseline examined; owner ratification and separate GO | 0,7 |
| O13 | Document unused interfaces/limitations; do not implement them speculatively | 6.1 |
| O14 | Permanent regression; actual method proves future extension first, back-implement if easy/useful; no retrofit | 5,6.1 |

## 4. Independent examination response ledger

Statuses AGREED / AGREED+ denote mutually accepted resolutions, including
the designer's accepted qualifications. Not a ratification or test result.
No PARTLY or OWNER questions outstanding. Do not reopen without a reason.

| ID | Status | Consolidated resolution | Design |
|---|---|---|---|
| S1 | AGREED - owner O1 | No staging or second copy. Develop directly in DEV src/methods; commit for review; owner pulls accepted code. Installation flag does not prevent DEV execution | 5 |
| S2 | AGREED+ | Permanent ordinary-suite scan of src source text and filenames: sentinel, E_990, demo variant IDs, .py.txt/.json.txt. Exclude caches/compiled files; declared method-specific helpers included. File/line or filename. Same check for named variant before import; no runtime gate | 3,4.3 |
| S3 | AGREED | New comments from actual living callers; no stale first-system wording, no existing-method edits | 1.1 |
| S4 | AGREED+ | Regression copyable as real method's own known-answer test pattern. Distinguish shared cases from demonstration-specific oracle/fixtures and template-only assertions; replace demo science in adapted tests | 1,5 |
| K1 | AGREED+ | In-process existing fixtures; no child, infrastructure copies, link/digest campaign or timeout. Forget selected family before/after including exceptional exits; assert family/helper origins before cleanup, including declared helpers outside family; restore import state | 4.1 |
| K2 | AGREED | O3: actual engine declared failure, malformed output and unexpected exception shown once each, not canned; no duplicate engine fault matrices or second integrated job. Payload-specific identity, short history, wrong score/vector/provenance verification tested | 4.2,4.3 |
| K3 | AGREED | Three read-only DEV assertions: infrastructure_files, find_variants incl refusals, infrastructure_paths | 4.3 |
| K4 | AGREED | Comments and sentinel metadata, no marker variable | 3 |
| K5 | AGREED+ | Named read-only interface check; sufficient legal invented history; actual accepted forecast required. Below-minimum only if legal view and method spec require; min 1 inapplicable via reader; no universal short-history requirement. No science PASS | 4.4 |
| D1 | AGREED | MAIN 15->19 at f+2, PB 3->9, avoids Oz supplementary collision | 2 |
| D2 | AGREED | E_020 folder vs E_20 method_id example at constant and refusal message | 1.2 |
| D3 | AGREED | Probability publishing fixed per variant in demo, usually per family in living methods | 2.1 |
| D4 | AGREED | pyflakes on renamed temporary payload, actual code practices; ASCII/CRLF inert files | 4.3,7 |
| D5 | AGREED | Describe actual unexpected exception behaviour; no engine comment-only edit | 1.1,4.3 |
| D6 | AGREED | Manual section 4 and measured backup estimate next ordinary install; README current now | 5,7 |
| D7 | AGREED | LAST3 float count scores distinct from empirical probabilities | 2.1 |
| D8 | AGREED - owner O2 | Self-explanatory rule-named test methods need comment only where purpose/fault not obvious; all ordinary functions and helpers full documentation | 1.1 |
| C1 | AGREED | Keep two variants to prove fixed settings, minima, both output forms | 1,2 |
| C2 | AGREED | Seven inert payload files beside src | 1 |
| C3 | AGREED | Known answers independently recomputed correct, D1 correction | 2 |

Owner questions:
- O1 YES, direct DEV development; no staging (entry 518).
- O2 YES, test method comments exception; ChatGPT concurs, Claude accepts.
- O3 YES, show existing engine answers once and test payload own failures;
  ChatGPT concurs, Claude accepts.
Designer questions:
- G1 YES in-process. Fresh interpreter-wide state is a difference but not
  required for this trusted-code diagnostic. Neither is an OS sandbox.
- G2 YES copyable regression and reduced interface check, two forms:
  diagnose.py template | diagnose.py <family>/<variant>.
All accepted in entry 519. No separate owner decision remains.

## 5. Technical questions V01-V11 - answers and implementation checks

These are settled design answers, not claims that the future implementation
has passed. Check only what is relevant to actual code and evidence.

| ID | Agreed answer | Check during implementation |
|---|---|---|
| V01 | E_990 free at examined baseline; reserved template/test identity | Recheck collision |
| V02 | Three family helpers, no new shared helper; _common infrastructure | Verify actual declared files and paths, case and origins |
| V03 | In-process existing fixtures | Before/after forgetting, exceptional cleanup, family/helper origins before cleanup |
| V04 | Small local exact-row builder with existing header/date/ledger helpers | Legal both-game rows, D1, positive control and suffix invariance |
| V05 | Small observer object, delegates once, temporary read_out wrapper | Actual call order and inputs/outputs; restore on exit |
| V06 | Named read-only DEV variant, no arbitrary root, no timeout | Valid identity/dependency copy, K5 scope and actual positive forecast |
| V07 | Ordinary review of RAT-40 comments, D8 exception, S3 truthful wording | Actual functions, examples and KEEP/ADAPT/REMOVE, marker coverage |
| V08 | Permanent test_research_method_template.py and copyable pattern | Existing test discovery and command reuse cases; report real runtime |
| V09 | Default report settings in tiny integrated job | Exit 0, no failure line, actual downstream files; probe counts not new constants |
| V10 | Remove unnecessary path/link/child tests | Actual required checks and any skipped/not-applicable scope; nonzero on failure |
| V11 | Both output forms, bounds/normalization, vector/provenance and non-persistence | Exact known answers; wrong valid score/vector/provenance refused by verify through actual engine; no duplicate malformed-output matrix |

The examiner's 4.9-second toy probe is evidence for feasibility of the
fixture route, not the template's implementation evidence. No new engine
features or additional reporting/OV-1 proof required.

## 6. Residual risks and proportionate mitigations

| Risk | Mitigation / limit |
|---|---|
| Obsolete first-system wording or framework | Living callers and current manual; historical guide only; no Mode H/release machinery |
| Comments become stale | Review affected template comments when an interface changes; regression detects broken code, not wrong sentences |
| Separate dummy diverges | Prove exact inert payload copies, no separate implementation |
| Demo accidentally enters living src | Sibling/inert originals, permanent marker/filename guard; adaptation complete before owner pull/run |
| Unfinished real code executes in DEV | Installation flag is not runtime lock; ordinary commit, independent review, then owner pull; no new gate |
| Rename/dependency inconsistency | Fixed/adaptable name comments, E_020 vs E_20 example, declaration closure and actual import origins |
| Residual toy mathematics | Sentinel in both maths blocks/settings/metadata; scan is not semantic proof; independent science review and method-specific tests |
| Weak comments/examples | RAT-40 every ordinary function and helper; descriptive rule-named test method exception only |
| Cached modules/helpers | Narrow before/after cleanup including exceptional exit, origin assertions on copied family and declared helpers; restore prior state |
| Accidental live data/updater/backup effects | Owned invented fixture root, synthetic settings, no_update and failing updater callback, no-backup stand-in; no real launcher; trusted code only |
| Uncontrolled paths or links | Fixed DEV source and ordinary declared copies into owned temp root; no arbitrary root/links/child/digest machinery; no malicious-code sandbox claim |
| Source changes during proof | Ordinary stable reviewed revision and reported scope; do not edit during proof, no new digest campaign |
| Same maths mistake in compute/verify | Independent counting routes and hand oracle; altered valid outputs must reach verify and be refused |
| N-1 test insensitive | Observe actual prefix, legal suffix change, positive earlier control and independent known answers |
| Ties/readouts misunderstood | One frozen ranking, stable same identity, both ends and disjointness; no cross-identity tie-order equality |
| Probability misuse | Exact empirical marginal oracle, bounds/sums before float conversion, transient vector/provenance; no calibration or persistence claim |
| Short history treated as universal | Scheduling minimum distinct from optional below-minimum answer; legal view and method spec, min 1 not applicable |
| Generic interface check misread as science | Actual accepted forecast required, explicitly INTERFACE CHECK; own scientific tests and review; unsupported scope reported |
| Excess machinery or duplicated tests | Existing fixtures and engine tests; small observed failure demonstrations; meaningful payload-specific planted faults |
| Future extension incompatibility | Actual method proves extension first; adapt template only if easy/useful |
| Platform/numeric differences | Python 3.15, ASCII/CRLF, distinguish cloud and owner Windows tests |

## 7. Resumption and acceptance

Phase 2 installed DEV, QA and PROD (entry 519); engine 7010d3cec419,
updater 69f204cea1c2, reporting 1182cb62c466. No rebuild or STOP.
Owner's fresh backups: DEV 190401588, PROD 189085034, QA 189024834 bytes.
Manual measured size and new template guidance at next ordinary install,
not now. H-1 v27 RAT-99, H-2 v25 RAT-100; their earlier prospective
template detail is superseded by this consolidation upon ratification.

Step 11: independent examination, owner O1-O3, designer ledger response
and examiner concurrence complete in substance. Claude short read to
confirm v0.3 reflects agreement, owner ratification, separate implementation
GO; Claude builds on Opus. No second broad examination requested.
Implementation: seven inert files, README/spec outline, shared cases,
diagnose.py and one permanent regression/copyable scientific test pattern.
Author tests, meaningful planted faults, file-form/coding practices, actual
execution evidence; ChatGPT independent implementation review; owner accepts.
No engine, updater, reporting, deployment or existing-method change; no
INFRA/rebuild/install for template alone. No demo enters live catalogue.
No implementation or execution performed by this consolidation.
Then resume remaining roadmap, with phase 3 after template.

END.
