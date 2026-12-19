# E_68 in PROD and QA: joint recommendation - DRAFT r2 for the reviewer (Claude, turn 3)

20 December 2026, 00:45. Drafted by the Claude web chat, the discussion with the owner on Opus (the reviewer is
asked to stay extra vigilant), from Claude's turn 1 (`exchange/Claude_E68_In_PROD_Options_Turn_1_20261219.md`,
entry 1299) and the reviewer's turn 2 (`exchange/ChatGPT_E68_In_PROD_Options_Turn_2_20261219.md`, `19d8fdcc`),
revised with the owner between 00:17 and 00:44 (entries 1301 and 1302). It becomes the joint recommendation when
the reviewer agrees; then it goes to the owner for his formal decision. Nothing is built, released or run by it.

**r2 replaces r1 (entry 1301) whole.** The owner and Claude simplified it: **no Python runner;** the BATs stay thin
and do the little deciding needed themselves (the owner's BAT principle allows what is simple); `Run_Studies.bat`
is the one list of studies, a study switched off by REM-ing its line; each study keeps its own small BAT, called
only by `Run_Studies.bat`; a study's identity narrowed to the files that carry its science; and how a study reaches
QA and PROD set out (section 3), as the owner asked.

## 1. Claude's independent check of turn 2

Each of the reviewer's facts was read in the code at `19d8fdcc`:

- **Confirmed: S1 (a new release part) would change the engine once.** `src/research/installed_record.py` names
  exactly the parts engine, updater, reporting and launchers (`PARTS`, `parts_now`), and the file lies under
  `src\research\`, which is engine (`code_identity.infrastructure_files`). Claude's turn 1 missed this; S1 is
  withdrawn.
- **Confirmed: S4 (the study inside the reporting part) needs no new mechanism.** See section 3 for the chain,
  checked file by file. **A cost turn 2 did not price:** a change in the reporting part makes every report held
  stale (`reporting/inventory.py`, `made_from`: "the reporting part changed"), so each tree remakes its reports once
  at its next run (manual section 6: after `ALL` about 4 minutes in DEV), at the install and at each later study
  edit. Minutes, not a recalculation; study edits are rare.
- **Confirmed: the receiver starts its own job** (`installer/receiver.py`, `run_tree_job`, `job_after_change`), not
  through `Run_Research.bat`.
- **Confirmed: help exits 0 without a job.** `research_job.py` reads its words with argparse, which also accepts the
  shortened forms `--h`, `--he` and `--hel` (argparse's default abbreviation) and rejects `/?` as an error (exit 2).
- **Found by Claude: a new root command changes the engine once.** The root files a tree ships are
  `code_identity.LAUNCHER_FILES` (`src/research/code_identity.py`; `installer/layout.py`'s `ROOT_FILES` derives from
  it), so adding `Run_Studies.bat` to it is an engine change: DEV's proof (manual 6.3) and one full recalculation in
  every tree at its install (about 15 to 30 minutes on the 3900X; longer on the i5). The owner has said that
  recalculation after an engine or infrastructure change is an accepted cost (entry 898), and accepted it here.

**Claude's challenges (for the reviewer's answer):**

- **C1, the receiver path: not needed.** Every draw is followed by the owner's ordinary `Run_Research.bat`, which
  runs the studies; a study recomputes its whole history each time, so a reading skipped after an install or a copy
  is caught up, whole, by the next ordinary run. Adding the studies to the receiver adds installer code, tests and
  explanation for no scientific gain. The owner reads this as leaving installs and copies as they are.
- **C2 (as revised with the owner): no per-study command for the owner;** each study's small BAT is called only by
  `Run_Studies.bat`, so it is not a command he must find (R-051's concern).
- **C3, evidence proportionate:** the installer's existing tests treat every reporting file alike. New proof: the
  study's tests moved to its new place and role; one test that a release carries the study's files in the reporting
  part; the two BATs seen in the owner's first Windows runs (help; a clean run; a non-clean one if it occurs; a study
  REM-ed out); DEV's report transition; old and moved code compared on the same invented histories (the CSV
  byte-identical, as at entry 1290).

## 2. The joint recommendation, for the owner's decision (each item marked)

1. **The studies run automatically after every clean ordinary research job.** `Run_Research.bat` keeps the job's
   exit code; one FOR line over the words typed notes a help request (`-h`, `--h`, `--he`, `--hel`, `--help`); if the
   code is 0 and there was no help request it calls `Run_Studies.bat`, otherwise it prints one plain line saying the
   studies were skipped and why; it then ends with the job's own exit code, whatever the studies did.
   `Run_Reports.bat` is not changed (a reports run brings no new results). **(recommended)**
2. **Also after the receiver's job (install or copy):** Claude: not needed (C1); the reviewer: recommended in turn 2.
   **(Claude recommends no; the reviewer to say)**
3. **Where the studies live: inside the reporting part, `src\reporting\studies\<study>\` (S4).** No new release part;
   releases, installed checks, plans and `software`/`both` copies carry them as every reporting file (section 3); a
   copy of `data` alone leaves them alone; each tree's study reports stay its own and are never copied. The trade:
   a missing or altered study file stops a QA or PROD command at the existing software check, like any reporting
   file; each study edit remakes every tree's reports once (minutes). **(recommended)** S1 (its own part):
   **(not recommended)**.
4. **`Run_Studies.bat`, a new root command in every tree, and the one list of studies.** Per study, one line calls
   that study's own BAT and one line prints a clearly separate warning if it did not end cleanly; then the next
   study; one closing line. No words, no Python, no parallel work. **A study is switched off by REM-ing its line**,
   which leaves it visible (an edit of the root part: flag and release, nothing remade or recalculated). The owner
   runs it at any time; `Run_Research.bat` calls it after a clean job. Cost: the one engine line of section 1.
   **(recommended)** The alternative without an engine change, a word read by an existing launcher (for example
   `Run_Reports.bat STUDIES`): **(not recommended:** less obvious, and the owner has accepted the cost).
5. **Each study keeps its own small BAT** beside its files (for E_68, `Run_Study_E68.bat`, moved and its tree root
   found four folders up), called only by `Run_Studies.bat`; anything a particular study needs to set up lives in
   that study's own Python. **(recommended)**
6. **No status per study** (nothing like a method's installable or retired flags). A study rides on the reporting
   part's approval (`Make_Installable.bat INFRA`); the list in `Run_Studies.bat` is the switch. **(recommended)**
7. **Where E_68 runs: every tree, each with its own reports, log and continuity** under its own
   `results\studies\E_068\`. **The project's reading is the 3900X PROD's;** the i5's PROD is a cross-check at equal
   histories; QA and DEV are rehearsal and development (four trees are not four independent tests). Forward start
   draws (Powerball 1594, Oz Lotto 1712), the frozen table, the laws, the mixture and the bands unchanged. At its
   start in QA or PROD the study checks the installed software with the existing check. **(recommended)**
8. **What the owner reads after each job** (FORWARD first, then the exploratory PAST), for example:
   `E_68 Powerball through 1596. Forward test, 3 draws: now -0.105 bits, peak 0.000 bits: the 10-bit threshold has
   not been reached.` and `E_68 Powerball past reading (exploratory), 346 draws: now -12.684 bits, peak 0.372 bits:
   not reached.` EMPTY, REFUSED and CONTINUITY UNCERTAIN said plainly, with where the log is. **(recommended)**
9. **A study's identity narrowed to the files that carry its science** (for E_68: `collective_law_v1.py` and
   `study_e68.py`; not its README or BAT), so that a wording fix to a README or a BAT does not make every tree's next
   run CONTINUITY UNCERTAIN. A change to the science itself is made as a new study (a new ID, folder and line), so
   the old record is never touched. This narrows the reviewer's clarification 3 of RAT-127 (all four study files).
   **(recommended)**
10. **RAT-127 amended operationally** (sections 5 and 10 and its operating instructions; items 3, 4, 7 and 9): the
   scientific specification keeps its identity; a short amendment says where and when it runs. **(recommended)**
11. **The transition:** the moved study has new file hashes, so DEV's next run would say CONTINUITY UNCERTAIN (or
   REFUSED at the same last draw). Before the first automatic run, the owner reviews and moves DEV's existing E_68
   reports aside, kept (the README's procedure); no automatic archiving, no restart of the forward wealth, no
   weakening of the guard. QA and the PRODs start with no earlier reports. **(recommended)**
12. **The backup:** the after-job backup is made inside the job, so it holds the studies' earlier reports, not the
   reading just made; the next backup has it. No change to backups. **(recommended)**

## 3. How a new or updated study reaches QA and PROD (the owner's question, 00:37 to 00:42)

"INFRA" in `Make_Installable.bat INFRA` means all the software that is not a method, in five parts, every one in
every release:

| Part | What it holds | A change recalculates? |
|---|---|---|
| engine | `src\` but the three folders below | yes, everything |
| updater | `src\updater\` | no |
| reporting | `src\reporting\`, every file, subfolders included (the studies) | no (the reports remade once) |
| root | the named root files (the BATs, `Run_Studies.bat` among them) | no |
| installer | `installer\` | no |

No step keeps a list of study files; each takes "every file under `src\reporting\`" afresh:

1. **Flag** (`Make_Installable.bat INFRA`, inside the owner's helper 1): the reporting part's fingerprint is computed
   over every file under `src\reporting\` (`code_identity.files_of_part`, recursive) and recorded in
   `src\I_AM_INSTALLABLE` with the other parts'. Any study file added, changed or deleted changes it.
2. **Release** (`Make_Release.bat`, helper 1): refuses unless the recorded fingerprints match the software as it
   stands (`release_tools.refusals`); then copies every file of every part into the release and lists them in
   `RELEASE.json` (`release_tools.members_and_document`).
3. **Install** (`Install_Release.bat`, helpers 2a, 2b and the i5's): compares the release's infrastructure with the
   tree's file by file (`planner.plan_infrastructure`: engine, updater, reporting, root), copies what is new or
   different, removes what the release no longer holds. A copy of `software` from a backup replaces `src\` whole.
4. **Checked every time** in QA and PROD: the installed record holds the reporting part's fingerprint, checked at
   every command's start.

So, for a new or updated study: write it in DEV under `src\reporting\studies\<study>\` and add (or edit) its line in
`Run_Studies.bat`; the reviewer reviews it; try it in DEV; then helper 1, helpers 2a and 2b, and the i5's helper.
Each tree's next run remakes its reports once and then runs the studies.

## 4. What it costs, and the order of work after the owner's decision

- **Code (Claude):** the study moved to `src\reporting\studies\E_068\` (its BAT's tree root, its role check, the
  installed-software check, its plain lines, its identity narrowed); `Run_Studies.bat` (new); `Run_Research.bat` (a
  few lines); the one line in `code_identity.py`; the study's tests moved and extended; one release test; the README
  and the operations manual. No method, no installer file (unless item 2 is chosen).
- **Then:** the reviewer's code review; the amendment ratified by the owner; DEV's old E_68 reports moved aside by
  him; DEV's proof (manual 6.3, for the engine line); helper 1 and a release into QA and both PRODs (each tree
  recalculates once for the engine line and remakes its reports); his first ordinary runs show the lines.
- **Model:** small code and a short amendment; Claude can write them on Opus with the reviewer extra vigilant, or
  wait for Fable, as the owner chooses.

## 5. Differences from what the owner decided or was shown (one line each)

1. RAT-127 (DEV only; `studies\` outside every release) would change: E_68 ships and runs in every tree.
2. `Run_Research.bat` would run `Run_Studies.bat` after a clean job, keeping the job's exit code.
3. The study would move from `studies\E_068\` into the reporting part (`src\reporting\studies\E_068\`).
4. Each study edit would make every tree remake its reports once (the reporting part changed).
5. A new root command, `Run_Studies.bat`, the one list of studies, a study switched off by REM.
6. One engine line (the root command's name): DEV's proof and one full recalculation in every tree, once.
7. E_68's identity would cover its two scientific files only, not all four (the reviewer's clarification 3).
8. The study would print plain-English reading lines after each run.
9. Claude's turn 1 lean (a new `studies` part) is withdrawn: it would recalculate every tree once and add code.
10. If item 2 is not chosen, installs and copies would not run the studies; the next ordinary run catches up.
11. r1's Python runner is withdrawn: the two BATs do the little deciding needed.
