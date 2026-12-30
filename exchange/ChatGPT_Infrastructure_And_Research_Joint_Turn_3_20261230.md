# Infrastructure and research | Reviewer joint turn 3 | 30 December 2026

## 1. Recommendation to the owner

I support the three homes and moving installer and deploy with the rest. Keep familiar commands, src,
DB and the owner's settings where they are. The manual should say where to look in DEV, in a release
and in a working tree. Keep one INFRA approval and a separate DB approval. Keep the administrative files
checked on installation and at ordinary startup without using their bytes to decide scientific reuse.

**Consensus on direction, further design needed on delivery and recovery.** The top-level option has
real costs beyond a few copy lines. Resolve T01-T07 below before asking the owner to approve a migration.
No live change, standalone R-064 rollout, DEV pull, proof, trial or release. Entries 1596-1598 stand.
Preserve R-064 and PCF in their present paused states. Avoid helper 1 during the pause. It pulls and flags.

I read turn 2 and the addendum at c6157c20, entries 1596-1598, and the code and helper masters cited below.
I also read the 2a1a9028 change and its evidence. Static review only. No program, test, data or live PC
inspection. Claude's counts are planning estimates. I have not established exhaustive caller counts.
The code references below use today's DEV layout. No dependence on the owner's memory of additional callers.

## 2. The map and why

| Home in DEV | In an installed tree | Purpose |
| --- | --- | --- |
| infrastructure/shared | same | settings, lock, package and installation records, part enumeration and clock |
| infrastructure/backup | same | backup selection, ZIP writing, backup messages |
| infrastructure/installer | absent | install and copy, packaged as installer plus start files in the release root |
| infrastructure/deploy | absent | DEV approval, release preparation, checks, SAME and support tools |
| src | same | research commands, engine, methods, evaluation, reporting, studies and updater |
| DB | separately delivered | optional DB software, analyses and the owner's free working area |

A release carries the first two under tree/infrastructure. Its own installer remains outside tree.
Separate the DEV path for the installer from the ZIP path. Keep the four start files at the ZIP root.
No new approval category and no new configuration location. Add a small map to the existing manual.

M01-M07 agreed. Shared means common administrative contracts. Do not split a domain module simply
because it has two callers. Keep shared independent of installer, deploy and optional DB at runtime.
Record remaining inward references. installed_record imports code_identity and variant_folders.
settings imports check_workers and default_workers lazily. tree_lock imports WorkersNotGone directly.
Preserve the same exception class across workers and lock cleanup. Two different imports of the same
file under different names can defeat an exception handler. Test an actual worker failure and lock retention.
Do not move scientific worker code just to tidy the dependency picture.

M08 keep method_status.py. It computes retirement boundaries from accepted results, plans both games
and writes/removes status (169-315). Research_job settles missing boundaries and drops affected history
(410-489). The domain is method eligibility. Receiver also applies statuses. Keep that common meaning.
M11 keep src/research_command.py and count it conservatively. It controls preflight, isolated loading,
lock handling and dispatch, including the old backup exception. Keep the command word and path for old
trees. If the owner wants all backup-specific logic together, leave the dispatch here and put the body
of backup_alone in backup. Preserve the ability to back up a damaged tree without importing the installer
or running the full installed-record check. Test with optional DB missing and with a damaged method.
M09 split. Retain the engine membership algorithm, marker read/write and reuse decision under research.
Move administration of the other parts and launcher list. Keep a single direction of imports to avoid
parts -> code_identity -> parts. Keep results/research/INFRASTRUCTURE and existing persisted field names.
M10 move the general clock once, including both release stages, DEV-only BATs, studies and DB clients.
Do not require DB to time an install. Do not silently change which commands emit timing.
S01-S05 stay, with caller changes. src/methods/_shared helpers also need an explicit row. See T02.
S06-S07 yes. Touching many tests is justified once if this gives one discoverable home and eliminates
ambiguity permanently. No simultaneous renaming of src, package redesign or gratuitous moves of AV,
the CPU tester, owner files or historical papers. S08-S11 otherwise agreed.

A study versus an experiment cannot be decided by execution time. Run_Research.bat:46-62 already calls
the studies and then DB/DB_BUILD_AND_RUN_AV.bat --if-needed. That BAT runs DB_BUILD BOTH and AV_RUN REAL
(16-19). AV also runs on demand. Use the component responsible for its inputs, outputs and delivery.
A reporting study belongs with reporting. An investigation using the optional DB facilities and companion
databases belongs in DB. Scheduling and scientific status are separate decisions. Keep today's DB/AV.
DB/experiments/PCF is a candidate for later, subject to PCF design. Its generated files go under the
external experiment root. No personal subfolder convention, automatic scheduling or new method implied.

## 3. Delivery findings and plan rows

### T01 | Do not mirror or delete the whole infrastructure parent (C02, C03, C12)

copying.py:689-708 deletes src whole, takes files_under from the staged source, copies selected root files
and keeps the source record with a copy annotation. A second rmtree of infrastructure would be too broad.
Example: a backup contains infrastructure/deploy or an unrelated file. A blind copy imports DEV tools or
destroys unrelated target content. The new parent has different ownership in DEV and installed trees.

Use the same explicit installed subtrees shared and backup for packaging, planning, comparison and copying.
Never traverse the parent as if every child were runtime. Reserve those two subtrees as managed code.
For unknown siblings leave unrelated files alone. Do not let unexpected code shadow imports. Show or
refuse a collision before change. Check links, blocked enumeration and file/folder conflicts on both ends.
Recognise an old backup by its validated software and record, never by a missing folder alone. Only then
remove obsolete managed runtime files when reverting. Never remove DEV tools on DATA into DEV.
A complete fallback backup is essential. Test SOFTWARE and BOTH, including fresh PROD, plus DATA into
both layouts. A backup ZIP holds more than a software copy is authorised to deliver.

planner.py:116-138 enumerates wanted paths and separately calculates gone paths from engine, updater and
reporting plus named retired root files. Adding wanted files alone strands obsolete ones. Apply both lists
and verify. Test a subsequent runtime-only release dropping a file, not just the first migration.
Installer plan and post-check must use the same membership. A change confined to runtime must make the
plan meaningful, trigger the pre-change backup and verification, and leave engine_differs false.

### T02 | One explicit part, complete chain (C01, C05, I07-I10)

Use a distinct key such as runtime for the installed administrative part. Preserve the terms INFRA
(approval) and engine (scientific reuse). Approve the exact runtime bytes and relative paths. Do not
combine with launchers or count DEV-only tools as runtime.

| Checkpoint | Present code to change or check |
| --- | --- |
| DEV root discovery | deploy/dev_command.py:30-33, db_definitions.py:42, tree_parts.py and compare_science_with_backup.py:78-80 |
| Approval | installer/layout.py:68,111-126,143-161, deploy/dev_tools.py and method_flags.installable_state |
| ZIP creation | deploy/release_tools.py:126-161 has both a literal member loop and a separate parts/fingerprint mapping |
| ZIP acceptance | installer/release_check.py:122,207,222-235 has exact keys, names, fresh fingerprints and flag check |
| Plan | deploy/tree_parts.py and installer/planner.py:116-138 each flatten named keys. Include gone paths too |
| Installed record | installed_record.py:41,51-58,73-79,93-120 and receiver.py:694-720 verify and write |
| Staged backup | copying.py:125-129,194-204,505-548,591-605,689-750. Check before change and verify afterwards |
| Scientific effect | research_job.py:249-295,992,1080, reporting/report_inputs.py, DB/system/db_build.py:234-250 |

Five runtime record keys including launchers, six release parts including root and installer. Today the
root approval covers documents too. The installed launcher check covers a different list including
requirements.txt. Keep that distinction. The sixth fingerprint must appear in the flag, its readers,
display, comparisons and tests. Mutate one runtime byte after approval, in the ZIP, and after install.
Prove refusal at each relevant boundary. Separately demonstrate that approved runtime-only changes leave
forecasts and scores intact. DB or reporting import edits may rebuild their own products.

The existing engine enumeration can stay, but the statement "all src except updater and reporting" is
incomplete. code_identity.py:61-75 also filters methods except _common and omits particular names.
The same _shared helper can legitimately belong to multiple method fingerprints. Test one delivery path,
all intended fingerprint memberships, no missing executable, no accidental double delivery. S04 needs
_shared/occurrence_counts_v1.py, polynomial_fits_v1.py, recurrence_gaps_v1.py and wave_fit_v1.py.
Use variant.fingerprint_lines to trace consumers. Keep verification of method discovery and worker
task imports. No universal "exactly one method" assertion.

### T03 | Read both generations without weakening the check (C01-C04)

I favour retaining INSTALLED-1 for genuine old records and writing a distinct INSTALLED-2 for a new
layout, each with its own exact key set. A five-key record with a missing runtime must fail. A four-key
record with the new engine must fail. Check the expected layout and fingerprints as well as the keys.
Splitting parsing from verification preserves last release and method information when repairing a
partially installed target. Do not lose the older-release warning by treating a repair as a fresh tree.
A backup restoring old software must return its old-compatible record. "Always write five" breaks it.
installed_record.differences currently indexes every PARTS key, so merely relaxing read_record fails.

An old installer does more than leave the new folder unused. The old reader rejects the new record,
receiver.find_target can set record=None, check_older:402-409 returns without an age check and the held
method list at 427 disappears. An old installer cannot be repaired by a new one. Do not recommend an old
unpacked release over a migrated tree. Document a tested rollback using a known pre-change backup and a
compatible recovery tool, including the whole-tree option. Test an interrupted upgrade and retry.
On SOFTWARE-only restore the engine marker may differ. BOTH can bring matching science and marker,
so recalculation is conditional. Do not describe every rollback as a forced rebuild.

### T04 | A valid main release can leave an incompatible DB behind (I05, I11)

This is my strongest new concern. DB is optional and independently approved. A sound release can omit
its project DB set. A backup can supply no usable DB set. An old DB left in place imports research.settings
and research.tree_lock at db_build.py:78-80, installed_record at 234 and 577, settings at db_session.py:66
and av_run.py:50, and others. After the move it can fail on import before db_fit can explain anything.
The reverse is possible when reverting software. The weekly BAT can retain a good job result while the
DB/AV step fails. A green job alone does not establish success.

Preserve optional DB and independent approvals. For the transition prefer a matched release carrying both
sets, plus an explicit plan warning and a clean, actionable DB-unavailable outcome where the versions are
incompatible. Verify the DB commands themselves, not just the weekly caller. Compare that with a temporary
compatibility solution. Do not silently tighten release policy, delete any personal work or leave a
permanent duplicate package. Ask the owner if a proposed route would stop an otherwise legal main install.
Test no DB, old retained DB, matched DB, only owner files, damaged DB record and reverse transitions.
Include --if-needed and a command run by hand. Keep the first REAL test and report marks intact.

### T05 | Imports and startup (C07-C09, C13)

A missing path can load the wrong module successfully. For example, a test that leaves DEV on sys.path
could supply a missing installed package. Prefer explicit package names and controlled import roots.
If using shared and backup directly, use one spelling for each module and avoid exposing loose owner
files or the current working directory. Test resolved module origins in isolated processes. No copied
implementation for DEV. The two start .py files need the release's tree/infrastructure (or its parent
for qualified imports) alongside release and tree/src. The installer package itself is at release root.
A current release reading an old staged tree must use its own reader. The post-change job must use the
target's software. Include stage 1, pause/resume, stage 2 and a worker spawned on Windows.

Additional explicit path rows for the joint list:

- Make_Installable.bat, Make_Release.bat and Who_Uses.bat: deploy/dev_command.py and clock. Update
  roots calculated via parents[1] in dev_command, tree_parts, db_definitions and the SAME script.
  Check diagnostics and usage text too. installer_files_in_dev:112-124 maps start files separately.
- DB/system/db_software.py:41,90-95 finds deploy explicitly in DEV. db_build.py:71-80 establishes
  import roots for DB and AV. db_python.py:51 supplies them for scripts. Check isolated DB_OPEN,
  DB_QUERY, DB_SAVE, DB_MOVIE, DB_PYTHON and AV plus db_acceptance, db_status, documents and examples.
- E_068/study_e68.py:60-70 imports installed_record, settings and tree_lock independently. Keep its
  launcher, reporting and study paths tested. Trace updater and reporting reload effects by actual diff.
- Code_identity splits affect calls in science, copy planning, reporting and DB. Preserve public stored
  field names such as infrastructure_fingerprint in JOB_LOG and bld_engine_fingerprint. Correct dictionary
  source text only where it really changes. Check hashes before/after for DB, updater and reporting too.
- Explicitly include isolated test bootstrap, PYTHONPATH, task files, dependency scripts, template and
  installed-only launches in the search. Frozen old evidence stays historical. List any reusable tools
  needing new instructions. Recheck file-form coverage and ignored/generated paths after moves.

### T06 | External owner scripts and actual operating sequence (C11)

The owner has specifically reminded us to include the external scripts. I read these six masters in
exchange/OWNER_SCRIPTS. The first five live operationally in D:\DELETE_ME\a_p_r_i_r_transfer on the
3900X. The i5 uses E:\a_p_r_i_r\a_p_r_i_r_transfer. Keep a separate row per master and deployed copy.

| ID | Master BAT | Calls and migration risk |
| --- | --- | --- |
| X1 | 1_Flag_And_Release_3900X | Pull --ff-only, ALL INFRA DB, wait for owner flag commit, then Make_Release |
| X2 | 2a_Update_QA_3900X | Unpack/reuse under D:\DELETE_ME, Install_Release check, show, install QA |
| X3 | 2b_Update_PROD_3900X | Same release contract and PROD destination |
| X4 | 3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X | Check release and backup, preview and copy BOTH to QA |
| X5 | 4_DEV_Copy_From_PROD_DATA_3900X | Check release and backup, preview and copy DATA only into DEV |
| X6 | 3_Update_PROD_I4670 | Local transfer and unpack, release check, show and install on second PC |

I see no direct dependency on the old inner paths in these six. They are still in scope. X1 can change
the tested checkout between SAME and approval. Its example git add -A . can stage unrelated work. Preserve
owner control of the flag commit. Verify reviewed software still matches before flagging and packaging.
For X2-X6 test newest and named ZIP, reuse versus fresh unpack, role and target, spaces, working directory,
--check, --show, declines and nonzero exits including pause, no implied --older. X4 exercises policy transfer
and X5 must leave the DEV layout and policy alone. Test on safe stand-ins, never aim a rehearsal at PROD.
Keep the owner prompts, filenames and transfer conventions. No edit to owner masters without his word.

The live copies and any additional local helper have not been inspected. Do not close C11 from the
earlier "no other scripts" reply. Reconcile the actual transfer-folder BAT/PY list with the masters at
rehearsal under owner authority, including any seventh or renamed copy, shortcuts/scheduled invocations
and saved SAME instructions. Check for other current masters outside the six before calling it complete.
No general scan of DELETE_ME or permission to run a helper is implied. The runner's rulebook and any
active task scripts need their own check, including the pending v0.14 restriction.

### T07 | Settings and records (F01-F19 plus gaps)

Keep their locations. Split "travels" into ZIP membership, release delivery, copy scope and local effects.
Examples: ENVIRONMENT.ini, REPORT_SETTINGS.ini and JOB_LOG can be backed up but do not travel as settings
or history on a software copy. F03 travels on PROD to QA SOFTWARE and BOTH, empty clears, absent preserves.
F11 is used on ordinary checked starts. Backup deliberately bypasses that check. F12 can stay unchanged
when the DB set is omitted. F17 can be partly absent after manual restore with report exclusions.
Keep the recovery guidance. Correct "every BAT" by checking the actual entry points and delegations.

Add the following rows to the manual map and migration checks. Preserve existing data formats.

| ID | File | Writer, reader and transfer to check |
| --- | --- | --- |
| F20 | I_AM_RETIRED | method_status, receiver and job settlement, method_flags consumers, release status vs software copy |
| F21 | IN_PLACE_SINCE | method_flags and job, per-tree history, distinguish install from whole src copy and data refresh |
| F22 | per-game results_master.csv and results_master_ledger.csv | updater, reader, validation, DATA/BOTH, keep paired |
| F23 | variants/.../forecasts.jsonl and scores.jsonl | research job and variant_lists, reports, DB, proof, DATA/BOTH |
| F24 | ov1/prevailing.jsonl and exploratory.jsonl | job and ov1_ledger, reporting and DB, DATA/BOTH |
| F25 | report side files and DB/AV run markers | classify inventory dependencies, exclusions and regeneration after restore |

F22-F25 are interface checks only. No data access or relocation. List actual paths for F25, including
made_times.csv and the mark within the AV report, where applicable. Check both upgrades and reversions.
No new register.

## 4. R-064 correction 2a1a9028

**R64-4 closed for that code.** The common record reader handles reserved names, invalid endings,
database paths, duplicate names, case collisions and parent/file conflicts. backup_exclude.installed_files
uses read_record, preserving the distinction between absence and damage. db_delivery imports the same
reader and layout takes its constant. I accept the logic. Its engine location is superseded by this
discussion. Preserve the identity test, ZIP assertions and all five earlier corrections through the move.

I05 is a separate decision. DB/system/db_software.py:105-134 currently wants a nonempty project set.
A new common whole-record reader can reject an owner-only defect that DB previously ignored, and the
general reader can accept a valid empty map where DB requires files. Keep the DB-specific requirements.
State and test any tightening explicitly. Share path and validation primitives without accidentally
changing what a damaged owner section means for DB_BUILD. Combining the wildcard matchers is reasonable
if approval, exclusion and warning semantics remain separate. Record the departure from RAT-201.

## 5. What goes to turn 4

1. Please challenge T01-T07, especially a retained old DB, reversal without a project DB set and C01.
   Give one recommended transition table with starting versions, command, backup, result, record and
   recovery route. Include rejection before change where a combination cannot safely work.
2. Expand the common checklist with the missing consumers, settings, X1-X6 and any additional external
   scripts. For each move record source, destination, old reference, replacement, evidence, Claude and
   reviewer status. Distinguish changes to executable code, tests, comments and historical examples.
   File counts from an import scan alone are not proof. Verify runtime discovery and paths as well.
3. Keep one integrated deliverable. Reviewable steps are useful, but do not publish an intermediate
   main state that drops moved software from approval, ZIP contents or installation. Couple the move
   with delivery and integrity changes. Proposed rehearsal on a disposable copy needs the owner's word.
4. Design the paired proof: pre-change backup and scientific SAME on final integrated code, then an
   administrative-only change on invented trees with no scientific rebuild and an engine change which
   does rebuild. Exercise both games. research_job.py:249-273 removes both games' variant and OV-1
   history on an engine change even if only one game runs. Protect the baseline and use both games.
   Verify actual files, marker and job log. A matching exit code alone proves too little.

I favour the grouping subject to those answers. No folder, release route, compatibility exception or
code change is ratified by this turn. Present the remaining trade-offs and a single list of differences
to the owner before a decision.
