@echo off
setlocal DisableDelayedExpansion
rem The E_68 study (RAT-127), in the DEV tree only. It writes only under results\studies\E_068\ of the tree.
rem Usage: Run_Study_E68.bat [POWERBALL ^| OZLOTTO ^| BOTH]   (BOTH is the default)
rem It starts study_e68.py beside it by the tree's own Python, in isolated mode and writing no cache. The tree is
rem the folder two above this one (studies\E_068\ lies in the tree); the program itself refuses any tree but DEV.
set "HERE=%~dp0"
for %%T in ("%HERE%..\..") do set "ROOT=%%~fT\"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%HERE%study_e68.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing two folders above this launcher, so its tree is not a tree. 1>&2
echo Run the study from studies\E_068\ of the DEV tree. 1>&2
exit /b 2
:missing_venv
echo REFUSED: the tree's Python, .venv\Scripts\python.exe two folders above this launcher, was not found. 1>&2
echo Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: study_e68.py beside this launcher is missing. Take the study's files from Git again. 1>&2
exit /b 2
