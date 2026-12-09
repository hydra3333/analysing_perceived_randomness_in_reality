@echo on
rem Phase B part 3 (PROD), the r1 sheet's steps 3P1 to 3N4 in one batch file, so that nothing is pasted by hand.
rem Written by the Claude web chat for the project owner (entry 891). Run it from a Command Prompt, not by a
rem double-click, by its full path. It stops (STOP) at the first check that does not hold, and pauses twice: before
rem the install, and before PROD's normal run (the results updater). To stop at a pause, close the window. Every
rem check below is one the sheet makes; the expected values are the sheet's. It changes nothing but what the sheet's
rem own commands change (the install, the normal run, the reports), and writes its evidence only into the evidence
rem folder, never over a file that exists.
setlocal DisableDelayedExpansion
set "DEV=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV"
set "PROD=G:\a_p_r_i_r_PROD"
set "EV=E:\SOFTWARE-Win11\powerball\phaseB_evidence"
set "TC=..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py"
set "PY=.venv\Scripts\python.exe"

rem ---- 3P1: DEV's folder, nothing pulled or changed since part 1, the program and the flag as they were, no locks
set "STEP=3P1"
cd /d "%DEV%"
cd
if /i not "%CD%"=="%DEV%" goto stop
if not exist "%TC%" goto stop
for /f %%h in ('git rev-parse HEAD') do set "HEAD=%%h"
if not "%HEAD%"=="93d84dfa7b7a554b527f169f387f8c43b11c5f34" goto stop
for /f "delims=" %%l in ('git status --porcelain -- . ..\exchange\CLAUDE_WEB_TOOLS\phaseB') do goto stop
for /f %%b in ('git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/phaseB/tree_counts.py') do set "BLOB=%%b"
if not "%BLOB%"=="272aa82d6a9caa6828bf8a55e14f90d30bb34239" goto stop
findstr /x /c:"fingerprint = 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160" src\I_AM_INSTALLABLE || goto stop
findstr /x /c:"updater_fingerprint = cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6" src\I_AM_INSTALLABLE || goto stop
findstr /x /c:"reporting_fingerprint = db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce" src\I_AM_INSTALLABLE || goto stop
findstr /x /c:"launcher_fingerprint = 107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626" src\I_AM_INSTALLABLE || goto stop
if exist records\TREE.lock goto stop
if exist T:\a_p_r_i_r_QA\records\TREE.lock goto stop
if exist G:\a_p_r_i_r_PROD\records\TREE.lock goto stop
for %%f in (PROD_before.json PROD_after.json PROD_after_run.json part3_PROD_show.txt part3_PROD_normal_run.txt) do if exist "%EV%\%%f" goto stop
echo 3P1: AS EXPECTED

rem ---- 3P2: PROD's settings: the nine lines exactly, and nothing else that begins with those words
set "STEP=3P2"
set "INI=%PROD%\ENVIRONMENT.ini"
findstr /b "role workers spread tree_root backup_root" "%INI%"
set "N="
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
type "%EV%\part3_PROD_show.txt"
if not "%RC%"=="0" goto stop
set "N="
for /f %%n in ('type "%EV%\part3_PROD_show.txt" ^| find /c /v ""') do set "N=%%n"
if not "%N%"=="3" goto stop
findstr /x /c:"INSTALL from DEV (%DEV%) into the PROD tree (%PROD%):" "%EV%\part3_PROD_show.txt" || goto stop
findstr /x /c:"  infrastructure: 7 files added or replaced, 0 removed. The engine differs, so the PROD tree's job makes everything again, in both games." "%EV%\part3_PROD_show.txt" || goto stop
findstr /x /c:"--show: nothing was changed." "%EV%\part3_PROD_show.txt" || goto stop
echo 3P4: AS EXPECTED

echo.
echo Every check before the install held. NEXT: Install.bat PROD (a backup of PROD first; then PROD's own job with
echo --no-update, which makes everything again: about 20 minutes). Press a key to go on, or close this window.
pause

rem ---- 3I1: the install, and PROD's own job (shown as it runs)
set "STEP=3I1"
call Install.bat PROD
set "RC=%ERRORLEVEL%"
@echo on
if not "%RC%"=="0" goto stop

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

echo.
echo The install held every check. NEXT: PROD's normal run (Run_Research.bat in PROD, the results updater included:
echo about 3 minutes; its lines are shown when it ends). Press a key to go on, or close this window.
pause

rem ---- 3N1, 3N2: PROD's normal run, from PROD's own folder; no REBUILD
set "STEP=3N1"
cd /d "%PROD%"
cd
if /i not "%CD%"=="%PROD%" goto stop
set "STEP=3N2"
call Run_Research.bat > "%EV%\part3_PROD_normal_run.txt" 2>&1
set "RC=%ERRORLEVEL%"
@echo on
type "%EV%\part3_PROD_normal_run.txt"
if not "%RC%"=="0" goto stop
findstr /b /c:"REBUILD" "%EV%\part3_PROD_normal_run.txt" && goto stop

rem ---- 3N3: PROD's reports, and no lock
set "STEP=3N3"
cd
if /i not "%CD%"=="%PROD%" goto stop
call Run_Reports.bat
set "RC=%ERRORLEVEL%"
@echo on
if not "%RC%"=="0" goto stop
if exist records\TREE.lock goto stop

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
echo PART 3 (PROD): EVERY STEP AS EXPECTED. Save this window as part3_PROD_console.txt and paste it to Claude.
exit /b 0

:stop
@echo on
echo.
echo STOP at step %STEP%: a check did not hold (see the lines just above). A STOP is a STOP: run nothing further,
echo change nothing, keep every backup; save this window as part3_PROD_console.txt and paste it to Claude.
exit /b 1
