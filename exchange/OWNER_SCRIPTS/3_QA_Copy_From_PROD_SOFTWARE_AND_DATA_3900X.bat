@echo off
rem 3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat - the owner's helper (R-039, decision log entries 1160, 1167): copy PROD's newest after-job backup (or one named) into QA, software and data.
rem It only calls the project's existing commands, in the order the owner types them; they keep every check, backup
rem and lock. It deletes nothing, retries nothing, never uses --older, and stops at the first non-zero exit code.
rem Answers: Y or N, in either case. Master copy: exchange/OWNER_SCRIPTS/ in the repository.
setlocal EnableExtensions EnableDelayedExpansion
set "RC=0"

set "TRANSFER=D:\DELETE_ME\a_p_r_i_r_transfer"
set "PARENT=D:\DELETE_ME"
set "TARGET=G:\a_p_r_i_r_QA"
set "BACKUPS=T:\a_p_r_i_r_backups\PROD"
rem ---- the backup: an explicit one (first argument), or the newest correctly named PROD after-job backup ---
set "BACKUP="
if not "%~1"=="" (
    if not exist "%~f1" ( echo STOPPED: no such file: "%~f1" & exit /b 2 )
    call :validbackup "%~nx1" || ( echo STOPPED: not a PROD after-job backup name: "%~nx1" & exit /b 2 )
    set "BACKUP=%~f1"
    goto :havebackup
)
for /f "delims=" %%F in ('dir /b /a-d /o-n "%BACKUPS%\PROD_3900X_*_after_job.zip" 2^>nul') do (
    call :validbackup "%%F" && ( set "BACKUP=%BACKUPS%\%%F" & goto :havebackup )
)
echo STOPPED: no correctly named PROD_3900X_YYYYMMDD_HHMMSS_after_job.zip in "%BACKUPS%".
exit /b 2
:havebackup
shift

rem ---- the release ZIP: an explicit one, or the newest correctly named RELEASE_3900X_*.zip --------
set "ZIP="
if not "%~1"=="" (
    if not exist "%~f1" ( echo STOPPED: no such file: "%~f1" & exit /b 2 )
    call :validrelease "%~nx1" || ( echo STOPPED: not a release ZIP name: "%~nx1" & exit /b 2 )
    set "ZIP=%~f1"
    goto :havezip
)
for /f "delims=" %%F in ('dir /b /a-d /o-n "%TRANSFER%\RELEASE_3900X_*.zip" 2^>nul') do (
    call :validrelease "%%F" && ( set "ZIP=%TRANSFER%\%%F" & goto :havezip )
)
echo STOPPED: no correctly named RELEASE_3900X_YYYYMMDD_HHMMSS.zip in "%TRANSFER%".
exit /b 2
:havezip
for %%Z in ("%ZIP%") do set "RNAME=%%~nZ"
set "REL=%PARENT%\%RNAME%"

set "RERUN="%~f0" "%BACKUP%" "%ZIP%""
echo.
echo Backup (source) : %BACKUP%
echo QA (destination): %TARGET%
echo Release ZIP     : %ZIP%
echo Unpacked at     : %REL%
call :ask "Unpack or reuse this release, check it, and check the backup against QA? (nothing is copied yet)"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer: nothing was changed by this BAT. & exit /b 0 )

rem ---- unpack (the ZIP holds its own top folder) or reuse; then the release's own check -------------
if exist "%REL%\" (
    echo The release folder already exists and will be reused after its own check: "%REL%"
) else (
    set "STEP=tar -xf (unpack)"
    tar -xf "%ZIP%" -C "%PARENT%"
    set "RC=!errorlevel!"
)
if not exist "%REL%\" ( set "STEP=tar -xf (unpack)" & set "RC=%RC%" & echo STOPPED: "%REL%" was not made. & exit /b 2 )
if not "%RC%"=="0" goto :failed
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
if errorlevel 1 ( echo Stopped at your answer. Left as it is: the unpacked release "%REL%". QA was not changed. & exit /b 0 )
set "STEP=Copy_From_Backup.bat --show"
call "%REL%\Copy_From_Backup.bat" "%BACKUP%" "%TARGET%" both --show
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
call :ask "Copy software and data from this backup into %TARGET% now?"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer. Left as it is: the unpacked release "%REL%". QA was not changed. & exit /b 0 )
set "STEP=Copy_From_Backup.bat (copy both)"
call "%REL%\Copy_From_Backup.bat" "%BACKUP%" "%TARGET%" both
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo DONE: QA copied from "%BACKUP%".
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
exit /b %RC%

:validrelease
echo %~1| findstr /r /x /c:"RELEASE_3900X_[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]_[0-9][0-9][0-9][0-9][0-9][0-9]\.zip" >nul
exit /b %errorlevel%

:validbackup
echo %~1| findstr /r /x /c:"PROD_3900X_[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]_[0-9][0-9][0-9][0-9][0-9][0-9]_after_job\.zip" >nul
exit /b %errorlevel%
