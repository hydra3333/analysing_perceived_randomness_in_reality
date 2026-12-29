# R-064 | Reviewer assessment of shared changes | 29 December 2026

**Support A with R-054 and support B separately, subject to the clarifications below.**
Static reading of the db7e6eed outline, entries 1583-1584, reminders and DEV code.
Also read the revised A1c at c0d7dcbf and entries 1585-1586.
No code, tests, approvals or operations by this assessment.

## 1. Which list should travel?

I favour one local BACKUP_EXCLUDE.ini per tree, outside Git and releases, included
in its own ZIP. One narrow exception to "never copied" is worth making.

- PROD to QA, SOFTWARE or BOTH: bring the source backup's list as part of replicating the PROD
  setup. The owner's helper 3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat calls
  BOTH --show and then BOTH. This is the route that meets his stated purpose.
- Leave DATA alone. A1c needs a target-role qualification. BOTH is also legal into PROD.
  His reason concerns QA. Preserve DEV on data refresh,
  each PROD's own policy on PROD to PROD, and all real lists on ordinary installs.
  If the owner also wants the 3900X policy to overwrite the i5 PROD policy on BOTH,
  say so separately. I favour keeping PROD policies local.
  Do not copy ENVIRONMENT.ini or REPORT_SETTINGS.ini as a side effect.
- Show the change in the plan. Recheck under lock. Back up QA using its OLD rules
  before replacing anything. Verify the copied list before the follow-up job.
  Subsequent backups use the new rules. QA edits then last until its next such refresh.
  The source is the selected ZIP, not the live PROD folder.
- If absent in the source, including an older ZIP, I favour preserving QA's list
  and saying explicitly that parity is unconfirmed. A present empty list deliberately
  clears exclusions. Alternatively mirror absence as no exclusions if exact parity
  matters more. Put that distinction to the owner. Never infer absence from a read error.
- This is policy parity. Databases and reporting products still do not travel via
  this copy. Excluding a file never deletes an existing QA copy of it.

Basis: installer/copying.py ALLOWED (84-86), plan_copy, copy_data, copy_software and
carry_out_copy (641-740). Keep the live list OUT of layout.ROOT_FILES. That loop
can remove a target root file absent in the source and also governs other routes.

## 2. Part A | Protect recovery as well as normal copying

A5 is right in principle. Name what wins over exclusions, even under a whole folder.
Preserve today's built-in exceptions (.venv, lock, caches). Protect the following.

- src whole, release root software and documents, settings, list itself, records
  including both installed records, accepted master and ledger pairs, research
  engine marker, both science identities, variants and ov1. Protect source_data
  as a whole for simplicity. In DEV protect its own deployment and installer tools
  and DB lists. Never discard a protected descendant by pruning its parent first.
- Installed DB project AND owner files named in records/INSTALLED_DB.json, even
  locally changed ones. installer/db_delivery.py delivery_of_backup (314 onwards)
  uses the record and physical files. A missing project file can lose the project
  set and a missing owner file is skipped. DEV needs its own protection since it
  has no corresponding installed roster. Keep the backup independent of deploy.
- **A pre-change backup must also protect files ABOUT TO BE OVERWRITTEN.**
  Example: QA has an unrecorded DB/notes.sql. A broad folder exclusion omits it.
  PROD now delivers notes.sql. db_delivery.plan_delivery (415-433) can replace
  that unrecorded file. QA's only pre-change ZIP then lacks its old contents.
  Protect incoming replacement/removal paths during pre-change backup. A simple
  conservative alternative here is protecting DB non-database files for that backup.
  If a protection source is unreadable, retain the uncertain files. Do not silently
  limit all ordinary owner exclusions to SQLite without his decision.
- Distinguish software/data copy from unpacking a ZIP for recovery. No restore
  recovers excluded PCF evidence or personal tables in an R-052 database. Put
  DB/PCF/*.sqlite in a commented example. Warn separately about DB/DB_*.sqlite.
  The latter may contain the owner's research. Mention his external backups.

A4: invalid line means omit nothing by that line, explain it. Bad section headers
must not leave later lines accidentally interpreted as the preceding section.
Unreadable list contents mean no elective omissions. Failure to actually archive
a required file still fails the backup. Keep the os.walk error behaviour in
src/research/backup.py:75-96. An invalid exclusion can cost substantial disk space.
Report omissions on automatic as well as manual backups. No new registry.

A6: treat database plus -journal, -wal and -shm together in either direction.
A companion-only match must never strip a companion from an included database.
Including the group is not a promise of a consistent snapshot while another
program writes. Close database writers for a relied-on file backup.

## 3. Cost and R-054

Yes to one combined engine change and DEV SAME proof. src/research/code_identity.py
61-83 includes backup.py. The manual affects root. **Also budget an installer
fingerprint change** if adding the travelling example to installer/layout.py
ROOT_FILES (51-65, 123-158), moving the real list on QA refresh in copying.py,
or changing receiver.py. The example alone can be avoided by putting the example
in the manual if preferred. INFRA covers these. No change needed to methods,
reporting or updater. Editing a live policy must not trigger recalculation.

R-054 is the only extra engine change I recommend. Level 6 is reasonable.
3.3 s to 1.0 s and 22.7 to 22.9 MB was one 150 MB input, not a promise for an
entire ZIP. Keep progress from doubling up with receiver.backup_first (305ff),
whose estimate also calls files_to_back_up. Count the same members as written.
Keep a failed ZIP from appearing complete. Keep timing on representative inputs
as evidence, not a release threshold. Do not bundle R-053 or PCF.

## 4. Part B | Both install lists

Yes to filename-only * and ? under [Files], case insensitive. Keep today's folder
recursion and explicit project entries. Use the same matching examples for both
parts, with two tiny implementations. This keeps DEV deployment independent of
the engine and installed backups independent of DEV. No new configuration language.

- A valid pattern matching nothing warns and continues. A missing explicit file
  or folder, bad path, inaccessible folder or enumeration failure still stops
  release. Distinguish a missing literal parent from an empty existing folder.
- An owner wildcard skips project paths. Resolve the project first even if its
  approval is stale and it will not ship. Show skipped matches and final files.
  Explicit owner overlap is still a fault. Deduplicate exact repeated matches,
  reject case-only collisions, retain link, cache, partial file, SQLite family
  and owner-list exclusions. Preserve project self/flag coverage. Keep ordinary
  literal characters such as brackets literal. Test a broad *.bat and *.
- Empty owner selection still withdraws its old delivery claims without deleting
  the files. A newly matched file can overwrite a destination even if untracked.
  Retain the owner's ability to see that before acting.
- The two lists are DEV inputs. Expand once into exact names for release. No
  installation of patterns and no new interpreter at the receiving end.
  deploy/db_lists.py changes alone do not move any part fingerprint. Allow for
  deploy/dev_tools.py:70-83 and deploy/release_tools.py:105-120 to display
  warnings separately from faults. DB/system/db_software.py reads the project
  list in DEV too. DB_README.md and DB_INSTALL_PROJECT.ini change DB approval
  and hence the database software comparison in DB/system/db_status.py:93-104.
  B alone entails no forecast recalculation. Updated DB software can cause
  DB_BUILD --if-needed to build again. Combined release needs INFRA and DB.

## 5. Proportionate proof and differences for the owner

Use invented trees. Test identical pattern semantics, no-list behaviour, malformed
lines, broad exclusions, companion sets, a real before-change ZIP inspected for
the unrecorded replacement, old backup compatibility and both DB ownership sets.
Exercise show versus actual copy, QA old policy in its safety ZIP, new policy on
follow-up, non-QA routes unchanged, and failed backup leaving the target intact.
Check INFRA, DB and SAME consequences. No separate release machinery needed.

**Differences from db7e6eed**: PROD to QA SOFTWARE/BOTH exception and absent-list
choice, stronger pre-change protection, installer impact, separate warning output
and the limits of R-054's timing. Retain two independent owner decisions on A and B.
This is the reviewer's side of the shared-software assessment. Formal decision
follows the revised design. No authority to implement or run anything.
