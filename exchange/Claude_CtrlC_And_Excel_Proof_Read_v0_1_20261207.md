# Ctrl+C and a workbook held in Excel: Claude's proof-read of the final build, v0.1

**Version** v0.1, 7 December 2026, 03:40. **Author:** the Claude web chat, **on Opus** (Fable unavailable for about
38 hours; the owner's choice, entry 778): **the reviewer is asked to be extra vigilant and to read the code itself,
not this note.** **Why:** the owner decided (entries 777 and 778) that neither his Ctrl+C nor a workbook held open
in Excel is tested live in T038; instead Claude and the reviewer each proof-read those paths of the final build and
iterate to agreement that they work, and he accepts the remaining risk. **Code read:** DEV at `b133e8d` (unchanged
since; line numbers below are of that commit). The method: follow each event from the console to the exit code,
name the evidence that already stands, and say plainly what no run has shown.

## 1. Ctrl+C: the path, end to end (a research job or a reports run at 10 workers, started by its launcher)

1. **Who receives it.** In a CMD window Windows sends the Ctrl+C event to every process attached to the console: the
   launcher's `cmd.exe`, the job's Python and its ten workers. **The workers ignore it:** the first statement of
   `work_pool._worker_main` (line 188) is `signal.signal(SIGINT, SIG_IGN)`. **The job acts on it:** Python raises
   KeyboardInterrupt in its main thread, also out of the one wait on the workers' pipes (T034 round 2 proved this on
   Windows: the press landed during the wait and the job ended by KeyboardInterrupt).
2. **The work in hand.** A method's calculation runs on a worker and is not interrupted (ignored there). In the
   job, the line being written is either written or not: list appends are followed by `sync_touched` under
   `except BaseException` (research_job.py lines 729 and 763), which syncs what was written, retries a sync cut short
   once and re-raises; a torn last line is cut by `cut_torn_tail` at the next job. A report file is written to
   `<name>.writing` and put in place by `os.replace` (printouts.py 150 to 156); a press between the two leaves a
   `.writing` file, which the next run's plan lists as not expected and removes (report_job.py `self.remove`), and
   the draw being made stays pending (the inventory is written before the making starts, line 512). No path in
   `src/` swallows KeyboardInterrupt: every `except Exception` lets it pass (it is a BaseException), and every
   `except BaseException` either re-raises (research_job 729, 763, 855; backup.py 104, which first removes the
   unfinished ZIP) or is in an ending whose exit code is already decided (research_job 1033, 1043, 1056, 1089;
   report_job 760, 827).
3. **The workers are ended.** The KeyboardInterrupt leaves the `with Workers(...)` block: `Workers.__exit__` (line
   460) calls `_force_end`, which **first ignores Ctrl+C** (`_quiet_interrupts`), terminates every started worker
   that is alive (only the job's own process objects, RAT-141), closes every pipe end, and proves each gone by
   `join()` and an exit code (`_release`); then it restores the job's handler. RAT-154 added only: a suspect worker
   (a contradicted handle) is never touched (lines 498, 530), and its ending is exit 5 with the lock kept; it cannot
   arise from a Ctrl+C. A worker that cannot be proved gone gives WorkersNotGone: exit 5, the lock kept and marked.
4. **The ending.** research_job.py: `run_locked` says the APPLIED lines if the start had not finished (1160 to
   1162) and re-raises; the lock's context ends (`FileLock.__exit__`, tree_lock.py: the file is removed unless kept or
   marked kept); `run` catches KeyboardInterrupt (1036): "RESEARCH JOB - END - stopped by the owner (Ctrl+C) ...",
   **exit 4**. A press after the games' work (during the job log line or the backup) becomes `StoppedLate`, whose
   words say truthfully what was already done (1185, 1208). report_job.py: the same shape (810, 846): "REPORTS - END -
   stopped by the owner (Ctrl+C) ... the draws being made stay pending", **exit 4**, the words let go if they cannot
   be said.
5. **The launcher.** `Run_Research.bat` runs `"%PY%" -I -B -u "%TOOL%" research %*` then `exit /b %ERRORLEVEL%`.
   After a Ctrl+C, **CMD itself asks "Terminate batch job (Y/N)?"** once the Python has ended. Either answer is
   safe: the job has already ended its workers and released the lock. **N** lets the launcher return the job's own
   exit code (4); **Y** ends the batch file at once, and the code CMD then reports is not the job's (not proved here).
   **For the manual:** "after Ctrl+C, wait for the END line; then answer N (or Y: the job has already stopped)".
6. **A second press.** During `_force_end` it is ignored. After it, the job's handler is back: a second press in
   the few milliseconds of saying the APPLIED lines, removing the lock file or saying the END line could escape as a
   new KeyboardInterrupt. In the first two places it is caught by the same clauses (exit 4). **In the lock file's
   removal itself** (between `marked_kept` and `unlink`, microseconds) it could leave the lock file in place with no
   exit 4; the owner then removes it by hand (entry 759's manual section). T034 round 1 pressed twice at once on
   Windows: the second press was counted, not acted on (it fell inside the quiet ending). I judge this window
   negligible; it is said, not closed.
7. **What RAT-154 changed on this path.** Only: the placement step after the greetings runs under
   `_DeferredInterrupt` per worker (a press there is acted on just after, so that no identity reading is separated
   from its action), and a contradicted handle leaves Ctrl+C ignored for the rest of the process (by design: the
   exit is then 5, never 4). Everything else on the path is S1's, proved on Windows by T034 (`37ccd52`), plus S2 to
   S5's phase handling, proved on Windows by the suite (real SIGINT at the job's entry and after the clean-up in both
   jobs, T042: 1207 tests, none skipped).

**Each phase.** Start (greetings, placement): KeyboardInterrupt from `Workers.__enter__` ends the started workers
(line 387) then as above. Methods (forecasts), OV-1 tables, fair-law walks, ranking reports: all are runs of the
same pool, so the same ending. The results updater (only without `--no-update`) runs in the job's own process and
is left as it is (RAT-148): a press there ends the job by the same clauses; **not read here**: whether the updater
leaves a browser process of its own behind.

**Not shown by any run (accepted by the owner, entry 777):** a console Ctrl+C on the final build through the real
`.bat` launcher; CMD's exit code after "Y"; a press during a worker's own start-up (before its first statement: a
second or two at the start; the worker would then die, and the job's own KeyboardInterrupt still decides the ending,
`_DeferredInterrupt` "the owner's stop wins").

## 2. A workbook held open in Excel

1. **What Windows does.** While Excel has `rank_<GAME>_d<draw>.xlsx` open, deleting or replacing it fails with
   ERROR_SHARING_VIOLATION or ERROR_ACCESS_DENIED, which Python raises as **PermissionError** (both map to EACCES).
2. **The code.** Removing a stale workbook (report_job.py 518 to 527): PermissionError on a name ending `.xlsx` is
   noted NOT CURRENT ("Is it open in Excel? ..."), the draw kept pending, the run goes on. Replacing one
   (`put_workbook`, 353 to 372, through `write_bytes`'s `.writing` file and `os.replace`): the same; the temporary
   file is removed; the old workbook stays as it was. Any other OSError is said as a write failure. The research
   job's own reporting part uses the same `make_reports`: its failure makes the job "finished, but not cleanly"
   (exit 1), with the words. The next run with Excel closed remakes the pending draw and clears NOT CURRENT. **The
   suite proves this logic** with a planted PermissionError (`test_research_reporting_workbook.py` lines 765 and 803,
   run on Windows by T042), not with Excel itself.
3. **One thing the planted test does not show: Excel's own hidden owner file.** Opening a workbook for editing makes
   Excel write a hidden `~$...xlsx` file beside it (in the draw's `rankings/d<draw>/` folder) until it is closed.
   `ranking_files_on_disk` lists it (`rglob`), it is not an expected name, so the plan lists it for removal. Then
   either the delete succeeds (harmless) or Windows refuses it: the name ends `.xlsx`, so it is handled as a held
   workbook: noted, that draw kept pending, the run ends INCOMPLETE (Run_Reports exit 1; the research job "not
   cleanly", exit 1), with words naming the `~$` file and asking whether it is open in Excel. **No science and no
   report is harmed;** closing Excel and running again puts it right. Only the wording is odd (it names Excel's file).
   I recommend **no code change** now (KISS; the message is true and the recovery is the ordinary one), and one
   sentence in the manual: "Close Excel before a run; if a workbook (or Excel's hidden ~$ file beside it) is open,
   the run ends INCOMPLETE naming it: close Excel and run the same command again." Whether Excel refuses the delete
   of its owner file is not established here.

## 3. My conclusion, for the reviewer to confirm or correct

The Ctrl+C path of the final build ends the job with exit 4, its workers proved gone and the lock released, in
every phase; the residual windows are the ones named in 1.6 and the unshown items above. The Excel path keeps the
science and every other report, says NOT CURRENT or INCOMPLETE truthfully, and recovers on the next run; Excel's
owner file gives an odd but true message. Proposed: the two manual sentences (1.5 and 2.3) go into the manual's
words for the owner's ratification; no code change.

END.
