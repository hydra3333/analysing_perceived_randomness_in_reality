@echo off
setlocal DisableDelayedExpansion
rem Installs the packages this tree's list requires into its .venv, ready-made packages only, no versions
rem prescribed (S6 section 4; RAT-170). No word, INSTALL_UPGRADE or UPGRADE also upgrades them; INSTALL does not.
rem Usage: install_upgrade_dependencies_into_venv.bat [INSTALL_UPGRADE ^| INSTALL ^| UPGRADE ^| VERIFY]
rem It starts install_upgrade_dependencies_into_venv.py, beside this file, with this tree's own .venv Python;
rem VERIFY installs nothing and reports whether every required package is installed and pip check passes.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%install_upgrade_dependencies_into_venv.py"
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
"%PY%" -I -B -u "%TOOL%" %*
exit /b %ERRORLEVEL%
:missing_venv
echo [DEPS] ERROR: this tree's .venv\Scripts\python.exe was not found. Run create_venv.bat first. 1>&2
exit /b 2
:missing_tool
echo [DEPS] ERROR: install_upgrade_dependencies_into_venv.py beside this script is missing. 1>&2
exit /b 2
