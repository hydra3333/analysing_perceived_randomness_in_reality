@echo off
rem 3_Update_PROD_I4670.bat - the owner's helper (R-039, decision log entries 1160, 1167): install the newest release (or one named) into the i4670's PROD (software only).
rem It only calls the project's existing commands, in the order the owner types them; they keep every check, backup
rem and lock. It deletes nothing, retries nothing, never uses --older, and stops at the first non-zero exit code.
rem Answers: Y or N, in either case. Master copy: exchange/OWNER_SCRIPTS/ in the repository.
setlocal EnableExtensions EnableDelayedExpansion
set "RC=0"
set "SELF=%~f0"

set "TRANSFER=E:\a_p_r_i_r\a_p_r_i_r_transfer"
set "PARENT=E:\a_p_r_i_r\a_p_r_i_r_transfer"
set "TARGET=E:\a_p_r_i_r\a_p_r_i_r_PROD"
if not exist "%TARGET%\ENVIRONMENT.ini" ( echo STOPPED: "%TARGET%" has no ENVIRONMENT.ini: these helpers are for established trees only. & exit /b 2 )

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

set "RERUN="%SELF%" "%ZIP%""
echo.
echo Release ZIP : %ZIP%
echo Unpacked at : %REL%
echo Target tree : %TARGET%
call :ask "Unpack or reuse this release, check it and show the plan for %TARGET%? (nothing is installed yet)"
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

set "STEP=Install_Release.bat --show"
call "%REL%\Install_Release.bat" "%TARGET%" --show
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
call :ask "Install %RNAME% into %TARGET% now?"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer. Left as it is: the unpacked release "%REL%". %TARGET% was not changed. & exit /b 0 )
set "STEP=Install_Release.bat (install)"
call "%REL%\Install_Release.bat" "%TARGET%"
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo DONE: %RNAME% installed into %TARGET%.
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
