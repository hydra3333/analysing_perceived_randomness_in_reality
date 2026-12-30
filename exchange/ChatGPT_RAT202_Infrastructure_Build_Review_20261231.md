# RAT-202 | Independent build review | 31 December 2026

**CONDITIONAL PASS for the architecture. Hold the DEV pull for B1-B3 and the migration instruction in B4.**
No new design round. Resolve R1 before ratifying the runner text. No pull, helper 1, rehearsal, proof,
approval, release, installation or other run follows from this review. PCF stays paused.

Scope: e13fd2d4, records/evidence 1ce32522, entries 1604-1605, RAT-202 plan v0.2 and rulebook v0.13
against candidate v0.14. Static reading through GitHub. I used the change inventory and patches and
read the critical paths below in the committed files. I did not read every changed line of all 149 files,
inspect the owner's PCs, or run tests. All execution results below are Claude's. Paths below DEV are
relative to a_p_r_i_r_DEV. No change to the owner's scientific decisions is proposed.

## A and B. What holds

- I accept the three homes, full names, and the four-part installed record. The twelve original
  launcher lines are followed by the two ordered folder file sets (infrastructure/shared/parts.py
  38-83, installed_record.py 56-63). The same record remains readable for ordering. Without those
  files the old input is preserved. In a normal new tree the old copier cannot verify the new set.
  Keep the TWELVE regression test when changing launchers. No fifth installed part or version tag.
- RELEASE-3 and INFRA separately cover the folders. See infrastructure/installer/layout.py 52-73,
  110-160, release_check.py 109-132, 185-234, infrastructure/deploy/dev_tools.py 69-86 and
  release_tools.py 125-158, 170-186. The installer is at the release root. DEV's deploy stays behind.
  Install enumerates and removes dropped files. Copy replaces src and the two named children, preserves
  unrelated siblings and removes the empty parent. The target is planned again under lock, backed up
  where applicable, then changed and compared before recording. See receiver.py 581-603, 642-674,
  planner.py 129-138, 251-273 and copying.py 681-751. Qualifications below.
- The normal mixed-layout results support J5-1. In particular the old copier refuses new software
  with and without --older. Missing folders from a recorded new backup do not make it old. An old
  installer still orders a readable new record. The mixed tree left by a deliberate old downgrade
  needs the documented recovery. A missing or malformed target record is still a different case:
  receiver.py 188-190, 405-419 cannot establish age from no record. Do not promise unconditional
  downgrade protection. This predates the move. No new recovery machinery requested.
- The warning in db_delivery.py 290-310, 369 applies to retained DB programs, including copies.
  Require the actual release to carry project DB. A clean job exit alone does not certify DB/AV.
  I accept the common wildcard matcher with separate list policies, the shared DB record check and
  the additional DB build checks (DB/system/db_software.py 101-146). A damaged owner section now
  also invalidates that record for DB build. This is consistent with using the whole record.
- I accept the QA-only transfer of the backup exclusion list with SOFTWARE/BOTH, including an empty
  list, and preservation when absent. Data alone and PROD keep their own. See copying.py 607-625,
  741-744. The experiment location remains local. Keep results/research/INFRASTRUCTURE untouched.

## Corrections

### B1. Before pull | Absence is still inferred from a failed status call

src/research/code_identity.py 61-73 and 76-85. os.walk(onerror=...) correctly propagates listing
failures once reached. os.path.lexists before it can return False for an OSError such as access denied.
That returns an empty list before walking. The new test at tests/test_research_infrastructure_folders.py
169-186 changes scandir only. It cannot catch this. A missing file relative to a good record will usually
produce a mismatch, but an inaccessible folder can still disappear from enumeration, including a
previously absent addition or one of the parts enumerated for approval. The engine has the same issue.

Use a common presence check that treats only FileNotFoundError as absent. Propagate other errors as
a named refusal. Keep the walk error handler. Test a failed initial status call independently of
scandir, including an access error at the named root and a genuinely absent legacy folder. Check DEV
approval, packing, source check and installed check use the resulting distinction.

### B2. Before pull | Keep the two new destinations inside the receiving tree

infrastructure/installer/copying.py 497-542, 687-694 and planner.py 95-103, 129-136, 257-260.
The release ZIP is checked for links. That says nothing about the destination. The working-folder
list in infrastructure/shared/tree_lock.py 63-65 does not include infrastructure. A real tree can
have an ordinary src but an infrastructure parent that is a junction. Its shared child can then be
an ordinary directory outside the tree. A software copy can remove that external directory. An install
can also write through the parent. Refusing a link at the final child alone does not address this.

Use the existing check_real_folder approach (tree_lock.py 77-111) on the two named relative paths,
including the parent, before target enumeration/change on install and SOFTWARE/BOTH, both in preview
and the locked plan. Refuse an obstruction before src is removed. Reject redirected subdirectories
on managed paths being traversed or written. Preserve unrelated siblings. Do not turn this into a
general scan of the owner's disks or DB workspace. Test a redirected parent with an ordinary child,
a redirected child, a non-folder parent and an absent parent. Verify unchanged target and external
sentinel on refusal. Invented stand-ins first, native junction case only in authorised scratch.

The owner's preflight still needs to check the tree root for infrastructure.py AND infrastructure,
including a stray initializer, before first migration. A stray initializer can execute on import
without belonging to either delivered folder. Keep to the agreed reservation of that name.

### B3. Before pull | The new test scans the owner's personal Python

tests/test_research_infrastructure_folders.py 57-76, 87-104. programs() recursively lists all DB and
parses every .py. The project's DB_INSTALL_PROJECT.ini names selected files and subtrees. The rest
can be personal work, including files listed for distribution only by the owner. A half-written file
can fail the suite. A perfectly good personal "import backup" can fail the full-name assertion even
though the namesake test was specifically meant to leave that use free. A relative import with no
module can also put None in imported_by. The test can count a personal caller towards the two-user rule.

Use only project-list Python files for the DB portion, never the owner's list or all DB. Skip a missing
module name when inspecting relative imports. Prove an unlisted invalid draft and a personal namesake
are ignored while an incorrect import in project software is caught. Keep the science separation check.
This is a test-scope correction, not a new restriction on the owner.

### B4. Before pull for the sequence | Operating instructions disagree

OPERATIONS_MANUAL.md 687-705 presently has pull, flag INFRA, rebuild, compare. RAT-202 section 10
requires review, owner preflight and pre-pull backup, pull, scratch rehearsal, then on separate authority
the DEV job without update and SAME, then approvals. Put a prominent RAT-202 exception beside the
general sequence, including no helper 1 and no DEV command after pulling until the rehearsal passes.
Keep the good pre-pull backup through rollout. A retry backup from a partial tree is not its replacement.

Correct these user-facing lines in the same pass before their commands are used:

- copying.py 635-638 omits both new folders from the SOFTWARE/BOTH preview. Name them and say that
  copying old software removes them. The preview matters before an irreversible replacement.
- Manual 1153, 1188-1195: use the new copier. "Differs" can mean a generation mismatch OR damaged
  software. Retry the check with the right tool. Do not dismiss a persistent difference or edit a record.
  For legacy name collisions move personal files clear in the source and make a fresh backup.
- infrastructure/installer/start_programs.py 58, 70, 76 still offers T: as QA. Use G: for QA in
  the examples as in the manual, retaining T: for backups. These examples predate the move.

## C. Twenty old remarks

Accept the deferral. They are historical text in versioned DB definitions/dictionaries. Leave their
bytes alone and correct the generator and generated text together on the next genuine version change.
Keep a note by the current generator location. No SQL version bump solely for these remarks.

## D. Candidate v0.14

I found no deletion of a v0.13 prohibition. The old locations remain covered by the words in 7(b).
The no-updater rule, no commands against the real trees, DEV interpreter exception and SQLite
companion-file stop stand. I would ratify after this small clarification.

**R1. Before ratification.** Candidate lines 23, 29, 37-40 (rule 5, rule 11 and section 2A).
"Copied only if a task file names it" for BACKUP_EXCLUDE.ini in "any real tree" could be read as
authority to copy even from real QA/PROD. Rule 11 still forbids that and item 3 does not list this
DEV file explicitly. Remove the ambiguity. Suggested wording:

> Never obtain BACKUP_EXCLUDE.ini directly from real QA or PROD. Use invented lists for rehearsal.
> If expressly named by a task, the real DEV list alone may be copied by reading into scratch,
> unchanged at source. A list already inside an owner-placed backup follows item 3.
> Never read, list, copy or write a real experiment store, even if its path is under the scratch root.
> A scratch experiment folder, if needed, is separate and named inside the task's scratch area.

If no real DEV list access is intended, omit that permission and use invented lists only. My preference
for this rehearsal is invented lists only. Do not infer a new permission from silence. If retaining the
DEV exception, name it consistently in rule 11 and item 3. The runner cannot inspect real ENVIRONMENT.ini
to discover the experiment location. The owner supplies any necessary exclusion path or confirmation.
Differentiate today's single-role settings from the earlier three-role form in item 5.

Rule 7(b) still lists five DB commands. Explicitly cover DB_MOVIE, DB_BUILD_AND_RUN_AV and AV_RUN and
their Python equivalents against real trees. A scratch Run_Research may chain into studies and DB/AV.
Name the chain and intended inputs in the task. No permission to start REAL against an owner's tree.
Use approved scratch stand-ins to avoid accidental scoring. Do not assume the historical runner
tools/check_module_origin.py, with its old contract registry and E2 fixtures, checks the current layout.
Use the current origin checks for the actual BAT starts, stage hand-off and workers.

## E. Evidence and close-out

I read the build README, committed summaries, caller and planted-fault logic, transition outcomes
and selected changed test passages. Claude reports 72/72 transition checks, 44 test files with 1,142
tests including skips and no failures, and 27/27 planted changes noticed. The repaired nonempty
forecast/score watch, older tool refusals, retained DB warnings and recovery examples are useful.
A nonzero test exit detects a mutation but does not by itself identify the failing assertion.
Caller comparison is for statically named imports. History scripts and live helpers need separate care.

No request for a blanket whole-suite run on this evidence alone. Rerun affected tests and negative
cases for the corrections, keeping scripts and output. If touching shared discovery, repeat the
mixed-generation transitions and origin checks. The 627 method tests were loaded only. Windows BATs,
real results and DEV's full suite were not shown. Retain the six helper masters and deployed-copy
comparison with permission, the agreed stand-ins, old and new release choices, actual command exits,
no update and no live targets in rehearsal. The final owner-run SAME proof remains separate.

The corrections fit the existing layout. No additional component, approval, data access or runtime
administration is requested. Please return a focused correction note before asking for the DEV pull.
