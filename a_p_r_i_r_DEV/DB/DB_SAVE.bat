@echo off
setlocal DisableDelayedExpansion
rem DB_SAVE.bat (R-052): backs up a results database: its schema, one table, everything, or your own work alone.
rem Usage: DB_SAVE.bat ^<database^> SCHEMA ^| TABLE ^<name^> ^| ALL ^| MINE [^<file to write^>]
rem ^<database^> is POWERBALL or OZLOTTO (the latest database of that game in this folder) or a file's name.
rem SCHEMA and MINE write an .sql file, TABLE a .csv file, ALL a second database. No file is ever written over; with
rem no name given, a new one is made in this folder. To carry your work into a newer build:
rem DB_SAVE.bat ^<the old one^> MINE my_work.sql, then DB_QUERY.bat ^<the new one^> my_work.sql.
rem It starts system\db_save.py by this tree's own Python, in isolated mode and writing no cache, and passes its
rem exit code back: 0 saved; 2 refused, no file written. The tree is the folder above this one.
set "HERE=%~dp0"
for %%T in ("%HERE%..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%system\db_save.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 1>&2
echo DB_SAVE.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe in the folder above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: system\db_save.py beside this launcher is missing. The database software is not whole: 1>&2
echo install a release that carries DB again (in DEV: take it from Git). 1>&2
exit /b 2
