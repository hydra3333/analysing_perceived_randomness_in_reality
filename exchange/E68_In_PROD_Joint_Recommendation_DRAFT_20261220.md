# E_68 in PROD and QA: joint recommendation - DRAFT for the reviewer (Claude, turn 3)

20 December 2026, 00:06. Drafted by the Claude web chat **on Opus** (the reviewer is asked to stay extra vigilant)
from Claude's turn 1 (`exchange/Claude_E68_In_PROD_Options_Turn_1_20261219.md`, entry 1299) and the reviewer's
turn 2 (`exchange/ChatGPT_E68_In_PROD_Options_Turn_2_20261219.md`, `19d8fdcc`). It becomes the joint
recommendation when the reviewer agrees; then it goes to the owner for his formal decision. Nothing is built,
released or run by it.

**Revision r1 (00:20), the owner's points of 00:17 and 00:18 folded in:** the decision after a job is made in
Python, not in the BAT (item 1); `Run_Reports.bat` unchanged (item 1); **a way to run the studies at any time, all
of them or one, each failure reported and the rest carried on** (items 7, 10, 11); a simple runner, one study after
another, no per-study BAT (item 11); a new root command costs one engine change (item 10, checked in the code);
differences 5, 9 and 10.

## 1. Claude's independent check of turn 2

Each of the reviewer's facts was read in the code at `19d8fdcc`:

- **Confirmed: S1 would change the engine once.** `src/research/installed_record.py` names exactly the parts
  engine, updater, reporting and launchers (`PARTS`, `parts_now`), and the file lies under `src\research\`, which is
  engine (`code_identity.infrastructure_files`). A new part therefore costs one full recalculation in every tree
  (manual section 6: about 15 to 30 minutes on the 3900X) and a transition for old records. Claude's turn 1 missed
  this; S1 is no longer the lean.
- **Confirmed: S4 needs no engine change.** `src/reporting/` is the reporting part (`code_identity.reporting_files`,
  recursive), already carried by releases, checked by the installed record, planned and copied by `software` and
  `both`. **A cost turn 2 did not price, which the owner should know:** a change in the reporting part makes every
  report held stale (`inventory.py`, the `made_from` comparison: "the reporting part changed"), so each tree remakes
  its reports once at its next run (manual section 6: "after ALL about 4 minutes" in DEV; PROD's similar), and the
  change goes through the ordinary flag (`Make_Installable.bat INFRA`) and release. That happens once at the
  install and again at each later edit of the study: minutes, not the engine's half hour, and study edits are rare.
- **Confirmed: the receiver starts its own job.** `installer/receiver.py`, `run_tree_job` and `job_after_change`:
  an install or a copy into an established tree runs the tree's job directly, not through `Run_Research.bat`.
- **Confirmed: help exits 0 without a job** (`research_job.py` uses argparse), so a BAT that runs the study after a
  0 must not treat `-h` / `--help` as a job.

**Claude's challenges (for the reviewer's answer in its review of this draft):**

- **C1, the receiver path: not needed, in Claude's view.** The owner's aim is that the study is not forgotten. Every
  draw is followed by his ordinary `Run_Research.bat`, which (R1) runs the study; the study recomputes its whole
  history each time, so a reading skipped after an install or a copy is caught up, whole, by the next ordinary
  run. Adding the study to the receiver puts more code in the installer, more tests and more paths to explain, for
  no scientific gain. Simplicity first: R1 only, and the receiver left as it is. (The owner may still choose it.)
- **C2, the separate launcher: drop it** (revised in r1: replaced by one root command for all studies, item 10).
  Under S4 the study's own BAT would sit four folders deep in `src\` (a
  command that is hard to find, R-051's very concern). With R1, `Run_Research.bat` is how the study runs; to rerun a
  refused or failed study, the owner runs `Run_Research.bat` again (a job with nothing new to do is quick). The study
  keeps three files: its law module, its program and its README.
- **C3, the minimum evidence: proportionate, not new frameworks.** Turn 2's section 5 is a good list of what must be
  true; most of it is already proved by the installer's existing tests, which treat every reporting file alike.
  New proof needed: the study's tests at its new place and role (moved, not rewritten); one test that the release
  inventory carries the study's files in the reporting part; the BAT's skip and keep-the-code behaviour seen in the
  owner's first runs on Windows (help; a clean run; and, if it occurs naturally, a non-clean one); and the
  transition of DEV's existing reports. Old and moved code compared on the same invented histories (the CSV
  byte-identical, as at entry 1290).

## 2. The joint recommendation, for the owner's decision (each item marked)

1. **When it runs: automatically after every clean ordinary research job (R1).** `Run_Research.bat` stays thin
   (the owner's BAT principle of 10 December): it keeps the job's exit code, hands that code and the words typed
   to the studies runner (item 11), then returns the job's code unchanged, whatever the studies did. **The runner,
   in Python, makes the decisions:** it runs nothing after a help request (`-h`, `--help`) or after a job that was not
   clean (any code but 0), and says in a plain line that the studies were skipped and why. `Run_Reports.bat` is not
   changed: a reports run changes nothing the study reads (only a research job brings new results).
   **(recommended)**
2. **Also after the receiver's job (install or copy):** Claude: not needed (C1); the reviewer: recommended in turn 2.
   **(Claude recommends no; the reviewer to say in its review of this draft)**
3. **How it is shipped: inside the reporting part, at `src/reporting/studies/E_068/` (S4).** No engine change, no
   new part; releases, installed checks, plans and `software`/`both` copies carry it as they carry every reporting
   file; a copy of `data` alone leaves it alone; each tree's study reports stay its own and are never copied. The
   trade: a missing or altered study file stops a QA or PROD command at the existing software check, like any
   reporting file; and each study edit remakes every tree's reports once (minutes). **(recommended)** S1 (its own
   part) is cleaner but costs one full recalculation in every tree: **(not recommended)**.
4. **Where it runs: every tree, each with its own reports, log and continuity under its own `results\studies\E_068\`.**
   **The project's reading is the 3900X PROD's;** the i5's PROD is a cross-check at equal histories, and QA and DEV
   are rehearsal and development (four trees are not four independent tests). Forward start draws (Powerball 1594,
   Oz Lotto 1712), the frozen table, the laws, the mixture and the bands are unchanged. **(recommended)**
5. **RAT-127 amended operationally** (sections 5 and 10 and its operating instructions): the scientific
   specification keeps its identity; a separate short amendment says where and when it runs. **(recommended)**
6. **What you will read after each job** (FORWARD first, then the exploratory PAST), for example:
   `E_68 Powerball through 1596. Forward test, 3 draws: now -0.105 bits, peak 0.000 bits: the 10-bit threshold has
   not been reached.` and `E_68 Powerball past reading (exploratory), 346 draws: now -12.684 bits, peak 0.372 bits:
   not reached.` EMPTY, REFUSED and CONTINUITY UNCERTAIN said plainly, with where the log is; a study failure is a
   clearly separate warning and never changes the job's result. **(recommended)**
7. **No launcher per study** (C2, as revised): `Run_Study_E68.bat` is dropped; the studies run after each job
   (item 1) and by the one root command of item 10, all of them or one named. **(recommended)**
8. **The transition:** the moved study has new file hashes, so DEV's next run would say CONTINUITY UNCERTAIN (or
   REFUSED at the same last draw). Before the first automatic run, you review and move DEV's existing E_68 reports
   aside, kept (the README's procedure); no automatic archiving, no restart of the forward wealth, no weakening of
   the guard. QA and the PRODs start with no earlier reports. **(recommended)**
9. **The backup:** the after-job backup is made inside the job, so it holds the study's earlier reports, not the
   reading just made; the next backup has it. No change to backups. **(recommended)**
10. **Running the studies at any time (the owner, 00:17): one root command in every tree, `Run_Studies.bat`**,
   with no words for all studies or a study's name for one (`Run_Studies.bat E_68`). It starts the same runner as
   item 1, takes no research job and fetches nothing. **Its cost, checked in the code:** the root commands a tree
   ships are listed in `src/research/code_identity.py` (`LAUNCHER_FILES`, from which `installer/layout.py`'s root
   files come), which is engine; a new root command therefore changes the engine once: DEV's proof (manual 6.3)
   and one full recalculation in every tree at its install (about 15 to 30 minutes on the 3900X; longer on the i5).
   The owner has said before that recalculation after an engine or infrastructure change is an accepted cost
   (entry 898). **(a) `Run_Studies.bat` with that one-off cost (recommended):** clear, found where every
   other command is (R-051's concern). **(b) No new root command:** a word read by an existing launcher before it
   starts its program (for example `Run_Reports.bat STUDIES`), no engine change, less obvious.
   Note: if the engine changes anyway for (a), S1's objection (item 3) is only its larger code, not the
   recalculation; Claude still prefers S4 as the smaller change.
11. **The studies runner, kept simple (the owner, 00:18: "no multitasking or anything complex"):** one Python
   program in the reporting part, `src/reporting/studies/run_studies.py`. It runs the studies **one after another,
   in a fixed list** (one line per study; a new study adds a line), each by calling that study's own `main`; a study
   that refuses or fails is reported in a clearly separate warning and the next one runs; it ends with one summary
   line. No parallel work, no scheduling, no discovery of folders. Anything a particular study needs to set up
   lives in that study's own Python, not in a BAT (the owner's BAT principle). Used by both item 1 and item 10.
   **(recommended)**

## 3. What it costs, and the order of work after your decision

- **Code (on Opus, Claude):** the studies runner and (if item 10 a) `Run_Studies.bat` with its one line in
  `code_identity.py`; the study moved to `src/reporting/studies/E_068/` (three files), its role check
  widened, the QA/PROD installed-software check at its start, its plain-English lines; `Run_Research.bat` (a few
  lines); the study's tests moved and extended; one release-inventory test; the README and the operations manual.
  No engine file, no method, no installer file (unless item 2 is chosen).
- **Then:** the reviewer's code review; the amendment ratified by you; DEV's old E_68 reports moved aside by you;
  `Make_Installable.bat INFRA` and a release into QA and both PRODs with your helpers (each tree remakes its reports
  once; nothing is recalculated); your first ordinary runs show the lines.
- **Model:** the amendment and this code are small; Claude can write them on Opus with the reviewer extra vigilant,
  or wait for Fable, as you choose.

## 4. Differences from what the owner decided or was shown (one line each)

1. RAT-127 (DEV only; `studies\` outside every release) would change: the study ships and runs in every tree.
2. `Run_Research.bat` would run the study after a clean job, keeping the job's exit code.
3. The study would move from `studies\E_068\` into the reporting part (`src\reporting\studies\E_068\`).
4. Each study edit would make every tree remake its reports once (the reporting part changed).
5. The study's own launcher `Run_Study_E68.bat` would be replaced by one root `Run_Studies.bat` (all or one study).
6. The study would print plain-English reading lines after each run.
7. Claude's turn 1 lean (a new `studies` part) is withdrawn: it would recalculate every tree once.
8. If item 2 is not chosen, installs and copies would not run the study; the next ordinary run catches it up.
9. If item 10 (a) is chosen, the engine changes once (a new root command name): DEV's proof and one full
   recalculation in every tree.
10. A studies runner program would be added to the reporting part.
