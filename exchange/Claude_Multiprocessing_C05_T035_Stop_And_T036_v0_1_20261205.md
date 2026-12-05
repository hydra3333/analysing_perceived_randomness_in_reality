# TASK_T035's STOP at step 8: the cause, the gate corrected, and TASK_T036 (continue from step 8)

**From:** the Claude web chat. **For:** the reviewer (a focused review of the gate's change and TASK_T036), then the
project owner's GO. **Report:** `CLAUDE_CODE_WORKING_FOLDER_TREE/outbox/REPORT_T035.md` (commit `2c748fb`).
**Changed:** `CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py` (blob `9b7dfc9d`); **new:**
`CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T036.md`. Nothing under `a_p_r_i_r_DEV/`; no rebuild; nothing has run.
Decision log entry 699.

## 1. What T035 showed

- Steps 1 to 7 passed. **The proof: `RESULT: SAME`** for both games, at 4 workers, every forecast, score and OV-1
  line; the rebuild took 2003 s (33.4 minutes); the environment the stored results were made with is this one
  (Python 3.15.2, 88 packages the same).
- Step 8 stopped: POWERBALL's reports all the same (13022 of 13022); OZLOTTO's the same but for **draw 1711 alone**:
  16 ranking files different (14 texts, the CSV, the workbook) and its two next-draw print-outs missing in the tree.

## 2. The cause (reproduced; not a fault of the build)

- DEV held 53 OZLOTTO forecasts for draw 1711 made **before** its result was on file. A rebuild makes them again
  with the result on file, so their envelope says `target_result_on_file: true`: step 7 used the allowed difference
  `MADE_LATER` exactly **53** times, for OZLOTTO only. This is known behaviour of every rebuild (entries 412, 413;
  `exchange/OWNER_REMINDERS.md`).
- The reports print that mark: `track_table` counts each track's scored forecasts made before and after
  (`made_before`, `made_after`; the text reports' "of the scored forecasts ... N were made before" line; the CSV
  columns; the workbook), and `make_reports` writes a next-draw print-out only for a draw with a forecast made
  before its result. Draw 1711's reports are the only ones that count draw 1711's forecasts, hence 16 + 2.
- **Reproduced in the cloud** on an invented tree (forecasts for draw 1161 made before its result, then a rebuild
  by a changed engine): the same pattern, every ranking file of the latest draw and its two next-draw print-outs.
  The rehearsals before had no forecast made before its result, so the gate's comparison was never tried on one.
  The miss was mine: the gate's report comparison did not allow for a difference the science comparison allows.

## 3. The correction (gate only): MADE_LATER judged exactly, not set aside

- `marks_moved` reads each method's forecast list in the backup and in the tree and finds the forecasts marked made
  before in the backup and made after in the tree; a mark moved the other way, or a list or target in one and not
  the other, stops it (the science comparison judges those; this is a guard).
- The draws whose ranking reports count them are those held at or after the earliest such target. For those draws:
  the system's own report maker (`report_draws.make_draw`, prepared as `make_rankings` prepares it, in the gate's
  process, no worker, nothing written) is first run on the records **as they are**, and must give the files on disk
  byte for byte; then the backup's marks are put back in the gate's copy of the records only (`with_old_marks`), the
  maker is run again, and **those files must be the backup's, byte for byte** (folder substituted as before). Every
  other report is compared on disk as before.
- **By name:** the names the system's rules give with the marks put back (`expected_other_files` then includes the
  next-draw print-outs of those draws) must be the backup's names; a file in the backup only must be the next-draw
  print-out of a moved target, else `not explained` and DIFFERENT.
- Rehearsed with and without forecasts made before, and with LAST-only and complete references: all SAME. **Planted,
  each caught:** a touched draw's file changed on disk (the as-is check, 29 of 30); the reference changed in a
  touched draw beyond the marks; the reference changed in an untouched draw; a backup-only file the marks do not
  explain. Every earlier planted fault (T035 r1, r2) is still caught.
- **New, `resume-check`:** before TASK_T036 carries on in T035's tree: ordinary folders, no lock, the tree exactly
  as its job's own backup `after_job` holds it (changed, gone, new all 0), and its software the repository's
  committed software byte for byte. Planted, each caught: a stray file, a changed software file, a lock.

## 4. TASK_T036 (continue from T035's step 8, no second rebuild)

Its steps: checks and blobs (the living system last changed at `4dfb80a`, as when T035 ran); `resume-check`;
`environment`; the corrected `compare-reports` (expected: OZLOTTO `MADE_LATER` 53, for draw 1711, 1 draw remade,
`REPORTS: SAME`) and the manifest; then T035's steps 9 to 11 unchanged (ALL --workbooks at 4 workers, measured;
`check-after-all` with R01; sizes; the suite on Windows); `git status`; the report. About 45 to 90 minutes,
unattended; the heat note repeated. **The launcher task the reviewer accepted as "T036" becomes TASK_T037.**

## 5. What this says about the proof

Nothing of the science changed: the stop was in the gate's report comparison. The result of every forecast,
score and OV-1 line at 4 workers stands as SAME. After T036 the reports will have been judged exactly, the 53
moved marks included.
