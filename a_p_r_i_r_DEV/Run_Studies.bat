@echo off
setlocal DisableDelayedExpansion
rem Run_Studies.bat (RAT-188): runs this tree's studies, one after another, from the list below. No words.
rem Run_Research.bat also calls it after every clean research job. Each study writes only under its own
rem results\studies\<study>\ folder and says what it found in a few plain lines.
rem The list: one line per study, call :study "<its BAT, from the tree root>" <its name>. To switch a study off, put
rem rem in front of its line: that one line holds both the study's call and its warning, so nothing of it is left.
rem The list is changed in DEV and released; never edit it in an installed tree.
rem Exit code: 0 if every study switched on ended cleanly (or none is on); 1 if any did not.
set "ROOT=%~dp0"
set "FAILED=0"
echo STUDIES - START - the studies of this tree, one after another.
rem ---- the list ----------------------------------------------------------------------------------------------
call :study "src\reporting\studies\E_068\Run_Study_E68.bat" E_68
rem ---- the end of the list ---------------------------------------------------------------------------------------
if "%FAILED%"=="0" goto :all_clean
echo STUDIES - END - WARNING: at least one study did not end cleanly; its lines above say why.
exit /b 1
:all_clean
echo STUDIES - END - every study switched on ended cleanly.
exit /b 0

:study
rem One study: its BAT (from the tree root) and its name. A failure is warned and noted, and the list carries on.
if not exist "%ROOT%%~1" goto :study_missing
call "%ROOT%%~1"
if errorlevel 1 goto :study_failed
exit /b 0
:study_missing
echo WARNING: study %~2 could not start: "%ROOT%%~1" is missing. Install the release again (in DEV: from Git).
set "FAILED=1"
exit /b 0
:study_failed
echo WARNING: study %~2 did not end cleanly (exit code %ERRORLEVEL%); its lines above say why.
set "FAILED=1"
exit /b 0
