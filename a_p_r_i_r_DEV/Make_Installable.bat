@echo off
setlocal DisableDelayedExpansion
rem DEV only (the simple scheme v0.2, sections 4 and 6): writes the flag I_AM_INSTALLABLE beside the methods
rem named, or beside every method (ALL), and/or in src\ for the infrastructure (INFRA), and/or in DB\system\ for the
rem project's database software (DB).
rem Usage: Make_Installable.bat family/variant ... ^| ALL ^| INFRA ^| DB    for example: Make_Installable.bat ALL INFRA
rem It starts infrastructure\deploy\dev_command.py with the word "make_installable", by this tree's own Python, in isolated mode and
rem writing no cache; what is typed after the command is passed on unchanged. The tree is the folder this file is in.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%infrastructure\deploy\dev_command.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
rem The times (R-056): infrastructure\shared\command_times.py says when this starts and ends. Without it this runs all the same.
set "CLOCK=%ROOT%infrastructure\shared\command_times.py"
set "BEGAN="
if exist "%CLOCK%" for /f "delims=" %%T in ('""%PY%" -I -B "%CLOCK%" START %~n0"') do set "BEGAN=%%T"
"%PY%" -I -B -u "%TOOL%" make_installable %*
set "CODE=%ERRORLEVEL%"
if defined BEGAN "%PY%" -I -B "%CLOCK%" END %~n0 "%BEGAN%"
exit /b %CODE%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. Write it from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: infrastructure\deploy\dev_command.py beside this launcher is missing. The software of this tree is not whole: install the release again. 1>&2
exit /b 2
