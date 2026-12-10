@echo off
setlocal DisableDelayedExpansion
rem Retire a method, or every method of a family, in THIS tree only, from this tree's own next draw
rem (the integrated design, S5; RAT-163). The words after the name are the reason.
rem Usage: Retire_Method.bat family/variant^|family [reason in a few words] [--show]
rem It runs src\research_command.py with this tree's own Python, in isolated mode and writing no cache;
rem what is typed after the command is passed on unchanged. The tree it works in is the folder this file is in.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%src\research_command.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" retire %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. In DEV, copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths. 1>&2
exit /b 2
:missing_venv
echo REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first. 1>&2
exit /b 2
:missing_tool
echo REFUSED: src\research_command.py beside this launcher is missing. The research system is not installed in this tree. 1>&2
exit /b 2
