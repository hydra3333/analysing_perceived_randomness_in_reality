@echo off
setlocal DisableDelayedExpansion
rem The E_68 study (RAT-127, run in every tree by RAT-188). It writes only under results\studies\E_068\ of its tree.
rem It is called by the tree's Run_Studies.bat (itself called by Run_Research.bat after a clean job); it is not a
rem command of its own. Usage: Run_Study_E68.bat [POWERBALL ^| OZLOTTO ^| BOTH]   (BOTH, the default, is what
rem Run_Studies.bat runs). It starts study_e68.py beside it by the tree's own Python, in isolated mode and writing no
rem cache, and passes its exit code back. The tree is the folder four above this one (src\reporting\studies\E_068\).
set "HERE=%~dp0"
for %%T in ("%HERE%..\..\..\..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%study_e68.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing four folders above this launcher, so its tree is not a tree. 1>&2
echo The study lies in src\reporting\studies\E_068\ of a tree; run it with the tree's Run_Studies.bat. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe four folders above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: study_e68.py beside this launcher is missing. Install the release again (in DEV: take it from Git). 1>&2
exit /b 2
