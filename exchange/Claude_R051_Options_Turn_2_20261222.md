# R-051, turn 2: options and recommendations for the commands that are hard to find

The Claude web chat, 22 December 2026, 19:10. Written on Fable 5.2. For the reviewer's review, then the project
owner's formal decision (his rule of 14 December: shared code and a ratified design are in question).
**Status: CLOSED UNREVIEWED by the owner on 22 December 2026, 19:19 (entry 1361): R-051 is no longer needed.
Nothing here was decided, built, released or run.**

**It follows** turn 1 (`exchange/Claude_R051_Commands_Inventory_Turn_1_20261221.md`) and takes in the reviewer's
R051-F01 to F06 (`exchange/ChatGPT_R051_Commands_Inventory_Review_20261221.md`, `3b1bc043`; entry 1342).
**R-051 stands on its own merits** (the owner, entries 1357 and 1358): it prepares nothing for R-052 and only avoids
making that later work harder. None of its recommended options touches what R-052 will need.

**Basis.** A static reading of `a_p_r_i_r_DEV` at `d59029c4`, the requirements baseline v1.4 r1 (REQ-10, REQ-15,
REQ-18, REQ-25), the manual, and the owner's helper `exchange/OWNER_SCRIPTS/4_DEV_Copy_From_PROD_DATA_3900X.bat`. Each
fact names its file. Nothing was run, so no executed check is claimed.

## 0. In short

- **(a) Copying data in, and checking a backup: no new command in the trees (recommended).** The owner's helper 4
  already is the routine command. It finds PROD's newest backup and the newest release, unpacks and checks the
  release, checks the backup against DEV, shows the plan and copies, asking before each stage. What was missing on
  19 December was a signpost to it, not a program.
- **(b) Other tasks that are hard to find: one "How do I ...?" index at the front of the manual (recommended),** and
  three stale lines of the manual put right.
- **(c) The W3 notices after a copy of data: leave them now (recommended), and fix the order of the job's last lines
  the next time the engine is changed for any reason.** The fix is small, but it is an edit of the engine, which
  means the proof of no moved science and a full rebuild in every tree. That is too much to spend on presentation
  alone.
- **What the recommended set changes:** the manual, one helper BAT of the owner's, and the README. No installer,
  engine or launcher changes. No release is needed, nothing is recalculated, and no ratified requirement changes.

## 1. The facts the options rest on (turn 1 as corrected by F01 to F06)

- **The release supplies the program; the tree supplies only the interpreter (F02).** `Copy_From_Backup.py` lies at
  the top of an unpacked release, puts the release's own `installer\` and `tree\src` first on the import path, and
  has the release checked whole before anything of a tree is read (`installer/start/Copy_From_Backup.py`). Stage 2
  runs that same program on the target's `.venv` Python. Its BAT says: "Run it from the unpacked release, never from
  inside a tree." QA and PROD hold no `installer\` folder. So turn 1 was wrong to say a copy started from a tree
  would be checked by "that tree's own software".
- **Where the command lives is a ratified requirement (REQ-18):** a release is unpacked "into a new folder outside
  every tree", and `Install_Release` and `Copy_From_Backup` "are inside the release". RAT-167 and REQ-25 settle what
  may go where.
- **The allowed directions (F03; `installer/copying.py`, `ALLOWED`):**
  - data alone goes into an established DEV (from a PROD or a QA) or QA (from a PROD), and never into a PROD;
  - software alone goes from a PROD into a QA;
  - both go from a PROD into a QA or a PROD.
- **The bare `--check` must keep working with no healthy tree (F04).** It runs on the PC's own Python from the
  release. Its exit code 0 does not show that both games' pairs were accepted: both messages are read.
- **After a copy, the tree's job is started by the receiver** (`installer/receiver.py`, `run_tree_job`: the research
  job with `--no-update`, under the lock). It does not go through `Run_Research.bat`, so the studies (E_68) do not
  run after a copy (F02).
- **What a change costs (F05; `research/code_identity.py`).** A new name in `LAUNCHER_FILES`, or any edit of
  `research_job.py`, changes the engine's fingerprint: the proof of section 6.3 of the manual in DEV, and a full
  rebuild in each tree. The manual and the two example settings files are root files outside the engine: a change to
  them recalculates nothing. DEV's own launchers and the owner's helpers are in no fingerprint.
- **The W3 notices (F06; REQ-15).** A start or a retirement that differs from the record "is told, not put back",
  by "a plain notice, repeated at its end" that names the game, the method, what the record held and what the file
  holds. The lines are alike but not identical. W3 also covers retirements and unreadable files, so it is never
  suppressed wholesale.
- **How a job ends** (`research_job.py`, lines 1305 to 1315): the END line, each game's ending, every rebuild said
  again, every warning said again, then one closing line. After a copy of data into DEV, about 125 repeated W3
  lines therefore stand between the endings and the bottom of the window.

## 2. Part (a): the routine uses of Copy_From_Backup

**What the owner needs, in practice.** Refresh DEV's data from PROD before a study, and check a backup. The first
was the case of 19 December (entry 1292). On the same day he chose helper 4 (entry 1293), which does both.

- **A-0 (recommended): no new command.** Helper 4 is the routine command, and the manual says so where the owner
  will look. Changes: the manual and helper 4 only. Nothing is recalculated and no release is needed.
- **A-1 (optional extra): a signpost in DEV's top folder.** A DEV-only `Copy_From_Backup.bat` that runs nothing and
  prints where the real command is and which helper to use. Changes: one small DEV-only BAT, in no fingerprint and
  no release.
- **A-2 (not recommended): a thin root BAT in every tree** that hands over to an unpacked release named on its
  command line. Changes: a new root file in every tree; REQ-18's wording; a release; a full rebuild if it is listed
  as a launcher.
- **A-3 (not recommended): a self-contained copy command installed into every tree.** Changes: the installer
  carried into the trees; a new installed part; REQ-18, REQ-25 and RAT-167 reopened.

**Why A-0.**
- The routine task is already one command. Helper 4 keeps every check, backup and lock of the project's own
  commands, deletes nothing, and stops at the first refusal.
- **Checking only** is the same helper: answer N at "shall the copy's plan be shown?". Nothing has been changed at
  that point; the release and the backup have both been checked.
- A command in a tree's top folder could not do the job by itself. It would still need an unpacked, checked release
  beside it (REQ-18), so the owner would type more, not less, than with the helper.
- A-0 leaves REQ-18's protection whole: a tree never runs a copy with its own, possibly changed, code.

**What A-0 changes.**
1. **The manual's guide before section 1** says "five helper BATs" and does not describe helper 4. It becomes six,
   with helper 4 as a refresh of DEV's data, separate from the release sequence, and its "answer N to check only".
2. **Helper 4 gains one last question** after a successful copy: "Run the studies now (`Run_Studies.bat`)?". The
   copy's own job does not run them, so today E_68's report in DEV stays as it was until the next ordinary run.
   It also ends with one line saying where to read the result: the game endings, which stand above the repeated
   warnings.
3. **Section 11.3's first lines** say plainly where the command lives and name the helpers as the usual way in.

**A-1, if the owner wants something in DEV's top folder.** It answers the exact moment of 19 December: he looked
there and found nothing. It would refuse with three lines (the command is run from an unpacked release, never from
inside a tree; to refresh DEV's data use helper 4; the manual, section 11.3). Against it: a file named like a command
that is not one. Claude's lean is that the index of part (b) is enough, and A-1 is his call.

**Why not A-2.** It adds a file to every tree, but data alone is never allowed into a PROD, so in both PRODs it could
only ever copy "both" or check. It saves no typing, since the release still has to be named. And it changes a
ratified requirement for a convenience the helper already gives.

**Why not A-3.** It reverses the ratified place of the command. Two copies of the program would then exist, the
tree's and the release's, and the bare `--check` must still come from a release (F04). It also adds a part to the
installed record, which today names exactly four (`research/installed_record.py`), so records and backups that are
valid today would need a transition. Far more than the task is worth.

## 3. Part (b): other tasks that are hard to find

Every command has its entry in Appendix A. What is hard is knowing which command a task needs, and where it lives
(F05). So the answer is an index of tasks, not more launchers.

- **B-0:** nothing.
- **B-1 (recommended): a one-page "How do I ...?" index at the front of the manual,** and three stale lines put
  right. Changes: the manual only.
- **B-2 (not recommended): DEV-only launchers** for the three programs typed with DEV's Python (the science
  comparison, the method check, the test suite). Changes: three BATs and their tests, for commands the owner seldom
  types.

**The index's rows (each: the task, the command, where it lives, the manual's section).** Wording is settled when it
is written; the list is here so that the reviewer can check it.
- Refresh DEV's data from PROD: helper 4.
- Check a backup without a tree, or against a tree: `Copy_From_Backup.bat --check`, from an unpacked release, in its
  two forms, with the warning that exit code 0 is not proof of accepted pairs.
- See what a copy would do, changing nothing: `--show`.
- Look inside a backup, as against making one: `--check`, against `Backup.bat`.
- Put a release into the trees: helpers 1, 2a, 2b and the two numbered 3.
- Make the reports for one earlier draw, or for all draws: `Run_Reports.bat DRAW n` and `ALL`.
- Run the studies by themselves, for example after a copy: `Run_Studies.bat`.
- Check the environment against the tree's list: the dependency script with `VERIFY`.
- Prove that a change moved no science (DEV): `deploy\compare_science_with_backup.py`.
- Check one method's interface (DEV): `method_template\diagnose.py`, with its scope: the unordered view only.
- Run the test suite (DEV): the recipe with its `PYTHONPATH` line.
- Find which methods use a shared helper file (DEV): `Who_Uses.bat`.
- Test a new PC's processor layout (DEV): the `cpu_topology_tester\` folder and its README.
- Retire or reinstate a method: `Retire_Method.bat` and `Reinstate_Method.bat`.

**The three stale lines (F01):** "five helper BATs" (six); section 1's statement that each root BAT has its Python
program beside it (true only of the two start programs of a release); and helper 4 missing from the manual.

**Why not B-2.** The local runner and the AIs run those three far more than the owner does, and each already has its
exact line in Appendix A, which the index will point to. A launcher would not widen the method check's scope either
(F05).

## 4. Part (c): the W3 notices after a copy of data

**The cause stays.** DEV keeps its own start files in Git, and a copy brings PROD's record, so the differences are
real and REQ-10 has them told. They return at every refresh of DEV. The copy's own plan already says "notices about
starts and retirements from the next job are expected" (`installer/copying.py`).

- **W-0 (recommended now): leave the notices.** The index and helper 4's last lines say what to read: the game
  endings. Cost: none.
- **W-1 (recommended for the next engine change): at a job's end, say the warnings again first, then the game
  endings and the closing line.** Every line is kept, and the lines that matter are the last on the screen. Cost: an
  edit of `research_job.py` in two places and its tests, which is the engine: the proof of no moved science in DEV,
  a release, and a full rebuild in each tree.
- **W-2 (not recommended): group the like start differences** under one heading, each method still named, at the
  start and at the end. Cost: as W-1, plus more code and tests, and a change to REQ-15's "a plain notice" for each
  method.

**Why W-0 now and W-1 later.**
- W-1 keeps REQ-15 to the letter: every notice is still given and still repeated at the end; only the order of the
  closing lines changes. It directly answers "they bury the lines that matter" (entry 1295).
- But it is an engine edit made only for presentation. By itself it would cost the section 6.3 proof, a release
  through four trees and four full rebuilds. Riding with the next engine change it costs a few lines.
- So it is recorded as owed, in `exchange/OWNER_REMINDERS.md`, to be built with the next change to the engine,
  whatever that change is for. If the owner would rather have it now, it can be built and released by itself.

**Why not W-2.** Grouping trades one clear line a method for a structure the reader has to decode, needs care to keep
"start draw" and "first counted draw" apart (F06), and risks hiding a real W3 among expected ones. W-1 gets the
benefit without any of that.

## 5. The recommended set, in total

- **A-0:** `OPERATIONS_MANUAL.md` and `exchange/OWNER_SCRIPTS/4_DEV_Copy_From_PROD_DATA_3900X.bat`. The manual changes
  the root files' fingerprint only. No engine change; nothing recalculated.
- **B-1:** `OPERATIONS_MANUAL.md`, and one line of `README.md` pointing to the index. As above.
- **W-0:** no file now; one reminder recorded for W-1.


- The manual reaches QA and both PRODs with the next ordinary release, whenever that is. DEV has it at once.
- The owner copies the changed helper 4 into his transfer folder after his next `git pull`, as the guide says.
- The reviewer reads the manual's and the helper's changes as an ordinary commit.
- **For R-052 later:** nothing here adds a command, a part or a rule that it would have to work around.

## 6. Questions for the owner (with the recommendations)

1. **Part (a):** A-0, no new command in the trees; helper 4 documented as the routine command, with its new last
   question about the studies? **Yes (recommended).**
2. **The signpost A-1** in DEV's top folder as well? **Your call; Claude leans to no,** since the index covers it.
3. **Part (b):** B-1, the "How do I ...?" index and the three stale lines? **Yes (recommended).**
4. **Part (c):** W-0 now, with W-1 recorded to ride with the next engine change? **Yes (recommended).** The
   alternative is W-1 now, by itself, at the cost of the section 6.3 proof, a release and four full rebuilds.

## 7. Differences from what the owner decided or was shown before (one line each)

- Entry 1292 asked to assess "giving every tree a root command" for the routine uses; the recommendation is none.
- The routine command is taken to be his own helper 4 (entry 1293), which lies outside every tree.
- Helper 4 would gain a question it does not ask today (run the studies after the copy).
- Entry 1295's notices are not changed now; one change of order is proposed for a later engine release.
- The manual gains an index before section 1 and loses three stale statements.
- Turn 1's section 2 is corrected: the release's program, not the tree's software, checks a copy (F02).
- Nothing is proposed for the DEV programs typed with DEV's Python, or for the CPU tester, beyond the index.
- No requirement of the baseline changes under the recommended set; A-2 and A-3 would change REQ-18.

## 8. For the reviewer

1. Are section 1's facts right, each against the file it names?
2. Is A-0 sufficient for the owner's need, or does the review find a routine use that helper 4 does not serve (for
   example data from PROD into QA alone, or anything on the i5)?
3. Is the index's list complete and correct, command by command?
4. Does W-1 keep REQ-10 and REQ-15 whole, and is deferring it sound?
5. Anything over-engineered here, or anything the owner decided that is missing?

## 9. Addendum, 22 December 2026, 19:25: the gap behind R-051, and what sections 0 to 6 under-weighted

**The owner (19:06 to 19:12):** "why did r051 arise ? A lack of importing from backup into something ?"; "of itself I
would not have raised it unless it did something important that was missing as a native command. what is the gaps
?"; "ask ... if it remembers they gap I thought existed (whether it did or not) as the basis for asking for this
change, because I would not have wasted effort for nothing."

**What the record of that evening says (entry 1292, written at 22:42 on 19 December).** He looked for
`Copy_From_Backup.bat` in DEV's top folder to refresh DEV's data before the first E_68 run and did not find it. His
point, as recorded: "a routine command should not be buried in a subfolder or live only in an unpacked release (his
releases are unpacked under `D:\DELETE_ME\`, a folder kept to be emptied)". Claude accepted it in part: S7's reasons
for the release hold for an install and a copy of software, not for a copy of data into a tree that exists or for
`--check`. Entry 1292 is Claude's record of his point, not his words verbatim.

**So the gap he saw was real, and it is this:** every tree can make a backup by itself (`Backup.bat`), but nothing in
any tree can read one. Copying data in, checking or inspecting a backup, and the check step of a restore all need an
unpacked release, whose only part in those tasks is to supply the program. The owner's releases lie in a folder
meant to be emptied. If it has been emptied, helper 4 stops ("no correctly named RELEASE_3900X_... .zip"), and a new
release has to be made from DEV before DEV's own data can be refreshed or a backup looked into.

**Sections 0 to 6 treated R-051 as a matter of finding the command. That was too narrow.** A-0 hides the typing; it
does not remove the dependency. Three ways to remove or soften it, for the reviewer to assess with the rest:

- **A-4 (new; not yet designed or checked in detail): a DEV-only native command** for a copy of data into DEV and
  for `--check`, using DEV's own `installer\` code. DEV is the one tree that holds the installer's source.
  - For: it closes the gap for the routine case (refreshing DEV) with no release. As far as Claude can tell, it
    touches no engine file, needs no release and recalculates nothing: DEV-only launchers and `deploy\` are in no
    fingerprint.
  - Against: the copy would run DEV's installer code as it stands in Git, not a checked release. That needs a small,
    explicit DEV-only exception to REQ-18 ("inside the release"). The backup before replacement, the plan, the
    lock, the pair checks and the allowed directions all stay.
  - Not covered: QA and both PRODs hold no installer folder and would still need a release. Those cases are rare.
  - To be checked: whether `installer/copying.py` and `installer/start_programs.py` can be used from DEV's own layout
    without a release (today the start program expects `tree\src` and `RELEASE.json` beside it), and where the
    backup is staged.
- **M-1 (no rule changed): keep the newest release ZIP somewhere that is not emptied,** and have helper 4 look there
  as well. A habit and a line in a helper.
- **M-2 (no rule changed): helper 4, on finding no release, says exactly how to make one** (helper 1) and stops.

**Claude's revised view.** The recommendation of A-0 stands as the least that should be done, but it does not answer
the gap by itself. Either M-1 with A-0, or A-4, does. The choice between them is the owner's, after the reviewer has
checked A-4 against the code and the requirements. Question 1 of section 6 is to be read with this section.

**One more difference for section 7:** A-4 would be a DEV-only exception to REQ-18.

END.
