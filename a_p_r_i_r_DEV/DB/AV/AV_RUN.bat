@echo off
setlocal DisableDelayedExpansion
rem AV_RUN.bat (the study AV, average vectors): runs the whole experiment on each game, and makes its report.
rem Usage: AV_RUN.bat INVENTED [a number from 1 to 9999] ^| REAL   [--game POWERBALL ^| OZLOTTO]
rem                   [--worst assignment ^| density ^| off]   [--if-needed]
rem INVENTED runs it on one invented fair history of each game, which is pure chance: to see how it all looks.
rem REAL runs it on the drawn history, read from the results database of each game that goes furthest; it changes none.
rem That database must be built from exactly the results this tree accepts now: run DB_BUILD.bat BOTH, in DB, first.
rem Each makes a NEW database for each game in the DB folder, AV_..., and the report there:
rem AV_REPORT_INVENTED.html, or AV_REPORT_REAL_... with a name of its own each time, and the same in short as .txt.
rem Nothing is written in this folder. --if-needed goes with REAL: it runs only if the DB folder has no finished report
rem of the same draws that holds as much; DB_BUILD_AND_RUN_AV.bat uses it.
rem It starts av_run.py beside it by this tree's own Python, in isolated mode and writing no cache, and passes its exit
rem code back: 0 done; 2 not done. The tree is the folder above the DB folder. More: AV_README.md beside this file.
set "HERE=%~dp0"
for %%T in ("%HERE%..\..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%av_run.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing two folders above this launcher, so that folder is not a tree. 1>&2
echo AV_RUN.bat lies in DB\AV of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe two folders above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: av_run.py beside this launcher is missing. The database software is not whole: 1>&2
echo install a release that carries DB again (in DEV: take it from Git). 1>&2
exit /b 2
