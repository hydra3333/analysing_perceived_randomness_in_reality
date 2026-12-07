# TASK_T043 r0 - DEV's install of the multiprocessing build and worker spreading: the owner's steps

**Written by:** the Claude web chat, on Opus, 7 December 2026 (decision log entry 795). **For:** the project owner,
who runs every command himself on the 3900X. **Not a local-runner task:** the runner never runs a command against a
real tree (its rulebook, rules 7(b), 9 and 11), so nothing here is for Claude Code. **Authority:** RAT-149 (the
multiprocessing build), RAT-154 (worker spreading, qualified by TASK_T042 and TASK_T038), RAT-155 (the manual's
words); entry 757's sequence (DEV first) and entry 790 (then QA with a full normal run, then PROD, each on its own GO).
**Each part needs the owner's own GO; part B also the reviewer's PASS of this paper first.** A STOP is a STOP: on
anything not as written here, stop, change nothing, keep everything, and paste the lines to Claude.

**What it does:** DEV's results were made by the engine `7010d3cec419`. DEV's software is already the reviewed
build (commit `b133e8d`; only the manual has changed since). Part A flags that software for installing later
(nothing is installed by it). Part B backs DEV up, makes every result again with the new engine at 10 workers spread,
and proves with `compare_science_with_backup.py` that the science did not move (the manual, section 3, "Proving that
a change moved no science", steps 1, 4 and 5). QA and PROD are not touched; their tasks follow on their own GO.

## Before either part

- The USB3 backups have finished. No command is running in DEV, QA or PROD. Excel is closed.
- One plain command window (CMD), in DEV's folder:

      cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

- `git pull` there, then `git status --short`: expect no line for a file under `a_p_r_i_r_DEV\` (a line for
  something you know of elsewhere is fine; say so). Otherwise STOP.

## Part A - the infrastructure's flag (on your GO; about one minute)

A1. `Make_Installable.bat INFRA` then `echo RC %ERRORLEVEL%`. Expect a `flagged:` line for the infrastructure and
    `RC 0`.

A2. `type src\I_AM_INSTALLABLE`. The four fingerprints must be exactly these (RAT-154's build `b133e8d`, as TASK_T042
    found them on this PC):

        fingerprint = dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7
        updater_fingerprint = 69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c
        reporting_fingerprint = db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce
        launcher_fingerprint = d509ec38322be50a0a7ae2c9a61cdb7528f1def87a0c2fc3045711198d630871

    Any other value: STOP, do not commit.

A3. Commit and push that one file:

        git add src\I_AM_INSTALLABLE
        git commit -m "DEV: INFRA flag for RAT-149 and RAT-154 (multiprocessing build, worker spreading)"
        git push

    Paste A1 to A3's lines to Claude.

## Part B - backup, rebuild at 10 workers, proof SAME (on your GO after the reviewer's PASS; about 25 minutes)

B1. **Settings, by hand.** Open DEV's `ENVIRONMENT.ini` in Notepad++. In its `[environment]` section there must be
    exactly one of each of these two lines (change an existing `workers` line rather than adding a second):

        workers = 10
        spread = auto

    Change nothing else. Save and close it.

B2. **HWMonitor** open, both CCD readings in view, its logging to CSV started (as for TASK_T042).

B3. **Back up DEV:** `Backup.bat` then `echo RC %ERRORLEVEL%`. Expect `Backup made of the DEV tree at ...: <path>`
    and `RC 0`. Note the file name it prints (`DEV_..._on_demand.zip`).

B4. **Make everything again:** `Run_Research.bat --no-update` then `echo RC %ERRORLEVEL%`. **Never without
    `--no-update`.** About 15 minutes for both games (TASK_T042: 872 s at 10 workers), then the latest draw's
    reports and the backup after the job. Watch for:
    - near the start, `REBUILD: everything, in both games (<n> stored method results deleted): the engine is not
      the one these results were made with. ...`;
    - the four start lines, near the start (the fourth once the workers have started):

          WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <number>
          AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
          REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
          APPLIED: 10 of 10 workers VERIFIED on their planned cores

    - at the end, `RESEARCH JOB - END - ...`, then `The job finished.`, and `RC 0`.

    **Heat (the manual, section 8):** stop at 90 C on either CCD, or earlier on a reading that keeps climbing:
    Ctrl+C **once**, wait, answer `N` at `Terminate batch job (Y/N)?`, then read the last lines and the code (exit
    4 normally; exit 5 keeps the lock: ask first). If it must stop at once, the owner-only rule (entries 757 and
    769): end only a worker whose process ID you have matched in this run's start lines; otherwise a Start-menu
    shutdown, the held power button last. Any stop, an `APPLIED:` line other than the one above, a `REBUILD:` line
    other than that one, any `WARNING`, or a code other than 0: STOP; nothing more; paste the lines to Claude.

B5. **Compare** (it reads only; under a minute or a few), with the name from B3:

        .venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py <the name from B3> > E:\SOFTWARE-Win11\powerball\T043_compare.txt
        echo RC %ERRORLEVEL%
        type E:\SOFTWARE-Win11\powerball\T043_compare.txt

    Expect, as the manual says: the last line `RESULT: SAME: ...` and `RC 0`; the two engine fingerprints
    different (`7010d3cec419` in the backup, `dd4a3727f37d` in DEV); the methods line ending `missing 0, unexpected
    0, changed 0`; `TIME` used on every forecast and score line. Anything else (`DIFFERENT`, `NOT COMPARED`, any
    `MISSING`, `UNEXPECTED` or `CHANGED` line): STOP; keep the backup; do not install anywhere.

B6. **Report:** paste to Claude B3's lines, B4's `REBUILD:` line, start lines, last lines and `RC`, the whole of
    `T043_compare.txt`, and the hotter CCD's highest reading (or attach the HWMonitor CSV). Claude records them and
    writes the review request; the reviewer judges DEV's install. Then QA's task (`Install.bat QA` and a full normal
    run, entry 757) is written for review, on its own GO.

## What this does not do

No `Install.bat`, `Copy_From_PROD.bat` or `Restore.bat`; nothing in QA or PROD; no results update (`--no-update`
throughout); no `pip`, environment change or test suite; no change to any other line of `ENVIRONMENT.ini`. DEV's
reports beyond the latest draw's (`Run_Reports.bat ALL`) are not needed for the proof; T042 measured them already.
