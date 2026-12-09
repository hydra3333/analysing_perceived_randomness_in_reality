@echo on
rem Phase B part 3 (PROD), the r1 sheet's steps 3P1 to 3N4 in one batch file, so that nothing is pasted by hand.
rem r1 (entry 892): with the reviewer's points P3-B01 (the owner looks at each run's lines at a gate before the next
rem step) and P3-B02 (every Git check fails closed; each gate takes G to go on, anything else is a STOP).
rem Written by the Claude web chat for the project owner. Run it from a Command Prompt by its full path, not by a
rem double-click. It is automated checks PLUS the owner's own checks at five gates: at each gate, compare the lines
rem above with the expected lines printed there; type G only if every one is as written, otherwise S (a STOP). It
rem stops (STOP) at the first automated check that does not hold. It changes nothing but what the sheet's own
rem commands change (the install, the normal run, the reports), never ends a process, never retries, and writes its
rem evidence only into the evidence folder, never over a file that exists. The owner may stop his PC at any time.
setlocal DisableDelayedExpansion
set "DEV=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV"
set "PROD=G:\a_p_r_i_r_PROD"
set "EV=E:\SOFTWARE-Win11\powerball\phaseB_evidence"
set "TC=..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py"
set "PY=.venv\Scripts\python.exe"
set "HEAD="
set "BLOB="
set "N="
set "RC="

rem ---- 3P1: DEV's folder, nothing pulled or changed since part 1, the program and the flag as they were, no locks
set "STEP=3P1"
for %%f in (PROD_before.json PROD_after.json PROD_after_run.json part3_PROD_show.txt part3_PROD_normal_run.txt part3_PROD_git_head.txt part3_PROD_git_status.txt part3_PROD_git_blob.txt) do if exist "%EV%\%%f" goto stop
cd /d "%DEV%"
cd
if /i not "%CD%"=="%DEV%" goto stop
if not exist "%TC%" goto stop
git rev-parse HEAD > "%EV%\part3_PROD_git_head.txt"
if not "%ERRORLEVEL%"=="0" goto stop
for /f "usebackq" %%a in ("%EV%\part3_PROD_git_head.txt") do set "HEAD=%%a"
if not "%HEAD%"=="93d84dfa7b7a554b527f169f387f8c43b11c5f34" goto stop
git status --porcelain -- . ..\exchange\CLAUDE_WEB_TOOLS\phaseB > "%EV%\part3_PROD_git_status.txt"
if not "%ERRORLEVEL%"=="0" goto stop
for %%z in ("%EV%\part3_PROD_git_status.txt") do if not "%%~zz"=="0" goto stop
git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/phaseB/tree_counts.py > "%EV%\part3_PROD_git_blob.txt"
if not "%ERRORLEVEL%"=="0" goto stop
for /f "usebackq" %%a in ("%EV%\part3_PROD_git_blob.txt") do set "BLOB=%%a"
if not "%BLOB%"=="272aa82d6a9caa6828bf8a55e14f90d30bb34239" goto stop
findstr /x /c:"fingerprint = 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160" src\I_AM_INSTALLABLE || goto stop
findstr /x /c:"updater_fingerprint = cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6" src\I_AM_INSTALLABLE || goto stop
findstr /x /c:"reporting_fingerprint = db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce" src\I_AM_INSTALLABLE || goto stop
findstr /x /c:"launcher_fingerprint = 107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626" src\I_AM_INSTALLABLE || goto stop
if exist records\TREE.lock goto stop
if exist T:\a_p_r_i_r_QA\records\TREE.lock goto stop
if exist G:\a_p_r_i_r_PROD\records\TREE.lock goto stop
echo 3P1: AS EXPECTED

rem ---- 3P2: PROD's settings: the nine lines exactly, and nothing else that begins with those words
set "STEP=3P2"
set "INI=%PROD%\ENVIRONMENT.ini"
findstr /b "role workers spread tree_root backup_root" "%INI%" || goto stop
for /f %%n in ('findstr /b "role workers spread tree_root backup_root" "%INI%" ^| find /c /v ""') do set "N=%%n"
if not "%N%"=="9" goto stop
findstr /x /c:"role = PROD" "%INI%" || goto stop
findstr /x /c:"workers = 10" "%INI%" || goto stop
findstr /x /c:"spread = auto" "%INI%" || goto stop
findstr /x /c:"tree_root = E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "%INI%" || goto stop
findstr /x /c:"backup_root = T:\a_p_r_i_r_backups\DEV" "%INI%" || goto stop
findstr /x /c:"tree_root = T:\a_p_r_i_r_QA" "%INI%" || goto stop
findstr /x /c:"backup_root = T:\a_p_r_i_r_backups\QA" "%INI%" || goto stop
findstr /x /c:"tree_root = G:\a_p_r_i_r_PROD" "%INI%" || goto stop
findstr /x /c:"backup_root = T:\a_p_r_i_r_backups\PROD" "%INI%" || goto stop
echo 3P2: AS EXPECTED

rem ---- 3P3: PROD counted before, and every figure checked against the sheet's (a mismatch: nothing changed yet)
set "STEP=3P3"
"%PY%" -I -B "%TC%" count "%PROD%" "%EV%\PROD_before.json"
if not "%ERRORLEVEL%"=="0" goto stop
"%PY%" -I -B -c "import json,sys;d=json.load(open(sys.argv[1]));S={'engine':'dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7','updater':'69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c','reporting':'db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce','launchers':'ffc68b25e2b8f6ce2ab3748b86db9ebf73d773bc919544c0004178f5ab1ccc5f'};X={'POWERBALL':[1594,'7664ffc3561577f03049da68d3ac27c08ef01bb0c9fd40d66b515bb041286643',9,'UPDATE','71d178a043ec5ffc47472ef7d5c62317def189fbcd64da9c87feec34807d9e06',24474,24410,[450,1145,1594],[1,1594,1594]],'OZLOTTO':[1711,'97660cb8cc51a0e657846a5469f0f6adccc4d43b980c70cdc8b22ff0586331c6',9,'NO_CHANGE','c6a84c43567f00156e5e360c331c2455b74e1e07ccb0a4e77f53339133705e15',10842,10778,[237,1475,1711],[1,1711,1711]]};G=lambda v:[v['last_draw'],v['results_sha256'],v['ledger_version'],v['ledger_action'],v['ledger_sha256'],sum(p[0] for p in v['lines'].values()),sum(p[1] for p in v['lines'].values()),v['series']['exploratory'],v['series']['prevailing']];R={g:G(d['games'][g]) for g in X};T=[('the stored engine',d['stored_engine']==S['engine']),('the software in the tree, the build of 7 December',d['software']==S),('64 methods',len(d['methods'])==64)]+[(g+' '+str(X[g]),R[g]==X[g]) for g in X];[print('  '+n+': '+('yes' if h else 'NO')) for n,h in T];[print('  '+g+' found: '+str(R[g])) for g in X if R[g]!=X[g]];ok=all(h for n,h in T);print('BASELINE: '+('AS EXPECTED' if ok else 'NOT AS EXPECTED (nothing has been changed; paste this to Claude)'));sys.exit(0 if ok else 1)" "%EV%\PROD_before.json"
if not "%ERRORLEVEL%"=="0" goto stop

rem ---- 3P4: what the install would do (changes nothing): exactly its three lines
set "STEP=3P4"
call Install.bat PROD --show > "%EV%\part3_PROD_show.txt" 2>&1
set "RC=%ERRORLEVEL%"
@echo on
type "%EV%\part3_PROD_show.txt" || goto stop
if not "%RC%"=="0" goto stop
set "N="
for /f %%n in ('type "%EV%\part3_PROD_show.txt" ^| find /c /v ""') do set "N=%%n"
if not "%N%"=="3" goto stop
findstr /x /c:"INSTALL from DEV (%DEV%) into the PROD tree (%PROD%):" "%EV%\part3_PROD_show.txt" || goto stop
findstr /x /c:"  infrastructure: 7 files added or replaced, 0 removed. The engine differs, so the PROD tree's job makes everything again, in both games." "%EV%\part3_PROD_show.txt" || goto stop
findstr /x /c:"--show: nothing was changed." "%EV%\part3_PROD_show.txt" || goto stop
echo 3P4: AS EXPECTED

rem ---- GATE 1, before the install
set "STEP=GATE 1 (before the install)"
@echo off
echo.
echo GATE 1. Every automated check before the install held: 3P1, 3P2, 3P3 BASELINE: AS EXPECTED, 3P4.
echo NEXT: Install.bat PROD - a backup of PROD first, then PROD's own job with --no-update, which makes
echo everything again (about 20 minutes, shown as it runs).
choice /c GS /n /m "Type G to go on to the install, or S to STOP: "
if not "%ERRORLEVEL%"=="1" goto stop
@echo on

rem ---- 3I1: the install, and PROD's own job (shown as it runs)
set "STEP=3I1"
call Install.bat PROD
set "RC=%ERRORLEVEL%"
@echo on
if not "%RC%"=="0" goto stop

rem ---- GATE 2, after the install: the owner's look at its lines
set "STEP=GATE 2 (the install's lines)"
@echo off
echo.
echo GATE 2. Install.bat PROD ended with exit code 0. Look at its lines above. Every one of these must be there:
echo   INSTALL from DEV ... into the PROD tree (G:\a_p_r_i_r_PROD): and the 7 files, 0 removed line
echo   Backup made of the PROD tree: T:\a_p_r_i_r_backups\PROD\PROD_..._before_install.zip
echo   Installed into the PROD tree: 7 infrastructure files, 0 methods.
echo   Now the PROD tree's own research job (results updater left out), under the lock held:
echo   RESEARCH JOB - START - ... - the PROD tree at G:\a_p_r_i_r_PROD
echo   About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
echo   REBUILD: everything, in both games (128 stored method results deleted): ...
echo   WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process J
echo   AVAILABLE ... and REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; ...
echo   APPLIED: 10 of 10 workers VERIFIED ... ten process numbers, all different, none equal to J
echo   POWERBALL: finished. Results on file through draw 1594; written: 24474 forecasts, 24410 scores, ...
echo   OZLOTTO: finished. Results on file through draw 1711; written: 10842 forecasts, 10778 scores, ...
echo   Backup made: ...after_job.zip, RESEARCH JOB - END, both finished lines again, REBUILT (said again): ...
echo   The job finished.  and  Install finished: the PROD tree has the software and its results are up to date with it.
echo And none of: WARNING, failed, REFUSED, STOP, FAIL, an error. (2 report files that the records no longer give
echo were removed is normal: QA had it too.)
choice /c GS /n /m "Type G if every line is as written, or S to STOP: "
if not "%ERRORLEVEL%"=="1" goto stop
@echo on

rem ---- 3I2: PROD counted after, and compared; no lock
set "STEP=3I2"
"%PY%" -I -B "%TC%" count "%PROD%" "%EV%\PROD_after.json"
if not "%ERRORLEVEL%"=="0" goto stop
"%PY%" -I -B "%TC%" install "%EV%\PROD_before.json" "%EV%\PROD_after.json"
if not "%ERRORLEVEL%"=="0" goto stop
if exist G:\a_p_r_i_r_PROD\records\TREE.lock goto stop

rem ---- 3I3: QA's and PROD's report files side by side (an observation for phase E)
set "STEP=3I3"
"%PY%" -I -B "%TC%" reports "%EV%\QA_after.json" "%EV%\PROD_after.json"
if not "%ERRORLEVEL%"=="0" goto stop

rem ---- GATE 3, before the normal run
set "STEP=GATE 3 (before the normal run)"
@echo off
echo.
echo GATE 3. 3I2 COUNTS: SAME and no lock; 3I3 the reports side by side (an observation).
echo NEXT: PROD's normal run, Run_Research.bat in PROD, the results updater included (about 3 minutes; its lines
echo are shown when it ends).
choice /c GS /n /m "Type G to go on to the normal run, or S to STOP: "
if not "%ERRORLEVEL%"=="1" goto stop
@echo on

rem ---- 3N1, 3N2: PROD's normal run, from PROD's own folder; no REBUILD
set "STEP=3N1"
cd /d "%PROD%"
cd
if /i not "%CD%"=="%PROD%" goto stop
set "STEP=3N2"
call Run_Research.bat > "%EV%\part3_PROD_normal_run.txt" 2>&1
set "RC=%ERRORLEVEL%"
@echo on
type "%EV%\part3_PROD_normal_run.txt" || goto stop
if not "%RC%"=="0" goto stop
findstr /b /c:"REBUILD" "%EV%\part3_PROD_normal_run.txt"
if not "%ERRORLEVEL%"=="1" goto stop

rem ---- GATE 4, after the normal run, before the reports: the owner's look at its lines
set "STEP=GATE 4 (the normal run's lines)"
@echo off
echo.
echo GATE 4. The normal run ended with exit code 0 and printed no line beginning REBUILD. Look at its lines above.
echo Every one of these must be there:
echo   RESEARCH JOB - START - ... - the PROD tree at G:\a_p_r_i_r_PROD   and   About to work: POWERBALL, OZLOTTO
echo   the WORKERS, AVAILABLE, REQUESTED lines, and APPLIED: 10 of 10 workers VERIFIED (ten different numbers, none J)
echo   [MASTER] POWERBALL: UPDATE: fetching from 2026-07-01 in 1 search
echo   [MASTER] POWERBALL: search 1 of 1: 2026-06-30 to 2026-12-09
echo   [MASTER] POWERBALL: checked C overlapping draws (all matched), added 0, warnings 0   and its grab kept line
echo   POWERBALL: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, ...
echo   [MASTER] OZLOTTO: UPDATE: fetching from 2026-07-01 in 1 search, and search 1 of 1: 2026-06-30 to 2026-12-09
echo   [MASTER] OZLOTTO: checked C overlapping draws (all matched), added 1 (1712..1712), warnings 0
echo   its grab kept and backup line; OZLOTTO: finished. Results on file through draw 1712; written: 64 forecasts, 64 scores
echo   Backup made: ...after_job.zip, RESEARCH JOB - END, both finished lines again, The job finished.
echo And none of: WARNING, failed, REFUSED, STOP, FAIL, an error; warnings other than 0.
choice /c GS /n /m "Type G if every line is as written, or S to STOP: "
if not "%ERRORLEVEL%"=="1" goto stop
@echo on

rem ---- 3N3: PROD's reports, and no lock
set "STEP=3N3"
cd
if /i not "%CD%"=="%PROD%" goto stop
call Run_Reports.bat
set "RC=%ERRORLEVEL%"
@echo on
if not "%RC%"=="0" goto stop
if exist records\TREE.lock goto stop

rem ---- GATE 5, after the reports: the owner's look at their lines
set "STEP=GATE 5 (the reports' lines)"
@echo off
echo.
echo GATE 5. Run_Reports.bat ended with exit code 0 and PROD has no lock. Look at its lines above. These must be there:
echo   REPORTS - START - ... - the PROD tree at G:\a_p_r_i_r_PROD - LAST
echo   the WORKERS, AVAILABLE, REQUESTED lines, and APPLIED: 10 of 10 workers VERIFIED (ten different numbers, none J)
echo   POWERBALL: reports made: ... and its seconds line; OZLOTTO: reports made: ... and its seconds line
echo   REPORTS - END - ... - every report asked for is made and current.
echo And none of: WARNING, failed, REFUSED, STOP, FAIL, an error.
choice /c GS /n /m "Type G if every line is as written, or S to STOP: "
if not "%ERRORLEVEL%"=="1" goto stop
@echo on

rem ---- 3N4: PROD's normal run checked by its counts, from DEV's folder
set "STEP=3N4"
cd /d "%DEV%"
cd
if /i not "%CD%"=="%DEV%" goto stop
"%PY%" -I -B "%TC%" count "%PROD%" "%EV%\PROD_after_run.json"
if not "%ERRORLEVEL%"=="0" goto stop
"%PY%" -I -B "%TC%" run "%EV%\PROD_after.json" "%EV%\PROD_after_run.json"
if not "%ERRORLEVEL%"=="0" goto stop
if exist G:\a_p_r_i_r_PROD\records\TREE.lock goto stop

echo.
echo PART 3 (PROD): every automated check held and the owner passed all five gates. Save this window as
echo part3_PROD_console.txt and paste it to Claude.
exit /b 0

:stop
@echo on
echo.
echo STOP at step %STEP%: a check did not hold, or S was chosen (see the lines just above). A STOP is a STOP: run
echo nothing further, change nothing, keep every backup; save this window as part3_PROD_console.txt and paste it
echo to Claude.
exit /b 1
