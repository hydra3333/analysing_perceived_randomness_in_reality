# Plain environment scripts: two simple .bat files, no Python programs - Claude's proposal (v0.1)

13 December 2026. Written by the Claude web chat on Opus 5.5 (the reviewer is asked for extra vigilance). For the
reviewer, then the owner's ratification and a separate GO to code. Nothing here is coded, installed or run yet.

**The owner's direction (20:53 to 21:07, entry 1105):** after RAT-170, `create_venv.bat` with `create_venv.py`, and
`install_upgrade_dependencies_into_venv.bat` with its `.py`, read "close to obfuscated to a human". Turn them back into
really simple, clear, commented, easy-to-read `.bat` files only, with no `.py` files. Near the start, the dependency
script upgrades the `.venv`'s pip. The list of required packages is kept explicit inside the `.bat`, well commented
(each comment on its own line, never `& rem`). **The `.bat` is the one source of install truth in every tree; it writes
`requirements.txt` as its output for the other programs, which read only that text file ("I dislike the thought of
code opening other code").** pip options: `--no-cache-dir`, `--upgrade`, `--upgrade-strategy eager` (for the upgrade);
not `--check-build-dependencies` (it acts only on builds from source with `--no-build-isolation`, and we install
ready-made packages only) and not `--verbose` by default (it buries the script's own lines).

RAT-170 stands unchanged in substance: no prescribed Python or package versions; the five required packages; pip's
resolution, ready-made packages only; no version warnings or refusals; the checks that a required package is
installed; `pip check`; versions recorded for provenance only.

## 1. The two files

**`create_venv.bat`** (draft; the code's wording may differ slightly):
```bat
@echo off
rem ============================================================================================
rem create_venv.bat - makes this tree's own Python environment (.venv), beside this file.
rem It uses the Python Windows finds as "python" (the first on your PATH), whatever version you installed.
rem It never changes or deletes a .venv that is already there: delete it yourself first for a new one.
rem It does not leave the .venv active in this window.
rem Next step: install_upgrade_dependencies_into_venv.bat
rem ============================================================================================
setlocal
set "VENV=%~dp0.venv"

if defined VIRTUAL_ENV (
    echo [VENV] REFUSED: a Python environment is active in this window. Open a new window and run this again.
    exit /b 1
)
if exist "%VENV%\" (
    echo [VENV] There is already a .venv here: %VENV%
    echo [VENV] Nothing was changed. To make a new one, delete that folder first, then run this again.
    exit /b 1
)
where python >nul 2>nul
if errorlevel 1 (
    echo [VENV] REFUSED: no Python was found as "python". Install Python first.
    exit /b 1
)

echo [VENV] Making .venv with this Python:
python --version
python -m venv "%VENV%"
if errorlevel 1 (
    echo [VENV] FAILED: the .venv was not made.
    exit /b 1
)
echo [VENV] SUCCESS: .venv made. Next: install_upgrade_dependencies_into_venv.bat
exit /b 0
```

**`install_upgrade_dependencies_into_venv.bat`** (draft):
```bat
@echo off
rem ============================================================================================
rem install_upgrade_dependencies_into_venv.bat
rem Installs the packages this tree needs into its own Python environment (.venv, beside this file).
rem
rem How to run it (from this folder):
rem   install_upgrade_dependencies_into_venv.bat           upgrade pip, then install and upgrade everything
rem   install_upgrade_dependencies_into_venv.bat UPGRADE   the same (INSTALL_UPGRADE is the same too)
rem   install_upgrade_dependencies_into_venv.bat INSTALL   upgrade pip, then install only what is missing
rem   install_upgrade_dependencies_into_venv.bat VERIFY    install nothing; only check
rem
rem It always uses this tree's own .venv Python, never another. No versions are prescribed: pip
rem chooses the newest ready-made (wheel) versions that work together.
rem
rem This file is the one place the required packages are listed. Every run writes them, one per
rem line, to requirements.txt beside it: the other programs read only that file.
rem ============================================================================================
setlocal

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
set "RECORD=%RECORDS%\installed_packages.txt"

rem ---- Which mode ----
set "MODE=%~1"
if "%MODE%"=="" set "MODE=UPGRADE"
if /i "%MODE%"=="INSTALL_UPGRADE" set "MODE=UPGRADE"
if /i "%MODE%"=="UPGRADE" goto :mode_ok
if /i "%MODE%"=="INSTALL" goto :mode_ok
if /i "%MODE%"=="VERIFY" goto :mode_ok
echo [DEPS] REFUSED: unknown word "%~1". Use UPGRADE, INSTALL or VERIFY, or no word.
exit /b 2
:mode_ok

rem ---- Write the list for the other programs: one name per line ----
(for %%P in (%REQUIRED%) do echo %%P) > "%LIST%"
echo [DEPS] The required packages, written to %LIST%:%REQUIRED%

if not exist "%PY%" (
    echo [DEPS] REFUSED: there is no .venv here. Run create_venv.bat first.
    exit /b 2
)
echo [DEPS] Mode %MODE%. This .venv runs:
"%PY%" --version
if /i "%MODE%"=="VERIFY" goto :check

rem ---- Upgrade pip itself first ----
echo [DEPS] Upgrading pip in this .venv ...
"%PY%" -m pip install --upgrade --no-cache-dir pip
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
"%PY%" --version > "%RECORD%"
"%PY%" -m pip freeze --all >> "%RECORD%"
echo [DEPS] Record of what is installed: %RECORD%
echo [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
exit /b 0

:failed
echo [DEPS] NOT READY: see the lines above. This is a failure, not done.
exit /b 1
```
(`errorlevel` is read on its own line after each command, so nothing depends on `||` or delayed expansion. In the
`for` block, `if errorlevel 1` is evaluated when it runs, so it sees each `pip show`'s result.)

## 2. What else changes

1. **`create_venv.py` and `install_upgrade_dependencies_into_venv.py` are deleted** from DEV and from every release; an
   install removes them from a tree as files the release no longer holds.
2. **`requirements.txt`** (the five names, one per line, written by the `.bat`) is a root file of the tree, committed in
   DEV and carried by every release; each run of the `.bat` in a tree writes it again (the same content).
   `src/research/package_list.py` reads it: `LIST_FILE_NAME = 'requirements.txt'`; one name per line; blank lines
   ignored; a missing or empty file, or a line that is not a plain package name, is "the list cannot be read" (as
   now: W6 at a command's start; `Make_Release` refuses; the receiver refuses). `differences` is unchanged (a required
   package not installed). **The older `THE_LIST` form inside a `.py` is no longer read** (the owner: no code opening
   code): a copy of software from a backup made before this change is refused, the list being unreadable; a copy of
   data alone reads the target's own list and is unaffected.
3. **The pause no longer needs a new window:** `create_venv.bat` leaves nothing active, so the receiver's step 6 says
   only "Run the same command again"; manual section 11.2 likewise. The paused-folder set keeps `transitory_data`.
4. **The environment files the receiver puts in at a pause:** `create_venv.bat`, `install_upgrade_dependencies_into_
   venv.bat`, `activate_venv.bat`, `deactivate_venv.bat` and `requirements.txt` (with the two example settings files).
5. **The record:** one file, `transitory_data\dependency_snapshots\installed_packages.txt` (the Python version, then
   `pip freeze --all`), overwritten each run, in place of a new dated file each time. Each job's log still records the
   versions it used.
6. **Adding or removing a required package** is: edit the `.bat`'s list in DEV, run it there (which writes
   `requirements.txt` and installs the package), commit both, flag INFRA, release. The `.bat` and `requirements.txt`
   stay fingerprinted as root files (the release ships the approved list); a change to them never causes a
   recalculation.
7. **Documents:** the manual (sections 5, 11.2 and Appendix A's environment scripts and exit codes); a short amendment
   to RAT-170's paper (REQ-21: the list's place and form; the scripts are `.bat` files; the record) and a new index.

## 3. Cost, tests and acceptance

- **One more recalculation and DEV proof:** `package_list.py` is under `src\`, so the engine's fingerprint moves; each
  tree's next job recalculates once.
- **Tests (cloud):** `package_list` reads `requirements.txt` (good, empty, missing, bad lines); the receiver's
  environment files and the pause's step 6; the two `.py` files gone; the `.bat` checked as text (its list lines, the
  file it writes, its pip options); the whole cloud suite. The `.bat` files cannot run in the cloud: **their Windows
  proof is the owner's own use** below.
- **Acceptance (on the owner's GO), as RAT-170's:** in DEV, `git pull`; `install_upgrade_dependencies_into_venv.bat
  VERIFY` (installs nothing, so the comparison is on an unchanged environment; it writes `requirements.txt` and the
  record); `Backup.bat`; the INFRA flag; `Run_Research.bat --no-update`; the comparison (SAME). Then a release into QA
  and PROD (each job recalculates once). Then **in QA, the two scripts in full:** delete its `.venv`, `create_venv.bat`,
  `install_upgrade_dependencies_into_venv.bat` (pip upgraded; packages installed and upgraded), an ordinary job; then
  the same in DEV and PROD when the owner wishes.

## 4. Differences from what the owner decided or was shown before (his rule, entry 1036)

1. The environment scripts are plain `.bat` files only; `create_venv.py` and `install_upgrade_dependencies_into_
   venv.py` are removed (his direction; the BAT rule allows a simple BAT alone).
2. The list lives in the dependency `.bat`, one commented line per package; the `.bat` writes `requirements.txt`, which
   the other programs read (his direction).
3. The dependency script upgrades pip first, and uses `--no-cache-dir`, and `--upgrade --upgrade-strategy eager` for
   UPGRADE (his direction; `--check-build-dependencies` and `--verbose` left out, as above).
4. `create_venv.bat` no longer leaves the `.venv` active; the pause's "open a NEW window" goes.
5. One record file overwritten each run, in place of a dated file per run.
6. A list inside an older backup's `.py` is no longer read: a copy of software from a backup made before this change
   is refused.
7. One more recalculation in each tree, with a DEV SAME proof.
