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
rem After the studies (the owner, 28 December 2026) it builds the results database of each game again, if anything it is
rem made from has changed (DB\DB_BUILD.bat BOTH --if-needed), and then runs the study AV on the real draws, if there is a
rem new one (DB\AV\AV_RUN.bat REAL --if-needed). Whatever becomes of these, the exit code stays the job's own.
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "TOOL=%ROOT%src\research_command.py"
if not exist "%ROOT%ENVIRONMENT.ini" goto :missing_settings
if not exist "%PY%" goto :missing_venv
if not exist "%TOOL%" goto :missing_tool
rem The times (R-056): DB\system\db_times.py says when this starts and ends. Without it this runs all the same.
set "CLOCK=%ROOT%DB\system\db_times.py"
set "BEGAN="
if exist "%CLOCK%" for /f "delims=" %%T in ('""%PY%" -I -B "%CLOCK%" START %~n0"') do set "BEGAN=%%T"
echo When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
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
echo The studies and the databases were skipped: the research job did not end cleanly (exit code %CODE%). They run after the next clean job, or with Run_Studies.bat, DB\DB_BUILD.bat and DB\AV\AV_RUN.bat.
goto :done
:skipped_help
echo The studies and the databases were skipped: help was asked for, so no research job ran.
goto :done
:no_studies_command
echo WARNING: Run_Studies.bat is missing beside this launcher, so the studies did not run. Install the release again.
:databases
if not exist "%ROOT%DB\DB_BUILD.bat" goto :no_databases
echo Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if there is a new draw.
call "%ROOT%DB\DB_BUILD.bat" BOTH --if-needed
if not "%ERRORLEVEL%"=="0" goto :databases_failed
if not exist "%ROOT%DB\AV\AV_RUN.bat" goto :done
call "%ROOT%DB\AV\AV_RUN.bat" REAL --if-needed
if not "%ERRORLEVEL%"=="0" goto :av_failed
goto :done
:no_databases
echo This tree has no database software (the folder DB), so no results database was built.
goto :done
:databases_failed
echo WARNING: a results database was not built, so the study AV was not run: the lines above say why. The research job is done and whole. When it is put right: DB\DB_BUILD.bat BOTH, then DB\AV\AV_RUN.bat REAL.
goto :done
:av_failed
echo WARNING: the study AV was not done: the lines above say why. The research job and the databases are done and whole. When it is put right: DB\AV\AV_RUN.bat REAL.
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
