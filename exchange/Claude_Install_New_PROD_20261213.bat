@echo off
setlocal EnableExtensions DisableDelayedExpansion
rem Claude_Install_New_PROD_20261213.bat - the first real install of PROD on the 3900X (S8 section 2 step 4),
rem run sheet exchange/Claude_First_Install_PROD_Run_Sheet_v0_2_20261213.md. Written by the Claude web chat.
rem Run it from an open CMD window in which no .venv is active, from D:\DELETE_ME\a_p_r_i_r_transfer.
rem It stops at the first result that is not the expected one (STOP: ..., exit code 1) and asks GO twice.
rem Scratch: it lives in D:\DELETE_ME\a_p_r_i_r_transfer and is deleted with that folder.

set "REL=D:\DELETE_ME\a_p_r_i_r_transfer\RELEASE_3900X_20261213_103848"
set "TREE=G:\a_p_r_i_r_PROD"
set "OLDNAME=a_p_r_i_r_PROD_OLD_20261213"
set "OLDTREE=G:\a_p_r_i_r_PROD_OLD_20261213"
set "BK=T:\a_p_r_i_r_backups\PROD"
set "SETTINGS=G:\a_p_r_i_r_PROD\ENVIRONMENT.ini"

echo PROD INSTALL BAT - START - %date% %time%
echo.
echo [P0] Checks before anything is changed
set "WHY=a .venv is active in this window (VIRTUAL_ENV is set): open a new CMD window and start again"
if defined VIRTUAL_ENV goto :stop
call :python_check
set "WHY=%PYWHY%"
if not "%PYOK%"=="yes" goto :stop
echo OK: this PC's own Python first: %PY1%
set "WHY=the release folder is missing: %REL%"
if not exist "%REL%\Install_Release.bat" goto :stop
(call )
cd /d "%REL%"
set "RC=%ERRORLEVEL%"
set "WHY=cd /d to the release folder failed"
if not "%RC%"=="0" goto :stop
set "WHY=the old PROD's settings file is missing: %TREE%\ENVIRONMENT.ini"
if not exist "%TREE%\ENVIRONMENT.ini" goto :stop
set "WHY=the old PROD's Backup.bat is missing: %TREE%\Backup.bat"
if not exist "%TREE%\Backup.bat" goto :stop
set "WHY=a lock is in the old PROD: %TREE%\records\TREE.lock - something of it is running"
if exist "%TREE%\records\TREE.lock" goto :stop
set "WHY=the name for the old PROD is already taken: %OLDTREE%"
if exist "%OLDTREE%" goto :stop
call "%REL%\Install_Release.bat" --check
set "RC=%ERRORLEVEL%"
set "WHY=Install_Release.bat --check ended with exit code %RC%, not 0"
if not "%RC%"=="0" goto :stop
echo OK: P0 checks passed; nothing has been changed.
echo.

echo [P1] The old PROD's settings
type "%TREE%\ENVIRONMENT.ini"
echo.
echo Its [PROD] section's backup_root must read exactly: %BK%
echo Y: it does; back up the old PROD with its own Backup.bat and rename it to %OLDTREE%.
echo N: stop here; nothing is changed.
choice /c YN /m "GO"
set "RC=%ERRORLEVEL%"
set "WHY=GO not given at P1: nothing was changed"
if not "%RC%"=="1" goto :stop
echo.

echo [P2] The old PROD's last backup, with its own old Backup.bat
set "BEFORE="
for /f "delims=" %%F in ('dir /b /o:d "%BK%\*.zip" 2^>nul') do set "BEFORE=%%F"
(call )
cd /d "%TREE%"
set "RC=%ERRORLEVEL%"
set "WHY=cd /d to the old PROD failed"
if not "%RC%"=="0" goto :stop
call "%TREE%\Backup.bat"
set "RC=%ERRORLEVEL%"
set "WHY=the old Backup.bat ended with exit code %RC%, not 0: the old PROD is unchanged"
if not "%RC%"=="0" goto :stop
(call )
cd /d "%REL%"
set "RC=%ERRORLEVEL%"
set "WHY=cd /d back to the release folder failed"
if not "%RC%"=="0" goto :stop
if /i not "%CD%"=="%REL%" goto :stop
set "AFTER="
for /f "delims=" %%F in ('dir /b /o:d "%BK%\*.zip" 2^>nul') do set "AFTER=%%F"
set "WHY=no new backup appeared in %BK%: the old PROD is unchanged"
if not defined AFTER goto :stop
if "%AFTER%"=="%BEFORE%" goto :stop
echo OK: the old PROD's last backup: %BK%\%AFTER%
echo.

echo [P3] The old PROD renamed
(call )
ren "%TREE%" "%OLDNAME%"
set "RC=%ERRORLEVEL%"
set "WHY=ren failed (is a window, Explorer view or file of the old PROD open?): the old PROD is unchanged"
if not "%RC%"=="0" goto :stop
set "WHY=after ren the old name is still there: %TREE%"
if exist "%TREE%" goto :stop
set "WHY=after ren the old PROD is not under its new name: %OLDTREE%"
if not exist "%OLDTREE%\ENVIRONMENT.ini" goto :stop
echo OK: GONE: %TREE%  RENAMED: %OLDTREE%
echo.

echo [P4] The new PROD: an empty folder, the plan shown, then the install up to its pause
(call )
mkdir "%TREE%"
set "RC=%ERRORLEVEL%"
set "WHY=mkdir %TREE% failed"
if not "%RC%"=="0" goto :stop
call "%REL%\Install_Release.bat" "%TREE%" --show
set "RC=%ERRORLEVEL%"
set "WHY=Install_Release.bat --show ended with exit code %RC%, not 0"
if not "%RC%"=="0" goto :stop
set "WHY=%TREE% is not empty after --show"
for /f "delims=" %%A in ('dir /b /a "%TREE%" 2^>nul') do goto :stop
echo OK: --show wrote nothing.
call "%REL%\Install_Release.bat" "%TREE%"
set "RC=%ERRORLEVEL%"
set "WHY=the install up to the pause ended with exit code %RC%, not 6 (NOT FINISHED, paused)"
if not "%RC%"=="6" goto :stop
echo OK: paused for the environment (exit code 6), as expected.
echo.

echo [P5] The new PROD's settings file, written by this file
set "WHY=%SETTINGS% already exists"
if exist "%SETTINGS%" goto :stop
> "%SETTINGS%" echo(; The PROD tree's settings on the 3900X, written for the project owner on 13 December 2026 by
>> "%SETTINGS%" echo(; Claude_Install_New_PROD_20261213.bat. ENVIRONMENT.example.ini beside it explains every line.
>> "%SETTINGS%" echo([environment]
>> "%SETTINGS%" echo(role = PROD
>> "%SETTINGS%" echo(backup_root = %BK%
>> "%SETTINGS%" echo(pc = 3900X
>> "%SETTINGS%" echo(workers = 10
>> "%SETTINGS%" echo(spread = auto
set "WHY=the settings file was not written: %SETTINGS%"
if not exist "%SETTINGS%" goto :stop
type "%SETTINGS%"
echo.
echo Y: it is right; build the .venv, finish the install and run the first job.
echo N: stop here; the new PROD stays at its pause, the old PROD stays renamed with its backup made.
choice /c YN /m "GO"
set "RC=%ERRORLEVEL%"
set "WHY=GO not given at P5: the new PROD is at its pause with this settings file"
if not "%RC%"=="1" goto :stop
echo.

echo [P6] The new PROD's .venv (create_venv.bat in a separate cmd, so that nothing stays active here)
(call )
cd /d "%TREE%"
set "RC=%ERRORLEVEL%"
set "WHY=cd /d to the new PROD failed"
if not "%RC%"=="0" goto :stop
cmd /c ""%TREE%\create_venv.bat""
set "RC=%ERRORLEVEL%"
set "WHY=create_venv.bat ended with exit code %RC%, not 0"
if not "%RC%"=="0" goto :stop
call "%TREE%\install_upgrade_dependencies_into_venv.bat"
set "RC=%ERRORLEVEL%"
set "WHY=install_upgrade_dependencies_into_venv.bat ended with exit code %RC%, not 0"
if not "%RC%"=="0" goto :stop
(call )
cd /d "%REL%"
set "RC=%ERRORLEVEL%"
set "WHY=cd /d back to the release folder failed"
if not "%RC%"=="0" goto :stop
if /i not "%CD%"=="%REL%" goto :stop
set "WHY=a .venv is active in this window after P6 (VIRTUAL_ENV is set)"
if defined VIRTUAL_ENV goto :stop
call :python_check
set "WHY=after P6: %PYWHY%"
if not "%PYOK%"=="yes" goto :stop
echo OK: the .venv is at the list; "python" here is still this PC's own: %PY1%
echo.

echo [P7] The install, resumed: stage 1 on this PC's Python, stage 2 on the new PROD's
call "%REL%\Install_Release.bat" "%TREE%"
set "RC=%ERRORLEVEL%"
set "WHY=the install ended with exit code %RC%, not 0"
if not "%RC%"=="0" goto :stop
echo OK: INSTALL COMPLETED (exit code 0).
echo.

echo [P8] The new PROD's first ordinary run: both games' whole history fetched, everything calculated
(call )
cd /d "%TREE%"
set "RC=%ERRORLEVEL%"
set "WHY=cd /d to the new PROD failed"
if not "%RC%"=="0" goto :stop
call "%TREE%\Run_Research.bat"
set "RC=%ERRORLEVEL%"
set "WHY=Run_Research.bat ended with exit code %RC%, not 0"
if not "%RC%"=="0" goto :stop
set "WHY=the lock is left: %TREE%\records\TREE.lock"
if exist "%TREE%\records\TREE.lock" goto :stop
echo OK: the job finished (exit code 0); PROD: no lock.
echo.
echo PROD INSTALL BAT - END - %date% %time% - every step as expected. Paste this whole window to Claude.
exit /b 0

:stop
echo.
echo STOP: %WHY%
echo PROD INSTALL BAT - STOPPED - %date% %time%. Nothing more was done. Paste this whole window to Claude.
exit /b 1

:python_check
rem Sets PYOK=yes and PY1 to the first "python" Windows finds, if it is not under G:\ and not in a .venv.
set "PYOK=no"
set "PY1="
for /f "delims=" %%P in ('where python 2^>nul') do if not defined PY1 set "PY1=%%P"
set "PYWHY=no Python was found as python"
if not defined PY1 exit /b 0
set "PYWHY=the first python is under G:\ - %PY1%"
if /i "%PY1:~0,3%"=="G:\" exit /b 0
set "PYTEST=%PY1:\.venv\=%"
set "PYWHY=the first python is in a .venv - %PY1%"
if /i not "%PYTEST%"=="%PY1%" exit /b 0
set "PYOK=yes"
exit /b 0
