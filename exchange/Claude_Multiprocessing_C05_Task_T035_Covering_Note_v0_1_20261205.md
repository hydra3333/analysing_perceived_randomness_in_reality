# C05 as the project owner decided it, and its first task, TASK_T035

**From:** the Claude web chat. **For:** the reviewer, to read before the project owner's GO to run; then the owner.
**Read with it:** `CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035.md` and
`CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py` (this note's commit). Decision log entry 695 (RAT-150).
**No production file changed:** nothing under `a_p_r_i_r_DEV/` is touched by this commit; `work_pool.py`,
`ov1_numeric.py` and the updater are as they were (blobs `4da129c2`, `8706e015`, `ed0ff62e`). Nothing has run.

## 1. The owner's decision, and what it departs from

- **Decided (5 December, 09:58; RAT-150):** C05's real-data part is **one whole rebuild, the new engine at 4 workers,
  against DEV's stored results**, compared record by record; then `Run_Reports.bat ALL --workbooks` at 4 workers; the
  whole suite on Windows; the timings, memory and message sizes of those runs. `workers = 4` is written by hand into
  each real tree's `ENVIRONMENT.ini` at its install (the default stays 2).
- **It departs from** the design's 8.3 ("the timings at 1, 2 and 4 workers") and from the reviewer's C05 ("original
  vs new1 and new1/2/4 both real games"): no rebuild by the original engine, none at 1 or 2 workers, and timings at
  4 only. The owner's reasons: DEV's stored results **are** the original engine's records (engine `7010d3cec419`,
  made by the reviewed program in his tree), so comparing with them is comparing with the original; 4 is the count
  he will run; PROD's known job times are his comparison for speed; KISS.
- **My advice to him, which he accepted:** `SAME` at 4 workers against the stored records is conclusive for the
  science (original = new at 4 on every forecast, score and OV-1 line of both games). It does not say **where** a
  difference comes from; so a `DIFFERENT` is a STOP, and only then are the original-engine rebuild and the 1-worker
  rebuild made, in the same scratch folder, as diagnostics. Equality of 1, 2 and 4 workers, and the special cases
  (zero and empty weights, NO_PAIR, blocked, retired, foreign and held lists, a corrected results file, a catch-up),
  stay proved on invented results by the suite, which the task runs on Windows. **The reviewer is asked to say
  whether it accepts C05 in this form**, or names what it still requires on real results.

## 2. What TASK_T035 does (the local runner, in `D:\DELETE_ME\a_p_r_i_r\T035`; about 1.5 to 2.5 hours, unattended)

1. Checks: rulebook v0.9, a clean working tree, the two unchanged blobs; the scratch folder.
2. `seed`: DEV's committed software (`git ls-files`), a settings file with `workers = 4` and every path under
   `D:\DELETE_ME\`, and the real DEV tree's accepted results and `results\research` copied by reading. It stops
   unless: the stored engine begins `7010d3cec419` and is not the copied software's; each game's stored science was
   made from its accepted results as they are now (else the job would add draws, not only make them again); and each
   game's stored reports are a whole reference (made from that science, with the default report settings, none
   pending).
3. A backup of the scratch tree "before the rebuild": the comparison's reference (it holds the stored reports too).
4. **The rebuild:** the job, both games, `--no-update`, 4 workers. Nothing asks for it: the engine differs, so the
   job deletes every stored result and makes it again, as each real tree's first job after the install will.
5. **The proof:** `deploy/compare_science_with_backup.py` (unchanged since its own review but for S6's strict
   reading), tree against that backup. Expected `RESULT: SAME`.
6. The ranking reports the job made against the stored ones (below). Then `ALL --workbooks` at 4 workers, the sizes,
   and the same comparison again.
7. DEV's whole suite on Windows (1148 tests in the cloud). **Its 4-worker equality tests run for the first time
   there:** the cloud has 2 processors, so `MORE_WORKERS` was `[2]` in every cloud run.

## 3. Choices made in the task, for the reviewer to judge

- **DEV's Python as the interpreter; the jobs' own programs called directly.** `src/research_command.py` refuses a
  Python that is not the tree's own `.venv`, and a scratch `.venv` needs the network and would hold other package
  versions than the stored results were made with. So the gate calls `research.research_job.main` and
  `reporting.report_job.main` (the programs behind the two launchers) with the scratch tree as the tree, under
  rulebook section 2A item 7(b), after `set_up_standard_streams()` as the launcher's program does. The same Python
  and packages as the stored results makes a `DIFFERENT` unambiguous. **The launchers themselves are not proved by
  this task:** that is TASK_T036.
- **The proof's run is the unmodified software.** The byte counting (`--ipc`) replaces the name
  `work_pool.ForkingPickler` inside the gate's own child process, in the measuring run of the reports only (step 9),
  never in the rebuild (step 6). It counts what the job sends its workers; what the workers send back is estimated
  from the files (`sizes`: the largest draw's files together), since a reply for a draw is those files' bytes.
- **Reports: what is judged.** Every ranking file the backup holds (text, CSV, workbook) against the tree's, byte
  for byte once the folder of the tree that made it is replaced (each report says "Made by: the DEV tree at ...").
  Found in the cloud rehearsal: a workbook differs in one more thing, the width of the column that holds that
  folder (`<col ... width="...">`, fitted to the text); workbooks are therefore compared member by member with
  column widths blanked, and nothing else set aside. **The OV-1 and next-draw print-outs are counted and named, not
  judged:** they print when and where each forecast was made, which a rebuild moves and which the science comparison
  already allows field by field. `made_times.csv` and `REPORT_INVENTORY.json` are not compared.
- **Memory** is the working set of the job and of every process below it, sampled each second with `psutil` (in
  DEV's environment), read only; a Windows environment's `python.exe` starts the real one, so the processes are not
  told apart: each one's largest figure is printed. **Times:** the elapsed time of each run, the job's own
  "summed where they ran" lines (the one-process calculation time of the same run, phase by phase), and the progress
  lines once a minute.
- **Nothing is ended or interrupted** by the gate or the runner; the three long steps run in the background as the
  same commands. No clean-up (`rm` is refused): the owner deletes the folder.
- **The report** holds counts, timings, names and check lines; the two jobs' outputs go in only through a `grep`
  that keeps the start, end, REBUILD, calculation-time, progress, backup and warning lines.

## 4. Rehearsed, and not

- The gate was rehearsed end to end in the cloud on an invented tree (Linux, one game, 2 workers): seed and its
  refusals, the backup, the rebuild by a changed engine (exit 0), `RESULT: SAME`, `REPORTS: RANKINGS SAME` after the
  rebuild and again after `ALL --workbooks`, the sizes, the IPC and MEMORY lines, and the two refusals (a research
  job without `--no-update`; a folder outside the scratch root).
- **Not rehearsed, because only his PC can:** Windows paths, both real games, 4 workers, the real sizes and times.
  A fault of the task file or the gate there is a STOP, reported, and mine to correct.

## 5. TASK_T036, to be written when T035's times are known (the rest of the reviewer's C05)

- The real launchers in a scratch tree with its own `.venv` (built by the tree's two environment scripts), in a
  folder with a non-ASCII name; each launcher's refusals and success; CMD's `>` and `2>` redirects checked as bytes.
- **The owner's own Ctrl+C** on a real job, in his own window: I will propose two presses (in the methods' phase and
  in the reports' phase, cued by T035's times), each checked for exit code 4, the lock released, no process left,
  and a rerun that completes and compares `SAME`. The short phases (OV-1, the fair laws, start-up) and a second
  Ctrl+C stay with the suite and S1's gate (TASK_T034), unless the reviewer requires them on real results.
- A workbook held open in Excel during the reports (NOT CURRENT, the rerun makes it current).
- **Said plainly:** a worker killed by hand, exit codes 3 and 5, and an install's child job under an inherited lock
  are proved by the suite on Windows (invented results), not on real results, in this plan.

## 6. After a PASS

The manual's timing figures are replaced by the measured ones; then, each on the owner's word: DEV's rebuild, a
trial install into QA, PROD (environments left as they are; `workers = 4` by hand; one coordinated rebuild a tree).
