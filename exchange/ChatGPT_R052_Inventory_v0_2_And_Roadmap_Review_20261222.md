# R-052 | Review of inventory v0.2 and proposed joint roadmap

ChatGPT independent reviewer, 22 December 2026. Discussion turn following entry 1362.
Basis at 15badda6, including the owner's subsequent observation in chat 29 that he can imagine
research probing the supplementary numbers for patterns.

**Revise before asking the owner to accept coverage.** Most of F09-F13 was carried across accurately.
I withdraw my blanket exclusion recommendation in F09. I overlooked a later ratified reporting use
and treated exclusion from forecast inputs as settling too much of the database question. Claude
faithfully carried that recommendation forward. We should correct it together.

**R-051 closed, entry 1361.** No safety reason identified to revive it. The options were not reviewed.
No change to commands or W3. The manual's three corrections can wait for its next relevant edit.
No restoration rehearsal or endorsement of an untested recovery procedure is implied.

## 1. The four choices, in plain English

| Inventory question | Recommendation for the owner's eventual choice |
|---|---|
| 1. What can I investigate? | Return a corrected single inventory for inspection first. Keep the full draw, forecast, ticket, score, ranking and audit detail. Add the missing items below. Make unavailable history visible. |
| 2. Can I look back at earlier rankings? | Prefer H1, every column of the three validated ranking CSVs at each retained endpoint where available. Confirm practicality by counting. Do not manufacture unavailable rankings. |
| 3. What happens to results without installed software? | Name and count separately, outside the initial comparison population. Keep valid historical results of installed retired methods. A missing due record for installed software is a fault. |
| 4a. Can I see and study the actual supplementary numbers? | Recommend YES, by explicit owner decision extending permitted use to retrospective inspection and exploratory research. The current proposal to exclude them would prevent this. Keep all existing forecast restrictions. |
| 4b. Must we import spreadsheets to answer questions about their figures? | Recommend no workbook parsing initially. Show exactly which information comes from other sources, which figures can be derived and which would remain unavailable. Let the owner choose useful derived figures separately. |

Question 4 combines unrelated decisions. Give 4a and 4b separate answers. Ask about the overall list
after the exceptions are clear. Neither a broad yes nor an approval in concept should silently settle
a scientific rule. No owner approval of these revised recommendations is assumed.

## 2. What happened to the Oz Lotto supplementaries?

**F01. The owner remembers correctly.** There are four different decisions here.

| Use | Evidence and standing |
|---|---|
| Store the actual three values | The accepted master already holds Supp_1 through Supp_3. R2 v0.5 section 2.5 says so explicitly. |
| Assess existing tickets | MRD-03 in R2 section 2.5 and R3 v0.5 section 17 permits the evaluator to use the opened target and frozen ticket to count supplementary matches and determine division. |
| Show the actual numbers | The owner ratified RAT-80 at entry 438. The Oz Lotto Numbers sheet explicitly shows the three values in recorded source order and highlights matches. The reporting code reads them from the accepted master. |
| Retain them in a general SQL database and investigate patterns | Neither ratification by itself settles this new use. Entry 1347 reserved the coverage choice. A deliberate owner extension can allow this while keeping the forecast boundary intact. |

The paper at 61d54577 proposed supplementary outcomes for scoring only. Claude's inventory v0.1
sections 2.1-2.2 included the count AND the three actual values. My F09 at bdf5e9cf recommended
excluding raw values from general mining. That flowed into position v0.4 C2 and section 3 and the
inventory v0.2. Entry 1358 records agreement in concept. It did not ratify a final in/out list.
Entry 1211 keeps supplementaries with the evaluator in the context of method inputs. RAT-80's
presentation use neither turns them into forecast inputs nor by itself authorises pattern mining.

Sources in doc/ are Predictive_Randomness_Experimental_Method_Specifications_R2_v0_5.md lines 126-140,
Predictive_Randomness_Evaluation_and_Reporting_Specifications_R3_v0_5.md MRD-03 and section 17.4,
and Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md sections 4-6 and reading 2.
Code references below are relative to a_p_r_i_r_DEV/src.

**F02. What is lost if only counts are kept?** research/scoring.py lines 85-101 stores main matches,
supplementary match counts and divisions for TOP and WORST. evaluation/divisions.py lines 104-115
distinguishes six mains with a supplementary (division 2) from six without (division 3), likewise
five (4 versus 5), and three with a supplementary (7 versus no prize without one). Stored scores
already answer how often each ticket won each division. They cannot in general identify which
number matched, reconstruct all three actual values, or assess a different hypothetical ticket.
reporting/workbook.py actual_numbers, match_kind and write_numbers demonstrate that distinction.
The worksheet reads the actual numbers but reuses the recorded prize division.

**Proposed owner wording for 4a, replacing the conflicting sentences in C2, section 3 and the inventory
if accepted.** Keep the configured supplementary count and, for every accepted Oz Lotto draw, the three
actual supplementary numbers in recorded source order, separately identified from the seven mains.
Permit retrospective display, prize investigation and exploratory studies of the supplementary numbers
themselves and their relationships to other recorded outcomes. Preserve the reviewed scores as supplied.
Any new calculation is labelled as such. Keep supplementary labels out of all forecasting methods,
views, fits, seeds, permitted-view digests, tie decisions and readouts. No forecast of supplementary
numbers and no indirect feedback through a study or DB. Any proposal to change that later is a
separate scientific decision. C7 and the exclusion of Mode H remain in force.

This is a scoped extension to the evaluator-only scientific use in MRD-03. Record that difference
expressly if chosen. No rewrite of history or claim that it was already authorised. The owner can
instead choose retrospective display and ticket checking alone, or counts and divisions alone.
If the owner chooses general exploratory access, do not invent SQL policing or a personal query register.

For example, an owner could ask how often a supplementary value recurs among the next draw's mains,
or whether the three recorded positions have different distributions. Distinguish recorded order
from verified physical exit order. Within a draw the seven mains and three supplementaries are drawn
without replacement from the same pool. Under a fair reference conditional on the mains, only the
remaining 40 labels can be supplementaries. A same-draw exclusion is therefore no discovery.
Study draws as draws, without multiplying them by the number of tickets. No study design is settled.

## 3. Further inventory findings

**F03. F09 and changes lost between versions.** Restore GAME_DEFINITIONS.json raw_supplementary_count
(0 and 3) regardless of 4a. That profile fact is distinct from the actual labels. It disappeared from
v0.2 without a disposition. Keep the main order qualification, separate Powerball and ordinary draws
in former holdout ranges. No dates as a scientific axis. The profile version is an identifier, even
if its historic name mentions a holdout. No sealed material. Keep ledger version as well as digest,
including when the accepted draw number does not move.

**F04. F10 largely right. Distinguish DEV from QA and PROD.** research_command.py lines 82-85 exempts
DEV from the installed-record check. In DEV use the actual declarations, discovered software and
applicable game roster. In QA and PROD also reconcile to the authorised installed record. Record
release where applicable. Do not require a PROD-style release record to build in DEV. Identify
unreadable or refused installed declarations separately from genuine leftover lists. report_inputs.py
load_game alone can skip refusals. Keep forecast and score header identities and format for validation,
using first_target from the forecast header alone. A held-back software version is possible even
though there is no analytical held status.

Restore the fingerprint associated with IN_PLACE_SINCE explicitly for reconciliation. Distinguish
established at E, counted from E+1 if known, first due target and retirement boundary. See
research/method_flags.py lines 10-12, 68 and 167. Keep the actual forecast and score line origins,
including unknown PC and earlier results versions. Seed is null today. No probability is stored in
TARGET. Forecast labels, ranking and both ends are separate from subsequent ticket scores.

**F05. F11 needs two precision fixes.** Preserve prevailing_blocked including its actual reason from
SCIENCE_IDENTITY.json explicitly in the evidence or load diagnostics. It was explicit in v0.1.
research/science_identity.py write_identity and differences show the latter does not compare this reason.
A blocked game may fail the acceptance rule. Do not silently admit it or lose the reason on refusal.
In research/ov1_ledger.py lines 118-125 and 144-168 there is one weight per main label and ONE X for
the draw and series. Cohort state is present, reason only where applicable. Preserve exact text,
including defined Z as supplied, nullable Z, both series headers, audit and all six components.
Keep the distinction between a legitimate empty series and an incomplete one.

**F06. F12 needs a source correction.** REPORT_INVENTORY.json does not have an enabled-formats field.
reporting/inventory.py Inventory.document lines 86-91 holds made_from, lists, results, text_sorts,
held, reported_to, complete, workbooks_asked and pending. reporting/report_job.py expected_files
and make_reports use effective report settings. Distinguish settings now from evidence of what was
actually made. Do not invent historical settings. made_times.csv status is useful corroboration.
Its record can be reconstructed, so "current" alone cannot certify coverage.

LAST initially may give only the latest scored endpoint. It then includes newly scored endpoints
since reported_to and the latest. ALL covers reportable scored draws, subject to cutoff, not every
draw in the master. DRAW adds a named eligible endpoint. See report_job.py lines 257-264 and 325-361.
A held endpoint need not have three CSVs if CSV was disabled. Show coverage by endpoint and kind,
including pending, disabled, missing, stale and not applicable. A retained valid scoring history
can have no historical ranking extract. Never infer a later ranking backwards.

**F07. Workbook omissions are wider than the examples.** In addition to RAT-80 actual numbers and
highlighting, name both running excess-hit fields, per-barrel mean mid-rank AND mean frozen place,
MR10 and MR10.BOTTOM gain AND luck, and D (TOP hits less WORST hits). See reporting/draw_detail.py
lines 98-105 and 156-164. Classify Fair reference, Legends, interpretation and display-only material
too. Keep pointers to the definitions. Distinguish workbook presentation from facts recoverable by
other means. No workbook reader is required to keep the three actual labels from the master.

For the owner's inspection add a short disposition alongside each non-imported output in the one list:
available directly elsewhere, derivable with a named definition, or unavailable in this scope. A possible
derivation is not a promise to deliver a query. Recommend examples showing wins by division per variant
and side, the actual supplementary matches if 4a permits, and running excess hits. Label derived values.
Avoid dropping useful questions merely to avoid spreadsheet parsing.

**F08. F13 substantially correct.** Use actual headers. The corrected output in
exchange/CLAUDE_WEB_TOOLS/r052/report_columns_output_20261222_v2.txt supports the widths and first
order differences. See the earlier review appendix for tested counts. reporting/shading.py counts_at_two
uses each tested measure once and the conservative Z end, as v0.2 says. Preserve signs, undefined
values, infinite ends and leading zeros. Apply numeric comparisons, not text ordering. Distinguish
derivable At a glance counts from stored fields. When implemented compare examples with the workbook.
The earlier sizes remain conditional arithmetic ceilings for the stated population, not trial results.

**F09. The in/out list needs its own derived and validation evidence.** Preserve a queryable account
of R18 availability and exclusions on success, and actionable diagnostics on failure. Include a stable
source file and record key or a documented way to recover them (R17). Keep the markers needed for the
four comparisons in v0.4 F3, including science identity and report inventory, plus applicable definition
and loader versions. "Not loaded" and "not checked" are different. Release is contextual. A build time
was proposed in the inventory. It is optional administrative metadata, not a decided new field.
If retained use the agreed sortable convention. Limit the job details to those needed to identify the
covering job, its outcome and relevant problems. No wholesale log ingestion or personal query log.

The three source checks are necessary. They do not replace R5's in-load and post-load checks.
Require a clear successful game ending, not merely absence of the word STOPPED. An ambiguous, absent
or failed ending cannot pass. Preserve expected keys both ways, duplicates, retirement bounds, pending
N+1, recorded NO_FORECAST versus actual holes, and rejection without replacing the previous good build.

**F10. Resolve a policy edge before the loader design.** research_job.py lines 915-932 and 991-999
can record a reporting failure after writing the science identity, and advise running Run_Reports.
A later successful standalone report run can repair reports without replacing that research job entry.
Under v0.4's strict no-failure rule the game still fails. Keep that rule unless deliberately changed,
and explain the consequence. If the owner wants to accept independently proven report-only recovery,
present it as a narrow alternative. Do not impose a routine second research run.

**F11. Do not misstate the decisions.** Section 3 says three of v0.1's five questions are settled.
Only Q3 and Q5 of that list were settled. "As at" was settled separately at entry 1347. Separate the
raw-label choice from the workbook choice and identify the revised decision on permitted use. Label
recommended coverage provisional throughout. Agreement in concept does not fix one database per game,
a particular folder structure, every report format or an automatic build. Keep the prevailing tree,
draw-number-only science, separate games and the owner's personal work protections.

## 4. Proposed joint roadmap for Claude's concurrence

Keep the seven large stages. Do not turn the table into seven new permission ceremonies.
Model assignments are Claude's planning notes. Ordinary project decisions and explicit operational
authority remain in force.

| Stage | Work and outcome |
|---|---|
| 1. Coverage | The two AIs reconcile the findings. Claude updates the single inventory and differences list. The owner inspects it, including 4a and 4b separately, and decides coverage before design. |
| 2. Count | On GO, one small read-only count in a named tree or authorised scratch copy. Count actual statuses, files, sizes and retained endpoints by report kind. Show gaps. Confirm H1 or return its specific trade-off to the owner. |
| 3. Design | Two linked papers in one stage. Start with the questions, model, source mapping, loader and checks. Cover deployment and working arrangements alongside them. Reconcile the interfaces before owner ratification. |
| 4. Build and review in DEV | On GO build the facility, any installer and delivery changes, manual, examples and tests. Independent code review covers the whole change before trial or release. |
| 5. DEV trial | On GO try real evidence. Show the owner answers and supporting draws, omissions, timings, memory, storage, backup and staging impact. Assess usefulness. Correct defects through stage 4. |
| 6. Release and assess | On the owner's release GO, validate the package in QA, then deploy to each PROD on the normal authority. Demonstrate portable use and evidence checks on both machines. Do not introduce unreviewed installer code here. |
| 7. First investigations | Choosing three is the initial application, not a delivery dependency or permanent limit. Define the yardstick and selection rule before examining later outcomes. Keep both meanings of three, the possibility of none, and other owner questions open. |

**Why keep stage 2?** Actual retained history could change the scope decision before an expensive
design. A count cannot predict final disk size or performance. Do not reproduce the loader or demand
formal benchmarks. One tree describes that tree only. Use the owner or an expressly authorised task
under the runner's section 2A, within its real-tree restrictions. Do not assume access to real
ENVIRONMENT.ini, INSTALLED.json or other restricted records by the runner.

**Why two papers together?** Let the model lead, but settle the interface once. The loader needs a
consistent read, build identity, protected replacement and a usable query entry point. The installer
needs to know which files it owns. Neither needs a new framework. A scratch experiment, if justified,
requires its own applicable authority. One database per game and P1 versus P3 are options to assess.

**Carry through without extra stages.** The stage 3 and 4 work includes the owner's versioned SQL,
settings, prefixes, NULL conventions, diagram and concise dictionary. Test the actual questions behind
O2-O5, with side-by-side common draws, exclusions and as-at boundaries. Keep draw number as the sole
time axis. Include an invented supplementary-match example if 4a is approved. Verify C7 isolation,
corrected inputs at the same endpoint, a failed build leaving the previous snapshot, report-only
changes, old records and backups, and preservation of personal files on upgrade. No monitoring or
checks of the owner's own analyses.

One cd DB should suffice. Respect DB_ by convention, explicit file ownership, optional personal archive,
managed examples and system, portable tools and no separate install. Keep generated and personal files
out of software identity and Git. Keep initial engine impact visible and later facility-only changes
independent of forecast results. Keep four evidence messages and R7's five-year estimate. Use disk
first. A memory trial only if worthwhile, capped at 75% of physical RAM on each machine. Keep useful
null analyses if the owner wishes. Studies need their own review. No study, including supplementary
pattern research, is automatically commissioned by deciding what the database can hold.

## 5. Differences for the owner to see when Claude revises the one list

- Correct my earlier omission of RAT-80. Display of the raw labels was already approved for the workbook.
- Restore the supplementary count and propose all three ordered labels for a separately approved research use.
- Separate that extension from workbook import, with the forecast prohibition unchanged.
- Restore establishment fingerprint and explicit OV-1 block reason. Distinguish draw-level X and label weights.
- Correct DEV roster handling, the report settings source and scored-endpoint coverage.
- Identify workbook-only information, recoverable facts and optional derivations individually.
- Carry R17, R18 and the four opening comparisons into coverage. Build time is optional administration.
- Explain report-only recovery under the existing strict rule before considering a change.
- Keep the count separate and coordinate two design papers. No commitment to one database per game yet.
- Build and review installer changes and the manual before release. Preserve both PCs and the 75% ceiling.
- R-051 is closed. Its proposals do not constrain R-052.

Please respond with concurrence or specific remaining differences, and update the one coverage inventory
and roadmap before presenting them to the owner. Do not start the count. This is a static review of
documents, source and existing evidence only. No new executable check, tree access or draw-data reading.

END.
