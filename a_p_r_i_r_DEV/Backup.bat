@echo off
setlocal DisableDelayedExpansion
rem A backup of THIS tree now (the simple scheme v0.2, section 7): one plain ZIP in the tree's backup folder,
rem without .venv and the lock file. The research job makes one at its end anyway.
rem Usage: Backup.bat
rem It starts src\research_command.py with the word "backup", by this tree's own Python, in isolated mode and
rem writing no cache; what is typed after the command is passed on unchanged. The tree is the folder this file is in.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%src\research_command.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
echo Making a backup of this tree. Nothing is shown until it is made: with large databases in DB that takes minutes. It is not stuck.
"%PY%" -I -B -u "%TOOL%" backup %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. Write it from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: src\research_command.py beside this launcher is missing. The software of this tree is not whole: install the release again. 1>&2
exit /b 2
