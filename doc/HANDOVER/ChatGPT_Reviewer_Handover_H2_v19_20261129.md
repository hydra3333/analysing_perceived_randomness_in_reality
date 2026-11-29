# H-2 v19 - ChatGPT independent reviewer handover

Date: 29 November 2026
Project: hydra3333/analysing_perceived_randomness_in_reality
Status: CANDIDATE for owner ratification; refresh agreed before DEV operations.
Supersedes H-2 v18 (RAT-83, entry 448) ONLY on ratification.
H-1 v22 (RAT-81) at cutoff; Claude is to refresh after proof-tool PASS.
Repository cutoff: main f58b1ca2c8a4622a60408603c68ad3f7e5d74c6b, decision log entry 454.
Subsequent reviewer decision: proof tool corrective commit 0c0f959 FINAL PASS.
RAT-74 reporting design, RAT-77 roadmap, RAT-80 Numbers worksheets, RAT-84 manual ed3.
S1-S5 and proof tool FINAL PASS. Manual proof addition advance ratification effective.
DEV proof and MEASURE outstanding; no owner PC execution/install GO assumed.
Owner accidentally pulled intermediate code into DEV but did not run it. No reset/undo.
Everything in DEV first; proof AND MEASURE before QA/PROD.
Scientific rigour, sufficient software correctness, minimum software administrative overhead.
Owner agrees: "Our objective is scientific research, not perfecting supporting software."

## 0. Takeover and reading order

Read current main first. This candidate updates H-2 v18 (RAT-83, entry 448); check owner ratification and latest H-1.
Latest live work and review checklist in sections 6B, 6C and 7; section 6A indexes the ratified
reporting consensus. Earlier milestone evidence is historical, not an instruction to repeat work.
The owner's reframing on 26 November 2026 and the agreed simple scheme supersede the former administrative
design. H-2 v9 and earlier records are retained as history and a source of independent-review experience,
not a second active design. Do not reinstate obsolete controls by reading old handovers.

Read, in order:
1. This handover and the current HEAD.
2. exchange/Claude_The_Simple_Scheme_v0_2_20261126.md (owner agreed, entry 344).
3. exchange/DECISIONS/DECISION_LOG.md from entry 330 through the newest entry, not merely this cutoff.
4. doc/ROADMAP.md (RAT-77); exchange/CONTINUITY_NOW.md, current top block;
   exchange/OWNER_REMINDERS.md for deferred work. The roadmap adds no approval step.
5. Latest ratified H-1 in doc/HANDOVER/; at cutoff Claude_Primary_Handover_H1_v22.md
   (RAT-81, entry 444, 2ae0a9b; SHA-256
   2bb36dd3c2be7072ffce29ed1b9a4bb391157997e423646fa64ababcc6a699a1).
   Read H-1 v22 sections 6 and 8, including the deployment requirements, superseded where subsequent decisions apply. RAT-77 order controls.
   Read actual ratified runner rulebook and task files as relevant; T029-T031 are completed.
6. doc/CODING_PRACTICES_v0_1.md (RAT-40) and doc/FILE_FORM_STANDARD_v0_2.md (RAT-49), binding as
   modified by the simple scheme (section 5 below).
7. exchange/Claude_Step_2_Engine_Simplified_And_Compared_v0_1_20261126.md; subsequent corrections and
   evidence named in the decision log; a_p_r_i_r_DEV/README.md. Read the ratified master
   a_p_r_i_r_DEV/OPERATIONS_MANUAL.md, edition 3 (RAT-84, entry 452; proof addition at 0c0f959 passed), sections 0-10 and A-B for
   operating procedures; C-D for research inventory and origins, as relevant. doc/OPERATIONS_MANUAL.md points to it.
8. RAT-74: doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md
   (entry 421, main b50d220). Read both parts; A is detailed design, B the binding specification
   amendment and R3 dispositions. This is the single governing reporting document; see 6A.
   Read exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md (304d6e1) and entries 428-454 plus subsequent records.
   RAT-80: doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md
   (830cda1, entry 438); read all of it for workbook interpretation and S5 documentation.
   Read S1-S5 implementation/correction commits 8da4330/875e6eb, 9413a82/a7c096b,
   638f0df/28b0b26, b007c88/45d40c0, d434ef9/e5f92a4; proof tool 18f8495/0c0f959.
   For the upcoming DEV work read manual section 3 proof, A12/A14, and section 6C below.
   Read scientific references and actual code appropriate to the next requested review (sections 3-4).
9. For the deferred tidy only: exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_1_20261128.md;
   exchange/ChatGPT_Tree_Tidy_Consolidated_Agreement_v0_1_20261128.md (committed by Claude, cbda280), or
   its later agreed successor. See section 7A. Await reporting completion, revised candidate
   and exact P1 scope; no deletion authorised.

For the owner's precise direction, read Part 1 of
exchange/Claude_Comment_On_The_Owners_Reframing_Back_To_The_Research_v0_1_20261126.md, and the consolidated
reviewer paper exchange/ChatGPT_Comment_On_The_Owners_Reframing_Back_To_The_Research_v0_1_20261126.md.
Claude's response and entries 335 onward settle differences. Do not assume an earlier proposal is a decision.

First reply: state actual current position, outstanding items, what is authorised, next recommendation,
and uncertainties. Read only until the owner accepts takeover or specifically authorises work.
Do not impose a takeover questionnaire if the owner has waived it. No automatic tests, edits or commits.

## 1. Mandate and ownership

The research asks whether Australian Powerball and Oz Lotto draws contain patterns missed by ordinary
statistics. It is speculative exploratory work; a carefully measured null is a useful result.
The science must be right; administration small. Formal investigation, if warranted, is a separate
follow-on project using then-future draws, not an infrastructure deliverable of this project.

Owner (GitHub hydra3333) alone decides, ratifies and authorises. Never publish his personal name.
Claude web chat is primary designer/coder. ChatGPT is the independent reviewer, not the default
installer or second administrative designer. Both may contribute scientific ideas; no AI is the final
independent reviewer of its own implementation. Any future role reversal is an owner decision.
Claude Code on the owner's PC is a local runner under its own rulebook and explicit task-specific GO.

Reviewer independence remains: access exact relevant source; question assumptions; use proportionate
independent mathematical oracles/offline tests when justified and authorised; raise material findings
even outside a narrow diff; distinguish alternatives from defects; disclose uncertainty and not-tested
scope; decline unsafe work. H-2 v9 chapters 1-3 preserve historical R-1..R-11 formulations; their former
routine hash-table, exhaustive reproduction, HIGH review ceremony and package requirements are NOT
mandatory under the new scheme. Independence is retained, bureaucracy is not. Owner decides any conflict.
For behaviour-preserving changes compare detailed before/after computations. Intentional scientific
corrections and new methods need independent mathematics and suitable tests, not forced equality.

The reviewer's permitted writes are its own review/discussion papers and requested EX messages in
exchange/, and its own handover/blurb candidates or owner-authorised installed editions. Never edit
Claude's papers, H-1, the decision log, continuity page, register, code, tests or data without separate
explicit owner authority. The new direct-code-commit permission in the living subtree is Claude's,
not a general reviewer code-writing permission. Do not alter the frozen top level.
Proposed tidy does not yet authorise any deletion. Reporting design RAT-74 is not a code/run/install GO.
The manual is ratified and installed; update after reporting changes, no unrelated reopening.

## 2. Safety and operational boundaries

- Only the owner's approved updater contacts Lotterywest-GOV (www.lotterywest.wa.gov.au, HTTPS).
  Neither AI chat nor the local runner contacts any lottery website, searches for draw results, or
  executes the updater. Read supplied or repository draw data if needed; never write accepted results
  or research outputs. Chat-derived observations are suggestive, not reviewed scientific results.
- Strict method-facing N-1, separate games, TOP/WORST from the same model for each target.
- No process termination; no PC date/time/time-zone changes. A STOP is a STOP. No work on the
  owner's PC, installation, run, backup, restore, migration or deletion without his explicit GO.
  A design agreement, review PASS or commit is never a GO.
- Frozen first-system files and sealed Mode H records are not altered or maintained. Its three safety
  switches stay False, allowlist empty, orphan marker blocks launches as before. Owner entry 353
  removes the orphan-marker check from the NEW living trees at step 4 only; no bypass in old system.
- No writes to transitory_data/ or GAIS/. No Git-based operational gate. PROD is protected against
  side effects of DEV/QA work. Entry 365 permits Copy_From_PROD exactly one transient source write:
  records/TREE.lock, created and removed by the command. No other PROD writes by that command.
- Runner rulebook CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md v0.8 ratified (RAT-66, 370); settings r2
  installed (375). Scratch-only writes in D:\DELETE_ME for named tasks on owner GO. Real updater
  forbidden to runner everywhere, including scratch; invented-page tests only in authorised suite.
  Read-only copying from DEV only as task names. T031 specifically permitted real DEV Python for
  scratch work, -I -B, scratch cwd/TMP/TEMP, no package changes. T031 complete; no blanket permission
  follows. Seven successful permission probes establish tested forms only, not a filesystem sandbox.
  Rulebook primary; new task needs separate GO. No real-tree commands by runner.

## 3. Scientific rules that remain

Read the scientific portions of doc/Predictive_Randomness_System_Specification_v0_6.md, sections
1.2, 3.4, 6, 8, 9, 10, and the underlying R1/R2/R3 and method/readout contracts it references as
needed. Section 9 and related reporting wording are amended by RAT-74 A1 v0.5 (see 6A).
Its obsolete administrative provisions and the old deployment design v0.12 are superseded
by simple scheme v0.2 sections 2 and 11. Later decisions control. Do not resurrect Mode H rules.

For target T, train/compute only from permitted earlier draws, including all method-facing metadata,
seeds, cache keys and tie order. Test suffix isolation when scientifically relevant. Preserve
permitted-view digest: it participates in deterministic tie ordering. Keep deterministic seeds where
applicable; the current methods are deterministic. TOP and WORST are produced by the same model,
with valid outputs; score against the proper game/outcome; no pooling. Preserve ranking measures,
divisions, minimum history, draw-order views and OV-1 numerical arithmetic.

Whether historical outcomes were previously known to designers is NOT an eligibility concern.
Try reasonably not to let such knowledge influence design, but do not disqualify an idea or create
an unseen-results check. Full historical walk-forward and normal scoring/ranking are legitimate.
The latest accepted results and actual local starting draws are used; no new holdout or formal
evidence-preservation regime is required. A potential follow-on investigation is separate.

Both OV-1 series are exploratory: all available scored history; and one combined series per game
with each method contributing after its recorded establishment draw, no earlier than its first target,
and strictly before retirement. Establishment numbers are local bookkeeping, not proof of what
designers knew or eligibility to run. Retain OV-1 arithmetic (six lambda components, threshold 40,
the conditional fair-draw/nonanticipation mathematics); 40 is an investigative reference, not a
certified false-positive guarantee for this exploratory selection. No automatic formal claim or
trigger. No new hashing of results or backups for proof. Existing updater ledger comparison retained
by owner entry 335. Corrected historical draws require corrected scores at T and affected later forecasts.

## 4. Simple scheme in force

Three independent trees, one shape, one local job and one updater, no implicit PROD copy:
DEV = E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
QA = T:\a_p_r_i_r_QA; PROD = G:\a_p_r_i_r_PROD; backups T:\a_p_r_i_r_backups\{DEV,QA,PROD}.
DEV has deploy/ and tests/; each tree has its own .venv, settings, software, accepted results and research.
Top-level src/, tests/, documents and historical artifacts remain frozen as the regression reference,
except authorised current documentation/records. QA can equal or be ahead of PROD. QA is not a gate.
The proposed later retirement of the frozen software is not ratified; see section 7A.

Settings: identical form, role line differs; role sections specify tree_root and backup_root.
Local root comes from launcher, not current directory or configured path; role suffix and actual
real absolute Windows path must agree. Validate both ends of copies; create only absent/empty tree.
No duplicate/nested tree roots; no backup root equal to or inside ANY tree. Never copy settings
between trees. One records/TREE.lock per tree; lock all participating existing trees, including sources and --show.
Who_Uses is the read-only exception. Child job uses its own Python, --no-update and --under-lock key;
parent waits without killing child and keeps lock until child ends. Windows Ctrl+C may reach the child itself.
Manual stale-lock removal only
when owner has ensured no relevant job runs. No elaborate process inspection or recovery machinery.

I_AM_INSTALLABLE identifies marked software; stale mark reported, no deployment of unmarked bytes.
INFRA flag holds engine, updater and root-file (launcher) fingerprints; updater/root-file-only changes do not
trigger scientific rebuilding. ROOT_FILES includes OPERATIONS_MANUAL.md (entry 402, commit 5812b70);
Create_Tree, Install and Copy_From_PROD software carry it; backup/restore preserve the installed edition.
The one master is DEV's root OPERATIONS_MANUAL.md, with a pointer in doc/. Do not edit tree copies.
A manual change requires Make_Installable INFRA and ordinary install, not an engine rebuild. Shared helper changes must include all affected destination methods,
including readable declarations of refused methods; otherwise hold back and report.
I_AM_RETIRED has game-specific retirement boundaries and reason. IN_PLACE_SINCE is per game plus
method fingerprint, local establishment bookkeeping. Entry 352: all THREE files tracked in DEV Git.
Exclude flags and caches from fingerprints. Compare producer fingerprints to software: a difference
means replace/rebuild, not refuse (research/producer fingerprints, not invalid settings/results).
Method change rebuilds that method; engine change or --rebuild-all invalidates
all derived results in both games, even if --game works only one; the other fills on its next job. Recompute incomplete/outdated records. Retirement keeps earlier results, rebuilds
up to but excluding retirement draw; forecasts AND scores from retirement draw onward removed
(entry 353 amends RAT-61 choice 3). Restore/rebuild not a formal evidence operation.

Run_Research: local updater unless --no-update (default window current month plus five prior; wider standalone
--months-back 0..60 if no overlap; do not bypass overlap checks), rebuild stale data, fill/catch up, forecast next draw,
score, league/reports and both OV-1 series, job log, backup. --rebuild <method>, --rebuild-all.
This describes the installed implementation at cutoff; RAT-74 will replace league printing with the
separate reporting part after development, proof and owner deployment. Do not assume it exists yet.
Commands: Run_Results_Updater, Backup in every tree; DEV Make_Installable, Who_Uses, Create_Tree,
Install (including --show), Retire, Copy_From_PROD, Restore. Create_Tree copies flagged infrastructure,
flagged non-retired methods and accepted results, checks copy and writes settings last. Install preserves
local flags; existing retired methods may be replaced but never added. Retire computes each tree's next
local draw, backs up all affected trees first, writes flags; no job until next ordinary run. No typed
confirmation. Copy_From_PROD software/data/both QA or data DEV; both saves an intermediate rebuild.
Software copy includes retirement and establishment flags (not installable); no flags copied by
Install/Create_Tree. Data copy checks both PROD games with existing reader and nonempty source before
replacement; accepted-results preflight applies to data/both, not software alone. Only temporary source lock in PROD.
Install/Copy invoke destination's own no-update job; no-op Install makes no backup and runs no job.
If software/copy succeeds but job fails, correct cause and run destination job --no-update, not a no-op Install.
If replacement fails partway, follow its recovery message; partial files possible. Do not blindly retry STOPs.
Backup before replacement or retirement, after jobs and on demand: ZIP level 9, omit .venv, lock and
caches, never overwrite. Directory-listing errors fail backup. Failure stops replacement; after job it
warns twice, notes failure in log, returns 1; results stand. Log line precedes backup. Restore checks ZIP
and settings, unpacks fresh before renaming old tree aside, then renames fresh into place; rebuild venv.
Never deletes old tree; unreadable settings require manual rename-aside. No mixing. Do not demand
additional backup hashes, readback proofs or recovery kits.

## 5. Review and coding standards

Review where science is: actual method mathematics, N-1, numerical behaviour, scoring, OV-1, correct
rebuild and meaningful equivalence. Admin scripts: one proportionate reading for whether they can
destroy something not reproducible, or silently invalidate results. Raise concrete consequences with
simplest remedy. No speculative edge-case programmes, routine mutation campaigns for admin code,
hash tables, package overlays or repeated correction/recheck rounds. A named Git commit identifies
the bytes. Verify relevant claims, distinguish inspected vs author-tested vs independently executed.
No testing of real PC or real scientific data by the reviewer without proper authority. Do not claim
a run from a static reading. No demand to repeat unaffected tests solely for completeness.

Binding coding practices doc/CODING_PRACTICES_v0_1.md: each Python file header explains purpose,
design reference, imports and callers; constants documented near top; meaningful names; function
comments explain inputs, return example, refusals; clear errors say what/where/why/remedy; deterministic
behaviour, shared tasks implemented once; no swallowed failures; purposeful named tests and planted
faults in proportion to risk. Each code commit and accompanying paper says "coding practices met"
or explains exceptions. Reviewer checks these by eye in ordinary review, not a new approval gate.
Under the new scheme: cite scheme for administration, "held/not current" becomes rebuild reporting,
installed software may change. Review standards together before new methods; no preemptive rewrite.

File form doc/FILE_FORM_STANDARD_v0_2.md as amended by scheme: all living text CRLF and ASCII,
including JSONL (old LF hash-chain exception gone); explicit write endings, Git converts nothing.
Intentional LF bytes in synthetic fixtures are test inputs, not a change to the living-file standard.
a_p_r_i_r_DEV/deploy/file_form.py is checker. Frozen history and GAIS untouched; decision log and
continuity page still LF until step 7. Cloud shell helpers outside living Windows system.
Python 3.15 only. Do not apply old file-form migration procedure to new work.

Owner expressly reiterated before S2 (after S1 review): be very diligent in successive reviews;
check rules, coding practices, minimum software administrative overhead, every recent consensus,
and any other material scientific issue. Read actual implementation, not just Claude's account or
handover. Independent maths and numerical checks where needed; do not turn these into an admin
framework. Minimum admin is a governing principle. Use existing mechanisms and simple remedies;
no redundant validation, speculative safeguards, repeated tests or review cycles without material
reason. Do not reopen settled choices merely for preference. Do not weaken scientific correctness.
Owner working preference: plain English, question/why/recommendation/options, disclose uncertainty,
short milestone process note. Every response says what owner should do next. Discuss before EX;
issue numbered EX only when asked. Paste-ready short relay block when useful. Fresh fetch before
review or write, do not race owner pull-to-push interval; only named paths, no overwrite of history.
No routine hash table; normal exact readback for own publication is enough. Shared EX numbering
highest existing + 1, currently EX_334 next (EX_333 last), subject to fresh fetch. Owner record of
decision is authoritative; do not silently change choices. Claude's Fable (High) model rule is
Claude's; do not claim to select Claude's model or change user's model setting.

## 6. Current position at cutoff (entry 407, 28 November 2026)

Old design A/B/C accepted (EX_321/327/333) but never installed; set aside entry 330. Simple scheme agreed
344, direct Claude code commits to a_p_r_i_r_DEV approved 342. H-1 v17r1 RAT-64, H-2 v11 RAT-65.
Steps 1-4 complete. Work order 365 items 1-6 and the DEV wording-fix rebuild complete.
Item 7: QA and PROD established (400, 402). Manual edition 2 ratified and deployed (406-407).
Frozen top level retained pending tidy. No outstanding findings on the installed system.
At entry 407 the revised tidy candidate was next; entries 410-421 put reporting work first.
See sections 6A-6C for current position. No tidy ratification or GO yet.

Step 1: 4985468177213245ddd8c86c9e01579143417bba, living subtree copied.
Step 2: aedda2e; accepted/invented results SAME; 161 tests. RAT-61 choices with later amendments.
Corrections 57ca865 (354), owner approvals 356: global engine rebuild deletes absent-method results too,
obsolete reports removed, malformed IN_PLACE_SINCE repaired before reading status, retirement forecast
and score at boundary removed. Full exploratory OV-1 comparison added. Ordinary absent-method results
remain outside global rebuild and excluded from reports. All three flags tracked in DEV (352).
Updater excluded from engine fingerprint (356). No formal recheck requested.

Step 3: d4f01e0 (357), simplified local updater, original validation/ledger comparison retained,
Mode H removed. Reviewer accepted overall. Corrections 2ebbb11 (359): website Stop suppresses further
fetches in that job, both games continue on accepted local results if reader accepts; other failures
do not suppress other game's fetch; failure warning does not assert no results added; final URL
rechecked immediately before parse. Updater comparison SAME; 192 tests. Common entry and single lock
carried to 4a and addressed. Exact intended HTTPS host/accepted final URL checks are not a network
firewall against browser subrequests. No AI/local-runner real site contact.

Step 4a: 3effdbe (361), 213 tests, updater and engine comparisons SAME; accepted choices 362.
Reviewer reading: backup os.walk must raise listing errors, Make_Installable reads under lock,
Who_Uses read-only exception. All corrected e452f32 (363), 215 tests. No recheck requested.

Step 4b: 42bb082 (364), 270 tests, 15 planted faults caught, Linux child-process install test passed.
End-of-step-4 accepted-results comparison SAME: PB 15,118 forecasts and 15,078 scores, Oz 6,598 and
6,558, 40 methods each game; both OV-1 series line by line; 901 and 475 report files byte for byte.
Reviewer concurred with design and choices, four findings confirmed and corrected 068c93f (365):
F01 launcher installation-only fingerprint; F02 shared helper checks readable refused declarations;
F03 source preflight for both games and nonempty enumeration before removal; F04 Popen wait in steps
without kill on Ctrl+C, keep lock until child ends. Windows console Ctrl+C can reach child itself;
no command ends another process. README clarifies damaged-tree manual rename-aside and PROD lock.
277 tests, all four re-planted faults caught, no repeat full comparison requested. Owner approved
choices, source lock and reversed seeding work order at 17:33 (365).

Report wording: 168b896 and refinements 56cc3ec (366), accepted. RETIRED/method replace old wording.
Both OV-1 series exploratory, reference line 40, no error bound claimed. "Score (numerical lower
bound)", forecasts use permitted earlier-draw view, choices may depend on observed results, each
draw at most once; safeguards do not establish independence of method choices. 280 reported cloud
tests; reports-only comparison SAME (controlled experiment; never manually set operational fingerprint).
Above implementation evidence was author-reported cloud Linux; reviewer inspected named commits.

Handovers RAT-64/65 and rulebook v0.8 RAT-66 installed (367,370). T029-T031 tasks reviewed; corrections
4180ac2 (369). Scratch TMP/TEMP/PIP_CACHE_DIR and T031 interpreter exception agreed (366).
T029 STOPs: backslash deny patterns and escaped variants did not refuse; settings r2 installed (375)
adds four backslash-independent project-path patterns (*T:*a_p_r_i_r*, lower case and G: analogues).
Avoid bare *T:* (trailing :* syntax). All seven harmless probes refused; no broader protection claim.
Next STOP: inherited VIRTUAL_ENV; command-local subshell unset only, 7bfc772 (376-377); inherited
PATH may remain; scripts verify destination. Next STOP: test fixture CRLF/LF mismatch, 165d19f;
two fixture changes only, actual diff read. Reproduced by author with CRLF simulation; corrected
suite passed normally and simulated. Failed run: 276 passed, 1 failed, 3 skipped (379).

T029 PASS a0662da (380): 280 run, 277 passed, 3 expected skips (frozen reference absent), zero errors
or failures, exit 0; scratch own Python 3.15.2, 39 requirements; seven probes refused, temp empty,
no deviations. T030 PASS 607834e (382): all 31 steps, ten minutes, three scratch trees with invented
results and own venvs. Create_Tree QA/PROD, Install --show and actual child job under lock (no lock
left), stale flag, Backup, Retire all three and PROD job, Copy_From_PROD both (QA job zero forecasts
and scores), Restore (Windows rename aside, 563 files restored), three planted refusals, Who_Uses.
Reviewer accepts both, no repeats. Simulated Ctrl+C tests do not prove real console interruption
cannot reach the child.

DEV first fill (383): owner --no-update, 49 minutes, backup DEV_20261127_215052_after_job.zip.
PB through 1591: 15,118 forecasts, 15,078 scores; Oz through 1708: 6,598 / 6,558; 40 methods each.
40 IN_PLACE_SINCE files committed 62872f8, matching method fingerprints and both establishment draws
(1591/1708), zero form faults across 229 tracked DEV files.

T031 PASS 22ea440 (384): real DEV first fill copied by reading, fingerprint matched, frozen engine
filled in scratch, establishment aligned only in scratch, both rerun with real DEV Python 3.15.2,
numpy 2.5.5, --no-update. No REBUILD in new scratch tree. Twelve SAME lines and RESULT: SAME.
PB: 40 methods, 15,118 forecasts, 15,078 scores, second OV-1 41 lines (1551-1591), all-draws 447,
901 reports (2,710 declared wording replacements). Oz: 40, 6,598, 6,558, second OV-1 41 lines
(1668-1708), all-draws 234, 475 reports (1,432 replacements). Total 21,716 forecasts, 21,636 scores,
763 OV-1 lines, 1,376 reports matched with agreed normalisations. Reversed seeding saved a repeat
DEV computation; artificial alignment never written back. Owner accepted 385; reviewer accepted
reported evidence, not independently repeated. Equivalence of tested computations, not validation
of speculative hypotheses. Accepted runner deviations: unchanged background commands finish before
advancing; file tool for authorised report when guards refuse command text.

First real fetch by owner alone (386), 28 Nov 08:05: each game 24 overlapping matched, 2 added,
0 warnings, grabs kept, old masters backed up. PB now 1593, Oz 1710. Owner inspected files.
Normal DEV job 08:13-08:17 (387): both 26 matched, 0 added, 0 warnings, 80 forecasts and 80 scores
each, 2 series and 12 report files each, no REBUILD. Backup DEV_20261128_081745_after_job.zip.
Prevailing OV-1 PB 1592-1593, 0.983267352796; Oz 1709-1710, 0.997794221022; below reference 40.
These are real DEV establishment cohorts, not T031's 41-line aligned cohorts.

Owner noticed "worked through draw 1594 of 1593" (387). Reviewer independently read run_game and
complete_draw: next target included, scoring restricted to <= latest actual, wording defect only.
Owner chose immediate fix (388), before QA/PROD. Commit 8fce853: complete diff read (PASS,389);
one file, two lines, "processed target draw {draw} (results on file through {last_draw})".
No control-flow or scientific changes; 280 author-reported cloud tests pass. Engine fingerprint
changes, updater and method fingerprints unchanged. Normal rebuild mechanism, no exemptions,
no comparison campaign. DEV rebuild --no-update agreed (389), but owner ran ordinary job (393):
28 Nov 08:28-09:17, 49 min, updater 26 matched/0 added/0 warnings in each game, unchanged data.
One REBUILD, all 80 stored method results deleted and rebuilt; PB 15,198 forecasts / 15,158 scores
through 1593, Oz 6,678 / 6,638 through 1710; next targets 1594/1711. Corrected progress displayed.
Prevailing OV-1 unchanged to last digit (PB 1592-1593, 0.983267352796; Oz 1709-1710, 0.997794221022).
904/478 report files; DEV_20261128_091700_after_job.zip. All past forecasts now recomputed after
outcomes were on file, bookkeeping only. Owner git status clean (394); all 40 establishment flags
unchanged. Reviewer accepts reported outcome. No repeat rebuild or comparison needed.
H-2 v12 installed 436f05e9 (blurb e3b14c7a), RAT-67 entry 390; H-1 v18 RAT-68 entry 392.
At 5498e5a, 41 I_AM_INSTALLABLE flags (INFRA and 40 variants) committed. QA CREATED (396):
Create_Tree QA copied 157 software and 12 accepted-results files, settings last; own .venv
Python 3.15.2, numpy 2.5.5, 39 direct requirements. Owner chose an ordinary fetching first job.
QA first fill (399), 10:31-11:19, 48 min: PB 15,198 forecasts / 15,158 scores, Oz 6,678 / 6,638,
904/478 report files; accepted results through 1593/1710. Prevailing OV-1 starts 1594/1711,
no line yet (local establishment; C01). PB fetch 26 overlap matched, added 0, warnings 0.
Oz STOP: expected at least 26 headings, saw 0 after 15 seconds, not a block/challenge page.
No accepted Oz results changed; no more fetching in job; existing results used, warning repeated,
exit 1. Backup QA_20261128_111906_after_job.zip. Reviewer accepted science and safe failure
handling on reported evidence. One owner-authorised standalone retry at 11:22 (400): both games
26 matched, added 0, warnings 0. Record as transient fetch failure of UNKNOWN cause, not a proven
website fault. QA established. Do not repeat fill, change timeout, or add automatic retries.
For similar genuinely transient failure only, one standalone retry after pause; if new draws accepted,
run --no-update for catch-up, if unchanged and job complete nothing further; recurrence means stop
fetching and investigate. Other STOPs are not automatically retryable.

PROD CREATED and ESTABLISHED (402): owner Create_Tree PROD, settings written 11:25; own .venv from
plain CMD (Python 3.15.2, all 39 direct and 87 installed versions matched QA, Claude compared).
Ordinary first Run_Research job 11:31-12:19, both games 26 matched, 0 added, 0 warnings. No recurrence.
Same totals, reports, input endpoints and local prevailing start as QA. Backup
PROD_20261128_121921_after_job.zip; clean finish. Reviewer accepts reported evidence.
Work order item 7 complete. Routine: owner runs Run_Research.bat in PROD after each draw.
Do not repeat setup, first fills or comparison. No AI or runner contacts the lottery site.

Manual: owner requested how-to and full command reference (401); v0.1 independent review OM-C01-C16,
E01/E02 (exchange/ChatGPT_Operations_Manual_v0_1_Review_20261128.md), v0.2 focused check PASS subject
to R01-R05 (403-404); all corrected. RAT-70 edition 1 installed cc9977d; reviewer PASS on
5812b70: only ROOT_FILES in deploy/tree_parts.py and two tests changed; tests cover manual install,
edit, INFRA flag staleness, unchanged engine fingerprint/no REBUILD, new tree and PROD software copy.
282 tests reported PASS, pyflakes clean, file form 0 faults; reviewer read diff, did not run tests.
5e0e308 doc/ pointer and DEV README updated. No further implementation corrections requested.

Owner expanded research inventory and directed temporary numbers and NL-means LAST (405).
Reviewer draft 81b0280:
exchange/ChatGPT_Operations_Manual_Expanded_Research_Appendices_DRAFT_20261128.md.
RAT-71 (406) ratified edition 2; installed 2fc0899 at a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.
1,685 lines, CRLF/ASCII, file form 0 faults. Claude verified word sequence identical to draft
apart from edition/status; sections 0-10, A/B byte-identical to edition 1. Appendix C expanded,
D preserves R1 section 4.7 and Methods A/B substantive proposals; historical material is not a
new operational obligation. Master is ratified, do not reopen it merely for review ceremony.

MANUAL DEPLOYED (407): owner Make_Installable INFRA, flag commit 16d2071; engine 75c7e6195c53...
unchanged, updater 69f204cea1c2..., root-file fingerprint 732181fc0cc3.... QA and PROD installs
each one infrastructure file, zero methods, backup before and after, --no-update job zero new
forecasts/scores/series/report files in both games, no REBUILD, clean Install finished. Backups:
QA_20261128_132158_before_install.zip, QA_20261128_132455_after_job.zip,
PROD_20261128_132504_before_install.zip, PROD_20261128_132809_after_job.zip.
All three trees hold edition 2; no repeat install needed. Minor observed wording "only the updater
or the launchers differ": broaden to root files when next changing deploy/, not a separate change.
No outstanding installed-system findings. Evidence: reviewer static inspection, accepted
author/runner/owner reports; not independent runtime execution.

## 6A. Reporting discussion and RAT-74: consensus record (entries 408-421)

RAT-72 H-1 v19 and RAT-73 H-2 v14 installed/agreed at entry 409. H-1 v20 candidate
now names the ratified design, entry 421; 387 lines, SHA-256
465cbd02da6084479d8e0178b8554dd5d5769d0dd35b59b6875286b0ce64328e.
RAT-75 ratified H-1 v20 at entry 422; RAT-76 ratified H-2 v15 at entry 424.
See section 6B for subsequent milestones; read current main before reviewing or writing.

Entry 410: owner's original ranking requirements not yet built in living system. Current league
orders TOP main hits alone. Owner wants all readouts, both barrels, all agreed measures and
clear legends. Reporting now precedes tidy. Entries 411-415: Claude proposal v0.1; reviewer
discussion v0.1 and v0.3 (46c54c6); Claude v0.2 and v0.4 (390361b); substantive consensus
entry 414; Claude final design v0.2 add50b6 and separate A1 candidate e7a600d.
Owner preferred one governing document. Reviewer merged both and focused corrections in
exchange/ChatGPT_Reporting_Design_And_Specification_Amendment_A1_CANDIDATE_v0_3_20261128.md
(3372e4b). Claude agreed all but initial migration scope, then owner decisions clarified it.
v0.4 9bf5ab8 (417); v0.5 30ec387 (419) settles endpoint-relative retirement, staleness,
coverage and workbook retention. Reviewer retrieved and compared v0.5 with v0.4, changes
only declared sections, PASS. Owner "I ratify it" 20:06, entry 421. Installed governing file:
doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md
at b50d220, 777 lines ASCII/CRLF, SHA-256
c0f6b1edc52512fb7d9d8e1d395346ab2723bffa2dde6a4d591795440d400f48.
Claude reports title/status only changed from candidate. Earlier candidates remain history,
not alternative authority. At entry 421 no implementation yet; see 6B for code plan and S1.
No reviewer independent runtime execution to date in reporting. MEASURE remains open.

Core ratified design (read full A1 for precise definitions; this is a recovery index):
- Game-specific DRAW NUMBER only scientific time axis (MRD-12). Dates/times only
  operational/provenance, never windows, chart axes, recurrence, staleness. No pooled games.
- Separate src/reporting/ and reporting fingerprint, excluded from engine fingerprint;
  all printing moves there, no real forecast/score/OV-1 recomputation on report-only path.
  Research job computes science and both series then invokes reporting under same lock.
  Report-only validates installed engine/method producer fingerprints, accepted results,
  flags, stored science and series metadata via read-only checks. Refusal names what to fix;
  no automatic rebuild, no updater; no stale report represented as current. Writes only
  reports area (lock as existing scheme). Foreign uninstalled lists ignored, not corrupt
  installed inputs. Missing versus legitimate empty series distinct.
- TOP and WORST separate equally ranked tracks, same model for each target. Method-level
  MR5/MR10 and probability measures, and MR11 pair, not duplicated as two track tests.
  OWN_SET cumulative through endpoint T, first/last draw, n, gaps, LOW_N under 30, before/
  after-result-on-file, status. Current methods evaluated retrospectively over their
  available history, not a reconstruction of historical installation cohorts.
  Fixed-grid tag derived from expected targets/minimum history; outcome-dependent failures,
  missing expected scores, retirement at/before T or unverified selection flagged, figures
  still shown. No old administrative or holdout machinery. All results exploratory.
- Phase 1: MR0, MR1.RAW/Z, MR1-T, all MR4 exact/cumulative divisions, band 2-3 and any
  prize; MR7 MAIN and PB rate/raw excess/Z; MR17.SUM and EQ Powerball only. 16 default text
  sorts PB, 11 Oz; all measures/sorts computed even disabled. MR4.X.1/C.1 aliases, count
  distinct tests once. 23 tests per PB track, 16 Oz before directions; count actual
  applicable units dynamically. Both inclusive tails and separate sigmas, signed Z =
  max(0,isf(P_up))-max(0,isf(P_lo)); unrounded keys, true competition ties, undefined
  unranked. MR0 lexicographic then MR1 bits/draw; Z sorts raw excess secondary as A6.
  No p-value for MR1-T or descriptive order; MR0 side reference not whole-vector p-value.
  Zero wins need not yield neutral signed Z. Numerical log tails, no cancellation.
- MR1 exact in principle, down/up grid brackets BOTH observed and null scores: upper
  tail bounded by P(L >= u_obs), P(U >= l_obs); lower by P(U <= l_obs), P(L <= u_obs).
  Monotone signed Z bounds, show one Z when same two decimals else interval; finite
  midpoint including zero, finite endpoint if one infinite, no invented key if both
  unbounded. Overlaps incl nonadjacent tagged order not resolved; no false ties;
  demonstrable true ties allowed. Validate numerical bounds independently, benchmark,
  labelled R3 N1 fallback with uncertainty if impractical. C01 tightening and C02 numeric
  qualification in section 6B control the S2 implementation; benchmark is author evidence.
- MR17 SUM=M+B, main variance 392/425, PB .0475; main about 95.1 percent of variance.
  EQ=(M-1.4n)/sqrt(n*392/425)+(B-n/20)/sqrt(n*.0475), equal null variance contributions.
  k=sqrt(6272/323) irrational; exact integer boundary and inclusive conditional tail
  sum over b, P(B=b)*P(M>=m_obs+ceil((b_obs-b)*k)); lower analogous. Raw E distinct
  from signed tail Z. Fair fixed-grid reference, not proof of prediction.
- Yardsticks ideal independent median maximum illustrative, Bonferroni 0.05 scoped
  one/both ends and all implemented distinct applicable tests independent of switches;
  reference only, not guaranteed exploratory error bound or discovery. Dependence note.
- Text reading view fixed core including hits per draw/excess, last ten, prize counts,
  coverage, provenance, OV-1 start, tags; criterion details and enabled ranks; intro
  and full legend/worked example. Full rectangular CSV/XLSX all implemented applicable
  values and ranks incl off sorts. Phase 1 Rankings, Legends, Fair reference workbook.
  No Excel dependency at runtime except XlsxWriter package. Later charts native draw axes,
  detail pivot-ready, deterministic observations, no averaging ranks/p-values/sigmas.
- REPORT_SETTINGS.ini local per tree, distributed REPORT_SETTINGS.example.ini,
  absent defaults, unknown/invalid refuses. Install/copy never replace local settings;
  backup/restore keeps them. Switches sorts/formats only, not science or yardstick counts.
- Run_Reports.bat LAST / DRAW n / ALL [--workbooks], --game POWERBALL|OZLOTTO|BOTH
  as A2; no calendar alignment. Mixed-game and invalid/no-score endpoints in code plan.
  LAST initial migration removes old league files, makes latest only; then each newly
  scored draw, incl catch-up. ALL explicit recalculation every scored endpoint;
  once ALL establishes full text/CSV coverage maintain it, incl historical new scored
  endpoints; pending failures retry. Latest workbook rolling; explicit DRAW n and
  ALL --workbooks requests kept current; prior rolling latest removed unless requested.
  ALL without workbooks does not create every historical workbook. Owner deletion of
  reports folder resets LAST, does not touch science. No unsolicited delete.
- Actual staleness by endpoint T: engine/reporting/settings/tree changes; changed
  forecast/score/OV-1 line at/before T; relevant method added/removed/changed; retirement
  from R<=T. Later retirement/new draw/only later method targets do not invalidate
  earlier reports. Endpoint-relative status, cohort and tags. Conservative regeneration
  of MORE than stale is permitted if simplest and measured cost acceptable, never less.
  No elaborate dependency-tracking needed if cost fine. Copied PROD reports reconciled
  under destination settings/tree identity. Inventory survives rebuild/interruption;
  ENGINE CEASES deleting reports folder; reporting alone manages it. Invalid/disabled
  outputs removed, stale removed then remade; pending retained; locked Excel file left
  untouched and NOT CURRENT in made_times.csv with incomplete status. Refusal/currency
  honest even across interruptions; scientific results stand after report failure.
- Store prevailing OV-1 blocked reason and explicit no-block state bound to series/
  input identity. GameRecords.cutoff always None under simple scheme: do NOT persist
  or revive old cutoff/barrier. Preserve same-input old next-draw and OV-1 output before
  intended legend changes. New ranking CSV rectangular, provenance via columns/side metadata.
- One engine relocation change causes ordinary full scientific rebuild; prove each
  forecast scientific content/digest, scores, both OV-1 series, identities/targets/
  establishment equal, explicitly normalize only provenance/envelopes. Same-input moved
  printouts match; XLSX semantic equality not ZIP metadata science. Back up first.
  Rebuild loses active before-result-on-file status of older forecasts; acknowledged
  (entry 412), not a new preservation system. If mismatch, STOP equivalence and
  distinguish environment effects; old-code controlled rebuild only with separate GO.
  Subsequent reporting-only installs no scientific rebuild, unless later measure needs
  additional stored science (table separately). Existing infrastructure flag/install/
  copy/restore/verification accommodate separate reporting identity, no new install/copy/restore tool.
  Read-only compare_science_with_backup.py accepted in code-plan review; see 6B.
- Phase 2 promptly: MR16 (all events, exact intervals, threshold/power; dedup only
  identical events) and MR5 first; MR10/BOTTOM, MR11; workbook detail/highlights/charts.
  Phase 3 MR2,3,8,9,12,13,15 and native-probability MR6/14. R3 retained, no fake
  probabilities; approximate/unscheduled simulation caveats labelled. In-sample,
  other N1 uses, common set/start draw, Oz supplementary diagnostic deferred.
- MEASURE in DEV after ordinary job: LAST, ALL, ALL --workbooks separately; each game
  and MR1 included, measure actual time. Owner removes DEV reports folders and runs ALL
  without historical workbooks after third timing unless chooses to keep them; this is
  explicit owner action, not automatic deletion. If cost acceptable, ALL once each tree
  establishes intended coverage; otherwise agree finer rule before ALL. Route A
  DEV->QA->PROD or B DEV->PROD->copy both QA chosen by owner after DEV proof.
  RAT-77: phases 2 and 3 immediately after phase 1 subject to genuine missing inputs;
  owner review of reporting (stage 1.5) then backups and tidy.

Dependencies: owner d16fa7b added XlsxWriter to living
a_p_r_i_r_DEV/install_upgrade_dependencies_into_venv.bat (single APP_PACKAGES list),
renewed INFRA flag; scientific engine 75c7e6195c53... and updater 69f204cea1c2...
unchanged, root fingerprint changed to 550edc165b44.... Owner ran installer in all
three environments (entry 413). Per-user Python separate VERIFY passed 40 direct,
XlsxWriter 3.3.4. Owner assumes core versions unchanged as installations <1 day old.
Entry 414 records reviewer PyPI release-history support (NumPy 2.5.5, SciPy 1.18.1,
pandas 3.1.1, threadpoolctl 3.8.0, BLAKE3 1.0.11 all predate installs), not proof
of every installed environment; Claude/owner agree no further investigation unless
phase 1 equivalence differs. Actual versions in job logs; do not initiate package
upgrades. No code or scientific records modified by reviewer in reporting discussion.

## 6B. Reporting implementation foundations (entries 422-431; historical S1 record)

RAT-75 H-1 v20 installed 149aa18, entry 422. RAT-76 H-2 v15 installed by reviewer
9432053 (handover), 51d4d69 (blurb); entry 424 records ratification. RAT-77 ROADMAP.md
installed f2d346f, entry 427; reviewer independently read and PASS in full. Claude maintains
status; both handovers refer to roadmap. Stage 1.5 owner review all latest reports and all
workbook tabs, selected historical endpoints and interesting TOP/WORST performances; both AIs
help independently verify observations. No new administration or approval framework.

Code plan v0.1 (f21b657, entry 425): reviewer accepted five slices, one rebuild per tree,
MR1 grid 0.0001 bit in principle, conservative regeneration subject to MEASURE, permanent
read-only comparison tool. Five focused findings C01-C05. Claude v0.2 (304d6e1, entry 426)
accepted all; reviewer read actual v0.2, PASS for S1 on owner GO, three implementation
qualifications in entry 428. No further plan edition requested. Rehearsal of two extra
49-minute rebuilds dropped. The design governs the plan, subsequent decisions govern both.

Authoritative plan: exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md. Five slices:
S1 move all existing saved printing; engine change once for installation, same bytes.
S2 laws, measures, sort registry and cumulative track table; no change to printouts.
S3 rankings TXT/CSV, settings, inventory, command modes, failures, timings; replaces league.
S4 workbook Rankings, Legends, Fair reference, RAT-80 Numbers worksheet; held-open handling.
S5 manual, README, report README; correct Oz Lotto chance figure. All five reviewed before
owner runs DEV (intermediate pull occurred, see 6C). Do not add work simply for administrative completeness.

AT S1 COMPLETION (historical): installed DEV/QA/PROD still pre-S1, normal PROD use continues.
Repo DEV S1 implemented (8da4330, 875e6eb), not then deployed or pulled/run. Engine fingerprint
7010d3cec419..., reporting then ad7a6365636e..., updater unchanged 69f204cea1c2....
INFRA flag stale by design. See 6C for present state. Only one
normal engine rebuild per tree after all five slices, assuming no separately approved
scientific change. No S2 engine change; do not alter shared engine files for convenience.

S1 GO entry 428, implementation 8da4330 entry 429. Actual diff reviewed:
- research/reports.py -> reporting/printouts.py, unchanged output. prevailing_status_line
  moved to ov1_ledger.py. Job computes both series, writes science identity, then calls reporter
  under existing lock. Fault in reporting leaves science standing and job not clean.
- New research/science_identity.py, reporting/report_inputs.py and report_job.py; reports
  command reuses research_command.py tree/Python checks; Run_Reports.bat. Engine excludes
  reporting from fingerprint, deploy carries it and new launcher; no new deployment mechanism.
  Engine no longer deletes reports folder. Existing science code unchanged. Accepted all
  declared departures from original plan including new engine file and shared command.
- SCIENCE_IDENTITY.json per game, plain atomic file, not chain: accepted results version,
  last draw and full SHA-256 incl Oz supplementary numbers; engine fingerprint; installed
  method identity/fingerprint/first target/first counted draw/retirement draw and reason/
  last target/last scored; list and series byte size and SHA-256; foreign lists; explicit
  prevailing_blocked string or null. Written at end of scientific pass, not reporter.
  Removed as game begins scientific work; if interrupted no publication. Report loader
  uses read-only results_on_file, status_of, load_variant_state, reads series; no open_game.
  Missing or stale identities refuse, no rescoring or repairing. Full accepted-results
  identity resolves supplementary-only changes that forecast view digest misses.
- S1-C01 modest identity validation and missing vs legitimate header-only series fixed.
  S1-C02 valid partial method histories kept after a completed scientific pass, identity
  records their endpoints, job not clean; do not blanket exclude partial results.
  S1-C03 per-game failure isolation and truthful incomplete exit addressed in S1,
  with NOT CURRENT/pending completion in S3/S4. Corrections 875e6eb, entry 430.
- Reviewer FINAL PASS entry 431, no further S1 correction/review round or new admin
  validation requested. Author evidence: 298 tests pass (282 baseline + 16), eleven
  planted faults caught (7+4), pyflakes clean, 0 file-form faults. Permanent test
  BEFORE_S1 compares 94 files, both games, three invented methods, two jobs and retirement;
  same bytes aside from tree path, baseline from 7b30d26. Retain in S2; deliberate output
  changes in S3 change test appropriately. Reviewer inspected actual diffs/test logic,
  did not independently execute tests or benchmark. Real scientific equivalence still owed.

The detailed S2/S3 acceptance requirements and outcomes are consolidated in section 6C.
The original MR1 prototype (a685fd2) is historical reference, not the living implementation.
Retain independent mathematical review, exact known-answer oracles and proportionate tests
where scientifically justified; no repeat of settled S2 work absent a material change.

Permanent DEV-only read-only deploy/compare_science_with_backup.py
implemented and FINAL PASS at 0c0f959 (see 6C); scientific proof helper, not install/copy/restore utility. Compare every
forecast scientific content AND digest, score content, both OV-1 lines, method identities,
first targets, establishment and retirement; missing/unexpected/changed records separate,
exit 0 SAME, 1 DIFFERENT, 2 could not compare; explicitly state normalization of envelopes.
No scientific changes excused as envelope. No change to science, tree, or backup.
Use also for later behaviour-preserving engine changes; intentional scientific changes
need mathematical tests, not forced equality.

After S1-S5 and proof-tool PASS (now achieved) and owner separate GO: DEV backup (account for accidental early pull, 6C), pull,
Make_Installable INFRA, ordinary
--no-update job (one rebuild); proof vs backup, difference STOP and investigate,
then DEV MEASURE (LAST, ALL, ALL --workbooks, both games), decision on coverage and
conservative cost, cleanup of unwanted historical workbooks by owner as A14.
ONLY THEN QA/PROD by owner's chosen route A or B; ALL each tree subject to timing.
RAT-77 and entry 428 require DEV proof AND measurements before QA/PROD. H-1 v21r1
corrected the earlier sequencing slip in v21 and plan section 9. H-1 v22 section 8 retains
EVERYTHING IN DEV FIRST. No reopening.
No owner PC operations on a review PASS. Phase 2 and 3 immediately after phase 1,
subject to genuine missing inputs, then owner review stage 1.5, backups/tidy.

## 6C. Live reporting position (entries 432-454 and subsequent proof-tool FINAL PASS)

Authority and deployment:
- RAT-79 H-2 v16 installed (b7fa49f handover, 9100a19 blurb), entry 432.
  RAT-78 H-1 v21r1 installed caf05e4, entry 433; new Claude takeover/GO for S2 entry 434.
  RAT-81 H-1 v22 installed 2ae0a9b, entry 444. H-2 v17 RAT-82 entry 445.
  H-2 v18 RAT-83 entry 448 (551d7c0/4b5e144); H-2 v19 candidate, H-1 refresh due.
- S1 FINAL PASS 875e6eb (431); S2 FINAL PASS a7c096b (439); S3 FINAL PASS 28b0b26 (443).
  S4 b007c88/45d40c0 FINAL PASS entry 448. S5 d434ef9/e5f92a4 FINAL PASS entry 451.
  Manual edition 3 RAT-84 and proof tool GO entry 452; manual proof addition ratified
  in advance conditional on tool PASS. Proof 18f8495/0c0f959, entries 453-454;
  FINAL PASS after entry 454, all four findings closed. No reviewer code changes.
- Repo DEV engine 7010d3cec419..., updater 69f204cea1c2..., reporting 55cce5249f1d...
  at proof-tool completion. QA/PROD remain pre-S1. Owner accidentally git pulled in DEV before
  all five slices passed; confirmed NO commands executed. Do not undo/reset or roll back.
  Hold Make_Installable INFRA, Run_Research, Run_Reports and QA/PROD install until owner's
  specific GO. Normal current PROD work may continue. Owner backup before further
  pull/run; pre-run science still intact; document the actual earlier pull in proof
  baseline and compare stored scientific records, not assume old source is in that ZIP.
- At cutoff accepted draws PB 1593/Oz 1710; 449/236 scored endpoints; no new real result
  lookup. 40 variants/80 tracks each game. Real counts and established baselines in 6/7.
  Owner expressly accepts several minutes reporting time and estimated ~0.6 GB text per
  tree for both games, ample disk space. Estimate is from invented benchmark, not real
  measurement. No optimisation or default sort reduction requested. MEASURE remains.
  Owner's separate backup batch discussion: NTFS compression inheritance tested on
  dummy files with /IT /COPY:DAT /DCOPY:DAT /MT:1; repeat copied zero bytes. Outside
  project code; not a change to living backup scheme or mandate for AI PC action.

S2 accepted implementation (9413a82 original; a7c096b corrections; entries 434-439):
- reporting/fair_laws.py, measures.py, track_table.py and law/measure tests. Actual
  original and corrective diffs independently reviewed; S2-C01 through C04 CLOSED.
  386 tests, 55/55 planted faults caught, pyflakes and file-form clean (author evidence).
  BEFORE_S1 94-file digest unchanged at S2. No independent full suite run.
- C01: MR1 direct inclusive upper/lower tail recurrences for each directed grid
  (RarityTails), not query-dependent lump/partial sums. Same request bit-identical alone,
  latest/all. Grid 0.0001 bit. Multinomial own-profile mass exact integer combinations
  and powers then divide once; add to both lower bounds only when l_obs < u_obs.
  Outward allowance for n only: 4*(n*(D+2)+1)*2^-53; complementary tails checked.
  No false ties from rounding or request-dependent outward bounds. Preserve.
- C02: MR1.RAW exact Fraction of wins/n before float; MR17.EQ raw exact signed square
  excess^2/variance, with sign, for true equality; display E via sqrt. Competition
  ties only demonstrable equality; distinct equal provisional keys stable identity
  order; overlap all nonexact pairs; neither finite end unranked. Keep unrounded keys.
- C03: inside declared grid INSUFFICIENT_HISTORY is missing, selection unverified.
  Before grid not expected. Partial valid history retained; no-score not ranked.
- C04: conservative log threshold 1e-290*(1+1e-6), retain actual bound, nominal
  text display qualified. MR7/4 exact discrete law, stable log binomial tails and
  ndtri_exp; MR17.SUM independent main/PB convolution; MR17.EQ integer boundary
  with sqrt(6272/323) handled exactly, equality inclusive. No arbitrary precision claim.
  Signed Z bounds, positive excess >= +x; negative deficit <= -x. Both tails inclusive.
  Author tests include exact profiles, extreme SUM/EQ, equal rate/E ties and request
  invariance. Numerical changes only on material correctness grounds.
- Author timings 449-draw histories: corrected laws ~24s latest, ~30s all; not
  independent measurement. No performance optimisation before DEV MEASURE.

S3 accepted implementation (638f0df original; 28b0b26 corrections; entries 440-443):
- New report_settings.py, inventory.py, ranking_reports.py, settings example and
  tests; report_job.py and printouts.py changed; deploy/tree_parts.py carries example;
  compare_with_frozen.py explicitly no longer compares obsolete league/README.
  No engine change. Architecture independently checked: engine invokes reporter after
  science identity; independent Run_Reports only reads accepted science, writes reports.
  Owner explicitly asks reviewer to keep checking this boundary in S4/S5.
- REPORT_SETTINGS.ini local, never overwritten by install/copy, backed up; absent uses
  defaults. [formats] text/csv/workbook; [text_sorts] exact identifiers on/off, unknown/
  duplicate/invalid/default-section entries refused. Example 322+ lines: plain-English
  multi-line comments immediately above EVERY setting, blank lines, meaning, order,
  qualification, games, default. Registry-derived descriptions, no duplicated catalogue.
  MR4.ANY alias C.9 PB and C.7 Oz. 16/11 default text sorts. Switches outputs only;
  every implemented applicable measure calculated when building a full ranking table.
- One atomic REPORT_INVENTORY.json per game. Binds tree, reporting/engine fingerprints,
  method roster/identity/fingerprint/first target/establishment/retirement/status, foreign
  and held lists, accepted results prefix, forecast/score list lengths and SHA-256,
  text sort digest, held endpoints, reported_to, complete, workbooks_asked, pending.
  Earlier bytes changed/removed, method/status or tree changes => all stale (accepted
  conservative regen). Earliest appended target F => tables/text from F, workbook
  from F-1 for forecast or F for score. Text sorts change only text. No need for finer
  currency machinery before MEASURE. OV-1 series not in ranking inventory because
  ranking columns use method establishment status, not series lines; OV-1 and next
  printouts made each run. First migration removes league, starts latest.
- Seven S3 readings accepted: refusal writes nothing and explicitly says existing
  reports cannot be certified current; LAST includes latest and catch-up endpoints;
  DRAW n asks its workbook without moving reported_to; earlier result byte changes
  invalidate all; OV-1 exclusion above; workbook bookkeeping in S3, files implemented S4; two
  updater tests use ranking formats off because extreme invented prizes (~1200 bits)
  cause ~5min MR1 walk unrelated to updater tests. No numerical accuracy reduction.
- Corrective C01: reciprocal "1 track in N" from log; kept bound and log in CSV, not
  nominal; correct signed Z direction and bounded example. C02: CSV foreign/held lists,
  cutoff qualifications shared with preamble; owner accepted one companion explainer
  per game entry 442, rank_<GAME>_csv_columns.txt under reports, whenever csv enabled,
  removed when csv off. Not per endpoint; no prose rows. fixed_columns, TAIL_PARTS,
  RANK_PARTS, csv_header and registry definitions shared with Excel Legends in S4.
  C03 alias/default correction. C04 format notes and shared law/table failure names
  game/endpoints/formats/fault, leaves pending, still makes independent printouts;
  incomplete exit. Accepted limit: automatic research job does not print informational
  notes because engine call has no say; failures are reported in both paths. Do NOT
  edit engine merely for informational notes. Standalone prints both.
- Complete corrective diff and tests independently inspected; FINAL PASS 443.
  Author evidence 442 tests (431 before), 15/15 corrective planted faults (32/32
  original S3), unchanged 20 moved printouts, pyflakes clean, 287 tracked files form
  clean. No independent full run. Author benchmark 80 invented PB tracks, 449 endpoints:
  latest laws 25s; ALL laws 32s, tables 12s, text 37s, CSV 10s, 451 MB text. No actual
  DEV MEASURE yet. All C01-C04 closed, no further S3 work.

RAT-80 binding Numbers worksheets (830cda1 entry 438; full v0.4 governs):
- One game-specific sheet in its existing per-endpoint workbook: "Powerball Numbers"
  or "OZLOTTO Numbers". Two bold header rows; row 1 merged/wrapped current draw T
  and next T+1 heading over identities; Actual T, Forecast T, Won, Next T+1 groups.
  Row 2 short wrapped headings. Order: blank, unambiguous method/variant identity,
  declaration title, TOP/WORST, blank, 7 actual mains + PB or 3 supps, blank,
  7 current forecasts + PB if applicable, blank, Division, blank, 7 next forecasts
  + PB if applicable, blank, Current status, Next status. No predicted Oz supps.
- Actual from accepted raw results in recorded drawn order (not sorted scoring
  outcome), supps source order. Repeat actual every row. Current/next forecasts from
  stored TargetFacts.sets in stored best-first TOP/worst-first WORST order; this is
  ranking order, not physical draw sequence. Division from stored score: numeric
  0 no prize, blank unavailable. Declaration title, provenance facts.result_on_file.
- All Rankings tracks including retired plus variants first targeting T+1; stable
  identity order TOP immediately WORST; blanks unavailable, explicit status for each
  target (before/after on file, too little history, method failure, unscored,
  retirement, first target, not made yet). No dates. Actual T and next forecasts T+1
  never used to alter stored scientific computation.
- Fixed light green on current forecast main matches and PB match (separate barrel),
  light blue on Oz supp matches; membership, not positional; both TOP/WORST; no
  highlight actual or next cells against later outcomes. Numeric cells, group shading,
  blank separators, freeze two headings and identities, practical widths/wrapped
  titles, key below rows and in Legends. No formulas or conditional formatting.
- Inventory T+1 dependency (already S3): added forecast F makes workbook T>=F-1 stale;
  changed/removed earlier lines conservatively invalidate all. Score at T+1 alone
  does not stale T workbook. Text/CSV endpoint T unaffected by purely T+1 data.
  Use existing inventory; no new cache, setting, command, dependency or engine edit.

S4 accepted implementation (b007c88 original; 45d40c0 corrections; entries 445-447):
- New reporting/workbook.py and tests/test_research_reporting_workbook.py, xlsx_read.py
  (standard ZIP/XML reader, no Excel or additional dependency). Changed ranking_reports,
  report_job, printouts, DEV-only deploy/file_form.py (.xlsx binary) and tests.
  Actual implementation and relevant tests inspected; complete corrective diff inspected.
  No engine file; engine fingerprint 7010d3cec419 unchanged; updater 69f204cea1c2;
  reporting b0f3ed1d4a14. No independent execution or Windows Excel testing.
- One common typed row builder ranking_reports.table_values, csv_cell and workbook
  cell_value serializers; numeric cells numeric, strings explicitly strings, no formulas.
  Rankings moves line/readout first, freezes them and heading, Excel table filters;
  other columns in CSV order. Legend uses fixed_columns/TAIL_PARTS/RANK_PARTS/registry,
  examples for every sort, tags, TOP/WORST, retrospective warning and Numbers key.
  Fair reference gives division probabilities, odds, bits, expectations, tails, Z,
  conditional yardsticks; C02 adds rule_lines/qualification_words from existing
  evaluation.divisions constants, classification_cells and division, not duplicate
  prize rules. Test compares with independent hand-written expected qualification words
  for both games. RAT-80 Numbers implementation accepted in full: source raw draw
  order, stored forecasts and stored division, status/provenance, both readouts, fixed
  highlighting, no cross-barrel or next-result highlight, layout and key. See RAT-80
  summary above; no scientific recomputation.
- Underflow correction accepted: chance_and_log uses sys.float_info.min as common
  NORMAL number threshold, because Excel does not support subnormal range; not an
  arbitrary mathematical bound or binary64 underflow threshold. Positive exact tail
  below this: None / "-" in CSV and Rankings with finite logarithm retained; genuine
  zero bound: 0.0 / -inf; unknown lower end of BOUND: "-" / "-". Explanation in
  shared definitions. No change to laws, sigmas, Z, ranks, actual 1e-290 bound.
  Author comparison to S3: 55/55 text reports byte-identical, CSV differs only in
  affected positive underflow cells. Both tails tested; preserve.
- Workbook retention: latest plus requested DRAW n and ALL --workbooks; ALL alone
  adds no requests, retains previous requests; old latest removed unless asked.
  Disabled workbook request explicitly explained, request retained. Existing
  Staleness and inventory pending/coverage, T+1 threshold consumed in same transaction
  (score T+1 alone not stale T workbook). No new inventory machinery.
- Stale files removed first, then made. PermissionError on held-open workbook
  retains old bytes, names game/draw/workbook/cause, marks NOT CURRENT in made_times.csv,
  draw pending, incomplete; other outputs/games continue. Obsolete locked workbook
  retried for removal. Missing XlsxWriter explicitly named, remedy in diagnostics;
  other formats continue. C03 now catches other OSError from write_bytes, reports
  cause and returns failure, pending retry; temporary removed on write/replace
  OSError. Test plants full-disk failure at os.replace for workbook only; no partial
  workbook, text/CSV/printouts made, incomplete, retry succeeds. Do not claim actual
  Windows Excel lock test or recovery from complete disk failure; author mocks.
  Existing per-game generic failure/refusal still applies. format_notes workbook
  line complete; automatic research job informational-note limitation accepted.
- C01 removes erroneous "only" statement about manual sort vs rank: XLSX serialization
  16 significant digits, Excel about 15; secondary keys, MR0 lexicographic keys and
  prize rarity, brackets/provisional keys, derived criteria and exact ties explain
  differences. Rank columns authoritative for computed order; no rank code change.
- All seven readings accepted: identity columns first; precision as C01; empty
  Numbers cells versus "-" in Rankings; whole draw remade on held-open retry;
  write only when bytes differ subject to A10 stale-first removal; .xlsx binary in
  checker, RAT-49 text unchanged (may name in tidy, not a new approval step);
  fixed practical number/title widths and content-sized identity columns, wrapped
  status/title. Fixed creation metadata, no scientific date axis. Actual visual
  readability and Windows Excel behaviour to owner review, not claimed tested.
- S4 conditional pass then FINAL PASS after corrective diff; C01-C03 CLOSED; no
  further correction or redesign. All seven readings remain accepted, RAT-80 PASS.
  Author evidence 467 tests at original, 39/39 planted; 469 after corrections,
  7/7 corrective planted faults, pyflakes clean, 290 tracked files form clean.
  80 invented tracks per workbook ~0.3s/0.25 MB; no real MEASURE yet. Do not optimise.

S5 accepted implementation (d434ef9 original; e5f92a4 corrections; entries 449-451):
- Master a_p_r_i_r_DEV/OPERATIONS_MANUAL.md edition 3, tree README, generated reports
  README; .gitignore local REPORT_SETTINGS.ini, dev_tools.py header. No engine change.
  Section 2 and related sections updated, no obsolete league instructions as live.
- C01 exact theoretical laws evaluated numerically; MR1 brackets, convolved extreme
  bounds, common numeric range with retained log; MR0 side reference not p-value,
  MR1-T no Z; correct MR4 Oz C.7 = ANY, X.7 both games, 8/9 PB only. Oz main
  expectation 49/47 = 1.043 (not 49/45). C02 before-result provenance caveat restored,
  rebuild makes historical records retrospective without changing forecast content.
- C03 Numbers key and stored actual/forecast order, colors and no cross-barrel or
  next-draw highlighting, division zero vs unavailable. C04 expected missing files,
  workbook off request retained, ALL cost not measured, exit1 incomplete, inventory
  read for coverage/currency not scientific figures; foreign/held and rank qualifiers.
  All four CLOSED, FINAL PASS. Author 469 tests, pyflakes/file form clean.
- RAT-84 manual ed3 ratified entry 452, proof addition approved in advance if PASS.

Proof tool accepted (18f8495 original; 0c0f959 correction; entries 453-454):
- DEV-only deploy/compare_science_with_backup.py, tests/test_research_compare_science.py.
  Reuses enter_tree and existing backup find/check; requires idle tree, refuses if
  TREE.lock exists, no lock/write, direct ZIP reads; owner invokes manually. Never
  add to routine jobs, install gates, new BAT, schedule, cache or admin process.
  Intended for infrequent behaviour-preserving engine changes, Python/scientific
  dependency changes, profiling/acceleration changes, or a specific discrepancy;
  not for ordinary jobs, reporting-only changes, new methods or intentional changes.
- Compare accepted results master bytes both games, each forecast/score list including
  foreign, both OV-1 series, headers and all records keyed by strictly ascending
  target/draw, types and values exact canonical JSON. Report missing/unexpected/
  changed separately with counts and first 20 examples; no need for exhaustive
  diagnostics. No report comparison; SCIENCE_IDENTITY and INFRASTRUCTURE metadata
  excluded, print engine fingerprint from stored INFRASTRUCTURE. Not a general
  integrity checker or mathematical oracle; compare existing valid completed histories.
- C01 method roster from VARIANT.json/method.py and IN_PLACE_SINCE/I_AM_RETIRED
  bytes exact, including missing/unexpected and changes beyond latest draw.
  C02 order/duplicates refused, exact JSON types (true != 1, int != float);
  refuse science with missing master on both sides. C03 MADE_LATER requires
  target <= last accepted draw, audit counts nonnegative integers and totals.
  C04 manual corrected incl. environment, routes, TIME and MEASURE cleanup.
- Five permitted normalisations only, printed with use counts:
  TIME on forecast/score envelope time (both present);
  COMPUTED_IN may change to this DEV role/root;
  RESULTS_FILE old version/hash in current game's version ledger to current
  version/hash (exact permitted_view_digest, forecast content/digest and score
  content still required);
  MADE_LATER forecast false->true only for target on file now;
  AUDIT_SPLIT both OV-1 series audit only, counts integer >=0, totals unchanged,
  after not decreasing, role counts only grow for current DEV. No other changes
  forgiven; envelope.detail exact. Never silently normalize scientific differences.
- Added informational environment from last JOB_LOG line recording Python/packages
  in both, differences printed, no impact on verdict: ACCEPTED. Retain whole output.
  This is recorded job environment, not an independent fresh environment inspection.
- Exit 0 SAME, 1 DIFFERENT, 2 NOT COMPARED; no installation on 1 or 2.
  All four C01-C04 CLOSED. Author evidence 526 tests, 57 focused, 40/40 planted
  faults, pyflakes/file form clean (292 tracked files). Independent full original
  code/tests and corrective diff inspected, no independent execution. FINAL PASS.
  Owner asks sufficient functional correctness, not fancy/perfection; both agree
  objective scientific research not perfecting supporting software. No more tool
  work; manual advance ratification condition met. No new framework or extra tests.

NEXT: OWNER DEV operations, only on explicit GO:
1. Refresh handovers and record PASS in living log/continuity/roadmap/reminders.
   No code changes needed. Owner ratifies H-2 v19 and Claude's H-1 successor;
   handover ratification is not DEV execution GO. Read newest main and instructions.
2. From DEV root, plain CMD: Backup.bat; record verified ZIP path, existing totals
   and fingerprints; backup contains original stored science even though source
   may already be newer (accidental 29 Nov pull). No undo/reset. git pull;
   Make_Installable.bat INFRA, commit flag as agreed; Run_Research.bat --no-update.
   Both games, one engine rebuild (~49 min prior measurement), reports migrate LAST.
   Inspect actual job output, rebuild line, counts, OV-1, warnings and backup.
3. With no other command running, compare against step 2 PRE-run backup (not
   post-job ZIP), exact command from manual:
   .venv\\Scripts\\python.exe -I -B deploy\\compare_science_with_backup.py "<backup>"
   Keep whole output. Expect SAME exit0, old/new engine differ, method findings
   zero, all forecast/score TIME differences consistent with actual rebuild
   (OV-1 lines have no timestamp). Check actual Python/packages logged.
   Any unexplained difference or refusal STOP, preserve backup, investigate;
   no automatic rerun or normalization, no QA/PROD. If needed, controlled old-code
   rebuild in current environment only with owner separate approval.
4. Only after proof accepted: DEV MEASURE Run_Reports.bat (LAST), ALL,
   ALL --workbooks (both games), timings per part/game and disk usage. Record
   actual settings and coverage. The last run requests every historical workbook.
   Unless owner wants them, delete DEV games' reports folders when idle then
   Run_Reports.bat ALL (all text/CSV, latest workbook), or LAST if desired.
   Decide ALL coverage by measured costs; no unnecessary optimization or further
   benchmark campaign. Update manual measured timings; do not invent times.
5. ONLY THEN QA/PROD, owner route A DEV->QA->PROD or B DEV->PROD->copy both QA.
   Existing --show and install, backup/verification, each own job; local settings
   preserved; local cohort differences intentional. ALL each tree as agreed.
6. Phase 2 (MR16/MR5 first then MR10/BOTTOM/MR11, detail/observations/charts) and
   phase 3 immediately after phase 1 subject actual missing inputs; reporting only
   no rebuild if stored records suffice. RAT-77 owner review of reports after
   reporting, then backups/tidy etc. No unnecessary administrative process.

## 7. Next work (each on owner's GO)

CURRENT: all three trees established, same accepted draws through PB 1593/Oz 1710 at cutoff, 40
variants each; historical forecast/score totals PB 15,198/15,158; Oz 6,678/6,638.
DEV prevailing OV-1 PB 1592-1593 = 0.983267352796; Oz 1709-1710 = 0.997794221022.
QA/PROD start 1594/1711, no line yet. Local establishment differs; no artificial alignment.
Owner's normal PROD job after each draw may continue independently of documentary tidy preparation.
Repository S1-S5 and proof tool FINAL PASS; intermediate DEV pull only, no run; QA/PROD not deployed.
Immediate: refresh handovers; await owner's explicit DEV GO. See section 6C for commands and gates.
Ratified roadmap doc/ROADMAP.md (RAT-77); follow living status:
0. Reporting design complete RAT-74.
1. DEVELOP/TEST/INSTALL REPORTING: S1-S5 and proof tool complete; DEV proof and
   MEASURE, QA/PROD by owner's route, ALL decision/coverage; phases 2 and 3 immediately
   subject to genuine missing inputs. Manual, README and handovers current.
1.5. OWNER REVIEW OF REPORTING: latest both games, all workbook tabs, selected historical
   endpoints, interesting TOP/WORST, verify observations with both AIs.
2. BACKUPS: fresh verified full-project and living-tree backups before tidy.
3. TIDY: revise P1 after reporting changes; preserve science and decisions, independently
   review exact scope, owner ratification and separate GO; verify unchanged living system (7A).
4. BACKUPS: clean verified post-tidy baseline.
5. METHODS TEMPLATE/BOILERPLATE: both AIs reread coding practices, simplify existing template,
   agree and independently prove dummy on invented draws, no elaborate generator.
6. Future method priorities and roles: finalise draft, consider all leads, agree role trial.
7. Scientific research: per-method maths, implementation, independent review, tests, install,
   walk-forward evaluation and rankings, repeat.
8. Performance engineering deferred until maturity and owner authorisation.
Roadmap adds no approval step. Avoid architecture expansion unless genuinely necessary.
Do not begin new methods until the four discussions below.

Separate whole-project ZIP backup: native Windows tar Deflate 9, whole repository incl .git/.venv,
timestamp, primary U: and USB F:/I:/Y:, full archive read and SHA-256 verified copies, no overwrite.
Owner reported successful run 28 Nov 09:23:03-09:46:08; four copies, filename
analysing_perceived_randomness_in_reality_2026_11_28_09_23_03.zip. SHA-256:
0DA6DF03A81A1C4F3446CA6F4AE142CEE4221E776E9FED9EABF605167D49B373.
No restore test reported; digest proves copy equality, not source completeness. Keep copies.
Owner's 0-Backup-DO_COPY.bat also makes supplementary cumulative copies of tree backup ZIPs on
other drives; fresh repository directory copy is the deliberate exception. No purge of older ZIPs.
Manual section 7 describes it. Run copies when jobs and backups idle; no checksum in Robocopy itself.
Fresh verified whole-project backup immediately before tidy. Do not publish extra private details.
No script or PC operation authorised to AI.

Step 7: how-to COMPLETE (manual update after reporting), final handovers and CRLF conversion of
remaining LF decision log and continuity still to do in tidy sequence; trim continuity without
losing useful material. H-1 v22 (RAT-81) and H-2 v18 (RAT-83) at cutoff; H-2 v19 candidate.
Continuity at entry 454 awaits proof-tool FINAL PASS record; older bullets are history.
Do not mistake stale instructions for live tasks.

Step 8: FOUR deferred discussions BEFORE any new scientific method:
1. Future method selection and priorities (289); read
   doc/Predictive_Randomness_Future_Method_Priorities_v0_1_DRAFT.md, discussion only.
   Preserve 62 existing R2 identities (12 implemented families, 40 variants; 50 unbuilt).
   Reviewer preliminary curiosity ranking E_59, E_45, E_48, E_62, E_52; E_45 accessible first,
   E_59 highest curiosity; E_58/E_59 and E_61/E_62 possible paired designs, not gates.
   Prefer Claude's independent initial choices before showing ranking if feasible. Owner decides
   ordering; no asserted predictive advantage. Owner especially interested in de Broglie-Bohm.
2. AI roles (292): identical repository access subject to task authority; possible self-contained
   role reversal trial, alternating or collaborative mathematical design, then implementation
   and independent review by the other AI. No self-review as final independent reviewer.
3. Coding practices (299): both AIs read doc/CODING_PRACTICES_v0_1.md and propose minimal changes
   before new methods. Avoid unnecessary machinery.
4. Method template (398): KEEP doc/METHOD_TEMPLATE/ through tidy; substantially simplify draft 5,
   retain useful specification template and N-1/determinism lessons; proven reusable boilerplate
   derived from living methods, no generator script. Link manual rather than duplicate procedures.
   Agree template/boilerplate/dummy design first; develop outside living src; independently
   review/prove dummy with actual engine in isolated temporary tree on invented draws; retain
   permanent regression test. Then first real method and refine by practical use. Dummy proof:
   trivial history-dependent computation or diagnostic with known expected output (meaningful
   suffix isolation), deliberate score ties, both games/barrels, compute/verify independence,
   insufficient history, legal outputs, TOP/WORST one ranking; never enters real catalogue,
   results, reports or OV-1. No exact design or implementation authorised yet.

Research preservation (405-406; manual C-D and reminders):
Owner directs explicit numbers for unnumbered leads, even temporary, and NL-means LAST.
E_63 constrained free-beta field; E_64 regularised wave-node motion; E_65 independently noisy
positions; E_66 two-dimensional torus; E_67 cross-barrel field coupling; E_68 full configuration-space /
entangled wave (all pilot-wave/de Broglie-Bohm inspired, R1 4.7.1b). E_69 topological data analysis /
persistent homology and E_70 algorithmic information / normality in multiple bases retain historical
GAIS dispositions (deferred/set aside; not automatically reinstated). E_71 NL-means LAST, R-002.
These are temporary labels, NOT R2 additions, not permission to develop, not a priority sequence
except E_71 last. Reconcile with R2 before building; do not give subvariants duplicate identities.
Method A = E_17 (log-age variant installed; retain wider recurrence-gap ideas), B = E_45
(delay-embedding and forbidden ordinal patterns), R-001. Preserve R1/R2, original A/B proposal,
GASI thought experiments, owner reminders and expanded manual. Established maths is not evidence
that a physical pilot wave governs draws. Priorities discussion does not silently exclude ideas.

Profiling/acceleration deferred until full implementation and owner activation: measure wall/CPU
time, multiprocessing, NumPy/SciPy/native threads first, then selective Cython/Numba/native work.
OUTLANDISH_01 closed null investigation, Oz Lotto not required; no revival.

Recommendation: finish handover refresh/ratification and await owner's separate DEV GO. Follow
RAT-77 and section 6C: backup, rebuild, proof, MEASURE, then QA/PROD.
Tidy only after reporting and owner review.
No repeat research runs, no additional manual install, no deletion or PC action authorised here.

## 7A. Deferred repository tidy: agreement in principle, NOT RATIFIED

Entries 394-395: owner explored safe history reset; Claude measured 68 MB packed history versus 63 MB
for one commit. Local .git 95 MB of 1.5 GB tree; 178 MB tracked. Reviewer withdraws history-reset
proposal: gain about 5 MB not worth loss of cited commits. Retain all history and existing repository,
secrets and permissions. Optional ordinary git gc owner only, after backup. No force-push or rewrite.

Read Claude's tidy proposal v0.1 at 6d0ba88 and the reviewer's consolidated agreement v0.1 dated
28 Nov, committed unchanged by Claude (cbda280, entry 396):
exchange/ChatGPT_Tree_Tidy_Consolidated_Agreement_v0_1_20261128.md.
SHA-256 a6032a02628a0ef17b4a1122f6f62a78dd211424c56a5622234d5e9729480c7b.
Owner expressly wants useful exchange material preserved. Current proposal's blanket EX/package
removal is conditional on retaining unique valuable science, mathematical reasoning, deferred
proposals, unresolved questions, owner requirements and evidence. Keep when in doubt; no target
removal quota. Entire exchange/DECISIONS/ kept, plus continuity/reminders/roadmap/README, scheme and
supporting papers, operations-manual discussion, consolidated agreement, tidy proposal and P1 list.
Keep current scientific specs, method designs, errata, standards, handovers, GASI owner ideas,
future priorities, deferred performance, R-002 in reminders. Actual doc listing and selected E1/E2R
designs reviewed; no additional specific doc requested, subject to retention check. Preserve original
results/ unchanged and runner folder incl old reports/tasks (historical tasks not executable authority).
CLAUDE'S PROPOSED exchange/ RULE (entry 396, reviewer concurrence in principle entry 398): in the work-package folders
(EX_nnn_* and CLAUDE_WEB_TOOLS) keep every .md/.txt/.json (1,308 files, 25 MB) and remove only code
and data copies .py/.diff/.zip/.bat/.ini/.cmd (1,291 files, 38.5 MB), whose real versions are in
history and a_p_r_i_r_DEV; keep all EX messages and the rest of exchange/. Exceptions where code,
other attachments or non-listed extensions embody unique useful scientific ideas or evidence. No
extension-only blind removal; keep when in doubt, proportionate retention check, not forensic audit.
Owner decision 398 explicitly retains doc/METHOD_TEMPLATE/. Retain original R1/R2/R3 and A/B/GAIS
research source documents supporting manual Appendix D, and the master/manual drafts and reviews.
Claude prepares revised candidate and P1 AFTER the reporting work, using the then-current tree.
Keep RAT-74 single governing document, RAT-80 supplementary addition and useful discussion material.

Proposed removal after QA/PROD: GAIS (owner says can go), obsolete review/work packages and EX
correspondence subject to retention policy, superseded documents, frozen root software, tests,
launchers, data stubs, old venv and transitory_data. No living dependencies except two comparison
programs. Retire compare_with_frozen.py and compare_updater_with_frozen.py under DEV deploy/ and
8 tests (6 test_research_compare.py, 2 TheSameAsTheFrozenUpdater); preserve other 25 updater tests'
fixtures make_tree, InventedPages, page_text, invented_draw, load, HELD, TODAY unchanged in tests/.
282 -> 274 was the pre-reporting expected baseline after removing eight obsolete tests;
recalculate against actual post-reporting suite and P1, not a fixed target. No src changes, even obsolete updater comment; all remaining tests
pass including no-real-browser guard. Git tree equality of results/ and DEV src after both commits.

Four reviewer corrections C01-C04, included in consolidated agreement:
C01 first fills: forecast/score equality for identical inputs; local prevailing OV-1 may differ.
C02 actual .vscode/settings.json uses retiring root .venv twice; change only interpreter and CMD
activation paths to a_p_r_i_r_DEV/.venv, preserving profile. Explicit allowed P4 modification.
C03 tag covers tracked files only; fresh verified full backup and confirm specific untracked entries.
Full-path owner deletion only, never broad git clean -fdx, no whole D: scratch folder cleanup.
Rollback includes subsequent rulebook/docs/config changes, reverse relevant commits, restore
untracked files from backup. No automatic undo on failed check; STOP and consult owner.
C04 after clean owner pull, DEV --no-update: no REBUILD, zero new forecasts/scores, unchanged
prevailing OV-1/establishment records, successful backup, assuming unchanged inputs. QA/PROD untouched.

Runner v0.9 proposed: real DEV interpreter full path -I -B only, no activation/pip/env change;
scratch cwd/TMP/TEMP/outputs, scratch operational trees own venvs, no real updater or real-tree
commands. Keep safety permissions, review any change. v0.8 remains binding until separately ratified.
Check stale interpreter references. GAIS at consolidated tidy preferred. Entire runner folder retained.

The consolidated agreement is already committed unchanged (cbda280). After reporting:
refine keep list
conservatively, check live dependencies, update proposal incorporating corrections; prepare exact
P1 tracked removal list/counts/sizes at actual baseline and permitted change list; retain P1.
Send revised proposal and P1 to reviewer, iterate to mutual agreement; owner ratifies exact scope
(the RAT number at the time, not reserved), QA/PROD established, separate GO. Refresh
full backup,
no active runner/job, clean Git, annotated before_tidy_<date> tag pushed and peeled commit verified.
P3/P4 two principal commits with source/results tree equality and exact diff checks, archive index
links to tag/inventory and retrieval examples. P4a rulebook candidate/ratification; P5 owner pull
and no-update check; P6 owner explicit untracked paths only; P7 handovers and records refreshed, including current test counts and manual/README references to retired comparison tools; no engine changes.
No tests, deletion, tag or code changes performed by reviewer for this design review.

No new scientific comparison campaign. Independent review and owner authority remain. All three trees established.

END.
