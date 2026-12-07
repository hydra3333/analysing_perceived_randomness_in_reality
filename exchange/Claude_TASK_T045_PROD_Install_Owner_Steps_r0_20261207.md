# TASK_T045 r0 - PROD's install of the multiprocessing build and worker spreading, and a normal run

**r0 (entry 808):** T044 r1 (FINAL TASK PASS, turn 72; carried out cleanly, entry 806) made for PROD, with turn
72's two readings built in (the conditions of P0 come before anything else; the install's line "Now the PROD tree's
own research job ..." is expected). Every command is typed and checked **one at a time**: look at what it printed
before typing the next.

**Written by:** the Claude web chat, on Opus, 7 December 2026. **For:** the project owner, who runs every command
himself on the 3900X. **Not a local-runner task** (its rulebook, rules 7(b), 9 and 11). **Authority:** RAT-149,
RAT-154, RAT-155; entries 757 and 790; DEV installed and checked (entries 800 to 803), QA installed with its full
normal run (entries 806 and 807), subject to the reviewer's judgement of QA. **Needs the reviewer's judgement of QA
and PASS of this task, then the owner's GO.** PROD (`G:\a_p_r_i_r_PROD`) is the tree whose results count.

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

**What it does.** PROD still runs the previous build (engine `7010d3cec419`). Q1 gives PROD a fresh settings file
with the full comments and `workers = 10`, `spread = auto` (entry 801), its old file looked at first and kept. Q2
checks PROD's baseline and shows what `Install.bat PROD` would do. Q3 installs: `Install.bat` backs PROD up, copies
DEV's flagged infrastructure, then runs PROD's own job (`--no-update`), which makes everything again with the new
engine. Q4 and Q5 are PROD's normal run after a draw: `Run_Research.bat` (the results updater included, the owner's
own tool) and `Run_Reports.bat`. PROD has no science comparison (the tool is DEV's only; DEV proved the engine SAME,
entry 800): PROD is judged on its own lines. DEV and QA are not changed.

**Start lines** (every job of this task prints these four; "as in Q3" below means exactly this): the job's own
process number first; then

    WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <J>
    AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
    REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
    APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes <P1> ... <P10>)

with ten numbers P1 to P10 all different, all above 0, and none equal to J. Anything else: STOP.

## P - preflight (in DEV's folder)

P0. **First:** no command running in DEV, QA or PROD; Excel closed; HWMonitor open, both CCDs in view, its CSV log
    started (please keep the CSV this time, or note both CCDs' highest readings).
P1. `cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`, then `cd`: it
    must print that folder.
P2. `git pull`: must succeed.
P3. `git status --short -- .`: must print nothing.
P4. `git log -1 --format=%h -- .`: `afde996c`.
P5. `if exist G:\a_p_r_i_r_PROD\records\TREE.lock (echo PROD LOCK PRESENT) else (echo PROD NO LOCK)`: `PROD NO
    LOCK`.
P6. `if exist records\TREE.lock (echo DEV LOCK PRESENT) else (echo DEV NO LOCK)`: `DEV NO LOCK`.
P7. `if exist T:\a_p_r_i_r_QA\records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)`: `QA NO LOCK`.

## Q1 - PROD's settings file, afresh with the full comments (still in DEV's folder)

Q1a. Look at the old file: `type G:\a_p_r_i_r_PROD\ENVIRONMENT.ini`. It must have `role = PROD` under
     `[environment]` and exactly these six paths: `[DEV]` `tree_root =
     E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`, `backup_root =
     T:\a_p_r_i_r_backups\DEV`; `[QA]` `tree_root = T:\a_p_r_i_r_QA`, `backup_root = T:\a_p_r_i_r_backups\QA`;
     `[PROD]` `tree_root = G:\a_p_r_i_r_PROD`, `backup_root = T:\a_p_r_i_r_backups\PROD`. Anything else (another
     path, another line that sets something): STOP and paste it, to be reconciled before it is replaced.
Q1b. The keeping place must be free:
     `if exist E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.PROD_before_T045 (echo ARCHIVE TAKEN) else (echo ARCHIVE
     FREE)`: `ARCHIVE FREE`, else STOP.
Q1c. Move it, never replacing anything (`/-Y` makes `move` ask; if it asks, answer `No` and STOP):
     `move /-Y G:\a_p_r_i_r_PROD\ENVIRONMENT.ini E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.PROD_before_T045`:
     `1 file(s) moved.`
Q1d. Both ends: `if exist E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.PROD_before_T045 (echo OLD KEPT) else (echo
     OLD MISSING)`: `OLD KEPT`; then `if exist G:\a_p_r_i_r_PROD\ENVIRONMENT.ini (echo PROD FILE STILL THERE) else
     (echo PROD FILE GONE)`: `PROD FILE GONE`. Otherwise STOP.
Q1e. Write the new one from DEV's example (`role = PROD`, the two settings made live; it refuses unless the example
     is exactly as expected and PROD has no settings file), then its code:

         .venv\Scripts\python.exe -I -B -c "import pathlib; t=pathlib.Path('ENVIRONMENT.example.ini').read_bytes().decode('utf-8'); assert t.count('\r\nrole = DEV\r\n')==1 and t.count('; workers = 2\r\n')==1 and t.count('; spread = auto\r\n')==1; t=t.replace('\r\nrole = DEV\r\n','\r\nrole = PROD\r\n').replace('; workers = 2\r\n','workers = 10\r\n').replace('; spread = auto\r\n','spread = auto\r\n'); q=pathlib.Path(r'G:\a_p_r_i_r_PROD\ENVIRONMENT.ini'); assert not q.exists(); q.write_bytes(t.encode('utf-8')); print('PROD ENVIRONMENT.ini WRITTEN')"
         echo RC %ERRORLEVEL%

     Expect `PROD ENVIRONMENT.ini WRITTEN` and `RC 0`. Otherwise STOP (the old file is safe in its keeping place; do
     not retry).
Q1f. `findstr /b "role workers spread tree_root backup_root" G:\a_p_r_i_r_PROD\ENVIRONMENT.ini`: `role = PROD`,
     `workers = 10`, `spread = auto` and the six path lines of Q1a, nothing else.
Q1g. Read it back with DEV's own (new) reader, as the install's job will (read-only; it also checks that this PC
     allows 10), then its code:

         .venv\Scripts\python.exe -I -B -c "import sys,pathlib; sys.path[:0]=['src']; from research import settings; s=settings.read_settings(pathlib.Path(r'G:\a_p_r_i_r_PROD'), must_be='PROD'); print('PROD SETTINGS:', s.role, s.worker_count, s.spread_value, s.origins()[0], '/', s.origins()[1], s.tree_root)"
         echo RC %ERRORLEVEL%

     Expect `PROD SETTINGS: PROD 10 auto from ENVIRONMENT.ini / from ENVIRONMENT.ini G:\a_p_r_i_r_PROD` and `RC 0`.
     Otherwise (a refusal included): STOP. (PROD's installed old reader ignores keys it does not know: checked at
     `080030a`; nothing runs PROD's old code in this task.)

## Q2 - PROD's baseline, and what the install would do (changes nothing; still in DEV's folder)

Q2a. `type G:\a_p_r_i_r_PROD\results\research\INFRASTRUCTURE`: `fingerprint =
     7010d3cec4198ff49fa12e7ae922ffa5dde1d55bb4efde26d80165624b4b3e77`.
Q2b. Count PROD's method folders (read-only; one line):

         .venv\Scripts\python.exe -I -B -c "import pathlib; print('PROD VARIANT FOLDERS:', sum(1 for p in pathlib.Path(r'G:\a_p_r_i_r_PROD\results\research').glob('*/variants/*/*') if p.is_dir()))"

     Expect `PROD VARIANT FOLDERS: 128`. A different engine (Q2a) or count: STOP, to be reconciled before anything
     is deleted.
Q2c. `Install.bat PROD --show`, then `echo RC %ERRORLEVEL%`. Expect `INSTALL from DEV (...) into the PROD tree
     (G:\a_p_r_i_r_PROD):`, then `  infrastructure: 27 files added or replaced, 0 removed. The engine differs, so the
     PROD tree's job makes everything again, in both games.` (27 and 0 as for QA, which held the same build; another
     n or m: STOP), no line for any method (no `replace:`, `add:`, `NOT INSTALLED` or `left alone`), `--show:
     nothing was changed.`, `RC 0`.
Q2d. P5 and P6 again: `PROD NO LOCK`, `DEV NO LOCK`.

## Q3 - the install, and PROD's own job (about 20 to 25 minutes; never Ctrl+C)

Q3a. `Install.bat PROD`, then (when it has ended) `echo RC %ERRORLEVEL%`. Expect, in order:
- the same plan lines as Q2c; `Backup made of the PROD tree: <path>` (note the full path); `Installed into the PROD
  tree: 27 infrastructure files, 0 methods.`; `Now the PROD tree's own research job (results updater left out),
  under the lock held:`;
- PROD's own job: `RESEARCH JOB - START - <time> - the PROD tree at G:\a_p_r_i_r_PROD`; `About to work: POWERBALL,
  OZLOTTO (results updater left out: --no-update)`; `REBUILD: everything, in both games (128 stored method results
  deleted): the engine is not the one these results were made with. ...`; the four start lines (top of this file);
- `POWERBALL: results on file through draw <n>; 64 methods in the tree`, its progress, `POWERBALL: finished. ...`
  with no "methods failed"; the same for OZLOTTO;
- `Backup made: <path>` (the job's own, after it; note it); `RESEARCH JOB - END - ... - the PROD tree at
  G:\a_p_r_i_r_PROD`; both games' finished lines again; one `REBUILT (said again):` line repeating the REBUILD line;
  `The job finished.`;
- `Install finished: the PROD tree has the software and its results are up to date with it.`; `RC 0`.
No `WARNING`, refusal, failure or `THE INSTALL DID NOT FINISH`. Otherwise STOP.
Q3b. `type G:\a_p_r_i_r_PROD\results\research\INFRASTRUCTURE`: `fingerprint =
     dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7` (the new engine).
Q3c. P5 and P6 again: `PROD NO LOCK`, `DEV NO LOCK`.
Q3d. The draws and counts in Q3a's finished lines are PROD's own (PROD may already hold POWERBALL 1594 or later, from
     the owner's own jobs after the draws): note them; they are reconciled with PROD's history, not required to equal
     DEV's or QA's. Its second (prevailing) OV-1 series counts from PROD's own first use (the manual, section 2: in
     PROD from POWERBALL 1594 and OZLOTTO 1711).

## Q4 - PROD's normal research job (a few minutes, more if new draws are on the website)

Q4a. `cd /d G:\a_p_r_i_r_PROD`, then `cd`: it must print `G:\a_p_r_i_r_PROD`. **Otherwise STOP: do not type the
     next command** (from DEV's folder it would start DEV's job and DEV's updater).
Q4b. `Run_Research.bat`, then (when it has ended) `echo RC %ERRORLEVEL%`. The normal command, the results updater
     included (the owner's own tool, run only by him). Expect, in order: `RESEARCH JOB - START - <time> - the PROD
     tree at G:\a_p_r_i_r_PROD`; `About to work: POWERBALL, OZLOTTO`; the four start lines; `POWERBALL: fetching new
     official results with the results updater`, among the updater's own lines `[MASTER] POWERBALL: checked <c>
     overlapping draws (all matched), added <k>` (a bracketed range of the added draws may follow `added <k>` when k
     is above 0), `warnings 0`, and its `grab kept` line; POWERBALL's work and `POWERBALL: finished. ...` (no
     "methods failed"); the same for OZLOTTO; the job's backup; `RESEARCH JOB - END - ...`; both finished lines
     again; `The job finished.`; `RC 0`. **No `REBUILD:` and no `REBUILT` line** (the engine's change was made in
     Q3). New draws (k above 0) are normal: the job forecasts and scores them; k of 0 is normal too; note k. No
     `WARNING`, `REFUSED`, `STOP` or failure. Otherwise STOP.
Q4c. `if exist records\TREE.lock (echo PROD LOCK PRESENT) else (echo PROD NO LOCK)`: `PROD NO LOCK`.

## Q5 - PROD's reports, as after a draw

Q5a. `cd`: it must still print `G:\a_p_r_i_r_PROD`. Otherwise STOP.
Q5b. `Run_Reports.bat`, then (when it has ended) `echo RC %ERRORLEVEL%`. Expect `REPORTS - START - <time> - the PROD
     tree at G:\a_p_r_i_r_PROD - LAST`; the four start lines; both games' `reports made:` and `seconds:` lines;
     `REPORTS - END - ... every report asked for is made and current.`; `RC 0`. Heat and stopping as at the top.
Q5c. `if exist records\TREE.lock (echo PROD LOCK PRESENT) else (echo PROD NO LOCK)`: `PROD NO LOCK`.
Q5d. Back to DEV: `cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`, then
     `cd`: it must print DEV's folder. Then P3, P4, P6 and P7 again: nothing; `afde996c`; `DEV NO LOCK`; `QA NO
     LOCK`.

## Q6 - report

Send Claude the whole console from P1 to Q5d as a text file, with the two backups' full paths (Q3a), k for each game
(Q4b), and the HWMonitor CSV or both CCDs' highest readings. Claude records it; the reviewer judges PROD's install.
That completes the installs (entry 790); then the deferred items (the manual's lock section, entry 759; the example
settings file's spread comment) and the full handovers and stock-take.

## What this does not do

Nothing in DEV or QA but the read-only checks; no `Copy_From_PROD.bat` or `Restore.bat`; no `--rebuild-all`, no
restamping, no method flags; no `pip`, `.venv` or dependency change, and no test suite; PROD's settings file changes
only as written (the three lines relative to the example), its old one kept; no new program.
