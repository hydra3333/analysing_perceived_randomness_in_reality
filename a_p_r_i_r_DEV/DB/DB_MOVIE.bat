@echo off
setlocal DisableDelayedExpansion
rem DB_MOVIE.bat (R-052): makes DB_MOVIE.html in this folder, the page that plays the draws as movies of blobs.
rem Usage: DB_MOVIE.bat (it takes no words). DB_BUILD.bat runs it after a build; run it again whenever you like.
rem It reads the latest database of each game in this folder, by the stamp in its name, and changes none. The page has
rem always the same name and is made afresh each time. Open it in any browser and choose the game at its top.
rem It starts system\db_movie.py by this tree's own Python, in isolated mode and writing no cache, and passes its exit
rem code back: 0 made; 2 not made, and the page made before is as it was. The tree is the folder above this one.
set "HERE=%~dp0"
for %%T in ("%HERE%..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%system\db_movie.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 1>&2
echo DB_MOVIE.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe in the folder above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: system\db_movie.py beside this launcher is missing. The database software is not whole: 1>&2
echo install a release that carries DB again (in DEV: take it from Git). 1>&2
exit /b 2
