@echo off
setlocal DisableDelayedExpansion
rem PCF_A.bat (PCF, R-062, probabilistic capture fields): A, the single prediction.
rem Usage: PCF_A.bat REAL ^| REPORT [a database] ^| INVENTED a number from 1 ^| FRESH
rem REAL      makes what is missing of what PCF_LISTS.ini asks for, on the real draws: the first time everything, later
rem           the new draws alone. It scores the tickets whose draws are known, checks its own work, and puts its
rem           report into a ZIP of its own in the folder REPORTS.
rem REPORT    makes the report again, from the newest real database of each game or from the one you name.
rem INVENTED  the same on an invented fair history, which is pure chance, in files of its own: for example
rem           INVENTED 6202.
rem FRESH     the real draws with one fresh seed, in files of its own.
rem The draws come from the results database of each game: run DB_BUILD.bat BOTH, in DB, when new results are in.
rem Everything is written in the folder R_062_PCF of the experiments' folder that ENVIRONMENT.ini names; nothing in
rem the tree. Stopped with Ctrl+C, it goes on at the next start. More: PCF_README.md beside this file.
rem It starts pcf_run.py beside it by this tree's own Python, in isolated mode and writing no cache, and passes its
rem exit code back: 0 done, or nothing new; 2 not done. The tree is the folder above the DB folder.
set "HERE=%~dp0"
for %%T in ("%HERE%..\..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%pcf_run.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing two folders above this launcher, so that folder is not a tree. 1>&2
echo PCF_A.bat lies in DB\PCF of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe two folders above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: pcf_run.py beside this launcher is missing. PCF's programs are not whole: take them from Git. 1>&2
exit /b 2
