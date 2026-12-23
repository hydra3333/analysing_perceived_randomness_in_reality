# R-052 stage 3 | Joint focused check of A and B v0.4 | 23 December 2026

**CONDITIONAL PASS.** Keep the architecture. Resolve 1-3 and correct the owner-facing promises in 4
before ratification. Short amendments suffice. I support both roadmap changes. No authority to build or run.

Static review at 31c7ace85d2fd504c1476d3877677708cd9d6abb, entries through 1401. References A and B are the
two Claude stage 3 papers v0.4. Also considered the response, reconciliation, generated DMD and field
report v0.3, sketch and game SQL, dictionary, check and mapping sources and recorded outputs, and relevant
DEV sources. No reviewer execution, Windows check, diagram rendering or access to operational data.
Examples below are hypothetical. The script results are Claude's evidence on invented rows.

## Before ratification

### 1. A 7.2A, N2. Accept the pending rule. Close a different gap involving disabled formats.

I withdraw my pending-workbook exception. I find no reliable per-CSV evidence binding those bytes to the
inputs in the current inventory. The inventories need not literally match before and after an input change.
What is missing is a trustworthy link between the surviving CSV and the inputs now recorded. A pending
draw's CSVs are present if found, currency unknown, withheld. Close Excel if relevant and rerun with CSV
enabled. The other draws and validated science stand.

**Non-pending counterexample.** D is a held historical draw with CSVs, no specific workbook request.
Change the reporting software in a way that preserves the headings and keys but changes a figure. Run
reports with CSV and text off, workbook on for the latest only. Stop just after the initial inventory write.

- src/reporting/report_settings.py 125-138 allows the switches. report_job.py 189-198 and 338-361
  give D no requested file. Its old CSV is queued for removal but D need not enter make or pending.
- report_job.py 580-585 publishes the new inputs first. Stop before removal. D is held, non-pending,
  still has its old CSV, and inventory.staleness (276-318) now compares against the new reporting code.
  A sound-looking stale number can pass every proposed structural test. The status file can still be old.
  The same issue survives turning CSV back on in settings without completing a reporting run.

**Amendment.** Do not certify a surviving file due for removal on the strength of that inventory.
If the relevant run cannot be shown to have retained tables for D, say unknown and give the remedy.
Do not equate today's switch with proof of yesterday's setting. State the evidence available and its
limit explicitly. If no reliable evidence exists, put the choice to the owner explicitly between a
known completed refresh with CSV enabled for affected history and accepting the residual risk of an
interrupted format change. I prefer the refresh where that situation is known or suspected. No automatic
rerun, blanket loss of held history, change to reporting code or new per-file register proposed.
Stage 4 should plant that sequence as well as the pending-workbook pair.

### 2. B 3.2, 6.3-7 and 9. Removing the last nomination must stop onward distribution.

If QA received x.py and the owner then empties his list, leave x.py on disk. But if the previous owner
section survives unchanged, a later SOFTWARE copy from a new QA backup sends x.py to PROD again, possibly
overwriting a local file. The same problem arises if a listed folder becomes empty. Entry 1401 authorises
replacement only within the nominated set. B 3.2 says no set, section 7 makes the record the copy list.

- A successful selection, including a valid empty selection, replaces the current owner section with
  exactly those names. Empty means zero names. A change to membership alone counts as plan work.
  Absent by design meaning no nominations should have the same effect. No physical deletion.
- Distinguish a failed selection or legacy release carrying no instruction. Preserve the previous section
  when omitted, say what remains copyable. A deliberately empty selection must travel through P2 too.
  An old backup necessarily represents its own selection, never today's DEV list.
- A file of his edited in the source tree travels as backed up under P2. Record the bytes actually delivered
  and name the backup origin. Never assert the original release's digest describes those edited bytes.
  If a named file is missing, say so and do not send part of the set.
- Keep the two sets disjoint at destination too. A release with the project omitted must not overwrite a
  retained project entry via the owner set. Example: a project BAT removed from DEV's list is still installed
  in QA. Do not silently transfer ownership. Resolve the project change first. If DEV's project list is
  unreadable, do not claim overlap was checked. Keep the main release independent.

No new register, history, approval or prompt. His named files still replace local ones on first and later
nomination. Omitted project software stays. Only a delivered project set retires obsolete project paths.

### 3. B 4, P4. Save the memory work on uncertainty. Do not promise proof from the header.

The recorded test shows one same-size change with a raised counter. SQLite says the counter may not
advance on each WAL transaction. A committed edit can live in the companion WAL. Even outside WAL,
size, time and counter are indicators, not a unique file identity. The supplied loader uses no WAL, but
the owner can use the shell or a different program. Single access does not prevent a prior edit.

Keep P4 for a normal closed, single-file source under his single-access convention. Compare with the
state at loading. On WAL mode, outstanding journal state, a changed or uncertain source, save the live
memory database by SQLite's copy route to a fresh unused stamped name immediately. Never replace just
the main file in those circumstances or delete its companions. Print both names. Keep the named
--save-as option, the stated race and disk-full limits. If simpler, always write a new name as B offers,
but that is a distinct owner choice. A 4.5 should call the memory journal setting MEMORY where observed,
not imply no rollback machinery. Check effective settings at stage 4.

SQLite references: https://sqlite.org/fileformat.html#file_change_counter and https://sqlite.org/wal.html
(section 4, the WAL file).

### 4. Correct the promises without adding controls

- **P1.** I accept the game's name as an explicit request for latest. No extra LATEST word. Remove
  "nothing is ever overwritten" and "the worst ... is new work" from B 2. A saved older build can be
  latest, and both databases can have the same research table. DELETE FROM notes can succeed on the
  wrong one. MINE cannot recover deleted rows. A 8 already recognises this. Print the chosen name
  first. Give the filename in examples for repeatable or destructive work. No new prompt.
- **B 4, sections 6.5 and 7.** DEV has no installed record. Let DEV test working project bytes and record
  their actual fingerprint. Approval controls release. Restrict the claim of verified installed software
  to QA and PROD. A project build never needs to read his owner selection.
- **A 8 and B 4.** All-or-nothing applies to database statements on the supplied query route. Writing
  the CSV first does not make a later failed COMMIT undo a file. Report a failed export or an uncommitted
  result explicitly. Protect the database itself from an output path naming it. A changed supplied table
  need not invalidate a view or break a foreign key. Promise detection of observable errors, not all
  semantic changes. Apply the view-resolution test to carrying work, without disabling unrelated everyday
  queries because one experimental view is unfinished. No checks on his own shell or Python sessions.

## Seven answers and examples for entry 1401

| Point | Recommendation | Short example |
|---|---|---|
| N1 | Yes, compare heading sets independently of order. | New producer column absent from the definition stops the build. One old CSV missing a heading loses only that file. |
| N2 | Yes, with finding 1. | An open workbook can leave sound CSVs pending. Show them as unverified until a clean refresh. |
| P1 | Yes, with honest warning in the guide. | Saving an older draw's research tonight makes that file latest even after a newer draw's build this morning. |
| P2 | Yes for SOFTWARE and BOTH, with finding 2. | A QA software copy receives the nominated script in the PROD backup. DATA alone leaves it untouched. |
| P3 | Yes, independent delivery. | A new personal query ships while a changed loader awaits approval. It may need a newer schema to work. |
| P4 | Yes with finding 3. | Another edit is detected. Save research under a fresh name before memory disappears. |
| P5 | Yes to ignoring generated reports only. | Ignore the stamped validation report, keep DB_my_draft_notes.txt eligible for Git. |

**P5 detail.** B 10.2's /DB/DB_*_d*_*.txt also matches that personal filename. Narrow to the actual
game names, numeric draw start and fixed numeric stamp shape, or a dedicated generated report location.
Keep explanations outside literal ignore patterns. Existing repository exclusions still apply. Neither
Git status nor an owner's edit is an approval test.

**Response 1.3.** Agreed. Print what will go, no release-to-release history. B 2 should say the DB
approval preview is informative only (6.2). Actual expansion at release governs.

**Response 1.7.** Accept named adoption of identical project bytes at a project path with no record,
provided the owner is told this means later replacement or deletion. It is an explicit exception to
unlisted-file protection, not proof of ownership. For example a local identical guide may disappear
when the project drops it. Refuse differing unowned bytes. No inference about neighbouring files.
This exception deserves its own line for his decision. His own nominated replacements are settled.

## Shared software, roadmap and stage 4

**Joint assessment, reviewer side.** I support B 6.5 including installer/copying.py, subject to the above.
layout.py 92-145 includes the installer in INFRA approval, with no need to extend PARTS. Keep the DB lists
out of tree_parts.infrastructure_paths and the four-part INSTALLED.json. research/code_identity.py 61-133
and the family paths do not include DB or the installer. I expect no engine, method, reporting or updater
fingerprint change on this route. INFRA approval is renewed for the changed installer. No research work
is owed because of DB alone. Existing obligations still run. This requires the owner's formal shared-code
decision and a separate build GO.

At stage 4 demonstrate optional sets in the release check and Plan.anything, verify the same plan under
lock, backup before change and verify before recording. Cover fresh, paused and established trees and
the separate downgrade comparison. Exercise copying.py 403-421, 469-497 and 625-681 including --check,
--show, DATA, SOFTWARE, BOTH, old and damaged records and a changed backup member. Test last withdrawal,
owner-only delivery with older project software, re-nomination, no wholesale folder operations, independent
approvals, unchanged fingerprints and C7. No new machinery is needed.

**Roadmap.** Agree to both B 12 changes. Remove the earlier stage 3 need for a pre-release i5 arrangement.
Stage 5 is DEV on the 3900X including the required memory round trip and peak. Stage 6 is QA, 3900X PROD,
then i5 PROD including its measurements. The 75 percent check is not proof of peak or disk-mode success.
Agree to B 10.3 line 4 for the owner-staged backup only, fresh scratch settings before launch, named
tasks and existing data rules. Confirm permissions before relying on them. No live-tree access added.

**Model and evidence.** Earlier structural findings on unscored and unattainable hit rates, actual eligible
draws, running division wins, the two measure patterns, tests in scope, keys and view descriptions are
addressed at sketch level. Keep nullable fct_rerun_name (research/game_state.py 147 reads it). The
17 view examples, two game forms and heading dispositions are useful. They do not prove production width
or all types. The check reports values observed for 114 of 138 view fields in its type check. The mapping
script lines 122-132 checks the shown wide fields against the CSV, not every generated wide column in the
reverse direction. Stage 4 should check both ways on expanded game definitions and tall views, reordered
columns, real writer formats on invented rows and the historical cutoff. Confirm the shell, readonly
memory clone, transaction handling, late failure and conflict saves on the intended platforms. The query
probe uses separate statements and a disk readonly connection. It does not exercise the complete tool.

**Reconciliation.** Keep the restored definition/check archive, DMD and dictionary, free DB root, two
lists, exact nested names, survivor caution, raw Oz supplementaries for research only, stored method
figures and variances, original ranks, both OV-1 series, Mode H exclusion and deferred options. No further
material omission identified in this focused pass. Keep differences visible. Nothing here reopens RAT-192
or authorises the next stage.

END.
