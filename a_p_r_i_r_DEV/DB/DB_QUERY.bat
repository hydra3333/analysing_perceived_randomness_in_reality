@echo off
setlocal DisableDelayedExpansion
rem DB_QUERY.bat (R-052): runs a file of your SQL against a results database, and prints or saves the answer.
rem Usage: DB_QUERY.bat ^<database^> my_query.sql [--readonly] [--csv out.csv]
rem                    [--memory [--save ^| --save-as new.sqlite]]
rem ^<database^> is POWERBALL or OZLOTTO (the latest database of that game in this folder) or a file's name.
rem The file is run whole or not at all: a fault while it runs leaves the database as it was. A fault after that undoes
rem nothing, and the screen says what was kept: read it before you run the file again. Your saved work goes into a newer
rem build this way: DB_QUERY.bat ^<the new database^> my_work.sql. Names are from the folder you are in.
rem It starts system\db_query.py by this tree's own Python, in isolated mode and writing no cache, and passes its
rem exit code back: 0 done; 2 refused, nothing run; 3 a fault, nothing kept; 4 the file was run whole and something
rem after it (the CSV's name, the save from memory, a message) failed or was cut off, or it cannot be told whether it
rem was run whole: look before you run it again. The tree is the folder above this one.
set "HERE=%~dp0"
for %%T in ("%HERE%..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%system\db_query.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 1>&2
echo DB_QUERY.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe in the folder above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: system\db_query.py beside this launcher is missing. The database software is not whole: 1>&2
echo install a release that carries DB again (in DEV: take it from Git). 1>&2
exit /b 2
