@echo off
rem ============================================================================================
rem create_venv.bat - makes this tree's own Python environment (.venv), beside this file.
rem
rem It uses the Python Windows finds as "python" (the first on your PATH), whatever version you
rem installed: no Python version is prescribed (RAT-170). It never changes or deletes a .venv that
rem is already there: delete it yourself first if you want a new one. It does not leave the .venv
rem active in this window, so you can carry on in the same window.
rem
rem Next step: install_upgrade_dependencies_into_venv.bat
rem Exit code: 0 made; 1 refused or failed (nothing changed, or a part-made .venv to delete).
rem ============================================================================================
setlocal EnableExtensions DisableDelayedExpansion
set "VENV=%~dp0.venv"

rem ---- Checks before anything is made ----
if not "%~1"=="" goto :usage
if defined VIRTUAL_ENV goto :active
if exist "%VENV%" goto :already_there
where python >nul 2>nul
if errorlevel 1 goto :no_python

rem ---- Make the .venv ----
echo [VENV] Making .venv with this Python:
python --version
python -m venv "%VENV%"
if errorlevel 1 goto :failed
echo [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
exit /b 0

rem ---- The refusals and the failure ----
:usage
echo [VENV] REFUSED: create_venv.bat takes no words. Nothing was made.
exit /b 1
:active
echo [VENV] REFUSED: a Python environment is active in this window. Open a new window and run this again.
exit /b 1
:already_there
echo [VENV] There is already a .venv beside this file.
echo [VENV] Nothing was changed. To make a new one, delete it first, then run this again.
exit /b 1
:no_python
echo [VENV] REFUSED: no Python was found as "python". Install Python first. Nothing was made.
exit /b 1
:failed
echo [VENV] FAILED: the .venv was not made whole. Look at the .venv beside this file, delete it, and run
echo [VENV] this again.
exit /b 1
