# TASK_T038 outline v0.1 - the launchers, the owner's Ctrl+C, Excel and the inherited lock, on the final build

**Version** v0.1, 7 December 2026, 02:50. **Superseded in part by the owner's decision of 02:07 (entry 777):** no
live Ctrl+C (part B's steps 1 and 3 and Q1, Q2 dropped; a joint proof-read instead); entry 778: no live Excel
check either: T038 is part A alone. **Author:** the Claude web chat, on Opus (Fable unavailable until about
8 December: the reviewer is asked to be extra vigilant). **For:** the owner's two choices and the reviewer's
agreement of the shape, BEFORE the task file is written (to save the review rounds T042 needed). Nothing here is a
run request. Basis: main `8bc916b`; the living system as passed, `b133e8d` (RAT-154); T042 PASS (entry 774).

## 1. What T038 must show (its scope, from RAT-154 section 8.3 item 4 and the reviewer's C05 notes)

1. The **real launchers** (`Run_Research.bat`, `Run_Reports.bat`, `Install.bat`) in a scratch tree with **its own
   `.venv`**, built by that tree's own `create_venv.bat` and `install_upgrade_dependencies_into_venv.bat`, in a
   folder whose path holds **non-ASCII characters**; each launcher's refusals and its success.
2. **CMD's redirected output** (`>` and `2>`) checked **as bytes** (UTF-8 without a signature, CRLF, no NUL, the
   non-ASCII path written correctly).
3. **The Windows entry point at 10 placed workers** through the real launcher (the start lines, `APPLIED: 10 of 10
   workers VERIFIED`, `workers = 10` and `spread = auto` from ENVIRONMENT.ini).
4. **The inherited lock:** an installing command (`Install.bat`) whose child job runs under the lock it holds, with
   10 placed workers; the child leaves the lock for its owner; the install ends normally and removes it.
5. **The owner's own Ctrl+C**, in his own CMD window, once in the methods' phase of a research job and once in a
   reports' run: exit code 4, the lock released, no worker left; then a run that completes and proves the same
   science (`RESULT: SAME`) and current reports.
6. **A workbook held open in Excel** during a reports' run: listed NOT CURRENT, the run otherwise completes; closed,
   the next run makes it current.

Not in T038: the probe; any run at 4 or 8; the i5 (C7, deferred); a real tree (never).

## 2. The proposed shape (KISS; T029, T030 and T042's patterns reused, no new permission)

- **Folder:** `D:\DELETE_ME\a_p_r_i_r\T038_Prüfung\` (the non-ASCII part is in the parent, so each scratch tree's
  name still ends in its role, as rulebook 2A item 5 needs). Trees: `s38_DEV` (with its own `.venv`) and `s38_QA`
  (the install's target, its `.venv` built the same way), both `workers = 10`, `spread = auto`, every path under
  `D:\DELETE_ME\`.
- **Part A, the runner alone, invented results, short** (the launchers started by the runner through `cmd /c`,
  each named with its arguments in the task, rulebook 7(c)): the two `.venv` builds (the one network use, `TMP`,
  `TEMP`, `PIP_CACHE_DIR` inside the folder); each launcher's refusals (no ENVIRONMENT.ini; no `.venv`) and a
  successful `Run_Research.bat --no-update` and `Run_Reports.bat LAST` on invented results, their `>` and `2>`
  files checked as bytes and their start lines checked as in T042 (`check-applied`); then `Install.bat QA` from
  `s38_DEV` (its child job under the held lock at 10 workers; the lock gone at the end; the child's start lines and
  the job-log record checked). A gate by machine, as T042's gate A.
- **Part B, the owner in his own CMD window, real results** (seeded into `s38_DEV` from the real DEV tree by
  reading, as T042; the stored results are the old engine's, so the first job rebuilds everything, about 15 minutes
  at 10 workers, which gives a long methods' phase). The task gives the owner **each command to type, exactly**,
  with its output redirected to a file in the scratch folder (Ctrl+C still reaches the job; he presses it by the
  clock, so he need not watch the output), and the runner checks each file afterwards:
  1. `Run_Research.bat --no-update`, **Ctrl+C about 3 minutes in** (the methods' phase). CMD then asks "Terminate
     batch job (Y/N)?": he answers **N**, so that the launcher returns the job's own exit code; then `echo
     %ERRORLEVEL%`. Expected: 4; the runner checks the output's ending, no lock, the job-log line.
  2. `Run_Research.bat --no-update` again, to the end (about 15 minutes): exit 0; the runner checks the start lines,
     then `compare-science` against the backup made before step 1 (`RESULT: SAME`) and `compare-reports`.
  3. `Run_Reports.bat ALL --workbooks`, **Ctrl+C about 2 minutes in**; N; exit 4; no lock.
  4. He opens one named workbook in Excel and leaves it open; `Run_Reports.bat ALL --workbooks` to the end: exit 0
     (or 1: the manual's code for "done, not cleanly", to be fixed in the task from the code), that workbook listed
     NOT CURRENT, every other one current. He closes Excel; `Run_Reports.bat LAST --workbooks` (or the draw's own
     command): that workbook current; then `check-after-all`.
  Heat: HWMonitor with its CSV log; THERMAL GO before steps 1 to 4; stop at 90 C; O01 as entry 769, **carried in
  the exact launch line the owner types for the runner** (P54-02).
- **Owner replies** (P54-01): at each confirmation step one clarification of an unrecognised reply is allowed while
  nothing starts; only the exact words continue; STOP ends the task.
- **Time:** about 2 hours, attended (part A about 30 minutes, mostly the two `.venv` builds; part B about 75).

## 3. Two choices for the owner

- **Q1. Real results for part B** (recommended: a realistic methods' phase to stop by the clock, and the SAME proof
  after a stop is the point), or invented results (shorter, but the phases last seconds, so a Ctrl+C by hand would
  rarely land in the phase named).
- **Q2. Part B typed by the owner in his own CMD window** (recommended: Ctrl+C is his act and the runner never
  presses it; the runner checks the files after each step), or not at all (then the owner's Ctrl+C stays unproved
  on the final build).

## 4. For the reviewer

Agree or correct the shape (section 2), the CMD "Terminate batch job" handling, and whether part A's invented
install and part B's real runs together meet RAT-154 8.3 item 4 and the C05 notes; then Claude writes the task file
and its program (reusing `TASK_T042_gate.py`'s commands where they fit) for your task review.

END.
