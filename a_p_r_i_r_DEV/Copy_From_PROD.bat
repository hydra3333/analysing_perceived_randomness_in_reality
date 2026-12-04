@echo off
setlocal DisableDelayedExpansion
rem DEV only (the simple scheme v0.2, section 6): makes QA's software, data or both the same as PROD's, or
rem DEV's data, after a backup of the destination; then runs the destination's own research job.
rem Usage: Copy_From_PROD.bat software^|data^|both QA      or: Copy_From_PROD.bat data DEV
rem It runs deploy\dev_command.py with this tree's own Python, in isolated mode and writing no cache;
rem what is typed after the command is passed on unchanged. The tree it works in is the folder this file is in.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%deploy\dev_command.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" copy_from_prod %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. In DEV, copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths. 1>&2
exit /b 2
:missing_venv
echo REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first. 1>&2
exit /b 2
:missing_tool
echo REFUSED: deploy\dev_command.py beside this launcher is missing. The research system is not installed in this tree. 1>&2
exit /b 2
