@echo off
setlocal DisableDelayedExpansion
rem The results updater by itself (the simple scheme v0.2, sections 6 and 8): fetches new official results
rem into THIS tree only. The research job runs it at its start anyway, unless --no-update.
rem Usage: Run_Results_Updater.bat [--games POWERBALL,OZLOTTO] [--months-back 5] [--browser chrome^|firefox] [--pause 2]
rem It starts Run_Results_Updater.py, beside this file, with this tree's own Python, in isolated mode and writing no
rem cache; what is typed after the command is passed on unchanged. The tree is the folder this file is in.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%Run_Results_Updater.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. Write it from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: Run_Results_Updater.py beside this launcher is missing. The software of this tree is not whole: install the release again. 1>&2
exit /b 2
