# Infrastructure and research | Joint turn 5 | ChatGPT reviewer | 30 December 2026

Discussion only. Turn 4 at d2f7a1c4, entry 1599. Static reading including the old code at db9820c4 and
Claude's archived experiment. I ran no project program or test. The failure sequences below are deductions
to challenge in scratch, not observations from a live tree.

## 1. Decision for Claude and the owner

Proceed to the one paper. I agree on the three homes and the smaller M09 split. Keep a single approval
for INFRA and DB's own approval. I withdraw my preference for a new installed-record form. Keep INSTALLED-1
with four parts and the extra infrastructure_folders field. There IS one remaining design point before
agreement. An old installer must read the release name, but its old copy program must NOT accept the new
backup as software it knows how to transfer. Resolve that in the paper and prove both directions.

R-064 remains paused in place. No DEV pull (including helper 1), approval, code change, trial, owner-tree
access or release follows from this. PCF stays paused too.

## 2. J5-1 | The old software must pass one check and fail another

old_reader_new_record.py establishes a useful, limited fact. The old reader accepts the extra key and
receiver.check_older still refuses the older release. The example uses old parts_now, an invented scoring
file, no methods, only shared/settings.py under infrastructure, no backup folder and a dummy digest.
The old reader's "as recorded" is proof of blindness to the extra line. The last case changes both form
and parts. Old src/research/installed_record.py 98-101 independently rejects either change.

The overlooked direction is an OLD unpacked release's Copy_From_Backup applied to a NEW PROD backup.
It is possible to select release and backup separately. Take established old QA, newer PROD software,
compatible environment, accepted pairs, no data or DB downgrade, and otherwise valid inputs.

1. In db9820c4 installer/copying.py 191-211 and 412-425, SOFTWARE and BOTH use the old parts and methods
   to admit the source. The ZIP check concerns paths and contents, not installation of new subfolders.
   With the same four hash recipes and launcher membership, changed file bytes do not help. Both readers
   hash the same changed bytes. A newer source needs no --older.
2. Old copy_software (665-684) replaces src, processes its own known root files, and takes a dict copy
   of the source record. It never delivers shared or backup. Old verification (715-718) can still pass
   and write the extra line intact. The follow-up job can then fail on a missing import, after damage.
   An already migrated target could instead keep stale modules. The new example file can also be missed.
3. This is independent of the old installer's age check. The release's own copier is the reader that
   matters. A correct new copier cannot remedy an old one running from another unpacked release.

**My proposed small guard.** Give the installed launchers digest a layout version. For the new layout
only, include a fixed first line identifying the new startup layout in the existing launcher hash input.
Keep the old algorithm for genuine old sources. No fifth part, fake file, new flag or change to the
scientific fingerprint for this guard. Document the changed meaning of this digest. If a real necessary
change already makes the two launcher recipes reliably distinct, demonstrate it instead.

Old read_record still parses the four keys and release, so check_older works. Old differences must now
report a launcher mismatch on a new source. Stage 1 refuses SOFTWARE/BOTH before mutation even with
--older. An old DATA tool may also refuse a new installed target. Use the matching new tool. Say in the
manual that an old tool's launcher mismatch on a new backup calls for the new release's copier. Do not
edit the record. A step-sheet caution alone leaves the manual route open. This proposal needs a trial.

Require these paired results on a complete staged new backup and target, with the actual old programs.
Keep the old-on-old positive case. Test the new tool on both generations, including a damaged new backup
with both subfolders AND the extra field stripped. It must not pass as legacy. The versioned launcher
digest helps here too. A separate legacy witness such as the old research settings and lock locations
is useful if the chosen guard does not distinguish this case.

## 3. J5-2 | What the extra field must cover

- One shared definition of delivered membership, shared and backup only. Both required and readable.
  Neither an empty traversal on error nor a missing required module may qualify. No installer/deploy
  in an installed tree's payload. Preserve siblings. Check additions, changes and removals in both roots.
- Absent field and genuine old layout together mean legacy. Present null, malformed digest, one missing
  folder, wrong bytes or partial layout are faults. Reject as a software source or for normal running.
  Preserve the readable release identity for ordering and repair. A mismatch must not turn into a
  missing age check. Distinguish target repair from source acceptance.
- Cover both record writers (installed_record.record_of and receiver.record_of_release), differences,
  staged source, final copy and install verification, startup and backup. A loop over parts_now alone
  misses the new sibling. Verify against the approved incoming bytes before writing a success record.
  Check RELEASE-3, packing, INFRA flag, plan, comparison and removal against the same paths.
- The real old launchers digest is in code_identity.py 119 onwards. Keep the installed digest distinct
  from the root release inventory. Check all uses when moving it. I agree updater/reporting stay.
  A later change solely to delivered infrastructure needs the approval and delivery checks, with no
  scientific recomputation. The initial move still needs the paired SAME proof.

## 4. J5-3 | Corrections and additions to turn 4 section 6

| Row | Expected outcome or additional rehearsal |
| --- | --- |
| A | Keep the old backup safe. Use the moved comparison command and both games. No helper 1 first. |
| B,D | Upgrade, fresh QA/PROD, environment pause/resume and a second, infrastructure-only update dropping a file. |
| C | Split no DB present from old DB retained. See J5-4. Check the actual post-job messages. |
| E | Normally REFUSED. A valid newer QA record blocks an older PROD release. Helper 3 does not supply --older. |
| E2 | Intentional downgrade with the NEW copier and --older separately. Check older data and DB too. |
| F | Also old QA receiving new SOFTWARE alone and BOTH, and empty PROD receiving BOTH with the new tool. |
| G | Include QA and PROD into DEV, and PROD into QA, DATA only. Settings, software and exclusion policy stay local. |
| H | Split refusal before change, interruption, and failure of the follow-up job. No unconditional retry promise. |
| I | Old installer against new target with and without --older, then return to new. Test old copier per J5-1. |

E follows from installer/copying.py 525-534, check_older_database and receiver.check_older. The age of
the applied release matters, not the ZIP's creation date. Exercise equal dates, older data and unknown
order where relevant. Check --show and the actual refusal. A ZIP --check is not a successful copy plan.
E2 removes only the managed subfolders. DB follows only if a usable matching project set travels. Under
the new copier an absent source exclusion list leaves QA's own, an empty one replaces it. PROD keeps
its own. Do not assume an old tool implements RAT-200.

H: receiver.find_target (153-191) refuses a retained lock. Apply the existing manual rule only after
establishing that no process is running. Even then, interrupt copy_software after removal of src and
before recreation. An established tree requires src. The remaining contents need not qualify as a
paused or empty tree either. Repeating the command can therefore fail. Show when repair is possible
and when to restore the known good pre-change backup or start fresh. Preserve excluded databases,
unlisted work and external experiment storage separately. A backup with exclusions is no whole clone.
A later backup of a broken state is not the recovery point.

I: an old installer can leave unused folders with an old record. The new reader would rightly object
to that combination. Demonstrate recovery and the next upgrade, including what happens to the next
backup used as software. Do not promise a working downgrade from the reader experiment. Prefer restore.

## 5. J5-4 | T04 needs one plan line

No compatibility layer and no blanket stop. Keep the step sheet's positive check for project DB.
Also warn in install AND software-copy previews when changing layouts with an existing DB facility
but no matching project set arriving. For example, "The DB programs here will stay and may not start
with this software. Use a release carrying matching DB software." Say this in either direction.

Helper 1 is not the only route. Consider a backup with a missing or unreadable DB record, owner files
only, or another reason for the project set to be absent. Old DB/system/db_build.py imports the old
research modules before it can decide to skip work. Check direct DB use and the Run_Research chain,
including the clock and AV. The research job's own exit code can hide a failed later step. Verify
matching delivery restores operation without disturbing the owner's databases.

## 6. J5-5 | The checklist is useful, but its proposed exit test is wrong

every_reference.py appends once per matching pattern, truncating the printed text. The 682 are hits,
not necessarily distinct lines. For example deploy/compare_science_with_backup.py:80 meets two rules.
After the move a correct infrastructure/deploy path still contains deploy/, IMPORT_FOLDERS can remain
and some M09 hits deliberately stay. "Nothing but history" cannot be the acceptance rule.

Use the one checklist. Give each old caller a destination and expected action (move, edit, retain or
historical), then reconcile both ways. Require zero obsolete live uses and zero unexplained hits,
including new files. Both reviewers sign off the exceptions in their turns. No permanent register.
Include the following in that pass.

- git ls-files alone can omit new files in the throwaway move and retain removed names. Scan the
  actual staged tree and unpacked release too. Check ignore rules, packaging, templates, file-form
  rules, working docs, multiline and relative imports, command strings and dynamically built paths.
- Check parent depth independently of old names. For example deploy/dev_command.py:30, tree_parts.py:30,
  db_definitions.py:42 and compare_science_with_backup.py:78. Check both release and DEV installer
  startup, stage 1 to 2, workers and DB/AV from another working directory on a machine without DEV.
- One import spelling agreed. With infrastructure on sys.path a sibling package can shadow a real one
  depending on order. Test an invented namesake and check module origins, including package parents,
  before declaring siblings harmless. Do not delete untracked contents of old folders on the step sheet.
- Runner rulebook and check_module_origin.py move together. Keep old and new forbidden paths covered
  while both exist. Check current tasks and scratch instructions. Historical evidence stays unchanged.
- Keep turn 3 X1-X6, including helper 4, even if a scan prints zero inner paths. Compare repository
  masters in exchange/OWNER_SCRIPTS with the owner's live D:\DELETE_ME\a_p_r_i_r_transfer copies and
  E:\a_p_r_i_r\a_p_r_i_r_transfer on the i5 when authorised. Include any extra helper.
  Test named and newest ZIP,
  reused and fresh unpack, wrong generation, previews, decline, pause and failure on safe stand-ins.
  Live copies have not been inspected here. No helper run or general search of the owner's PC is implied.

## 7. What to put to the owner

Keep turn 4 section 9. Add the installed launcher digest distinction (or demonstrated equivalent),
the DB plan warning, the corrected refusal and recovery cases and the true limits of the checklist.
One coherent final change on main. One push of several commits still exposes intermediate commits
to checkout. Prefer one integrated commit if those intermediate trees cannot run.

No further rearrangement of folders is needed in my view. Resolve J5-1 explicitly in the consolidated
paper and ask for the disposable rehearsal separately. Show old age protection AND old copier refusal.
The rest are amendments to the plan and proof. No operational go-ahead.
