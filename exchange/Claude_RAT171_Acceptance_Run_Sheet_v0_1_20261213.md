# RAT-171's acceptance - the run sheet (v0.1, for the owner's GO)

13 December 2026. Written by the Claude web chat on Opus 5.5. RAT-171 (plain environment scripts) is coded (`e3e6eab3`,
`07a788a7`, corrected `1d8594b0`; entries 1107 to 1109). As agreed (proposal section 3; the reviewer's PE-C03), it is
accepted as RAT-170 was: **part D**, DEV recalculates once on its unchanged environment with one comparison against
the backup taken first; then, on its own GO after Claude has checked D, **part R**, a release into QA and PROD; then
**part Q**, the two new BATs used in full in QA, the Windows proof. Paste each part's output; anything else than
expected is a STOP (change nothing more, paste it). **Before:** Excel closed; nothing running; a plain window.

## Part D: DEV (about 25 minutes)

```
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
Backup.bat
git pull
install_upgrade_dependencies_into_venv.bat VERIFY
echo %ERRORLEVEL%
git status --short
Make_Installable.bat INFRA
git add src\I_AM_INSTALLABLE
git commit -m "INFRA flag for RAT-171 (1d8594b0)"
git push
Run_Research.bat --no-update
echo %ERRORLEVEL%
.venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py <the backup's name from Backup.bat>
echo %ERRORLEVEL%
```

Expected:
- `Backup.bat`: the backup's name. **Note it.** `git pull`: a fast-forward to `1d8594b0` or later; it removes
  `create_venv.py` and `install_upgrade_dependencies_into_venv.py` and adds `requirements.txt`.
- The dependency BAT with `VERIFY` (the first real run of the new BAT; it installs nothing and does not upgrade pip, so
  DEV's environment stays as it is): `Mode VERIFY. This .venv runs:` and `Python 3.15.3`; the five names written to
  `requirements.txt`; `Checking ...`; pip check's "No broken requirements found."; the record's line; `SUCCESS`;
  exit 0. `git status --short`: **nothing listed** (the BAT wrote `requirements.txt` byte for byte as committed).
- The flag: engine and installer new, the root files new; committed by name and pushed.
- The job: `REBUILD:` (the engine changed), no W6, both games made again, "The job finished.", exit 0.
- The comparison: `RESULT: SAME`, exit 0, with every criterion of manual section 6.3 (the engines different; methods
  0/0/0; every list 0/0/0; `TIME` on every forecast and score line; the environments the same).

## Part R: the release, QA, PROD (about 45 minutes)

```
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
Make_Release.bat D:\DELETE_ME\a_p_r_i_r_transfer
echo %ERRORLEVEL%
cd /d D:\DELETE_ME\a_p_r_i_r_transfer
if exist "D:\DELETE_ME\a_p_r_i_r_transfer\<NAME>" (echo STOP: the release folder already exists) else (echo NEW: the release folder is not there)
tar -xf "<NAME>.zip"
cd /d D:\DELETE_ME\a_p_r_i_r_transfer\<NAME>
Install_Release.bat --check
echo %ERRORLEVEL%
Install_Release.bat G:\a_p_r_i_r_QA
echo %ERRORLEVEL%
if exist G:\a_p_r_i_r_QA\records\TREE.lock (echo STOP: the lock is left) else (echo QA: no lock)
Install_Release.bat G:\a_p_r_i_r_PROD
echo %ERRORLEVEL%
if exist G:\a_p_r_i_r_PROD\records\TREE.lock (echo STOP: the lock is left) else (echo PROD: no lock)
```

Expected, for QA and then PROD: "The target's environment is ready" (no pause); the plan names infrastructure files
added or replaced and **2 removed** (the two retired `.py` programs), the engine differs; the backup before the
install; the job, without fetching: `REBUILD:`, no W6, the same totals as before; "INSTALL COMPLETED ... clean"; exit
0; no lock. If anything in QA is not as expected, stop before PROD.

## Part Q: the two BATs in full, in QA (about 5 minutes and a job)

In a **new** window:
```
cd /d G:\a_p_r_i_r_QA
dir /b *.py
rmdir /s /q .venv
create_venv.bat
echo %ERRORLEVEL%
install_upgrade_dependencies_into_venv.bat
echo %ERRORLEVEL%
type requirements.txt
Run_Research.bat
echo %ERRORLEVEL%
if exist G:\a_p_r_i_r_QA\records\TREE.lock (echo STOP: the lock is left) else (echo QA: no lock)
```

Expected: `dir /b *.py` finds nothing ("File Not Found": the two programs are gone). `create_venv.bat`: "Making .venv
with this Python:", `Python 3.15.3`, `SUCCESS`, exit 0, and **the prompt has no `(.venv)`** afterwards. The dependency
BAT: `Mode UPGRADE`; pip upgraded; the five installed and upgraded with what they use; `Checking ...`; pip check
clean; the record; `SUCCESS`; exit 0. `type requirements.txt`: the five names, one per line. The job: no W6, no
`REBUILD` (a `.venv` change makes nothing again), "The job finished.", exit 0; no lock.

**Acceptance:** D's comparison SAME by every criterion; R's installs and jobs clean, 2 removed in each; Q's BATs as
expected. The reviewer reads them; the owner accepts. Then DEV's and PROD's `.venv` may be remade the same way, when
he wishes. **Old backups made before RAT-171 are deleted only by the owner, after the new backups exist.**

## Differences from what the owner decided or was shown before

None. It carries out the acceptance ratified with RAT-171 (proposal section 3), as the reviewer refined it (PE-C03).
