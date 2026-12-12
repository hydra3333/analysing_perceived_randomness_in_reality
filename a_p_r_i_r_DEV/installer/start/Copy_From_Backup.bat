@echo off
setlocal DisableDelayedExpansion
rem Copy_From_Backup.bat: copies data, software or both from a backup into a tree, or checks a backup
rem (the integrated design, S7).
rem Usage: Copy_From_Backup.bat <backup.zip> <target folder> data^|software^|both [--show] [--older]
rem    or: Copy_From_Backup.bat --check <backup.zip> [<tree>]
rem It starts Copy_From_Backup.py, beside this file, with this PC's own Python (the one Windows finds as python),
rem in isolated mode and writing no caches. Run it from the unpacked release, never from inside a tree.
set "TOOL=%~dp0Copy_From_Backup.py"
if not exist "%TOOL%" goto :missing_tool
where python >nul 2>&1
if errorlevel 1 goto :no_python
python -I -B -u "%TOOL%" %*
set "CODE=%ERRORLEVEL%"
endlocal & exit /b %CODE%
:missing_tool
echo REFUSED: Copy_From_Backup.py beside this file is missing. Unpack the release again. 1>&2
echo The steps of the whole operation: the manual (OPERATIONS_MANUAL.md), section 11.3. 1>&2
exit /b 2
:no_python
echo REFUSED: no Python was found ("python"). Install the Python version the release's list names first. 1>&2
echo The steps of the whole operation: the manual (OPERATIONS_MANUAL.md), section 11.3. 1>&2
exit /b 2
