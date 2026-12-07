# TASK_T044 r0 - QA's install of the multiprocessing build and worker spreading, and a full normal run

**Written by:** the Claude web chat, on Opus, 7 December 2026 (decision log entry 803). **For:** the project owner,
who runs every command himself on the 3900X. **Not a local-runner task** (its rulebook, rules 7(b), 9 and 11: never
against a real tree). **Authority:** RAT-149, RAT-154, RAT-155; entry 757 (after DEV's install, a full normal run in
QA before PROD) and entry 790; DEV installed and checked (entries 800 to 803; reviewer turn 70). **Needs the
reviewer's PASS, then the owner's GO.** A STOP is a STOP: on anything not as written here, stop, run nothing further,
change nothing, keep everything (the backups above all), and paste the lines to Claude. Nothing is rerun without the
owner's decision.

**What it does.** QA (`T:\a_p_r_i_r_QA`) still runs the previous build (engine `7010d3cec419`). Q1 gives QA a fresh
settings file with the full comments and `workers = 10`, `spread = auto` (the owner's direction, entry 801), checked
by DEV's reader before anything else. Q2 shows what `Install.bat QA` would do. Q3 installs: `Install.bat` backs QA
up, copies DEV's flagged infrastructure, then runs QA's own job (`--no-update`), which makes everything again with
the new engine. Q4 and Q5 are QA's full normal run, as PROD is run after a draw: `Run_Research.bat` (the results
updater included, the owner's own tool) and `Run_Reports.bat`. QA has no science comparison (the proof tool is DEV's
only; DEV proved the engine SAME, entry 800); QA is judged on its start lines, clean endings, counts and no lock.
PROD is not touched; its task follows on its own GO.

## Before anything

- No command is running in DEV, QA or PROD. Excel is closed. HWMonitor open, both CCD readings in view, its CSV
  log started (the first real tree run at 10 workers under load).
- One plain command window (CMD), in DEV's folder (every command below is typed there):

      cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
      git pull
      git status --short -- .
      git log -1 --format=%h -- .
      if exist T:\a_p_r_i_r_QA\records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)
      if exist records\TREE.lock (echo DEV LOCK PRESENT) else (echo DEV NO LOCK)

  Expect: `git pull` succeeds; nothing from `git status`; `afde996` (your Git may show `afde996c`); `QA NO LOCK`;
  `DEV NO LOCK`. Otherwise STOP.

## Q1 - QA's settings file, afresh with the full comments (about one minute)

Q1a. Keep the old file outside the trees (`move` asks before replacing anything; answer `No` if it asks, and STOP):

        move T:\a_p_r_i_r_QA\ENVIRONMENT.ini E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.QA_before_T044

    Expect `1 file(s) moved.`

Q1b. Write the new one from DEV's example: `role = QA`, and the two settings made live (it refuses unless the
    example is exactly as expected and the old file has gone):

        .venv\Scripts\python.exe -I -B -c "import pathlib; t=pathlib.Path('ENVIRONMENT.example.ini').read_bytes().decode('utf-8'); assert t.count('\r\nrole = DEV\r\n')==1 and t.count('; workers = 2\r\n')==1 and t.count('; spread = auto\r\n')==1; t=t.replace('\r\nrole = DEV\r\n','\r\nrole = QA\r\n').replace('; workers = 2\r\n','workers = 10\r\n').replace('; spread = auto\r\n','spread = auto\r\n'); q=pathlib.Path(r'T:\a_p_r_i_r_QA\ENVIRONMENT.ini'); assert not q.exists(); q.write_bytes(t.encode('utf-8')); print('QA ENVIRONMENT.ini WRITTEN')"
        findstr /b "role workers spread tree_root backup_root" T:\a_p_r_i_r_QA\ENVIRONMENT.ini

    Expect `QA ENVIRONMENT.ini WRITTEN`, then `role = QA`, `workers = 10`, `spread = auto` and the six path lines
    (DEV's, QA's `T:\a_p_r_i_r_QA` and `T:\a_p_r_i_r_backups\QA`, PROD's `G:\a_p_r_i_r_PROD` and
    `T:\a_p_r_i_r_backups\PROD`), exactly as DEV's file has them.

Q1c. Read it back with DEV's own (new) reader, as the install's job will (read-only; it also checks that this PC
    allows 10):

        .venv\Scripts\python.exe -I -B -c "import sys,pathlib; sys.path[:0]=['src']; from research import settings; s=settings.read_settings(pathlib.Path(r'T:\a_p_r_i_r_QA'), must_be='QA'); print('QA SETTINGS:', s.role, s.worker_count, s.spread_value, s.origins()[0], '/', s.origins()[1], s.tree_root)"

    Expect `QA SETTINGS: QA 10 auto from ENVIRONMENT.ini / from ENVIRONMENT.ini T:\a_p_r_i_r_QA`. Anything else (a
    refusal included): STOP. (QA's installed old reader ignores keys it does not know, so the new file is safe for
    it too; nothing runs QA's old code in this task.)

## Q2 - what the install would do (changes nothing)

        Install.bat QA --show
        echo RC %ERRORLEVEL%

Expect `INSTALL from DEV (...) into the QA tree (T:\a_p_r_i_r_QA):`, then `  infrastructure: <n> files added or
replaced, <m> removed. The engine differs, so the QA tree's job makes everything again, in both games.`, no line for
any method (no `replace:`, `add:`, `NOT INSTALLED` or `left alone`), `--show: nothing was changed.` and `RC 0`.
Anything else: STOP and paste it.

## Q3 - the install, and QA's own job (about 20 to 25 minutes; Ctrl+C must not be used)

        Install.bat QA
        echo RC %ERRORLEVEL%

Expect, in order: the same plan lines as Q2; the backup before the install (note its full path); `Installed into
the QA tree: <n> infrastructure files, 0 methods.`; then QA's own job:
- `RESEARCH JOB - START - ... - the QA tree at T:\a_p_r_i_r_QA`, `About to work: POWERBALL, OZLOTTO (results updater
  left out: --no-update)`;
- `REBUILD: everything, in both games (128 stored method results deleted): the engine is not the one these results
  were made with. ...`;
- the four start lines:

      WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <its number>
      AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
      REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
      APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes <ten different numbers>)

- each game: `<GAME>: results on file through draw <n>; 64 methods in the tree`, then `<GAME>: finished. ...` with
  no "methods failed";
- the job's backup after it, `RESEARCH JOB - END - ...`, the `REBUILT (said again)` recap of the one rebuild, `The
  job finished.`;
- `Install finished: the QA tree has the software and its results are up to date with it.` and `RC 0`.

**Heat:** stop at 90 C on either CCD, or earlier on a reading that keeps climbing. **Never Ctrl+C during
`Install.bat`** (the manual, section 8). If it must stop, the owner-only rule (entries 757 and 769): end one worker
whose process number you have matched in this run's `APPLIED:` line, never the job or `Install` itself; otherwise a
Start-menu shutdown, the held power button last (a forced power-off can affect files anywhere on the PC). Any stop,
a start line other than the above, a method failure, any `WARNING`, refusal or `THE INSTALL DID NOT FINISH`, or a
code other than 0: STOP; nothing further; paste everything to Claude.

## Q4 - QA's full normal research job (a few minutes, more if new draws are on the website)

        cd /d T:\a_p_r_i_r_QA
        Run_Research.bat
        echo RC %ERRORLEVEL%

The normal command, the results updater included (the owner's own tool, run only by him). Expect: `About to work:
POWERBALL, OZLOTTO`; each game's updater lines (`[MASTER] <GAME>: checked ... overlapping draws (all matched), added
<k>, warnings 0`); **no `REBUILD:` line** (the engine's change was made in Q3); the four start lines as in Q3; both
games `finished` with no method failed; the backup after the job; `The job finished.`; `RC 0`. A new draw found
(`added` above 0) is normal: the job then forecasts and scores it. Same heat and stop rules (Ctrl+C here is allowed
by the manual: once, wait, `N`; but stop only for heat).

## Q5 - QA's reports, as after a draw

        Run_Reports.bat
        echo RC %ERRORLEVEL%
        if exist records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)
        cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

Expect the four start lines as in Q3, both games' `reports made:` and `seconds:` lines, `REPORTS - END - ... every
report asked for is made and current.`, `RC 0`, `QA NO LOCK`.

## Q6 - report

Paste to Claude everything from the preflight to Q5 (or attach the console as a text file), the Q3 backup's full
path, and both CCDs' highest readings (or the HWMonitor CSV). Claude records it; the reviewer judges QA's install
before PROD's task is written, on its own GO.

## What this does not do

Nothing in PROD; no `Copy_From_PROD.bat` or `Restore.bat`; no `--rebuild-all`, no restamping, no method flags; no
`pip`, environment change or test suite; no change to DEV (its tracked files and flag stay as they are); no change to
any line of QA's settings but the three (role, workers, spread) relative to the example; no new program.
