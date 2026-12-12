# The one integrated design, section S7: the release, the receiver, and the manual's checklists (v0.7 r5)

10 December 2026, 22:57. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The seventh of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, points 7 to 10). It is not approved alone. No
code is written and nothing is authorised on any PC.
**v0.2, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.3, 10 December 2026, 23:37, on Fable 5.2: the corrections of the reviewer's whole-design review
made (WD-B03, WD-B04, WD-B05; `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`); nothing else changed.**
**v0.4, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (WD-B08, WD-B09, X-01, X-03, X-04, X-05):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**
**v0.5, 11 December 2026, 00:24, on Fable 5.2: the reviewer's confirmation review (WD-B11, WD-B12):
`exchange/Claude_Confirmation_Response_WD_B11_B12_v0_1_20261211.md`.**
**v0.6, 11 December 2026, 22:30, on Opus 5.5: RAT-164 (a release is one ZIP, unpacked whole by the owner; the separate
SHA-256 file goes), with the reviewer's CP1-B01 to CP1-B03
(`exchange/Claude_Change_Proposal_CP1_A_Release_Is_One_ZIP_v0_1_20261211.md`,
`exchange/ChatGPT_CP1_Single_Release_ZIP_Review_20261211.md`; decision log entry 1000): sections 0, 1, 2, 3, 4, 6, 7
and 8. Nothing else changed.**
**v0.7, 12 December 2026, on Fable 5.2: the corrections the owner decided on 12 December (decision log entries 1034
to 1040), after he found that this section had the whole receiver run on the PC's own Python, against his decision
of entry 934. Changed: section 1 (two phrases), section 2 (the start programs; check-only), section 3 (the two
stages; the order at a pause; an extra package), section 5 (three readings), section 6 (two checklists), section 7
(the tests), section 8 and section 9 (P12). The list of every difference, for his approval, is
`exchange/Claude_RAT167_List_Of_Differences_v0_1_20261212.md`. A CANDIDATE until he ratifies it (RAT-167); v0.6
stays unchanged as the record.**
**v0.7 r1, 12 December 2026, on Opus 5.5 (step 2e): the reviewer's review of the candidates (R167-B01 to B04) and
the owner's decisions of 12 December on the BAT rule (decision log entries 1042 to 1045). Changed: section 0 (two
rows), section 1 (`Make_Release`; the list), section 2 (a pair check not completed), section 3 (stage 2's recheck;
a copy of data alone; settings; the environment scripts; who makes a `.venv`; the list), section 5 (four
readings), section 7 (tests), section 8 and P12. Each changed place says "(RAT-167 r1)". The list of differences
is `exchange/Claude_RAT167_List_Of_Differences_v0_2_20261212.md`. v0.7 stays unchanged as the record.**
**v0.7 r2, 12 December 2026, on Opus 5.5: the reviewer's R167-R1-01: section 2's named-tree pair check no longer
limited to a `.venv` "missing, or not at its list" ("(RAT-167 r2)"). Nothing else changed. The list of differences
is `exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md`.**
**v0.7 r3, 12 December 2026, on Opus 5.5: the consolidated B2 review's corrections and the owner's decisions of 12
December (decision log entries 1060 and 1061; the reviewer's `exchange/ChatGPT_B2_Consolidated_Review_20261212.md`
and `exchange/ChatGPT_B2_Review_Followup_Owner_Agreement_20261212.md`). Changed: section 1 (the environment's
consistency), section 2 (the advice on releases; check-only on one extraction; refusals with steps), section 3 (stage
2's Python and the shared extraction; the recheck under the lock; a changed installed record; the environment's
consistency; a job that cannot be started), section 5 (the one extraction) and P12. Each changed place says
"(RAT-168)". The list of differences is `exchange/Claude_RAT168_List_Of_Differences_v0_4_20261212.md`. A CANDIDATE
until the owner ratifies it (RAT-168); v0.7 r2 stays unchanged as the record.**
**v0.7 r4, 12 December 2026, on Opus 5.5: the reviewer's focused review of the correction round
(`exchange/ChatGPT_B2_Correction_Focused_Review_20261212.md`; R2-B01, R2-B02, R2-C01 to R2-C03) and the owner's GO
with option (a) (decision log entry 1063). Changed, each marked "(RAT-168 r4)": section 2 (the bootstrap refusals);
section 3 (the extraction folder's ownership and its removal; verify, then write; the consistency wording, the
overstatement removed); section 5 (the extraction's removal; a replacement PROD's plan; a software copy's
recalculation line). The list of differences is `exchange/Claude_RAT168_List_Of_Differences_v0_5_20261212.md`; the
baseline line is in `exchange/Predictive_Randomness_Integrated_Requirements_Baseline_v1_4_r1_CANDIDATE_20261212.md`.
v0.7 r3 stays unchanged as the record.**
**v0.7 r5, 13 December 2026, on Opus 5.5: B3's STOP at its step B3 (decision log entries 1074 and 1075). Changed, each
marked "(RAT-169)": section 3 step 1 (a paused folder may also hold the record the dependency script writes) and step
4 (the pause's last instruction: a new command window). The list of differences is
`exchange/Claude_RAT169_List_Of_Differences_v0_6_20261213.md`. A CANDIDATE until the owner ratifies it (RAT-169); v0.7
r4 stays as the record.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| One DEV; independent trees; no command of one tree reads, changes, locks or runs anything in another; software and data move only as ZIP files the owner carries | REQ-02; proposal 17 |
| Two kinds of ZIP: a release (DEV's approved software, always complete, a complete offer each tree takes what applies to it from) and a backup | REQ-16; Z01 |
| A release holds only approved software (the infrastructure approved as it stands, the installer, the launchers, the environment scripts with the list, the manual, the example settings, each method approved as it stands); every method's status by name, its software included or not; never DEV's draw numbers, start or retirement files, settings or data; its identity (RELEASE, DEV's PC, the local time); the installer in a top-level folder of its own; one ZIP and nothing beside it, carrying its own list of contents | REQ-17 (RAT-164); Z02; SF-C04 |
| A release is unpacked by the owner, whole, into a new folder outside every tree, and checked whole by its own start program, by a program and never by eye, before anything of a tree is read or changed | REQ-18 (RAT-161, RAT-164) |
| One way to install: the release's own installer, never run from a backup; a faulty installer is mended by a new release; it has a fingerprint of its own | REQ-19; Z04 |
| An install is where DEV prevails, within what the release offers and the tree can take; it never approves, never removes or changes a method the release does not name, never installs an absent retired method, holds back and names what it cannot take; the tree records what it now holds; an older release is refused unless the owner says so; a failure after a change keeps the lock; the same release again is safe and reconciles local retires and reinstates; then, in an established tree, the tree's own job without fetching; a fresh tree gets no job | REQ-20 (RAT-162); proposals 11, 13; Z05 |
| A Python or package difference: the environment scripts put in (RAT-167 r1: six files), "not finished", the owner rebuilds `.venv` and runs it again; no pending state; tasks off meanwhile. **The installer runs with the tree's own Python; only its first checks and that pause are made without a working `.venv`** | REQ-21 (RAT-162, RAT-167); entry 934; entries 1034, 1036, 1039 |
| A package installed but not on the list is a warning only | the owner, entry 1036 (L2) |
| (RAT-167 r1) A simple BAT stands alone; where real logic is needed, a thin BAT starts a Python program that does it, which need not share the BAT's name or lie beside it; no placeholder or pass-through Python program | the owner, 12 December 2026 (entries 1043, 1045), superseding the rule recorded in entry 946 |
| A fresh tree: made into an empty folder whose name ends in its role; nothing runnable until complete; its first ordinary job fetches each game's whole history; its methods count from the draw after it; no retired methods; never another tree's calculations; a seed of the two results files, by hand, at the owner's choice | REQ-23 (RAT-162); Z08 |
| Which ZIP may go where; what data, software and both bring; what the receiving tree always keeps; the source checked before anything is replaced; both games' last draws shown on each side; older data or software needs the owner's word; a copy replaces its scope and never merges; every line keeps its origin | REQ-25; Z07; SF-B03 |
| A move, a restore, and recovery, by hand, by the owner's choice in no required order | REQ-26, REQ-27; Z10, Z11; entry 928 |

## 1. Making a release (DEV)

`Make_Release`, a thin BAT that starts DEV's command program with its word (`deploy\dev_command.py make_release`;
RAT-167 r1: no Python program of its own name), in DEV only, under DEV's lock. It refuses unless the
infrastructure is approved as it stands (today's `Make_Installable` marks, checked against the bytes; that approval
covers every root file the release ships, the manual and the example settings files included, as today) and DEV's
environment is at DEV's list (S6, RAT-167 r1: its Python the listed version, every listed package at its listed
version; a package that is installed but not on the list is a warning, not a refusal; (RAT-168) the versions are
checked, and the dependencies' consistency is checked by the dependency script when the `.venv` is built and with
its VERIFY, not again by this command).
**It writes one file, `RELEASE_<PC>_<yyyymmdd>_<hhmmss>.zip`** (RAT-164), in
the folder the owner names (or S6's `transfer_root`), under a temporary name, renamed when whole, never over an
existing name. Nothing lies beside it. Inside, one top folder of the same name, holding:

- **the two start programs:** `Install_Release` and `Copy_From_Backup`, each a thin BAT with its Python program;
- **`installer\`:** the receiver's code (its own fingerprint; its first stage needs only the standard library:
  section 3);
- **`tree\`:** the software as it lies in a tree, each approved part and each approved method with its approval mark;
- **`RELEASE.json`:** the name, DEV's PC, the time; each part's fingerprint, the installer's and the start programs'
  included; the release's exact membership (the existing parts' file lists, names added only where membership needs
  them; no second per-file hash list); every method by name with its status in DEV, active or retired, a retired
  method's reason in DEV's words (never a draw), and whether its software is included. It is the expected list and
  does not contain its own hash.

A method not approved as it stands is left out, its status still listed. `Make_Installable` and `Who_Uses` stay as
today, with their options. So do DEV's two tools that no other tree has: the comparison that proves an engine change
moved no science (`deploy\compare_science_with_backup.py`, adapted as S8 says) and the file-form checker. The
cross-tree commands `Install.bat`, `Create_Tree.bat`, `Copy_From_PROD.bat`, `Retire.bat` and `Restore.bat` go; what
the kept tools used of their code (finding a backup and checking it) stays with the kept tools.

## 2. Unpacking a release; its own check; the one path-and-CRC check (for backups)

**The owner unpacks the release whole** (RAT-164; CP1-B02) into a new folder outside every tree, in a short path:
by Windows' own `tar` (`tar -xf "RELEASE_....zip"` in the folder that is to hold it, the top folder not yet there) or
any ordinary means. On any extraction error or non-zero return: stop, delete the partial folder, and unpack again or
get another ZIP. Never unpack over an earlier release's folder, or into a tree. (RAT-168) Normally the owner uses the
latest approved release and keeps release ZIPs in a transfer folder on each PC; this is advice, not a check: older
releases stay usable for recovery (`--older` where section 4 asks for it).

**(RAT-168) Refusals that help:** where a start program or `Make_Release` is given missing or wrong words, or a
prerequisite is not met, it names the particular fault and then gives ONE shared text for that command: numbered
steps of the whole operation with a complete example command (the release ZIP told from a backup ZIP, the whole
unpacking, the target and scope, what to run, the pause's steps, `--older`), never a permission to overwrite a live
tree, delete the owner's files, ignore a STOP or bypass a check. No help system. (RAT-168 r4) The steps are given by
every refusal made once the command's Python program has loaded; a refusal before that (no Python, a missing start
file, too old a Python) names its own remedy and points to the manual's section 11. DEV's launcher of
`Make_Release` and `dev_command`'s early refusals (accepted in B1) are unchanged.

**The start programs** run from the unpacked release, without writing caches into it (`-B`). They begin the
receiver's first stage (section 3): with the PC's own Python and the standard library only, before anything of a
tree is read or changed, each:
1. confirms that it is running on a Python it supports (a stated minimum, which the tool's own code needs; the
   exact listed version matters only for a target's `.venv`, section 3 step 4); otherwise it says which is needed
   and touches nothing;
2. **checks the unpacked release whole** (CP1-B01): `RELEASE.json` is read and validated as ordinary project data
   (its identity, and its statuses and included flags consistent with the parts and approvals it lists); every file
   of the release, the start programs, the installer, the manual and the example settings files included, is
   there with exactly the fingerprint `RELEASE.json` gives and the approval mark DEV made, by the existing
   fingerprint code; a file the release does not list, or an entry that is not an ordinary file or folder, refuses.
   A release that fails is refused whole; the remedy is to delete the unpacked folder and unpack again, or another
   release;
3. for an install or a copy (`--show` included), checks that the release folder and the target do not contain each
   other (their resolved paths) before anything is written; then it goes on with the receiver (section 3).

**What that check is, and is not** (CP1-B01, said plainly): it checks the unpacked contents against the release's
own list and DEV's approval. It does not check the original ZIP's own SHA-256, its paths or its CRCs; it is not
independent of the release (code from the release necessarily runs to check it); and a whole release that is wrong
but consistent with itself could pass. Giving up the separate SHA-256 file (RAT-164) is a different risk choice for
an owner-only, trusted, local workflow, not a stronger check. A hostile archive is not in scope. The owner keeps
release folders outside every tree; nothing scans the PC for trees.

**The one path-and-CRC check stays, for backups only:** every member a plain relative path, nothing absolute or
escaping, no duplicate, no two names Windows would treat as one, no name both a file and a folder, no link; and
Python's own CRC test. A ZIP that fails is refused whole; names are never "cleaned up".

**Check-only**, each on the PC's own Python unless it says otherwise, and changing nothing:
- `Install_Release --check` (no target) checks the unpacked release it runs from, says what it holds, and says in
  those words that the original ZIP's SHA-256 and its paths and CRCs were not checked by this program, only the
  unpacked contents.
- `Copy_From_Backup --check <backup.zip>` checks its own unpacked release first, then applies the path-and-CRC check
  to the backup, unpacks it once into a folder removed when the command ends (RAT-168), and says what it is:
  its kind, its role read from inside it, its facts as S6 reads them, and whether
  it holds an installed record. It needs no tree and no `.venv`, so that a backup can be checked for a restore even
  when no tree is healthy. It says plainly that the results pairs inside were NOT checked; a last draw it shows from
  a file is a fact about the file, not a finding that the pair is accepted.
- `Copy_From_Backup --check <backup.zip> <tree>` does the same and then, **for each game, checks whether the results
  file and ledger inside are an accepted pair,** by the reader the copy uses (S2's shared check), run from the
  release's code on the named tree's own `.venv` Python (the reader needs it), on stage 1's one extraction (RAT-168:
  the ZIP is not unpacked twice, and no extraction is left behind). It says that the pairs were checked
  and what was found. (RAT-167 r1, r2) If that `.venv` cannot run the check, it says that the pair check was not
  completed, and why; the backup's own check is still reported. No tree is ever looked for
  or borrowed unasked.
- Neither form says anything about whether the backup's stored calculations are current, and neither refuses a
  backup on its pairs: a backup of an unhealthy tree can still be checked for a restore. The restore and seed
  checklists use them (section 6).

## 3. The receiver: the common contract, in two stages

**The receiver's code is the release's.** It runs from the unpacked release (`-B`); it never runs inside the tree it
changes, never runs the target's own project code, and never runs code from a backup.

**Which Python runs it** (the owner's decision of entry 934, restored on 12 December 2026: entries 1034, 1036):
- **Stage 1: the PC's own Python, standard library only.** The start program's checks (section 2), and of the steps
  below whatever needs no `.venv`. It ends in one of two ways: the planned pause for the environment (step 4), or
  the hand-over to stage 2.
- **Stage 2: the target's own `.venv` Python,** started by stage 1 from the same start program with one more word
  and the owner's own words, running the release's receiver. That word only selects the stage: stage 2 makes its
  own checks again and bypasses none. (RAT-168) Stage 2 refuses unless the Python running it is the target's own
  `.venv` (for `--check` with a tree, that tree's), and refuses plainly if the receiver's code cannot be loaded
  there. For a copy, stage 2 uses stage 1's one extraction of the backup, named in the hand-over: it accepts only a
  `STAGED_` folder beside its own release, and does not check or unpack the ZIP again; every other check it makes
  again. (RAT-168 r4) Stage 1 makes the extraction's folder for itself, in one step, so that it is never another
  command's (a `STAGED_` folder beside the release, holding the unpacked backup); when stage 1 ends, whatever the
  outcome, it removes that folder, and nothing else, once; if the removal fails, it says so and names the folder for
  the owner to delete (the outcome is unchanged, nothing is retried). An abnormal end may leave it; no housekeeping
  is added. (RAT-167 r1) If stage 2 finds the environment not ready, at step 1 or when it
  checks again under the lock at step 3, it refuses: nothing is changed, no backup is made, a lock it took is
  released; it never pauses (the pause is stage 1's). Stage 1 waits for stage 2 however long it takes, never ends
  it (Ctrl+C is said, and the wait goes on), and ends with its exit code.

**How the stages fall on the seven steps:**
- **The target's environment is ready** (its settings file and `.venv` are there, and the `.venv` is at the list
  that belongs to the arriving software; for a copy of data alone, at the target's own list): stage 1 makes the
  checks of step 1 that need no `.venv` and hands over. Stage 2 completes step 1 and makes steps 2 to 7; step 4
  then finds nothing to do.
- **It is not ready** (an install, or a copy of software or of both): stage 1 makes the checks of step 1 that need
  no `.venv`; shows a **preliminary plan** in place of step 2 (what the pause will put in, why, and that the full
  plan cannot be shown until the environment is ready); makes step 3 and step 4; and stops. When the owner has
  rebuilt `.venv` and runs the same command again, the environment is ready, and the first case applies.
- **(RAT-167 r1) A copy of data alone never pauses:** if the target's `.venv` is not at the target's own list, the
  copy is refused with instructions (rebuild `.venv` with the tree's own environment scripts), touching nothing.
  **An established tree's settings** stay under S6's rules: a settings file that is missing or cannot be read is
  refused as S6 says; the pause never writes or replaces an established tree's settings (only a fresh folder gets
  the two example settings files).
- **Checks that need no `.venv`, always made by stage 1 before anything is changed:** the release's own check; for
  a copy, the backup's path-and-CRC check, its staging, its role, the scope against the table of section 5, and, for
  software or both, its software against the installed record it carries; what the target is; and whether the
  arriving release or software is older than the one the target last applied, which needs `--older` before even
  the environment scripts are put in.
- **Checks that need the results reader, made by stage 2:** each game's last draw on each side; for a copy, each
  game's accepted pair, and for data or both each game's record and the engine's marker; older data.

In order:

1. **Check, changing nothing** (section 4 for an install, section 5 for a copy): the source; the target; the scope.
   The target is one of: an empty folder whose name ends in a role; a fresh folder left paused on purpose (holding
   only what the pause put in, and the `.venv` and settings the owner then made; (RAT-169) and the record the tree's
   dependency script writes as it fills the `.venv`, `transitory_data\dependency_snapshots`); an established tree of
   that role.
   Anything else is refused. A locked target is refused.
2. **Show the plan:** source, target, both games' last draws on each side, any draw that differs, what will change,
   what will be calculated again. `--show` ends here and writes nothing. (Where the environment is not ready, the
   preliminary plan above is shown instead, and `--show` ends there: it never backs up, puts in a script or
   changes the target in any way.)
3. **Lock the target, check again, back up** an established tree before a meaningful change (by its own copy of
   S6's backup code; a failed backup stops it, nothing changed). An empty or paused fresh folder needs no backup.
   (RAT-168) "Check again" means: steps 1 and 2 are worked out again under the lock, from a fresh reading of the
   target; if the plan differs from the plan shown (for example a job finished meanwhile), it refuses, changing
   nothing, and says to run the same command again; no corrected plan is offered. At a pause, stage 1 finds the
   target again under the lock and refuses if it differs. A change of the installed record alone (another release
   of the same bytes; a copy's provenance cleared) is a meaningful change; an identical record is not written
   again.
4. **The environment** (software arriving only): if the target's `.venv` is not at the list that belongs to the
   arriving software (S6, RAT-167 r1: its Python the listed version, every listed package at its listed version,
   (RAT-168) the versions checked, not the dependencies' consistency, which the dependency script checks), or there
   is no `.venv`, or a fresh folder has no settings file: put in only that
   software's environment scripts (RAT-167 r1: six files, the pairs `create_venv` and
   `install_upgrade_dependencies_into_venv` and the BATs `activate_venv` and `deactivate_venv`; and, in a fresh
   folder, the two example settings files), check that they are in place, end "not finished" with exact
   instructions, release the lock. The owner keeps the tree's tasks off, installs the listed Python on the PC if it
   is not there, writes the settings if needed (a fresh folder), deletes any old `.venv` (an established tree),
   runs `create_venv` and the dependency script, and runs the same start program again. Scripts only partly put in
   are a failed operation: the lock stays. **The receiver stops and is run again; it never waits at a question**
   (a waiting window would hold the lock while he rebuilds). (RAT-167 r1) Neither start program, nor the receiver,
   nor any ordinary command deletes, makes or fills a `.venv` by itself: the owner does, with the environment
   scripts. **A package installed in the `.venv` that is not on the list is said as a warning and is never a reason
   to pause** (the owner, entry 1036); a missing or wrong listed package, or another Python, is. (RAT-169) The
   instructions end: run the same command again in a NEW command window (`create_venv.bat` leaves the `.venv`
   active in its own window, where `python` would be the tree's, not the PC's own, and stage 1 would not run on the
   PC's own Python). (RAT-168) The
   receiver does not itself verify the dependencies' consistency: exact versions of every listed package do not of
   themselves prove it; the dependency script checks it when the `.venv` is built and with its VERIFY. (RAT-168 r4)
   This is a limited check, stated truthfully, which the owner approved as proportionate (the baseline's REQ-21,
   v1.4 r1); it does not claim that nothing else could make a `.venv` inconsistent.
   The target's environment is read by
   asking its `.venv` Python for its own version and the versions of its installed packages; none of the tree's
   own code is run for it, and the list is read as data (S6).
5. **Act within the scope only;** keep the target's settings, report settings, logs and `.venv`; every line keeps its
   origin; launchers last.
6. **Verify** the result against the plan; **write the installed record** (an install, a copy of software or both).
   (RAT-168 r4) Verify, then write: the tree is verified against the whole record it is to have, every authorised
   method included, BEFORE that record is written; an install whose record would not change does not write it.
   A failure after a change keeps the lock, whose line names the operation, and names the backup made in step 3.
7. **Then:** an established tree (or a tree that now holds copied data): its own research job **without fetching**,
   as a new process of the tree's own Python, borrowing the lock by its key; if that job ends with the lock kept
   (workers not proved gone), the receiver keeps it too. A fresh tree with no history: no job; the owner's first
   ordinary run. Work the job leaves owed is ordinary owed work, not a half-install. The job is started even when
   the install or copy found nothing to change, so that a repeat never leaves owed work behind. **Once the job has
   been started the receiving is complete, whatever the job's result:** the receiver says "install (or copy)
   completed" and then the job's own result, and ends with the job's exit code (0 clean; 1 not clean; 3 workers
   failed; 4 stopped by the owner; 5 the lock kept). (RAT-168) A job that cannot be started at all is a failure
   after a change (exit 7, the lock kept, the backup named). A job that refuses at its start is given as 1, with its
   words,
   so that 2 from the receiver always means "refused, nothing changed". Nothing is retried; the remedy is the
   ordinary `Run_Research` (with `--no-update` if no fetch is wanted). **The receiver waits for its job however long
   it takes and never ends it,** as today's install does: Ctrl+C pressed in its window is said, and it goes on
   waiting (the job itself may stop, as the owner's stop). The manual keeps its advice not to press Ctrl+C during
   an install or a copy.

No retry, no take-over, no website access. If anything is interrupted, the owner chooses: run it again, restore, or
start afresh.

## 4. Installing a release

- **The checks of step 1:** the release's own check (section 2), which holds each part and method in the unpacked
  release against its approval and its bytes (the installer's included, and the manual and example settings files,
  which the infrastructure's approval covers: S1); the target's installed record if it has one; that every change of
  status the plan really has to make can be made, so that no refusal is met after the software has been changed (only
  S5's own refusal applies: a retirement that needs a new draw in a game whose results cannot be read; a
  reinstatement, and a status that already agrees, need nothing); the release the target last applied: an older one
  (by the times in their names) is refused unless the owner adds `--older`; where the order cannot be told, both are
  shown and `--older` is asked for.
- **The plan** is today's planner (`deploy/install_tools.py`, moved into the receiver): put back missing approved
  software; replace altered or older; add approved methods; hold back, and name, a method whose shared helper would
  change another method behind its back, or which the tree cannot take as it stands; leave alone, and name, a method
  the release does not name; never install an absent retired method merely to retire it; in a fresh tree, install no
  retired method.
- **Statuses:** each method the release names is made to agree with it by S5's code, called as a function inside
  the install, under the lock it holds and after its backup (no second command, lock or backup): retired from the
  tree's own next draw; reinstated as S5 says. As decided (entry 913): retired in the release only, the method is
  retired here from this tree's next draw, with the reason the release carries; retired here only, it is
  reinstated; the same in both, it is left untouched, its boundaries in every game and its own reason kept (no
  install changes a reason alone). A retirement where a game has no results yet is written without that game's
  draw, which the job gives later (S5). Each change is named in the plan and at the end.
- **The installed record** lists every method the tree is now authorised to hold: installed, held back at an earlier
  approved version, or left alone. A held or extra method whose approval cannot be established makes the install
  refuse, naming it; nothing is deleted; the remedies are named (a release that names it; a restore; a fresh tree).
- The same release run again does only what is left.

## 5. Copying from a backup

| Source | Scope | Into | What the source must show (checked in the unpacked copy) |
|---|---|---|---|
| a PROD's or a QA's backup | `data` | DEV | for both games, an accepted pair and a record that agrees with the stored work (current science: not a record of failed or unfinished work); the engine's marker present, naming the engine the record names |
| a PROD's backup | `data` | a QA | the same |
| a PROD's backup | `software` | a QA | an installed record that its software matches byte for byte, nothing unlisted; and, for both games, an accepted pair (REQ-25: the source is checked whole, though no data is taken) |
| a PROD's backup | `both` | a QA, or a PROD (a replacement, into the old tree or an empty `_PROD` folder) | both of the above |

- **The backup is staged first:** after the same path-and-CRC check, it is unpacked into a new empty folder outside
  every tree (beside the unpacked release). Everything the copy checks and takes is read from there; no code from
  it is ever run; nothing is written into another tree. (RAT-168) It is unpacked once per command, by stage 1, and
  used by both stages; it is removed when the command ends, a copy, `--show`, `--check`, a pause or a refusal alike
  (was: the owner's to delete afterwards); (RAT-168 r4) if it cannot be removed, it is named for the owner to delete.
  (RAT-168 r4) The plan of a copy into a fresh replacement PROD shows the backup's last draws; the plan of a copy of
  software alone says whether everything will be calculated again by comparing the arriving engine with the engine
  the tree's stored work was made with (its marker), as the tree's next job will.
- **Never:** DEV's or a QA's data into a PROD; software into DEV; a merge of forecasts; a restamp of any line's origin.
- **What each scope asks of the source's science** (the table above, said plainly): a copy of **software** alone
  asks that both games' pairs are accepted, not that the stored calculations are current; a copy of **data** or of
  **both** asks for the accepted pairs and for each game's record agreeing with its stored work.
- **A copy of software or of both whose environment must pause** (section 3): before anything is written, stage 1
  has checked all that needs no `.venv` (the ZIP; the backup's role and scope; its software against the installed
  record it carries; an older software's `--older`); the pause then puts in only the environment scripts, taken from
  that already checked software; when the owner has rebuilt `.venv`, stage 2 checks the accepted pairs (and, for
  both, each game's record) **before any software or data is replaced.** A backup that fails then is refused: the
  tree holds its old software and data and the new environment scripts, and the owner runs the copy again with
  another backup, or restores the backup made before the pause. (The owner, 12 December: entries 1037, 1040.)
- **A copy of data alone never pauses and never changes the environment:** the target is judged against its own
  list, not the release's, and the source is checked whole before the target is touched. (RAT-167 r1) A target whose
  `.venv` is not at its own list is refused with instructions (rebuild it with the tree's own environment scripts).
- **Data** brings both games' accepted pairs and the calculations (the methods' lists, the summary series, the job's
  record, and the engine's marker `results\research\INFRASTRUCTURE`, which says which engine made them). It never
  brings software, start or retirement files, settings, report settings, logs, `.venv`, the updater's kept files or
  downloads, or the reports. The target must already be able to run its own job (in a QA
  or a PROD its installed record matches; in DEV its software is there; its `.venv` exists with the listed Python):
  refused otherwise, touching nothing.
- **Software** brings the software with its start and retirement files, its environment scripts and its installed
  record, to which the receiver adds one line naming the backup it came from (S1). It is a trusted snapshot, not an
  approval:
  DEV's next release has the last word. Its own list decides the environment pause.
- **Both** brings both together.
- **The engine's marker goes with the data, never with the software.** A copy of data or of both puts the source's
  marker in place with the calculations it describes; a copy of software alone leaves the target's marker as it is.
  The next job applies the ordinary engine rule (S3): the same engine as the tree's, and the copied work is judged
  by the ordinary checks; another engine, and everything is made again. The plan says beforehand which it will be.
- **Where a copy may land:** data or software alone, into an established tree of the right role. A copy of both into
  an empty `_PROD` folder is the authorised replacement of a PROD (REQ-25); it brings history and is not a fresh
  tree in REQ-23's sense. A fresh QA is made by an install, never by a copy.
- **Shown before acting:** both games' last draws on each side and any same-draw difference; older data (either game)
  or older software needs `--older`. A backup that holds a fault (a lock, settings it cannot read) is described
  plainly; an unusable source is refused before anything of the target is touched, (RAT-167 r1) except where a copy
  of software or of both must first pause for the environment (above): then only what needs no `.venv` has been
  checked when the pause writes the environment scripts, and the rest is checked before any software or data is
  replaced.
- **The receiving tree keeps** its settings, report settings and logs, and its reports and inventory, whose own test
  then decides what is made again (S4). After a copy of data the arriving record is the source's, and after a copy
  of software the arriving start and retirement files are the source's, so the next job's notices about starts and
  retirements are expected (S3).
- **The seed** (results alone into a fresh tree) is not a copy command: it is a checklist (section 6).

## 6. The manual's checklists (no program of their own)

- **Maintenance:** before an install or a copy, unpack the release whole into a new short folder outside every tree
  (section 2); switch the tree's Scheduled Tasks off and make sure no job of it is running; switch them on when it
  has finished.
- **A fresh tree:** unpack the release (section 2); make an empty folder whose name ends in its role; run
  `Install_Release` from the unpacked release, naming that folder; at its pause write
  `ENVIRONMENT.ini` from the example (the role, the backup folder, this PC, and `workers` and `spread` for this PC:
  S6), run `create_venv` and the dependency script; run `Install_Release` again; then your first ordinary
  `Run_Research` (it fetches both games' whole history). Its first reports are LAST: `Run_Reports ALL` if you want
  every draw's.
- **A seed, if you choose it** (after that install, before the first run): check a PROD's backup with
  `Copy_From_Backup --check <backup.zip> <the fresh tree>` (the fresh tree's new `.venv` runs the pair check) and
  go on only if it says that BOTH games' pairs were checked and are accepted; copy its two results files and two
  ledgers into the fresh tree's `source_data`; the first run then catches up as an ordinary update. No calculations
  are copied. If the official source stops that run, it stays stopped: there is no fallback.
- **A restore:** tasks off, no job running; choose the backup (its role alone does not prove it is this tree's); check
  it with `Copy_From_Backup --check <backup.zip>`, from any unpacked release (it shows the backup's role and the
  release it held: compare them with what you expect, and with the tree you are replacing; add a tree's folder,
  this tree's if its `.venv` still works, to have the results pairs checked as well); rename the tree
  aside; unpack the backup into an empty folder of the tree's name, never over a live tree; build `.venv` to the list
  in the restored dependency script; review the settings (another PC: adjust them); run `Run_Research --no-update`;
  then the ordinary run. A damaged backup: use another, or start fresh. DEV's recovery stays the owner's: his full
  backup or DEV's own backup, then Git.
- **A move:** tasks off, no job running; move the folder; delete and rebuild `.venv`; adjust the settings (the PC, the
  backup folder) and the tasks; run. Nothing is made again because of the move.
- **A left or kept lock:** make sure no process of the tree is running; delete `records\TREE.lock`; then run again,
  restore, or start fresh, as you choose.

## 7. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S1 | only the receiver writes the installed record; it takes the same lock in the same form; its job borrows it by key |
| S3 | the receiver's job runs without fetching on the new code; after a copy of data notices are expected |
| S4 | a copy never brings reports or an inventory; the receiving tree's own test decides |
| S5 | the receiver changes statuses only through S5's code |
| S6 | the backup code, the settings rules, the package list as data, the names |
| S8 the first install, tests, the manual | sections 1 to 6; tests in the scratch folder: one ordinary release made and unpacked by Windows' `tar` in a short path; a release with a missing, changed or unlisted file refused (a start program, the installer and the manual among them); an invalid `RELEASE.json`; a release folder and a target that contain each other; a damaged or unsafe backup ZIP refused; check-only; a fresh tree through its pause, (RAT-167 r1) the pause putting in exactly the six environment files and, in a fresh folder, the two example settings files; the first stage with numpy made unimportable; the hand-over to the target's `.venv` and its exit code passed on; `--show` with an unready environment writing nothing; an older release refused before the pause; both forms of the backup's check-only, each saying truthfully whether the pairs were checked (RAT-167 r1: a named tree whose `.venv` cannot run the check said as not completed); a package not on the list a warning only; a copy of software that pauses and refuses a bad backup afterwards; an update, a repeat, an older release refused and accepted with `--older`; a method held back with its helper; an unlisted method with no approval refused; statuses by release; a failed install keeping the lock (one representative); each copy scope, its refusals and an older-data refusal; no ZIP written over; no command reaching another tree; on Windows, launchers replaced and the job after an install using the new code |

## 8. Checked against the prior decisions

- Proposal 17, REQ-02: nothing reaches another tree; ZIPs only.
- Z01, Z02, REQ-16, REQ-17, SF-C04: section 1; a complete offer; statuses for every method; nothing of DEV's data.
- REQ-18 as amended by RAT-161 and RAT-164: section 2; the release unpacked whole by the owner and checked whole
  by its own start program before anything of a tree is read or changed; the one path-and-CRC check, for backups
  (copies and check-only). The reviewer's WD-B04 is superseded only as to a release's separate SHA-256 file and the
  check of a raw release ZIP; every protection of backups stands.
- Z04, REQ-19: one installer; never from a backup; its own fingerprint (in `RELEASE.json` and the approval).
- Proposals 11 and 13, Z05, REQ-20 as amended, SF-B01, SF-B02: sections 3 and 4; DEV prevails within scope; the
  planner's hold-back; nothing unnamed changed; no absent retired method installed; the record of what is authorised;
  older refused; a failure keeps the lock; the established tree's job without fetching, the fresh tree's none.
- Entry 934, REQ-21 as amended: section 3 step 4; the pause, with no state. **As corrected on 12 December 2026
  (entries 1034 to 1040): the receiver runs with the tree's own `.venv` Python, as entry 934 has it; only the first
  stage, through the pause, runs on the PC's own Python.** v0.2 to v0.6 of this section had the whole receiver on
  the PC's own Python, which he had not decided.
- The owner, 12 December 2026 (entry 1036; the reviewer concurring): `Copy_From_Backup` stays a start program of the
  unpacked release, a change from the ZIP requirements v0.9 (section 3), which had it as the receiving tree's own
  command; a package not on the list is a warning only.
- (RAT-167 r1) The owner, 12 December 2026 (entries 1043, 1045), superseding the rule recorded in entry 946: a
  simple BAT stands alone; `Make_Release` starts DEV's command program directly; the two start programs keep their
  Python programs, which do real work (they check the Python running and put the release's code on Python's path);
  the pause puts in six environment files. The reviewer's R167-B01 to B04: who makes a `.venv`; stage 2's recheck;
  a copy of data alone; an established tree's settings; a pair check not completed.
- Z08, REQ-23 as amended: sections 3 and 6; the fresh tree; the seed by hand.
- Z07, REQ-25, SF-B03: sections 3 and 5; every scope of the table; checks before the target is touched; what is
  kept; no merge; origins kept.
- Z10, Z11, REQ-26, REQ-27, entry 928: section 6; by hand; the owner's choice in no required order.

## 9. Points for the final cross-check

- **P10.** A replacement PROD by a copy of both into an empty `_PROD` folder goes through the fresh folder's pause
  first (settings, `.venv`), then the copy; the copied history means its job then runs without fetching.
- **P11.** "Older" is judged by the times in the release names; a release made on a PC with a wrong clock may be
  misjudged, which is why `--older` exists (accepted, REQ-20).

- **P12.** The hand-over word that selects stage 2 is not a way in: stage 2 checks the release's presence, the
  target and its own environment again, at step 1 and under the lock at step 3, before it changes anything;
  (RAT-167 r1) a failure there refuses, changing nothing, and never pauses. (RAT-168) It refuses on any Python but
  the target's own `.venv`, and takes a backup's extraction only from its own stage 1 (a `STAGED_` folder beside its
  release); the owner accepted ordinary trust in that extraction between the stages, with no token or protocol.

END.
