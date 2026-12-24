@echo off
setlocal DisableDelayedExpansion
rem DB_OPEN.bat (R-052): says how a results database stands, then starts the SQLite shell on it.
rem Usage: DB_OPEN.bat ^<database^>
rem ^<database^> is POWERBALL or OZLOTTO (the latest database of that game in this folder) or a file's name.
rem The shell is system\tools\sqlite3.exe and no other, started with system\shell_start.sql. Leave it with .quit
rem It starts system\db_open.py by this tree's own Python, in isolated mode and writing no cache, and passes its
rem exit code back: the shell's own, or 2 if it was not started. The tree is the folder above this one.
set "HERE=%~dp0"
for %%T in ("%HERE%..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%system\db_open.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 1>&2
echo DB_OPEN.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe in the folder above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: system\db_open.py beside this launcher is missing. The database software is not whole: 1>&2
echo install a release that carries DB again (in DEV: take it from Git). 1>&2
exit /b 2
