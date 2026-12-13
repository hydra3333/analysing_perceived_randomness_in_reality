# RAT-170's acceptance - the run sheet (v0.1, for the owner's GO)

13 December 2026. Written by the Claude web chat on Opus 5.5. RAT-170 (no prescribed Python or package versions) is
coded (`44910eda`, entry 1099) and the reviewer's code review is a PASS
(`exchange/ChatGPT_RAT170_Code_Review_20261213.md`, `92269f55`). This sheet is the acceptance agreed in proposal v0.3
section 4: DEV's ordinary job recalculates once on its **unchanged** environment, with **one** comparison against the
backup taken just before (manual section 6.3); then a release installed into QA and PROD by the normal receiver. **Two
GOs:** part D (DEV), then, after Claude has checked D's comparison, part R (the release, QA, PROD). Nothing else is
installed, upgraded or changed: **do not run the dependency script or touch any `.venv` until all of this is accepted.**
Paste each step's output; a result other than the one expected is a STOP (change nothing more, paste it).

**Before:** Excel closed; nothing of DEV, QA or PROD running; no Scheduled Tasks exist. A plain command window (no
`(.venv)` in the prompt).

## Part D: DEV (about 25 minutes)

```
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
Backup.bat
git pull
Make_Installable.bat INFRA
git add src\I_AM_INSTALLABLE
git commit -m "INFRA flag for RAT-170 (44910eda)"
git push
Run_Research.bat --no-update
echo %ERRORLEVEL%
.venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py <the backup's name from Backup.bat>
echo %ERRORLEVEL%
```

Expected:
- `Backup.bat`: `Backup made of the DEV tree at ...: T:\a_p_r_i_r_backups\DEV\DEV_...zip`. **Note its name.**
- `git pull`: a fast-forward bringing `44910eda` (and the records after it).
- `Make_Installable.bat INFRA`: the infrastructure flagged (the engine's fingerprint new). `git add` names only that
  file; the commit and push go through (if the push is refused because the remote moved: `git pull`, then
  `git push`).
- `Run_Research.bat --no-update`: a `REBUILD:` line (the engine changed); **no `WARNING W6`** (DEV's `.venv` holds the
  five required packages); both games made again (about 15 to 30 minutes); the reports; the after-job backup; "The job
  finished."; exit 0.
- The comparison: the last line `RESULT: SAME` and exit 0; the two engine fingerprints different; the methods line
  ending `missing 0, unexpected 0, changed 0`; nothing missing, unexpected or changed; `TIME` used on every forecast
  and score line; the environments line saying the backup's and DEV's job recorded the same Python and packages (DEV's
  `.venv` was not touched).

Paste the whole output. Claude checks every criterion of manual section 6.3; then part R on its own GO.

## Part R: the release, then QA, then PROD (about 45 minutes)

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
```

`<NAME>` is the new release's name without `.zip` (`RELEASE_3900X_20261213_<time>`). Expected:
- `Make_Release.bat`: the release made; the parts with the engine's new fingerprint (the others as Claude will
  compare with the flag); 64 of 64 methods; exit 0. `--check`: the same, 0 left out, "Nothing was changed.", exit 0.
- The QA install: stage 1, "The target's environment is ready" (no pause: QA's `.venv` holds the five packages, and
  no version is compared now); stage 2's plan (an established tree; infrastructure files replaced; the engine differs:
  the tree's job makes everything again); `Backup made of the QA tree: ...`; the install; the tree's job started
  under the lock: its updater, `REBUILD:`, both games made again, reports, the after-job backup, "The job finished.";
  exit 0; `QA: no lock`.

Paste it. If all is as expected, PROD, in the same window:

```
Install_Release.bat G:\a_p_r_i_r_PROD
echo %ERRORLEVEL%
if exist G:\a_p_r_i_r_PROD\records\TREE.lock (echo STOP: the lock is left) else (echo PROD: no lock)
```

Expected: the same as QA, for PROD. Paste it.

**Acceptance:** D's comparison SAME by every criterion; QA's and PROD's installs and jobs exit 0, no lock, no pause,
no W6. The reviewer reads them; the owner accepts. **Afterwards** Python 3.15.3 and package upgrades are the owner's own
steps (manual section 5).

## Differences from what the owner decided or was shown before (his rule, entry 1036)

None. It carries out the acceptance ratified with RAT-170 (proposal v0.3 section 4), with manual section 6.3's
proof as the one comparison, and the QA and PROD installs as on 13 December.
