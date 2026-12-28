@echo off
setlocal DisableDelayedExpansion
set "ERRORLEVEL="
rem DB_BUILD_AND_RUN_AV.bat: new results databases of both games, then the study AV (average vectors) on the real draws.
rem Usage: DB_BUILD_AND_RUN_AV.bat [--if-needed]
rem It runs DB_BUILD.bat BOTH and then, only if that ended well, AV\AV_RUN.bat REAL. --if-needed goes to both: a game
rem whose newest database still matches the tree is not built again, and the study is not run where a finished report of
rem the same draws holds all that a new one would.
rem Run_Research.bat calls it so after every clean job. By hand, without the word, both are made anew.
rem Exit code: 0 both ended well; else that of the one that did not (2 also for a word it does not know).
set "HERE=%~dp0"
if "%~1"=="" goto :build
if /i not "%~1"=="--if-needed" goto :unknown
if not "%~2"=="" goto :unknown
:build
call "%HERE%DB_BUILD.bat" BOTH %~1
set "CODE=%ERRORLEVEL%"
if not "%CODE%"=="0" goto :not_built
call "%HERE%AV\AV_RUN.bat" REAL %~1
set "CODE=%ERRORLEVEL%"
if not "%CODE%"=="0" goto :not_run
exit /b 0
:not_built
echo WARNING: a results database was not built, so the study AV was not run: the lines above say why. When it is put
echo right, run DB_BUILD_AND_RUN_AV.bat in the DB folder.
exit /b %CODE%
:not_run
echo WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
echo AV_RUN.bat REAL in the DB\AV folder.
exit /b %CODE%
:unknown
echo REFUSED: DB_BUILD_AND_RUN_AV.bat takes no word but --if-needed. Nothing was done. 1>&2
exit /b 2
