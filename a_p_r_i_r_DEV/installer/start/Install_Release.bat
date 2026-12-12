@echo off
setlocal DisableDelayedExpansion
rem Install_Release.bat: installs this release into a tree, or checks the release (the integrated design, S7).
rem Usage: Install_Release.bat <target folder> [--show] [--older]   or   Install_Release.bat --check
rem It starts Install_Release.py, beside this file, with this PC's own Python (the one Windows finds as python),
rem in isolated mode and writing no caches. Run it from the unpacked release, never from inside a tree.
set "TOOL=%~dp0Install_Release.py"
if not exist "%TOOL%" goto :missing_tool
where python >nul 2>&1
if errorlevel 1 goto :no_python
python -I -B -u "%TOOL%" %*
set "CODE=%ERRORLEVEL%"
endlocal & exit /b %CODE%
:missing_tool
echo REFUSED: Install_Release.py beside this file is missing. Delete the unpacked release and unpack the ZIP again. 1>&2
echo The steps of the whole operation: the manual (OPERATIONS_MANUAL.md), section 11.2. 1>&2
exit /b 2
:no_python
echo REFUSED: no Python was found ("python"). Install the Python version the release's list names first. 1>&2
echo The steps of the whole operation: the manual (OPERATIONS_MANUAL.md), section 11.2. 1>&2
exit /b 2
