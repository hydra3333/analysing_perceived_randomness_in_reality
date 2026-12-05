# TASK_T035 corrected for the reviewer's C05-T01 to T04 (r1), for the focused recheck

**From:** the Claude web chat. **For:** the reviewer's focused recheck, then the project owner's GO.
**Review:** `exchange/ChatGPT_Multiprocessing_C05_T035_Review_v0_1_20261205.md` (commit `cbce49d`): RAT-150 ACCEPTED;
T035 CONDITIONAL PASS. **Changed:** `CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035.md` (r1),
`CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py`, and the runner's rulebook v0.10 (below). **No production
file changed** (nothing under `a_p_r_i_r_DEV/`); no extra full rebuild; nothing has run. Decision log entry 696.

## The rulebook v0.10 (RAT-151, ratified by the owner at 10:48)

T01 asks for DEV's job log. Rulebook v0.9 let the runner copy only DEV's `source_data` and `results\research`, so
the owner ratified one addition: section 2A item 3 and rule 11 also name `records\JOB_LOG.jsonl`, copied by reading,
"never its lock `records\TREE.lock` or any other". Nothing else changed. Step 1 checks v0.10.

## C05-T01: the reference genuine and whole (seed)

- **The job log** is copied (if present) and the old environment set beside this Python: `Python: ... (the same |
  DIFFERENT)` and `packages: <n> the same; <n> at another version (names); <n> not installed now; <n> installed
  since`, or `NOT RECORDED`. Neither stops the task; both go to Observations. The note's earlier claim of "the same
  packages" is withdrawn as a claim: it is now measured and printed.
- **Method flags:** every `IN_PLACE_SINCE`, `I_AM_RETIRED` and `I_AM_INSTALLABLE` under DEV's `src\methods` on disk
  is compared byte for byte with the copy's (tracked or not); any difference stops. Step 1 also runs `git status`
  with `--untracked-files=all`.
- **The science, by the system's own load_game:** called with the engine's fingerprint taken as the stored one, in
  the gate's process only, so that every other check of load_game is made: the accepted results readable and their
  ledger agreeing; each method's two lists made by its files as they are (the variant fingerprint in each header);
  and `science_identity.differences` empty: results (version, last draw, SHA-256), every list's and both OV-1
  series' size and SHA-256, each method's fingerprint, first target, establishment and retirement, the foreign
  lists. Printed with the version and last draw.
- **The reports:** made by the reporting part named in the task (`--old-reporting a421106cd98c`) in a DEV tree;
  current by the system's own `inventory.staleness`, with one substitution only, the tree's folder (a copy must
  move it); the inventory's results equal to the file on disk; and `report_state`: the ranking files exactly those
  `report_job.expected_files` gives for the draws held (a workbook for the latest scored draw and each asked), the
  other files exactly those `make_reports` makes (next-draw print-outs of the draws forecast before their result,
  both OV-1 print-outs, README, the CSVs' companion texts, the two side files), nothing pending, the latest scored
  draw held, complete coverage only if noted, `made_times.csv` listing every file as current, every workbook a whole
  ZIP. It prints the exact coverage (held of scored, complete or not, workbooks asked); LAST-only coverage is
  accepted as such. DEV's own `REPORT_SETTINGS.ini`, if any, stops the task (the coverage check then also proves the
  default formats).

## C05-T02: missing and unexpected output (compare-reports, check-after-all)

- **Step 8 (after the rebuild):** the tree's reports current by the staleness rule and whole by `report_state`; the
  same coverage as the backup's (held, complete, workbooks asked); **the same files by name** (missing and
  unexpected each counted and named, both must be 0); then the bytes.
- **Workbook widths, narrowed:** a `<col>` width is set aside only where every column it covers holds a shared
  string containing the tree's folder (found from `sharedStrings.xml` and the sheet's cells); every other width,
  cell and member is compared, and the number set aside is printed. In the rehearsal it was one width (the rank
  table's `tree_root` column); a planted change of another column's width was caught as DIFFERENT.
- **Step 10 (after ALL --workbooks):** `report_state` with complete coverage and a workbook for every scored draw;
  every workbook a whole ZIP (`testzip`).

## C05-T03: other reports, and the reports' run proved read-only for the science

- **Companion texts** (README, the three CSV column texts) are now compared exactly, folder substituted. **OV-1 and
  next-draw print-outs** must be present in both by name; their bytes are not judged old-against-new (they print
  when and where each forecast was made).
- **A manifest** (size and SHA-256 of every file of the tree) is kept after step 8, in the scratch folder. After
  ALL, `check-after-all`: every file outside the reports folders unchanged (software, flags, master and ledger,
  science, identity, job log); in the reports folders none removed, none changed but the two side files (so every
  ranking report, workbook, print-out and companion text the job made is byte-identical to the one ALL made again),
  and every added file a ranking report; then the file-form checker (`deploy/file_form.py`, RAT-142) over every file
  the system wrote (results and records); nothing is rewritten. The accepted results are left out of the form check:
  they are DEV's, copied, not written here (RAT-148).

## C05-T04: discipline and labels

- Step 1 checks the blobs of `work_pool.py`, `ov1_numeric.py`, the canonical encoding, this task's gate and the
  helper, and the tree of the updater's folder (`HEAD:a_p_r_i_r_DEV/src/updater`, `6546fa94`; the folder is named,
  not the file, because the permission settings refuse a command naming it). Step 12 checks `git status` again.
- `environment --need-workers 4 --need-gb 10` refuses fewer usable processors or less space, and prints the worker
  counts the suite will compare (`[2, 4]` expected); `space --need-gb 5` before ALL.
- The job's child runs with `-u`. Every step prints its own `EXIT` before any `grep` or `cat`; a missing `EXIT` or
  expected line is a STOP. A `SKIPPED:` test of the workers stops the task. The progress pattern no longer ends in
  `$` (the output is CRLF on Windows).
- **Memory:** per-process peaks, the largest sum at one moment, labelled as overstating (working sets share pages),
  the PC's lowest available memory and swap in use; nothing if psutil is missing.
- **IPC:** in the measuring run only, what the job pickled for its workers **and** what it unpickled from them
  (`multiprocessing.connection`'s pickler counted in the gate's child process); the sizes command is labelled an
  estimate of the largest reply. Phase times are labelled worker wall time summed, not elapsed, CPU or serial time.
- An unexpected fault in the gate prints its kind and place only; its whole account stays in `gate_errors.txt` in
  the scratch folder.

## Rehearsed in the cloud (invented tree, Linux, one game, 2 workers)

Both reference coverages (LAST only, and complete) passed end to end: seed, backup, rebuild, `RESULT: SAME`,
`REPORTS: SAME`, manifest, `ALL --workbooks` with both IPC lines, `AFTER ALL: PASS`, sizes. **Planted faults, each
caught:** too few processors; a wrong old reporting part; a changed method flag in DEV; a stray file in DEV's
rankings; a changed ranking text and another column's width (DIFFERENT); a changed science identity and a broken
workbook after ALL (FAULTS); a research job without `--no-update`; a folder outside the scratch root.

## Section 3 (T036), as qualified by the reviewer

Noted for TASK_T036, to be written after T035's times: the real launchers in a scratch tree with its own `.venv`, a
non-ASCII folder, CMD's `>` and `2>` bytes, launcher refusals and success, the environment scripts' own output and
snapshot, two owner Ctrl+C presses (methods, reporting) on real data, a held Excel workbook (NOT CURRENT, pending,
the file undamaged, current after the rerun). **Plus the Windows entry-point and inherited-lock proof** on a small
invented scratch tree: a real `.bat` and an install's or copy's child job under the inherited lock, exit mapping, no
early release, exit 3 on a planted worker death and exit 5 on a planted unproved end (safe fixtures, never a live
worker left), retry. I will cite exactly which existing Windows tests already prove which of these, and add only
what they do not; anything the owner chooses to leave out will be named as not qualified.
