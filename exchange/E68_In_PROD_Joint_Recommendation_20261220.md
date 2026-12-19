# E_68 in PROD and QA: joint recommendation of the Claude web chat and the reviewer, for the owner's decision

20 December 2026, 00:52. Agreed by both AIs: Claude's draft r2
(`exchange/E68_In_PROD_Joint_Recommendation_DRAFT_20261220.md`, `9da0e78e`) with the reviewer's turn 4 amendments
(`exchange/ChatGPT_E68_In_PROD_Turn_4_20261220.md`, `be1fbea4`), which Claude checked and accepts. The path:
Claude's turn 1 (entry 1299), the reviewer's turn 2 (`19d8fdcc`), the drafts r1 and r2 with the owner (entries 1300
to 1302), the reviewer's turn 4. The discussion was on Opus; the reviewer was extra vigilant throughout. **Nothing is
built, released or run by this paper;** each item is for the owner's decision, each marked.

## 1. The aim, and the answer in one paragraph

The owner (19 December): E_68 must not sit in DEV "unremembered to be run"; it should run by itself after each
research job, in PROD and QA, with plain English he can read. **The answer:** the study moves into the reporting
part of the software, which every release already carries and every QA and PROD command already checks; a new root
command, `Run_Studies.bat`, holds the one list of studies; `Run_Research.bat` calls it after every clean ordinary
job; each study prints a few plain lines. No Python runner, no new release part, no change to installs or copies, no
status per study. The one cost of note: adding a root command's name is an engine change, so every tree
recalculates once (the owner has accepted this).

## 2. The items for the owner's decision

1. **The studies run automatically after every clean ordinary research job.** `Run_Research.bat` saves the job's
   exit code on the line straight after the job. If the code is not 0, it prints one plain line ("the studies were
   skipped: the job did not end cleanly") and does not look at the words. If it is 0, it looks through the words
   typed for a help request (any word beginning `-h`, which covers `-h` and grouped `-hh`, or `--h`, `--he`, `--hel`,
   `--help`, which argparse accepts as help). For a help request it prints a plain line and runs nothing; otherwise it
   calls `Run_Studies.bat` with no words. It always ends with the job's own exit code, whatever the studies did. The
   exact BAT form (a short SHIFT loop or a FOR) is settled at the code review and tested on Windows (item 13).
   `Run_Reports.bat` is not changed. **(recommended)**
2. **Installs, copies and report-only runs are not changed.** The job an install or a copy runs does not run the
   studies; the next ordinary `Run_Research.bat` does, and a study recomputes its whole history each time, so every
   scored line is caught up. (What a skipped run cannot do is publish that draw's NEXT law before the draw; nothing
   claims it did.) The reviewer withdrew its receiver proposal. **(recommended, jointly)**
3. **Where the studies live: in the reporting part, `src\reporting\studies\<study>\`.** No new release part; every
   release, install, `software`/`both` copy and installed check carries them as it carries every reporting file
   (section 3); a copy of `data` alone leaves them alone; each tree's study reports stay its own and are never
   copied between trees. The trade: a missing or altered study file stops a QA or PROD command at the existing
   software check, like any reporting file; and any edit in the reporting part (a study's README or BAT included)
   makes each tree remake its ordinary reports once at its next run (minutes; nothing recalculated; E_68's own
   history untouched). **(recommended, jointly)**
4. **`Run_Studies.bat`: a new root command in every tree, the one list of studies, a study switched off by REM.**
   Each study is **one line**, a call to a small label inside `Run_Studies.bat` that runs that study's BAT and, if it
   did not end cleanly, prints a clearly separate warning and notes the failure. REM-ing that one line switches the
   study off **with its warning check** (a bare call with a separate check line would leave a stale check behind:
   the reviewer's catch). It goes through the whole list whatever happens; it ends with one closing line, and with
   exit code 0 if every study switched on ended cleanly (or none is on), 1 if any did not. When `Run_Research.bat`
   calls it, the research job's own code is still the one returned. The owner runs it at any time. A switched-off
   study is still shipped and checked. The list is changed in DEV and released, never edited in an installed tree.
   **(recommended, jointly)**
5. **Each study keeps its own small BAT** beside its files (E_68: `Run_Study_E68.bat`, moved; it and the Python find
   the tree four folders up), called only by `Run_Studies.bat`; quoted paths, the tree's own isolated Python, the
   study's own exit code passed back. Anything a study needs to set up lives in its own Python. **(recommended)**
6. **No status per study:** no installable or retired flags. A study rides on the reporting part's INFRA approval;
   the list is the switch. **(recommended, jointly)**
7. **E_68 runs in every tree, each with its own reports, log and continuity** under its own
   `results\studies\E_068\`. **The project's reading is the 3900X PROD's;** the i5's PROD is a cross-check at equal
   histories; QA and DEV are rehearsal and development (four trees are not four independent tests). It reads both
   games' accepted histories even after a one-game job (`--game`), fetching neither; each game's line names its own
   last draw, so one game cannot look newly updated when it is not. In QA and PROD it runs the existing installed-
   software check under its lock before computing anything, standalone runs included. Forward start draws
   (Powerball 1594, Oz Lotto 1712), the frozen table, the laws, the mixture and the bands unchanged.
   **(recommended, jointly)**
8. **What the owner reads after each job**, FORWARD first, then the exploratory PAST, on DONE and LEFT AS IS alike,
   for example: `E_68 Powerball through 1596. Forward test, 3 draws: now -0.105 bits, peak 0.000 bits: the 10-bit
   threshold has not been reached.` then `E_68 Powerball past reading (exploratory), 346 draws: now -12.684 bits,
   peak 0.372 bits: not reached.` EMPTY, REFUSED and CONTINUITY UNCERTAIN said plainly; a refusal before the study's
   log could be opened says so (no log line to look for); one game done and the other refused both shown.
   **(recommended, jointly)**
9. **E_68's continuity identity narrowed to its two scientific files** (`collective_law_v1.py`, `study_e68.py`),
   while all four files (with the README and BAT) stay required as present, ordinary files. Today one list does both
   jobs; it becomes two (the reviewer's catch). A README or BAT wording fix then leaves the study's identity alone; any
   change to either Python file (a console message included) still trips the guard. A change to the science itself
   is made as a new study (a new ID, folder and list line), so an old record is never touched. This narrows the
   reviewer's clarification 3 of RAT-127. **(recommended, jointly)**
10. **RAT-127 amended operationally,** as a separate short amendment recorded before the first operational use
    (where and when the study runs; items 3, 4, 7 and 9); the ratified scientific specification keeps its identity.
    **(recommended, jointly)**
11. **The transition in DEV:** the moved study's identity differs, so DEV's next run would say CONTINUITY UNCERTAIN
    (or REFUSED at the same last draw). Before the first run by either command, the owner moves DEV's existing E_68
    reports aside, kept (the README's procedure); Claude compares their scored lines and NEXT laws with the moved
    code's. No automatic archiving, no restart of the forward wealth, no weakening of the guard. QA and the PRODs
    start with no earlier reports. **(recommended, jointly)**
12. **Backups unchanged:** the after-job backup is made inside the job, before the studies, so it holds their
    earlier reports; the next backup holds the new reading. **(recommended, jointly)**
13. **The evidence, proportionate:** the study's tests moved and extended (place, role, both identity lists: a
    README or BAT change leaves identity alone, a Python change trips the guard, a missing file is still caught);
    one release test that the study's files are in the reporting part and `Run_Studies.bat` in the root part; old
    and moved code giving byte-identical CSVs for both games on the same invented histories; and **one small
    Windows check of the two BATs**, in a throwaway folder under `D:\DELETE_ME`, with a stand-in job and a stand-in
    study (job 0 then a study failing: one warning, outer 0; job 1: no study, outer 1; a study REM-ed after a
    failure: no stray warning; help in several forms, no words, one game, a rebuild word; `Run_Studies.bat`'s own
    exit code). Claude would write it as one local-runner task, so it costs the owner little. The installer's
    existing tests cover the rest. **(recommended, jointly)**

## 3. How a new or updated study reaches QA and PROD

"INFRA" in `Make_Installable.bat INFRA` means all the software that is not a method, in five parts, every one in
every release:

| Part | What it holds | A change recalculates? |
|---|---|---|
| engine | `src\` (with `methods\_common\`) but the method folders, `updater\` and `reporting\` | yes, everything |
| updater | `src\updater\` | no |
| reporting | `src\reporting\`, every file in every subfolder (the studies), caches and compiled files left out | no (ordinary reports remade once) |
| root | the named root files (the BATs, `Run_Studies.bat` among them) | no |
| installer | `installer\` | no |

No step keeps a list of study files; each takes "every file under `src\reporting\`" afresh:

1. **Flag** (`Make_Installable.bat INFRA`, in the owner's helper 1): the reporting part's fingerprint over every file
   under `src\reporting\` (`code_identity.files_of_part`, recursive), recorded in `src\I_AM_INSTALLABLE` with the
   others'. A study file added, changed or deleted changes it. (An edit of `Run_Studies.bat` alone changes the root
   part's, not the reporting part's.)
2. **Release** (`Make_Release.bat`, helper 1): refuses unless the recorded fingerprints match the software as it
   stands (`release_tools.refusals`); then ships every file of every part, listed in `RELEASE.json`
   (`release_tools.members_and_document`).
3. **Install** (`Install_Release.bat`, helpers 2a, 2b and the i5's): compares the release's infrastructure with the
   tree's file by file (`planner.plan_infrastructure`), copies what is new or different, removes what the release no
   longer holds. A copy of `software` from a backup replaces `src\` whole. The job the install runs does not run the
   studies (item 2); the tree's next ordinary run does.
4. **Checked** in QA and PROD by every command that uses the existing installed-software check, and by the study
   itself (item 7): the installed record holds the reporting part's fingerprint.

For a new or updated study: Claude writes it in DEV under `src\reporting\studies\<study>\` and adds (or edits) its
line in `Run_Studies.bat`; the reviewer reviews it; it is tried in DEV; then helper 1, helpers 2a and 2b, and the
i5's helper. Each tree's next ordinary run remakes its reports once and runs the studies.

## 4. What it costs, and the order of work after the owner's decision

- **Code (Claude):** the study moved to `src\reporting\studies\E_068\` (its BAT's and Python's tree root, any role,
  the installed check, the plain lines, the two identity lists); `Run_Studies.bat` (new); `Run_Research.bat` (a
  few lines); the root command's name added to `code_identity.LAUNCHER_FILES` (the one engine line); the tests of
  item 13; the study's README and the operations manual. No method, no installer file.
- **Then, each on the owner's word:** the reviewer's code review; the amendment (item 10) ratified; the Windows
  check of item 13 (a local-runner task); DEV's old E_68 reports moved aside; DEV's proof (manual 6.3) for the engine
  line, about 15 to 30 minutes; helper 1 and a release into QA and both PRODs, where each tree recalculates once
  (about 15 to 30 minutes on the 3900X; longer on the i5) and remakes its reports; then his ordinary runs show the
  lines.
- **Model:** small code and a short amendment: Claude can write them on Opus with the reviewer extra vigilant, or
  wait for Fable, as the owner chooses.

## 5. Differences from what the owner decided or was shown (one line each)

1. RAT-127 (DEV only; `studies\` outside every release) would change: E_68 ships and runs in every tree.
2. `Run_Research.bat` would call `Run_Studies.bat` after a clean, non-help job, keeping the job's exit code.
3. The study would move from `studies\E_068\` into the reporting part (`src\reporting\studies\E_068\`).
4. Any reporting-part edit (a study's README or BAT included) would make every tree remake its reports once.
5. A new root command, `Run_Studies.bat`: the one list; one line per study, its warning bound to it; REM to switch off.
6. One engine line (the root command's name): DEV's proof and one full recalculation in every tree, once.
7. E_68's identity would cover its two Python files only; all four files still required (clarification 3 narrowed).
8. The study would print plain-English reading lines after each run, and check QA/PROD software at its start.
9. Installs, copies and report-only runs would not run the studies; the next ordinary run catches up.
10. Withdrawn along the way: a new `studies` release part (turn 1), the receiver hook (turn 2), a Python runner (r1).
11. A small Windows check of the BATs, by a local-runner task, is added to the evidence.
