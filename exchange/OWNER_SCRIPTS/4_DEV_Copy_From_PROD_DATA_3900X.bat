@echo off
rem 4_DEV_Copy_From_PROD_DATA_3900X.bat - the owner's helper (decision log entry 1293): copy the DATA of PROD's newest
rem backup, after-job or on-demand (or one named), into DEV. Never software: DEV's software comes from Git. DEV's results\studies
rem (the E_68 study's reports) are left alone by the copy (manual section 11.3).
rem Usage: 4_DEV_Copy_From_PROD_DATA_3900X.bat [<backup.zip> [<release.zip>]]  (run from anywhere)
rem It only calls the project's existing commands, in the order the owner types them; they keep every check, backup
rem and lock. It deletes nothing, retries nothing, never uses --older, and stops at the first non-zero exit code.
rem Answers: Y or N, in either case. Master copy: exchange/OWNER_SCRIPTS/ in the repository.
setlocal EnableExtensions EnableDelayedExpansion
set "RC=0"
set "SELF=%~f0"

set "TRANSFER=D:\DELETE_ME\a_p_r_i_r_transfer"
set "PARENT=D:\DELETE_ME"
set "TARGET=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV"
set "BACKUPS=T:\a_p_r_i_r_backups\PROD"
if not exist "%TARGET%\ENVIRONMENT.ini" ( echo STOPPED: "%TARGET%" has no ENVIRONMENT.ini: these helpers are for established trees only. & exit /b 2 )
rem ---- the backup: an explicit one (first argument), or the newest by the date and time in its name, after-job or on-demand ---
set "BACKUP="
if not "%~1"=="" (
    if not exist "%~f1" ( echo STOPPED: no such file: "%~f1" & exit /b 2 )
    set "CAND=%~nx1"
    call :validbackup || ( echo STOPPED: not a PROD after-job or on-demand backup name: "%~nx1" & exit /b 2 )
    set "BACKUP=%~f1"
    goto :havebackup
)
for /f "delims=" %%F in ('dir /b /a-d /o-n "%BACKUPS%\PROD_3900X_*.zip" 2^>nul') do (
    set "CAND=%%F"
    call :validbackup && ( set "BACKUP=%BACKUPS%\%%F" & goto :havebackup )
)
echo STOPPED: no correctly named PROD_3900X_YYYYMMDD_HHMMSS_after_job.zip or ..._on_demand.zip in "%BACKUPS%".
exit /b 2
:havebackup
shift

rem ---- the release ZIP: an explicit one, or the newest correctly named RELEASE_3900X_*.zip --------
set "ZIP="
if not "%~1"=="" (
    if not exist "%~f1" ( echo STOPPED: no such file: "%~f1" & exit /b 2 )
    set "CAND=%~nx1"
    call :validrelease || ( echo STOPPED: not a release ZIP name: "%~nx1" & exit /b 2 )
    set "ZIP=%~f1"
    goto :havezip
)
for /f "delims=" %%F in ('dir /b /a-d /o-n "%TRANSFER%\RELEASE_3900X_*.zip" 2^>nul') do (
    set "CAND=%%F"
    call :validrelease && ( set "ZIP=%TRANSFER%\%%F" & goto :havezip )
)
echo STOPPED: no correctly named RELEASE_3900X_YYYYMMDD_HHMMSS.zip in "%TRANSFER%".
exit /b 2
:havezip
for %%Z in ("%ZIP%") do set "RNAME=%%~nZ"
set "REL=%PARENT%\%RNAME%"

set "RERUN="%SELF%" "%BACKUP%" "%ZIP%""
echo.
echo Backup (source) : %BACKUP%
echo DEV (destination): %TARGET%
echo Release ZIP     : %ZIP%
echo Unpacked at     : %REL%
call :ask "Unpack or reuse this release, check it, and check the backup against DEV? (nothing is copied yet)"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer: nothing was changed by this BAT. & exit /b 0 )

rem ---- unpack (the ZIP holds its own top folder) or reuse; then the release's own check -------------
if exist "%REL%\" (
    echo The release folder already exists and will be reused after its own check: "%REL%"
) else (
    set "STEP=tar -xf (unpack)"
    tar -xf "%ZIP%" -C "%PARENT%"
    set "RC=!errorlevel!"
    if not "!RC!"=="0" goto :failed
)
if not exist "%REL%\" ( echo STOPPED: "%REL%" was not made. & exit /b 2 )
cd /d "%REL%" || ( echo STOPPED: cannot change to "%REL%". & exit /b 2 )
set "STEP=Install_Release.bat --check"
call "%REL%\Install_Release.bat" --check
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed

set "STEP=Copy_From_Backup.bat --check"
call "%REL%\Copy_From_Backup.bat" --check "%BACKUP%" "%TARGET%"
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo READ BOTH GAMES' PAIR MESSAGES ABOVE. An exit code of 0 does not prove that both pairs were accepted.
call :ask "Are both games' pairs accepted, and shall the copy's plan be shown?"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer. Left as it is: the unpacked release "%REL%". DEV was not changed. & exit /b 0 )
set "STEP=Copy_From_Backup.bat --show"
call "%REL%\Copy_From_Backup.bat" "%BACKUP%" "%TARGET%" data --show
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo READ BOTH GAMES' LAST DRAWS ON EACH SIDE IN THE PLAN ABOVE.
call :ask "Copy the data of this backup into DEV now?"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer. Left as it is: the unpacked release "%REL%". DEV was not changed. & exit /b 0 )
set "STEP=Copy_From_Backup.bat (copy data)"
call "%REL%\Copy_From_Backup.bat" "%BACKUP%" "%TARGET%" data
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo DONE: DEV's data copied from "%BACKUP%".
exit /b 0

rem ---- helpers -------------------------------------------------------------------------------------
:ask
rem Ask Y/N (either case). Returns 0 for Y, 1 for N, 9 for anything unexpected.
choice /c YN /m "%~1"
set "ANS=%errorlevel%"
if "%ANS%"=="1" exit /b 0
if "%ANS%"=="2" exit /b 1
echo STOPPED: unexpected answer code %ANS%.
exit /b 9

:failed
echo.
echo STOPPED: "%STEP%" ended with exit code %RC%. Nothing further was run by this BAT.
if "%RC%"=="6" echo It paused for the environment: follow its instructions above, then run again: %RERUN%
echo If it was refused for DEV's .venv: follow its instructions above, then run again: %RERUN%
exit /b %RC%

:validrelease
rem CAND must be RELEASE_3900X_<8 digits>_<6 digits>.zip (33 characters); tested as data, never run.
if /i not "!CAND:~0,14!"=="RELEASE_3900X_" exit /b 1
if not "!CAND:~22,1!"=="_" exit /b 1
if /i not "!CAND:~29!"==".zip" exit /b 1
set "DIGITS=!CAND:~14,8!!CAND:~23,6!"
if not "!DIGITS:~13,1!"=="" if "!DIGITS:~14!"=="" goto :validrelease_digits
exit /b 1
:validrelease_digits
for %%d in (0 1 2 3 4 5 6 7 8 9) do if defined DIGITS set "DIGITS=!DIGITS:%%d=!"
if defined DIGITS exit /b 1
exit /b 0

:validbackup
rem CAND must be PROD_3900X_<8 digits>_<6 digits>_after_job.zip or ..._on_demand.zip (40 characters); tested as data, never run.
rem A backup made before an install, a copy or a retirement is never taken: it holds what was about to be replaced.
if /i not "!CAND:~0,11!"=="PROD_3900X_" exit /b 1
if not "!CAND:~19,1!"=="_" exit /b 1
if /i not "!CAND:~26!"=="_after_job.zip" if /i not "!CAND:~26!"=="_on_demand.zip" exit /b 1
set "DIGITS=!CAND:~11,8!!CAND:~20,6!"
if not "!DIGITS:~13,1!"=="" if "!DIGITS:~14!"=="" goto :validbackup_digits
exit /b 1
:validbackup_digits
for %%d in (0 1 2 3 4 5 6 7 8 9) do if defined DIGITS set "DIGITS=!DIGITS:%%d=!"
if defined DIGITS exit /b 1
exit /b 0
