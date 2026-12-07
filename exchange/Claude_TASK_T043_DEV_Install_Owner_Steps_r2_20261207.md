# TASK_T043 r2 - DEV's install of the multiprocessing build and worker spreading: the owner's steps

**r2 (entry 798):** part A is done (the owner, `afde996`); A2's words corrected (entry 797: the launcher
fingerprint covers the manual too, so RAT-155 moved it to `ffc68b25e2b8...`); B0 names `afde996`. Part B is
otherwise r1's.

**r1 (entry 796):** r0 with the reviewer's turn 68 folded in: A68-01 (the preflight run on DEV's own folder; the
manual and base checked; a commit of the flag alone), B68-01 (the active baseline checked before anything is
deleted; the backup's own check), B68-02 (the evidence to expect and to paste; the full backup path in quotes).

**Written by:** the Claude web chat, on Opus, 7 December 2026. **For:** the project owner, who runs every command
himself on the 3900X. **Not a local-runner task:** the runner never runs a command against a real tree (its
rulebook, rules 7(b), 9 and 11). **Authority:** RAT-149 (the multiprocessing build), RAT-154 (worker spreading,
qualified by TASK_T042 and TASK_T038), RAT-155 (the manual's words); entry 757's sequence (DEV first) and entry 790
(then QA with a full normal run, then PROD, each on its own GO). **Part A needs the owner's GO (the reviewer passed
it, turn 68); part B the reviewer's PASS of r1 and then the owner's separate GO.** A STOP is a STOP: on anything not
as written here, stop, run nothing further, change nothing, keep everything (the backups above all), and paste the
lines to Claude. Nothing is rerun without the owner's decision.

**What it does.** The baseline is the **current system's active results in DEV** (`a_p_r_i_r_DEV\results\research`),
made by the previous engine `7010d3cec419`. (The retired first system's records archived on 7 December, entries 792
and 793, have nothing to do with this.) DEV's software in Git is already the reviewed build (`b133e8d`; only the
manual has changed since, ratified as RAT-155). Part A flags that software for installing later; it installs
nothing and computes no science. Part B checks the baseline, backs DEV up, makes every result again with the new
engine at 10 workers spread, and proves with `compare_science_with_backup.py` that the science did not move (the
manual, section 3, "Proving that a change moved no science"). QA and PROD are not touched.

## Before either part

- The USB3 backups have finished. No command is running in DEV, QA or PROD. Excel is closed.
- One plain command window (CMD), in DEV's folder, and these four commands:

      cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
      git pull
      git status --short -- .
      git hash-object OPERATIONS_MANUAL.md

  `git pull` must succeed. `git status --short -- .` must print nothing (it covers DEV's folder alone; something
  you know of elsewhere in the repository is no blocker). The manual's blob must be
  `f1988620a2016ccb185d08be1c665842cb0eba51` (RAT-155's words). Otherwise STOP. Nothing is stashed or reset.

## Part A - the infrastructure's flag (on your GO; about one minute)

A1. `Make_Installable.bat INFRA` then `echo RC %ERRORLEVEL%`. Expect `flagged:` for the infrastructure and `RC 0`.
    (If it says `already flagged, unchanged:` with the four values of A2, report that; there is nothing to commit:
    skip A3.)

A2. `type src\I_AM_INSTALLABLE`. The four fingerprints must be exactly these (RAT-154's build `b133e8d`, as TASK_T042
    found them on this PC, but the launchers' fingerprint, which covers the root launchers and also
    `OPERATIONS_MANUAL.md` and `REPORT_SETTINGS.example.ini`, moved with RAT-155's manual; entry 797):

        fingerprint = dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7
        updater_fingerprint = 69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c
        reporting_fingerprint = db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce
        launcher_fingerprint = ffc68b25e2b8f6ce2ab3748b86db9ebf73d773bc919544c0004178f5ab1ccc5f

    Any other value: STOP, do not commit.

A3. Commit that one file alone (the path after `--` limits the commit to it, whatever else is staged), then look
    and push:

        git commit -m "DEV: INFRA flag for RAT-149 and RAT-154 (multiprocessing build, worker spreading)" -- src/I_AM_INSTALLABLE
        git show --stat --format=%h HEAD
        git push

    The commit must list `a_p_r_i_r_DEV/src/I_AM_INSTALLABLE` and nothing else; the push must succeed. Paste the
    preflight's lines and A1 to A3's lines to Claude. **Part A gives no GO for part B.**

## Part B - baseline, backup, rebuild at 10 workers, proof SAME (on your GO after the reviewer's PASS; about 25 min)

B0. **Nothing has moved since part A.** In the same folder:

        git status --short -- .
        git log -1 --format=%h -- .

    Nothing from the first; the second `afde996` (part A's commit, the flag). Otherwise STOP: a change to any file
    the flag names (the manual included) puts the flag out of date, and nothing is installed until it is flagged
    again.

B1. **Settings, by hand.** Open DEV's `ENVIRONMENT.ini` in Notepad++. In its `[environment]` section there must be
    exactly one of each of these two lines (change an existing `workers` line rather than adding a second):

        workers = 10
        spread = auto

    Change nothing else. Save and close it.

B2. **The active baseline, before anything is deleted** (it reads two things; it changes nothing):

        type results\research\INFRASTRUCTURE
        .venv\Scripts\python.exe -I -B -c "import pathlib; print('VARIANT FOLDERS:', sum(1 for p in pathlib.Path('results/research').glob('*/variants/*/*') if p.is_dir()))"
        if exist records\TREE.lock (echo LOCK PRESENT) else (echo NO LOCK)

    Expect `fingerprint = 7010d3cec4198ff49fa12e7ae922ffa5dde1d55bb4efde26d80165624b4b3e77` (the engine that made
    DEV's results), `VARIANT FOLDERS: 128` (64 variants in each game) and `NO LOCK`. Anything else: STOP and paste
    it, so that it is reconciled before the rebuild deletes anything.

B3. **HWMonitor** open, both CCD readings in view, its logging to CSV started (as for TASK_T042).

B4. **Back up DEV:** `Backup.bat` then `echo RC %ERRORLEVEL%`. Expect `Backup made of the DEV tree at ...: <its full
    path>` and `RC 0`. Then check that the ZIP reads back whole (its CRCs; not a restore test), with **the full path
    it printed, in quotes**, in place of `PASTE_THE_FULL_PATH_FROM_B4_HERE`:

        .venv\Scripts\python.exe -I -B -c "import sys,zipfile; z=zipfile.ZipFile(sys.argv[1]); bad=z.testzip(); z.close(); print('BACKUP CHECK: OK' if bad is None else 'BACKUP CHECK: BAD '+bad); sys.exit(bad is not None)" "PASTE_THE_FULL_PATH_FROM_B4_HERE"
        echo RC %ERRORLEVEL%

    Expect `BACKUP CHECK: OK` and `RC 0`; anything else (an error included): STOP. Keep this backup.

B5. **Make everything again:** `Run_Research.bat --no-update` then `echo RC %ERRORLEVEL%`. **Never without
    `--no-update`.** About 15 minutes for both games (TASK_T042: 872 s at 10 workers; not a promise of time or
    heat), then the reports and the backup after the job. Expect, in order:
    - `About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)`;
    - `REBUILD: everything, in both games (128 stored method results deleted): the engine is not the one these
      results were made with. ...` (another count, or another `REBUILD:` line: STOP after the job ends);
    - the four start lines (the fourth once the workers have started), the fourth listing ten different process
      numbers, none the job's own:

          WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <its number>
          AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
          REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
          APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes <ten numbers>)

    - `POWERBALL: finished. ...` and `OZLOTTO: finished. ...` (neither "with ... methods failed");
    - at the end, `RESEARCH JOB - END - ...` with the after-job backup made, `REBUILT (said again): ...` repeating the
      one `REBUILD:` line above (that is the recap, not a second rebuild), then `The job finished.`, and `RC 0`.

    **Heat and stopping (the manual, section 8):** stop at 90 C on either CCD, or earlier on a reading that keeps
    climbing. Where it is safe: Ctrl+C **once** and wait; answer `N` at `Terminate batch job (Y/N)?`; read the last
    lines and the code (exit 4 normally; exit 5 keeps the lock: ask first). If it must stop at once, the owner-only
    rule (entries 757 and 769): end only a worker whose process number you have matched in this run's `APPLIED:`
    line, never the job itself; otherwise a Start-menu shutdown, the held power button last (a forced power-off can
    affect files anywhere on the PC). Any stop, an `APPLIED:` line other than the one above, any `WARNING`, refusal
    or failure, or a code other than 0: STOP; no B6 or later step; no further job until it is clear how this one
    ended; paste the lines to Claude.

B6. **Compare** (it reads only), with the same full path in quotes; the output and its code are kept at once:

        .venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py "PASTE_THE_FULL_PATH_FROM_B4_HERE" > E:\SOFTWARE-Win11\powerball\T043_compare.txt 2>&1
        echo RC %ERRORLEVEL%
        type E:\SOFTWARE-Win11\powerball\T043_compare.txt
        if exist records\TREE.lock (echo LOCK PRESENT) else (echo NO LOCK)

    Expect (the manual, section 3): its header naming that backup and DEV; the accepted results the same file in
    both; the engines `7010d3cec419` (backup) and `dd4a3727f37d` (DEV); the methods line ending `missing 0,
    unexpected 0, changed 0`; for each game, its 64 forecast lists, 64 score lists and both OV-1 series present,
    with nothing missing, unexpected or changed; `TIME` used as often as there are forecast and score lines (an
    OV-1 line has no time); other allowed differences only as the tool lists them; the last line `RESULT: SAME:
    ...`; `RC 0`; `NO LOCK`. If DEV is as TASK_T042 copied it, the line counts are POWERBALL 24410 forecasts and
    24346 scores, OZLOTTO 10842 and 10778, the OV-1 series 2 and 449 lines (POWERBALL) and 3 and 237 (OZLOTTO);
    other counts are not by themselves a failure: paste them, to be reconciled. The tool also prints the Python
    and package versions of the last job in each; a difference there is noted for the reviewer, not a failure (no
    `pip`). Anything else (`DIFFERENT`, `NOT COMPARED`, any `MISSING`, `UNEXPECTED` or `CHANGED` line, an error):
    STOP; keep the backup; install nowhere. The tool does not compare the reports (TASK_T042 proved those).

B7. **Report:** paste to Claude: B0's and B2's lines; B4's backup line, its full path and `BACKUP CHECK`; B5's
    `About to work`, `REBUILD:`, the four start lines, both games' `finished` lines, its last lines and `RC`; the
    whole of `T043_compare.txt` with B6's `RC` and lock line; and both CCDs' highest readings (or attach the
    HWMonitor CSV). Claude records them; the reviewer judges DEV's install before QA's task is written, on its own
    GO.

## What this does not do

No `Install.bat`, `Copy_From_PROD.bat` or `Restore.bat`; nothing in QA or PROD; no results update (`--no-update`
throughout); no `--rebuild-all` and no restamping (the engine's change alone rebuilds); no `Make_Installable.bat
ALL` and no method flags; no `pip`, environment change or test suite; no `Run_Reports.bat ALL`; no change to any
other line of `ENVIRONMENT.ini`; no new program. Nothing of the retired first system's archive is touched.
