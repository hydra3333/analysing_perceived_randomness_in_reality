# TASK_T044 r1 - QA's install of the multiprocessing build and worker spreading, and a full normal run

**r1 (entry 804):** r0 with the reviewer's turn 71 folded in: Q71-01 (the old QA settings looked at and kept with no
risk of replacement), Q71-02 (QA's baseline before the install; the stored engine and the locks after each step),
Q71-03 (the true order of a normal job's lines; one meaning of STOP; the working folder checked before each QA
command). Every command is typed and checked **one at a time**: look at what it printed before typing the next.

**Written by:** the Claude web chat, on Opus, 7 December 2026. **For:** the project owner, who runs every command
himself on the 3900X. **Not a local-runner task** (its rulebook, rules 7(b), 9 and 11). **Authority:** RAT-149,
RAT-154, RAT-155; entries 757 and 790; DEV installed and checked (entries 800 to 803; reviewer turns 70 and 71).
**Needs the reviewer's PASS of r1, then the owner's GO.**

**STOP, in this task, means two things.** (1) **After a command has ended** with anything not as written here: run
nothing further, change nothing, keep everything (the backups and the old settings file above all), and paste the
lines to Claude; the owner decides, after Claude and the reviewer have looked, what happens next. Nothing is retried,
no lock is removed and nothing is restored without that decision. (2) **While a job is running:** do not interrupt
it for a harmless difference in what it prints; let it end, then (1). Interrupt only for heat (90 C on either CCD, or
earlier on a reading that keeps climbing) or when the owner judges it necessary: in Q4 and Q5, Ctrl+C **once**, wait,
answer `N` at `Terminate batch job (Y/N)?`, then read the last lines, the code and the lock (the manual, section 8);
**never Ctrl+C during `Install.bat` (Q3)**: there, and whenever it must stop at once, the owner-only rule (entries
757 and 769): end one worker whose process number you have matched in this run's `APPLIED:` line, never the job,
`Install` or a process chosen by name; otherwise a Start-menu shutdown, the held power button last (a forced
power-off can affect files anywhere on the PC). After any interruption, nothing further until it is clear how the
command ended and that no lock is left.

**What it does.** QA (`T:\a_p_r_i_r_QA`) still runs the previous build (engine `7010d3cec419`). Q1 gives QA a fresh
settings file with the full comments and `workers = 10`, `spread = auto` (entry 801), its old file looked at first
and kept. Q2 checks QA's baseline and shows what `Install.bat QA` would do. Q3 installs: `Install.bat` backs QA up,
copies DEV's flagged infrastructure, then runs QA's own job (`--no-update`), which makes everything again with the
new engine. Q4 and Q5 are QA's full normal run, as PROD is run after a draw: `Run_Research.bat` (the results updater
included, the owner's own tool) and `Run_Reports.bat`. QA has no science comparison (the tool is DEV's only; DEV
proved the engine SAME, entry 800): QA is judged on its own lines. PROD is not touched.

**Start lines** (every job of this task prints these four; "as in Q3" below means exactly this): the job's own
process number first; then

    WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <J>
    AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
    REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
    APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes <P1> ... <P10>)

with ten numbers P1 to P10 all different, all above 0, and none equal to J. Anything else: STOP.

## P - preflight (in DEV's folder)

P1. `cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`, then `cd`: it
    must print that folder.
P2. `git pull`: must succeed.
P3. `git status --short -- .`: must print nothing.
P4. `git log -1 --format=%h -- .`: `afde996` (your Git may show `afde996c`).
P5. `if exist T:\a_p_r_i_r_QA\records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)`: `QA NO LOCK`.
P6. `if exist records\TREE.lock (echo DEV LOCK PRESENT) else (echo DEV NO LOCK)`: `DEV NO LOCK`.
P7. No command running in DEV, QA or PROD; Excel closed; HWMonitor open, both CCDs in view, its CSV log started.

## Q1 - QA's settings file, afresh with the full comments (still in DEV's folder)

Q1a. Look at the old file: `type T:\a_p_r_i_r_QA\ENVIRONMENT.ini`. It must have `role = QA` under
     `[environment]` and exactly these six paths: `[DEV]` `tree_root =
     E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`, `backup_root =
     T:\a_p_r_i_r_backups\DEV`; `[QA]` `tree_root = T:\a_p_r_i_r_QA`, `backup_root = T:\a_p_r_i_r_backups\QA`;
     `[PROD]` `tree_root = G:\a_p_r_i_r_PROD`, `backup_root = T:\a_p_r_i_r_backups\PROD`. Anything else (another
     path, another line that sets something): STOP and paste it, to be reconciled before it is replaced.
Q1b. The keeping place must be free:
     `if exist E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.QA_before_T044 (echo ARCHIVE TAKEN) else (echo ARCHIVE FREE)`:
     `ARCHIVE FREE`, else STOP.
Q1c. Move it, never replacing anything (`/-Y` makes `move` ask; if it asks, answer `No` and STOP):
     `move /-Y T:\a_p_r_i_r_QA\ENVIRONMENT.ini E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.QA_before_T044`:
     `1 file(s) moved.`
Q1d. Both ends: `if exist E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.QA_before_T044 (echo OLD KEPT) else (echo OLD
     MISSING)`: `OLD KEPT`; then `if exist T:\a_p_r_i_r_QA\ENVIRONMENT.ini (echo QA FILE STILL THERE) else (echo QA
     FILE GONE)`: `QA FILE GONE`. Otherwise STOP.
Q1e. Write the new one from DEV's example (`role = QA`, the two settings made live; it refuses unless the example is
     exactly as expected and QA has no settings file), then its code:

         .venv\Scripts\python.exe -I -B -c "import pathlib; t=pathlib.Path('ENVIRONMENT.example.ini').read_bytes().decode('utf-8'); assert t.count('\r\nrole = DEV\r\n')==1 and t.count('; workers = 2\r\n')==1 and t.count('; spread = auto\r\n')==1; t=t.replace('\r\nrole = DEV\r\n','\r\nrole = QA\r\n').replace('; workers = 2\r\n','workers = 10\r\n').replace('; spread = auto\r\n','spread = auto\r\n'); q=pathlib.Path(r'T:\a_p_r_i_r_QA\ENVIRONMENT.ini'); assert not q.exists(); q.write_bytes(t.encode('utf-8')); print('QA ENVIRONMENT.ini WRITTEN')"
         echo RC %ERRORLEVEL%

     Expect `QA ENVIRONMENT.ini WRITTEN` and `RC 0`. Otherwise STOP (the old file is safe in its keeping place; do
     not retry).
Q1f. `findstr /b "role workers spread tree_root backup_root" T:\a_p_r_i_r_QA\ENVIRONMENT.ini`: `role = QA`,
     `workers = 10`, `spread = auto` and the six path lines of Q1a, nothing else.
Q1g. Read it back with DEV's own (new) reader, as the install's job will (read-only; it also checks that this PC
     allows 10), then its code:

         .venv\Scripts\python.exe -I -B -c "import sys,pathlib; sys.path[:0]=['src']; from research import settings; s=settings.read_settings(pathlib.Path(r'T:\a_p_r_i_r_QA'), must_be='QA'); print('QA SETTINGS:', s.role, s.worker_count, s.spread_value, s.origins()[0], '/', s.origins()[1], s.tree_root)"
         echo RC %ERRORLEVEL%

     Expect `QA SETTINGS: QA 10 auto from ENVIRONMENT.ini / from ENVIRONMENT.ini T:\a_p_r_i_r_QA` and `RC 0`.
     Otherwise (a refusal included): STOP. (QA's installed old reader ignores keys it does not know: checked at
     `080030a`; nothing runs QA's old code in this task.)

## Q2 - QA's baseline, and what the install would do (changes nothing; still in DEV's folder)

Q2a. `type T:\a_p_r_i_r_QA\results\research\INFRASTRUCTURE`: `fingerprint =
     7010d3cec4198ff49fa12e7ae922ffa5dde1d55bb4efde26d80165624b4b3e77`.
Q2b. Count QA's method folders (read-only; one line):

         .venv\Scripts\python.exe -I -B -c "import pathlib; print('QA VARIANT FOLDERS:', sum(1 for p in pathlib.Path(r'T:\a_p_r_i_r_QA\results\research').glob('*/variants/*/*') if p.is_dir()))"

     Expect `QA VARIANT FOLDERS: 128`. A different engine (Q2a) or count: STOP, to be reconciled before anything is
     deleted.
Q2c. `Install.bat QA --show`, then `echo RC %ERRORLEVEL%`. Expect `INSTALL from DEV (...) into the QA tree
     (T:\a_p_r_i_r_QA):`, then `  infrastructure: <n> files added or replaced, <m> removed. The engine differs, so the
     QA tree's job makes everything again, in both games.` with n above 0, no line for any method (no `replace:`,
     `add:`, `NOT INSTALLED` or `left alone`), `--show: nothing was changed.`, `RC 0`. Note n and m.
Q2d. P5 and P6 again: `QA NO LOCK`, `DEV NO LOCK`.

## Q3 - the install, and QA's own job (about 20 to 25 minutes; never Ctrl+C)

Q3a. `Install.bat QA`, then (when it has ended) `echo RC %ERRORLEVEL%`. Expect, in order:
- the same plan lines as Q2c (the same n and m); `Backup made of the QA tree: <path>` (note the full path);
  `Installed into the QA tree: <n> infrastructure files, 0 methods.`;
- QA's own job: `RESEARCH JOB - START - <time> - the QA tree at T:\a_p_r_i_r_QA`; `About to work: POWERBALL, OZLOTTO
  (results updater left out: --no-update)`; `REBUILD: everything, in both games (128 stored method results
  deleted): the engine is not the one these results were made with. ...`; the four start lines (top of this file);
- `POWERBALL: results on file through draw <n>; 64 methods in the tree`, its progress, `POWERBALL: finished. ...`
  with no "methods failed"; the same for OZLOTTO;
- `Backup made: <path>` (the job's own, after it; note it); `RESEARCH JOB - END - ... - the QA tree at
  T:\a_p_r_i_r_QA`; both games' finished lines again; one `REBUILT (said again):` line repeating the REBUILD line;
  `The job finished.`;
- `Install finished: the QA tree has the software and its results are up to date with it.`; `RC 0`.
No `WARNING`, refusal, failure or `THE INSTALL DID NOT FINISH`. Otherwise STOP.
Q3b. `type T:\a_p_r_i_r_QA\results\research\INFRASTRUCTURE`: `fingerprint =
     dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7` (the new engine).
Q3c. P5 and P6 again: `QA NO LOCK`, `DEV NO LOCK`.
Q3d. The draws and counts in Q3a's finished lines are QA's own (its results may be newer than DEV's): note them;
     they are reconciled with QA's history, not required to equal DEV's.

## Q4 - QA's full normal research job (a few minutes, more if new draws are on the website)

Q4a. `cd /d T:\a_p_r_i_r_QA`, then `cd`: it must print `T:\a_p_r_i_r_QA`. **Otherwise STOP: do not type the next
     command** (from DEV's folder it would start DEV's job and DEV's updater).
Q4b. `Run_Research.bat`, then (when it has ended) `echo RC %ERRORLEVEL%`. The normal command, the results updater
     included (the owner's own tool, run only by him). Expect, in order: `RESEARCH JOB - START - <time> - the QA tree
     at T:\a_p_r_i_r_QA`; `About to work: POWERBALL, OZLOTTO`; the four start lines; `POWERBALL: fetching new
     official results with the results updater`, among the updater's own lines `[MASTER] POWERBALL: checked <c> overlapping draws (all matched),
     added <k>` line (a bracketed range of the added draws may follow `added <k>` when k is above 0), `warnings 0`, and
     its `grab kept` line; POWERBALL's work and `POWERBALL: finished. ...` (no "methods failed"); the same for
     OZLOTTO; the job's backup; `RESEARCH JOB - END - ...`; both finished lines again; `The job finished.`; `RC 0`.
     **No `REBUILD:` and no `REBUILT` line** (the engine's change was made in Q3). New draws (k above 0) are normal:
     the job forecasts and scores them; note k. No `WARNING`, `REFUSED`, `STOP` or failure. Otherwise STOP.
Q4c. `if exist records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)`: `QA NO LOCK`.

## Q5 - QA's reports, as after a draw

Q5a. `cd`: it must still print `T:\a_p_r_i_r_QA`. Otherwise STOP.
Q5b. `Run_Reports.bat`, then (when it has ended) `echo RC %ERRORLEVEL%`. Expect `REPORTS - START - <time> - the QA
     tree at T:\a_p_r_i_r_QA - LAST`; the four start lines; both games' `reports made:` and `seconds:` lines;
     `REPORTS - END - ... every report asked for is made and current.`; `RC 0`. Heat and stopping as at the top.
Q5c. `if exist records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)`: `QA NO LOCK`.
Q5d. Back to DEV: `cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`, then
     `cd`: it must print DEV's folder. Then P3, P4 and P6 again: nothing; `afde996`; `DEV NO LOCK`.

## Q6 - report

Paste to Claude everything from P1 to Q5d (or attach the console as a text file), with the two backups' full paths
(Q3a), n and m (Q2c), k for each game (Q4b), and both CCDs' highest readings (or the HWMonitor CSV). Claude records
it; the reviewer judges QA's install before PROD's task is written, on its own GO.

## What this does not do

Nothing in PROD; no `Copy_From_PROD.bat` or `Restore.bat`; no `--rebuild-all`, no restamping, no method flags; no
`pip`, `.venv` or dependency change, and no test suite; no change to DEV (its tracked files and flag stay as they
are); QA's settings file changes only as written (the three lines relative to the example), its old one kept; no new
program.
