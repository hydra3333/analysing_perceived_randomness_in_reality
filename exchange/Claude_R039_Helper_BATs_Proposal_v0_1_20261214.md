# R-039 proposal v0.1: the owner's helper BATs (flag, release, install, copy)

Version v0.1, 14 December 2026. Written by the Claude web chat on Opus 5.5, from the owner's preferences of 17:42
(OWNER -> CLAUDE: R-039 HELPER BATs; not a directive; for both AIs' agreement, then his approval, coding, a focused
review and first use for E_027's release). It changes no program, no tree, no fingerprint and no release; nothing is
scheduled. Each BAT only calls existing commands, in the order the owner types them today.

## 0. Differences from what the owner decided or was shown before (entry 1036)

1. The unpack step uses `tar -xf <zip> -C <parent>` (the ZIP holds its own top folder), so no `cd` or `mkdir`.
2. Reuse of an existing unpacked release is allowed only after `Install_Release.bat --check` (the release's own
   check, no target) ends 0; otherwise the BAT stops and names the folder for the owner to deal with.
3. The flag step pauses with `choice` for the owner's own commit and push; the BAT never touches Git beyond `pull`
   and `status --short`.
4. One small disagreement offered: none of substance. A shared include file is not proposed: each BAT is standalone
   (a little repetition, nothing hidden).

## 1. The five files (masters in `exchange/OWNER_SCRIPTS/`, copied by the owner to each PC's transfer folder)

| File | PC | What it runs |
|---|---|---|
| `1_Flag_And_Release_3900X.bat` | 3900X | `git pull` (repository root); `Make_Installable.bat ALL INFRA` (DEV); `git status --short`; `choice` "Have you committed and pushed the flag files yourself? Y/N" (N stops); `Make_Release.bat D:\DELETE_ME\a_p_r_i_r_transfer` |
| `2a_Update_QA_3900X.bat [zip]` | 3900X | pick the release (section 2); unpack or reuse in `D:\DELETE_ME`; `Install_Release.bat G:\a_p_r_i_r_QA --show`; `choice` Y/N; `Install_Release.bat G:\a_p_r_i_r_QA` |
| `2b_Update_PROD_3900X.bat [zip]` | 3900X | as 2a, target `G:\a_p_r_i_r_PROD` |
| `3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat [backup]` | 3900X | pick the backup (section 3); the release as 2a (the copy runs from an unpacked release); `Copy_From_Backup.bat --check <backup> G:\a_p_r_i_r_QA`; a pause: "Read BOTH games' pair messages above: an exit of 0 does not prove both pairs accepted"; `Copy_From_Backup.bat <backup> G:\a_p_r_i_r_QA both --show`; `choice` Y/N; the copy |
| `3_Update_PROD_I4670.bat [zip]` | i4670 | as 2b with the i5's paths: release in `E:\a_p_r_i_r\a_p_r_i_r_transfer`, unpacked there, target `E:\a_p_r_i_r\a_p_r_i_r_PROD`; software only (never the 3900X's data) |

## 2. Choosing the release (2a, 2b, 3, and the i5)

- An optional first argument names a ZIP by full path; it must exist and be named `RELEASE_<PC>_<8 digits>_<6
  digits>.zip`. Otherwise the newest by name of `RELEASE_*_*_*.zip` in the transfer folder (names sort by date and
  time; on the i5 the releases are the 3900X's). The full path is printed. None found: stop.
- The release folder is `<parent>\<zip name without .zip>`. Absent: `tar -xf "<zip>" -C "<parent>"`, then check the
  folder exists. Present: `Install_Release.bat --check` from it; 0 means reuse; anything else stops. Never unpack
  over it, never delete it.

## 3. Choosing the backup (the QA copy)

An optional first argument names a backup ZIP by full path; otherwise the newest by name of
`PROD_3900X_*_after_job.zip` in `T:\a_p_r_i_r_backups\PROD`. Source and destination printed before anything runs.

## 4. Behaviour common to all five

- `@echo off`, `setlocal EnableExtensions`; every path quoted; existing BATs started with `call`; after each,
  `if errorlevel 1` stops with the exit code shown. Exit 6 (the environment pause) is reported as "paused for the
  environment: follow its instructions above, then run this BAT again"; nothing is repaired.
- `choice /c YN` before anything that writes; N stops cleanly (exit 0, "nothing was changed by this BAT").
- No deletion, retry, `--older`, process ending, or move on to another tree. Each BAT is run by the owner alone.
- Validation, backups, locks and installs stay with the existing programs; the BATs duplicate none of them.

## 5. Tests (proportionate)

Static review by both AIs (Claude cannot run CMD). First use for E_027 under the owner's eyes, each `--show` and
`--check` read before Y. A one-time dry check: run each BAT and answer N at the first prompt (nothing written).

END.
