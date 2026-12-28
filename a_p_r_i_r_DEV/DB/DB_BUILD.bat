@echo off
setlocal DisableDelayedExpansion
rem DB_BUILD.bat (R-052): builds a new results database of a game from this tree's stored science.
rem Usage: DB_BUILD.bat POWERBALL ^| OZLOTTO ^| BOTH   [--if-needed]
rem --if-needed passes over a game whose newest database still matches the tree; DB_BUILD_AND_RUN_AV.bat uses it.
rem Each build makes a NEW file in this folder, DB_^<GAME^>_d^<last draw^>_^<date^>_^<time^>.sqlite, with its
rem validation report beside it. No build ever overwrites, replaces or removes a database: your research in an
rem earlier one stays where it is. A build that fails makes no database and leaves a report saying why.
rem It starts system\db_build.py by this tree's own Python, in isolated mode and writing no cache, and passes its
rem exit code back: 0 built, or none needed; 2 refused before any work; 3 a game was not built. The tree is the folder
rem above this one. After a 0 it then runs DB_MOVIE.bat, which makes DB_MOVIE.html again from the latest
rem databases; whatever becomes of that page, the build's exit code stays 0, and the last lines say if it failed.
set "HERE=%~dp0"
for %%T in ("%HERE%..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%system\db_build.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
if not "%ERRORLEVEL%"=="0" exit /b %ERRORLEVEL%
call "%HERE%DB_MOVIE.bat"
if "%ERRORLEVEL%"=="0" exit /b 0
echo.
echo THE DATABASES ARE BUILT, BUT THE PAGE DB_MOVIE.html WAS NOT MADE AGAIN: see NOT MADE above. The page there, if
echo any, is the one made before and does not show this build. When it is put right, run DB_MOVIE.bat.
exit /b 0
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 1>&2
echo DB_BUILD.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe in the folder above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: system\db_build.py beside this launcher is missing. The database software is not whole: 1>&2
echo install a release that carries DB again (in DEV: take it from Git). 1>&2
exit /b 2
