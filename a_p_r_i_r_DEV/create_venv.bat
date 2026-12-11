@echo off
setlocal DisableDelayedExpansion
rem Makes this tree's .venv with this PC's Python, if that is the version the list names (S6 section 4).
rem Usage: create_venv.bat   (no words). It never overwrites or deletes a .venv; it installs no package.
rem It starts create_venv.py, beside this file, with the Python Windows finds as "python"; on success it
rem activates the new environment in this window (activate_venv.bat).
set "ROOT=%~dp0"
set "TOOL=%ROOT%create_venv.py"
if not exist "%TOOL%" goto :missing_tool
where python >nul 2>&1
if errorlevel 1 goto :no_python
python -I -B -u "%TOOL%" %*
if errorlevel 1 (
    endlocal
    exit /b %ERRORLEVEL%
)
endlocal
call "%~dp0activate_venv.bat"
exit /b %ERRORLEVEL%
:missing_tool
echo [VENV] ERROR: create_venv.py beside this script is missing. 1>&2
exit /b 2
:no_python
echo [VENV] ERROR: no Python was found ("python"). Install the Python version the list names first. 1>&2
exit /b 4
