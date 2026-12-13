@echo off
rem ============================================================================================
rem install_upgrade_dependencies_into_venv.bat
rem Installs the packages this tree needs into its own Python environment (.venv, beside this file).
rem
rem How to run it (from this folder; use at most one word):
rem   install_upgrade_dependencies_into_venv.bat           upgrade pip, then install any missing
rem                                                        packages and upgrade them all, with
rem                                                        everything they use
rem   install_upgrade_dependencies_into_venv.bat UPGRADE   the same (INSTALL_UPGRADE is the same too)
rem   install_upgrade_dependencies_into_venv.bat INSTALL   upgrade pip, then install only the missing
rem                                                        packages; upgrade none of them (pip may
rem                                                        still change a package they use, if needed)
rem   install_upgrade_dependencies_into_venv.bat VERIFY    install nothing; only check
rem
rem It always uses this tree's own .venv Python, never another. No versions are prescribed
rem (RAT-170): pip chooses ready-made (wheel) versions that work together; downloads are fresh
rem each time (--no-cache-dir).
rem
rem This file is the one place the required packages are listed. Every run writes them, one per
rem line, to requirements.txt beside it: the other programs read only that file.
rem Exit code: 0 ready; 1 not ready (each fault shown); 2 refused before anything was done.
rem ============================================================================================
setlocal EnableExtensions DisableDelayedExpansion

rem ---- THE REQUIRED PACKAGES: the ones the project uses directly. One per line, no versions. ----
set "REQUIRED="
rem arrays and the methods' arithmetic
set "REQUIRED=%REQUIRED% numpy"
rem statistics used by the methods and the evaluation
set "REQUIRED=%REQUIRED% scipy"
rem the results updater's browser control
set "REQUIRED=%REQUIRED% selenium"
rem keeps each worker to one maths thread
set "REQUIRED=%REQUIRED% threadpoolctl"
rem writes the report workbooks
set "REQUIRED=%REQUIRED% xlsxwriter"

rem ---- Where things are ----
set "PY=%~dp0.venv\Scripts\python.exe"
set "LIST=%~dp0requirements.txt"
set "RECORDS=%~dp0transitory_data\dependency_snapshots"
set "RECORD=%~dp0transitory_data\dependency_snapshots\installed_packages.txt"

rem ---- Which mode (at most one word) ----
if not "%~2"=="" goto :usage
set "MODE=%~1"
if "%MODE%"=="" set "MODE=UPGRADE"
if /i "%MODE%"=="INSTALL_UPGRADE" set "MODE=UPGRADE"
if /i "%MODE%"=="UPGRADE" goto :mode_ok
if /i "%MODE%"=="INSTALL" goto :mode_ok
if /i "%MODE%"=="VERIFY" goto :mode_ok
goto :usage
:mode_ok

rem ---- This tree's own .venv must be there ----
if not exist "%PY%" goto :no_venv
echo [DEPS] Mode %MODE%. This .venv runs:
"%PY%" --version

rem ---- Write the list for the other programs: one name per line ----
> "%LIST%" (for %%P in (%REQUIRED%) do echo %%P)
if errorlevel 1 goto :cannot_write_list
echo [DEPS] The required packages, written to requirements.txt:%REQUIRED%
if /i "%MODE%"=="VERIFY" goto :check

rem ---- Upgrade pip itself first ----
echo [DEPS] Upgrading pip in this .venv ...
"%PY%" -m pip install --upgrade --no-cache-dir --only-binary=:all: pip
if errorlevel 1 goto :failed

rem ---- Install the required packages: ready-made only, fresh downloads ----
if /i "%MODE%"=="UPGRADE" goto :upgrade
echo [DEPS] Installing any missing required packages (upgrading none) ...
"%PY%" -m pip install --no-cache-dir --only-binary=:all: %REQUIRED%
if errorlevel 1 goto :failed
goto :check
:upgrade
echo [DEPS] Installing and upgrading the required packages and everything they use ...
"%PY%" -m pip install --upgrade --upgrade-strategy eager --no-cache-dir --only-binary=:all: %REQUIRED%
if errorlevel 1 goto :failed

:check
rem ---- Check: every required package installed, and all packages consistent with each other ----
echo [DEPS] Checking ...
for %%P in (%REQUIRED%) do (
    "%PY%" -m pip show %%P >nul 2>nul
    if errorlevel 1 (
        echo [DEPS] MISSING: %%P
        goto :failed
    )
)
"%PY%" -m pip check
if errorlevel 1 goto :failed

rem ---- Record what is installed (for reference only; nothing enforces it) ----
if not exist "%RECORDS%\" mkdir "%RECORDS%"
if not exist "%RECORDS%\" goto :cannot_record
"%PY%" --version > "%RECORD%"
if errorlevel 1 goto :cannot_record
"%PY%" -m pip freeze --all >> "%RECORD%"
if errorlevel 1 goto :cannot_record
echo [DEPS] Record of what is installed: transitory_data\dependency_snapshots\installed_packages.txt
echo [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
exit /b 0

rem ---- The refusals and the failures ----
:usage
echo [DEPS] REFUSED: use at most one word: UPGRADE, INSTALL_UPGRADE, INSTALL or VERIFY. Nothing was done.
exit /b 2
:no_venv
echo [DEPS] REFUSED: there is no .venv here. Run create_venv.bat first. Nothing was done.
exit /b 2
:cannot_write_list
echo [DEPS] NOT READY: requirements.txt could not be written beside this file.
exit /b 1
:cannot_record
echo [DEPS] NOT READY: the record of what is installed could not be written.
exit /b 1
:failed
echo [DEPS] NOT READY: see the lines above. This is a failure, not done.
exit /b 1
