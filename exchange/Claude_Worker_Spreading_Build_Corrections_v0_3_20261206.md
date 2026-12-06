# Worker spreading (RAT-154): corrections to the build for the reviewer's turn 46 (v0.3)

6 December 2026, night. Written by the Claude web chat **on Opus** (the reviewer is asked to be extra vigilant). It
answers turn 46 (`b04d9ff`: CONDITIONAL BUILD PASS; R46-B01, R46-B02, R46-C01 to C03) and changes nothing else of
`462db01` (note v0.2 beside this one). The corrections are one commit, named in Claude's turn 47 with the blobs.
Nothing runs on the owner's PC on this note.

## 1. R46-B01: the incomplete start's APPLIED lines on every startup ending

- **research_job.py:** a new `say_startup_applied(job)`, called in `run_locked`'s `WorkersNotGone`, `PoolFatal` and
  (new) `KeyboardInterrupt` clauses, before each re-raises or ends. It acts only when the pool's block was never
  entered (`job.workers is None`) and no APPLIED was said (`placement['said']`, set by `say_applied`): it says the
  lines from the record already in memory as an incomplete start, and lets any failure of saying them go
  (`except BaseException: pass`), so the ending in progress (exit 3, 4 or 5) stands. No process is asked anything;
  the record holds only the IDs recorded as each worker started; the suspect's entry names its own recorded ID, never
  the number its handle named. A completed start never says a second APPLIED.
- **report_job.py:** the same, as a small local function over `started_workers` and a said flag, in the
  `WorkersNotGone`, `PoolFatal` and (new) `KeyboardInterrupt` clauses of the worker block.
- **Exit codes, lock, log, backup:** unchanged. The latch still decides exit 5 first; an ordinary stop during the start
  keeps exit 4 (and now says what was recorded).
- **Tests:** every both-job contradiction path (`test_a_contradiction_in_the_research_job`,
  `..._under_an_inherited_lock`, `test_a_mark_that_cannot_be_written`, `test_a_second_interrupt_at_each_real_seam`,
  `test_an_artificial_interruption_before_the_clean_up`, `test_the_reports_job`) now asserts the partial APPLIED
  line with the exact started process IDs (the test's own, kept when its calls were bound), the suspect's NOT PLACED
  line with its own recorded ID, a never-reached worker's NOT REACHED line, that the handle's made-up number is not
  shown, and that they come before the ending. `test_a_diagnostic_that_cannot_be_said_does_not_divert_exit_5`: an
  output that fails on the APPLIED lines (an error after a contradiction; an interruption after an ordinary worker
  not proved gone) still ends with exit 5, the lock kept, no log, no backup. The ordinary-stop test asserts the stop
  says what was recorded.

## 2. R46-B02: a real Ctrl+C after the actual clean-up; the test's own workers

- The "after the clean-up" wrappers (research job, reports job, and now the inherited lock too) call the real
  `_force_end` first and, in their `finally`, raise a **real SIGINT after it has restored its handler**, then the
  synthetic KeyboardInterrupt. The real-entry wrappers stay; the research "between the pool and the lock" case was
  already after the clean-up; the artificial-boundary test stays, labelled.
- The reports and inherited cases now also assert no task or shared value sent and the suspect's own pipe end closed
  (with the exit-2 assertion).
- **The test's own workers:** `Planted.bind` (called when the pool asks for its calls, after every worker has
  started) keeps every started worker object and its process ID, so the clean-up covers all of them even if an
  assertion fails before any call reached one. No production change, no new timeout.

## 3. R46-C01 to C03

- **C01:** `fx.assert_applied(..., require_placed=True)` for the 8-and-10 tests (research and reports): every
  worker VERIFIED, without a second reading of the layout, so a fall back to unplaced fails them. The reports'
  reference asserts its inline APPLIED; each compared run and its no-op run assert their count's APPLIED. The
  every-PID test now skips 10 visibly ("only N usable processors") rather than silently. **For T042** (not built
  here): the gate requires, by name and from the test runner's own output, `test_one_two_and_four_workers_write_the_
  same`, `test_eight_and_ten_placed_workers_write_the_same`, their two reports counterparts, and
  `WindowsPlacement.test_every_worker_reads_its_own_planned_core` with both its 4 and 10 subtests run and passed (no
  skip counted as a pass).
- **C02:** `die_words` counts only the credible records the plan relies on, saying "of m" when others hold none of
  the job's processors; AVAILABLE shows a disagreement between Python's usable count and the process mask (both
  numbers; nothing is placed). Test: `test_available_counts_only_the_dies_relied_on_and_shows_a_count_disagreement`.
  No change to the allocator, the checks or the decisions.
- **C03 (evidence, stated precisely):** v0.2's suite run executed 1201 tests and skipped 4 (Windows-only): not
  Windows proof. Its planted faults were 33 caught by named failing tests and 1 (removing the Ctrl+C latch) caught by
  a hang ended with its own process group, disclosed; fault 25 was rerun after its own syntax error.

## 4. Evidence for these corrections (the cloud: Linux, Python 3.15.0b4, 2 processors)

- **The new and affected tests:** `test_research_worker_placement` 28 and `test_research_processor_layout` 28 (2
  Windows-only skipped), OK.
- **The suite:** the whole DEV suite ran 1207 tests in 807.7 s: **1203 executed, OK; 4 skipped** (the Windows-only
  tests; not Windows proof).
- **Planted faults for these corrections:** 5 of 5 caught, each by named failing tests
  (`exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/planted_faults_output_v0_3_20261206.txt`). One (a failed
  diagnostic diverting exit 5) was first MISSED: `say_applied` already lets an ordinary output error go, so the
  outer guard matters only for an interruption while the lines are said after an ordinary worker not proved gone;
  the test now covers that case and catches it. Unaffected earlier faults were not rerun.
- **Full fingerprints (SHA-256) after the corrections:**
  - engine `dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7`
  - reporting `db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce`
  - updater `69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c` (unchanged)
  - launchers `d509ec38322be50a0a7ae2c9a61cdb7528f1def87a0c2fc3045711198d630871` (unchanged)

## 5. Files changed since `462db01`

`src/research/research_job.py` (`say_startup_applied`, the said flag, the KeyboardInterrupt clause);
`src/reporting/report_job.py` (the same); `src/research/processor_layout.py` (`die_words`, the disagreement words);
`tests/research_fixtures.py` (`require_placed`); `tests/test_research_job_workers.py`,
`tests/test_research_report_workers.py` (`require_placed`, the reports' reference and no-op APPLIED);
`tests/test_research_worker_placement.py`; `tests/test_research_processor_layout.py`. `work_pool.py`, `tree_lock.py`,
`settings.py`, the manual, the example file and the tester are as in `462db01`. Outside DEV: `planted_faults.py`
(five faults added) and its v0.3 output.
