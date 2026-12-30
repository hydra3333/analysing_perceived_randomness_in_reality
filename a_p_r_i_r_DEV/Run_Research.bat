@echo off
setlocal DisableDelayedExpansion
set "ERRORLEVEL="
rem The research job (the simple scheme v0.2, section 5).
rem Usage: Run_Research.bat [--game POWERBALL^|OZLOTTO^|BOTH] [--no-update] [--rebuild family/variant ...] [--rebuild-all]
rem It starts src\research_command.py with the word "research", by this tree's own Python, in isolated mode and
rem writing no cache; what is typed after the command is passed on unchanged. The tree is the folder this file is in.
rem Then (RAT-188): after a job that ended cleanly (exit code 0), and unless help was asked for (a word beginning
rem -h, or --h, --he, --hel or --help: help ends with 0 and runs no job), it calls Run_Studies.bat; otherwise it
rem says why the studies were skipped. It always ends with the research job's own exit code, whatever the studies
rem did. An empty word typed as "" is passed over, not taken as the end of the words.
rem After the studies (the owner, 28 December 2026) it calls DB\DB_BUILD_AND_RUN_AV.bat --if-needed: new results databases
rem where anything they are made from has changed, then the study AV, unless a finished report of the same draws holds as
rem much.
rem Whatever becomes of these, the exit code stays the job's own; that BAT gives its own warnings.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%src\research_command.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
rem The times (R-056): infrastructure\shared\command_times.py says when this starts and ends. Without it this runs all the same.
set "CLOCK=%ROOT%infrastructure\shared\command_times.py"
set "BEGAN="
if exist "%CLOCK%" for /f "delims=" %%T in ('""%PY%" -I -B "%CLOCK%" START %~n0"') do set "BEGAN=%%T"
echo When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
"%PY%" -I -B -u "%TOOL%" research %*
set "CODE=%ERRORLEVEL%"
if not "%CODE%"=="0" goto :skipped_job
:scan_words
if not "%~1"=="" goto :look_at_word
if "%1"=="" goto :run_studies
shift /1
goto :scan_words
:look_at_word
set "WORD=%~1"
if /i "%WORD:~0,2%"=="-h" goto :skipped_help
if /i "%WORD%"=="--h" goto :skipped_help
if /i "%WORD%"=="--he" goto :skipped_help
if /i "%WORD%"=="--hel" goto :skipped_help
if /i "%WORD%"=="--help" goto :skipped_help
shift /1
goto :scan_words
:run_studies
if not exist "%ROOT%Run_Studies.bat" goto :no_studies_command
call "%ROOT%Run_Studies.bat"
goto :databases
:skipped_job
echo The studies and the databases were skipped: the research job did not end cleanly (exit code %CODE%). They run after the next clean job, or with Run_Studies.bat and DB\DB_BUILD_AND_RUN_AV.bat.
goto :done
:skipped_help
echo The studies and the databases were skipped: help was asked for, so no research job ran.
goto :done
:no_studies_command
echo WARNING: Run_Studies.bat is missing beside this launcher, so the studies did not run. Install the release again.
:databases
if not exist "%ROOT%DB\DB_BUILD_AND_RUN_AV.bat" goto :no_databases
echo Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
call "%ROOT%DB\DB_BUILD_AND_RUN_AV.bat" --if-needed
goto :done
:no_databases
echo DB\DB_BUILD_AND_RUN_AV.bat is not in this tree, so no results database was built and the study AV was not run.
:done
if defined BEGAN "%PY%" -I -B "%CLOCK%" END %~n0 "%BEGAN%"
exit /b %CODE%
:missing_settings
echo REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. Write it from ENVIRONMENT.example.ini. 1>&2
exit /b 2
:missing_venv
echo REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first: create_venv.bat, then install_upgrade_dependencies_into_venv.bat. 1>&2
exit /b 2
:missing_tool
echo REFUSED: src\research_command.py beside this launcher is missing. The software of this tree is not whole: install the release again. 1>&2
exit /b 2
