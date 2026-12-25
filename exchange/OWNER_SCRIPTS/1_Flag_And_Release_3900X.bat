@echo off
rem 1_Flag_And_Release_3900X.bat - the owner's helper (R-039, decision log entries 1160, 1167): pull, flag, your own commit, then the release.
rem It only calls the project's existing commands, in the order the owner types them; they keep every check, backup
rem and lock. It deletes nothing, retries nothing, never uses --older, and stops at the first non-zero exit code.
rem Answers: Y or N, in either case. Master copy: exchange/OWNER_SCRIPTS/ in the repository.
rem From 25 December 2026 (the owner's word, decision log entry 1461) it flags the database software too (DB), in the
rem same command. In the software DB's approval stays its own flag, apart from INFRA's: this BAT only asks for both.
setlocal EnableExtensions EnableDelayedExpansion
set "RC=0"
set "SELF=%~f0"

set "REPO=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality"
set "DEV=%REPO%\a_p_r_i_r_DEV"
set "TRANSFER=D:\DELETE_ME\a_p_r_i_r_transfer"
set "RERUN="%SELF%""
echo.
echo DEV tree : %DEV%
echo Releases : %TRANSFER%
call :ask "Pull DEV and flag every ready method, the infrastructure and the database software (Make_Installable.bat ALL INFRA DB)?"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer: nothing was changed by this BAT. & exit /b 0 )
cd /d "%DEV%" || ( echo STOPPED: cannot change to "%DEV%". & exit /b 2 )
set "STEP=git pull"
git -C "%REPO%" pull --ff-only
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
set "STEP=Make_Installable.bat ALL INFRA DB"
call "%DEV%\Make_Installable.bat" ALL INFRA DB
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo The flag files now waiting to be committed (git status --short):
set "STEP=git status --short"
git -C "%REPO%" status --short
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo ***********************************************************************************************************
echo *                                                                                                         *
echo * PAUSE HERE and start a new temporary CMD window **in the DEV root folder** so you can use git commands. *
echo *                                                                                                         *
echo * Commit and push the I_AM_INSTALLABLE flag files YOURSELF now, in that CMD window.                       *
echo * eg                                                                                                      *
echo *    git add -A .                                                                                         *
echo *    git commit -m "commit installable flags"                                                             *
echo *    git push                                                                                             *
echo *                                                                                                         *
echo * Once the git push has completed, you can close that CMD window.                                         *
echo *                                                                                                         *
echo ***********************************************************************************************************
echo.
call :ask "Have you committed and pushed the I_AM_INSTALLABLE flag files, and shall the release be made now?"
if errorlevel 9 exit /b 9
if errorlevel 1 ( echo Stopped at your answer. Left as they are: the flag files written by Make_Installable. No release was made. & exit /b 0 )
if not exist "%TRANSFER%\" ( echo STOPPED: the transfer folder "%TRANSFER%" does not exist. & exit /b 2 )
set "STEP=Make_Release.bat"
call "%DEV%\Make_Release.bat" "%TRANSFER%"
set "RC=%errorlevel%"
if not "%RC%"=="0" goto :failed
echo.
echo DONE: the release is in "%TRANSFER%" (named above).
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
