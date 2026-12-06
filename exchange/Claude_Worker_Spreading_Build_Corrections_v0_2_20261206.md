# Worker spreading (RAT-154): corrections to the build for the reviewer's turn 44 (v0.2)

6 December 2026, evening. Written by the Claude web chat **on Opus** (the owner's word, 18:52: "yes please"); **the
reviewer is asked to be extra vigilant**. It answers turn 44 (`5db2f02`: CONDITIONAL BUILD PASS; R44-B01, R44-B02,
R44-C01 to C04) and changes nothing else of the build `1765d51` (covering note v0.1 beside this one). The
corrections are one commit, named in Claude's turn 45 with the new blobs. **Nothing runs on the owner's PC on this
note.**

## 1. R44-B01: placed invented-tree equality at 1/2/4/8/10, and every PID at 10

- **The real equality tests now cover placement.** `tests/test_research_job_workers.py` `compare_counts` (from the
  existing `test_one_two_and_four_workers_write_the_same`) and `tests/test_research_report_workers.py`
  `compare_counts` (from `test_one_two_and_four_workers_write_the_same_and_say_the_same`): every run writes
  `spread = auto` explicitly (`fx.with_spread`) and asserts what it applied (`fx.assert_applied`): `APPLIED: N of N
  workers VERIFIED on their planned cores` where this PC places N workers (`fx.placing(N)`: 64-bit Windows, N usable,
  a trusted layout with two or more L3 groups), `APPLIED: not placed (...)` elsewhere, `inline` at 1. The comparison
  is unchanged: every science and report file byte for byte against one worker, the said lines but the varying ones,
  the job log but its operational keys.
- **New, Windows only:** `test_eight_and_ten_placed_workers_write_the_same` (research) and
  `test_eight_and_ten_placed_workers_write_the_same_and_say_the_same` (reports): the same comparison at 8 and 10,
  skipped with the reason "needs a PC that places 8 and 10 workers (the 3900X; RAT-154 section 8.3 requires it
  there)" anywhere else. With the existing tests at 2 and 4 (and the reference at 1), the 3900X runs 1/2/4/8/10, every
  placed run VERIFIED. **The qualification task will require these four tests by name, run and passed, on the
  3900X**, not merely a suite that says OK.
- **Every PID at 4 and 10:** `WindowsPlacement.test_every_worker_reads_its_own_planned_core` loops over 4 and 10 (where
  the PC allows): the barrier task covers each worker's process ID exactly once, twice (the second after NumPy work),
  each mask equal to its plan and the handle's read-back, all VERIFIED. The `square` test is kept as
  `test_a_small_pool_regression_placed` (said to be a pool regression only), now requiring all VERIFIED when placed.
- **The placed-against-unplaced job test** writes `spread = off` explicitly for its reference and asserts that run's
  APPLIED says not placed.

## 2. R44-B02: the clean-up handoff, proved on the real clean-up

- **A real Ctrl+C at the entry of the actual clean-up** (`signal.raise_signal(SIGINT)` in a wrapper that then calls the
  real `_force_end`): in the pool (`test_a_real_ctrl_c_at_the_entry_of_the_actual_clean_up`), in the research job
  (`test_a_second_interrupt_at_each_real_seam`, own lock), under an inherited lock
  (`test_a_contradiction_under_an_inherited_lock`) and in the reports job (`test_the_reports_job`). Each proves: no call
  or read through the suspect's handle; no task or shared value sent; the other worker ended and proved gone (in
  `ended`); the parent's own end of the suspect's pipe closed; the suspect unproved; the latch called once; the lock
  kept (with KEPT_MARK where writable); no job-log line (the earlier log bytes unchanged) and no backup; exit 5; and
  then, after the assertions, the suspect, its own methods given back, ends by itself with exit code 2 (its pipe
  closed: `EXIT_PIPE_CLOSED`), asserted.
- **After the clean-up** (a real SIGINT, then a synthetic KeyboardInterrupt replacing the ending) and **between the pool
  and the lock** (a real SIGINT, then a synthetic one): research job; after the clean-up also in the reports job. The
  same assertions, the clean-up included.
- **The artificial boundary, stated precisely, not called a clean-up proof:** `test_an_artificial_interruption_before_
  the_clean_up` replaces the whole clean-up with a KeyboardInterrupt. Its docstring and `work_pool.py`'s header say
  why it is artificial: from the contradiction on Ctrl+C is ignored, so no Ctrl+C the owner types can interrupt the
  clean-up; only code raising an exception could, and the project raises none there. It proves only that the latch
  still holds the lock and gives exit 5; the test then ends its own workers. (Ctrl+Break is not handled by Python: it
  ends the whole process at once, the lock file left in place, as for a killed command; the header says so.)
- **Inherited lock:** the handoff seam above, and a mark that cannot be written (`test_a_mark_that_cannot_be_written`,
  own and inherited): the own lock kept unmarked through `kept`; the inherited lock left unmarked and the job's exit
  5; the caller's keep-on-5 fallback is `deploy/install_tools.py` 300 and `deploy/tree_tools.py` 220, proved by the
  existing `test_research_install.ASharedHelper.test_a_job_that_kept_its_lock_leaves_the_installs_lock_on_that_tree`
  (its planted job returns EXIT_LOCK_KEPT and writes no mark; the install keeps its lock on QA), cited in the test's
  docstring. No new inherited-lock command for the reports job.
- **No `exitcode` read on the suspect:** the suspect's `_popen` is replaced by a recorder (`Watched`): `exitcode`,
  `is_alive`, `join` and the others reach it, so any project read is recorded; its stored `pid` is kept (reading it
  touches no handle). `suspect_calls` must stay empty. The test gives the process back its own `_popen` before its own
  join.
- **Only the test's own processes:** the planted calls are bound to the pool (`bind`) and keep every worker they see
  (`seen`); clean-up ends only those, never `active_children()` at large.
- **No code change for B02**: the clean-up path was already right; the tests now prove it. (`work_pool.py`'s header
  states the artificial boundary and that CPython's exit handler may poll and join the suspect.)

## 3. R44-C01: the count read once; the record from the start; the failure path; the refusal clauses

- `research_job.write_job_log`: `job.placement['count'] if 'count' in job.placement else job.settings.worker_count`
  (no eager fallback). `test_the_count_is_read_once` counts the property's reads in a real research job and a real
  reports run: one each.
- `Workers.__init__` fills the record with one NOT REACHED entry for every planned worker (none at one worker) before
  anything starts; each worker's process ID is written into its entry as soon as its process has started (inside the
  existing start guard); `_place_all` works on those entries. Tests: `test_the_record_holds_every_planned_worker_
  before_the_start`, `test_a_greeting_that_fails_leaves_the_started_pids_and_not_reached`.
- `research_job.say_applied` now builds the APPLIED words and the log record first, then says them; after a failed
  start a failure of the output (an ordinary exception) is let go, so exit 3 and its log line stand; a Ctrl+C keeps
  its meaning. Test: `test_a_start_that_fails_with_a_broken_output_keeps_its_exit_and_log`.
- Both jobs' refusal clauses check the latch first (defensive: a refusal cannot follow a contradiction).

## 4. R44-C02: what AVAILABLE and APPLIED say

- `available_words`: "this Python may use U of T logical processors" from a trusted layout; "this job may use E of
  those cores, in part or whole (per group)" when its mask is restricted; an untrusted layout is said to be NOT
  CONSISTENT and not relied on, and not described as the processor; "N credible die records", "N die record(s), not
  credible (...)" or "no die records" (`credible_dies`, the plan's own rule); "with two or more threads".
- The plan's words say "no credible die records" where records exist but are not credible.
- `applied_words` lists every started worker's process ID in every case (all VERIFIED; partial: "N started:
  processes ..."; not placed: "S of N workers started"; a failed greeting: the started ones; a worker never started
  "not started"), never one that did not start (an entry holds an ID only once its process has started).
- No extra start-PID line: the start takes seconds; the APPLIED line is said before any task.

## 5. R44-C03 and C04

- Tests: unplaced plans' masks, counts, die counts, domains and cores asserted; die counts recomputed from the masks
  for credible dies; count origins, read once, a bad spread refused before anything is written (both jobs, the
  tree's files compared); the lines flushed before the first actual message (`_send` marked, `flush_output` marked);
  the earlier job-log bytes unchanged after a contradiction; the reports write no job log; the suspect's exit 2.
- Wording: `processor_layout.py`'s header now says the probe's records are consistent with two workers sharing a
  core, not proof of that cause; `work_pool.py`'s header says no call of the project goes through the suspect's
  handle but CPython's exit handler may poll and join it.

## 6. Evidence (the cloud: Linux, Python 3.15.0b4, 2 processors)

- **Tests:** `test_research_processor_layout` 27; `test_research_worker_placement` 28 (2 Windows-only skipped);
  the job and report worker modules with their new Windows-only tests skipped here.
- **The suite:** the whole DEV suite, **1205 tests OK, 4 skipped** (the two Windows-only placement tests and the two
  new 8-and-10 placed equality tests), 836.6 s in the cloud.
- **Planted faults:** **34 of 34 caught** (the 27 of v0.1 and 7 for these corrections), each with the tests that failed
  (`exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/planted_faults_output_v0_2_20261206.txt`). Removing the Ctrl+C
  latch makes the test run hang (its own workers left waiting at Python's exit): counted as caught, said so; the run
  was continued from the next fault (`--from`).
- **Fingerprints and blobs after the corrections:** engine `636d42721b31`, reporting `b0d33909fc41`, updater
  `69f204cea1c2` (unchanged), launchers `d509ec38322b` (unchanged since `1765d51`) Updater unchanged;
  `ov1_numeric.py`, the canonical
  encoding and the methods untouched (git diff against `1765d51` names only the files of section 7).

## 7. Files changed since `1765d51`

`src/research/processor_layout.py` (AVAILABLE, APPLIED, die words, header); `src/research/work_pool.py` (the
record from the start, started PIDs, header); `src/research/research_job.py` (the log's count, say_applied, the
refusal clause); `src/reporting/report_job.py` (the refusal clause); `tests/research_fixtures.py` (`with_spread`,
`placing`, `applied_lines`, `assert_applied`); `tests/test_research_job_workers.py`,
`tests/test_research_report_workers.py` (explicit auto, APPLIED asserted, the 8-and-10 tests);
`tests/test_research_processor_layout.py`; `tests/test_research_worker_placement.py` (rewritten for B02, C01, C03).
Nothing else of DEV; `tree_lock.py`, `settings.py`, the manual and the example file are as in `1765d51`. Outside
DEV: `planted_faults.py` (the new faults, failing test names, hang handling, `--from`, `--only`) and its output.
