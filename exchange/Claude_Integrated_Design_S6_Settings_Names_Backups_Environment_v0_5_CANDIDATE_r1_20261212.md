# The one integrated design, section S6: settings, names, backups, the environment scripts and the package list (v0.5 CANDIDATE r1)

10 December 2026, 22:55. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The sixth of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, points 1 and 2). It is not approved alone. No code
is written and nothing is authorised on any PC.
**v0.2, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.3, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (X-02, X-04, X-07):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**
**v0.4, 11 December 2026, 22:30, on Opus 5.5: RAT-164 (a release is one ZIP, unpacked whole by the owner; the separate
SHA-256 file goes), with the reviewer's CP1-B01 to CP1-B03 (decision log entry 1000): the release is one ZIP
(`transfer_root`, a release's name). Nothing else changed.**
**v0.5, 12 December 2026, CANDIDATE, by the Claude web chat on Opus 5.5 (Fable having run out; the reviewer is
told): the corrections the owner decided on 12 December (decision log entries 1034 to 1040; the list of
differences for his approval, `exchange/Claude_RAT167_List_Of_Differences_v0_1_20261212.md`):
section 4 (a package installed but not on the list is a warning only: entry 1036).
Each changed place says "(RAT-167)". Nothing else changed; v0.4 stays as the record.**
**v0.5 CANDIDATE r1, 12 December 2026, on Opus 5.5 (step 2e): the reviewer's R167-B03 and B04 (one rule for "at
the list"; L3 and L4 shown as the owner's; an ordinary command's remedy) and the owner's decisions of 12 December
on the BAT rule (decision log entries 1042 to 1045): section 0 (four rows), section 3, section 4, sections 5 and 6.
Each changed place says "(RAT-167 r1)". The list of differences is
`exchange/Claude_RAT167_List_Of_Differences_v0_2_20261212.md`. The v0.5 candidate stays unchanged as the record.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| The settings file holds the tree's role, its backup folder, an optional transfer folder, workers and spread, an optional instance word, and the PC it was written for; it names no tree's folder; the root is where the launcher is; the role must match the folder name's ending; the backup and transfer folders lie outside the tree, (RAT-167 r1) on a local drive (the owner, entry 1038, L4); another PC: a warning, never a refusal; nothing rewritten automatically; never overwritten by an install or a copy | REQ-30; Z13; SF-C04 |
| Workers and spread as configured: default 2, or 1 on a one-processor PC, spread automatic | REQ-04 |
| No tree identity; ZIP names carry the kind, the role, the PC's name, an optional instance word and the local date and time; the instance word only for two trees of one role sharing a PC or a backup folder | REQ-29; Z12 |
| A backup is the whole tree less `.venv`, the lock and Python's caches, made even when the tree is unhealthy; every tree makes its own | REQ-16; Z01 |
| A backup's facts are read from its contents (the role) and its name (the PC that made it, the time); a fact that cannot be read is unknown, never guessed (RAT-167 r1: no facts file, as the owner confirmed, entry 1036, L3); no ZIP is ever written over, and none is presented before it is complete | REQ-18 (RAT-162); Z03; SF-C04 |
| One short list names the exact Python version and the exact version of every package the project and its tests use, those brought in included; one script installs exactly those, ready-made packages only, on every PC; an incomplete or inconsistent result is a failure, never "done" (RAT-167 r1: a package installed but not on the list is, alone, a warning); upgrading is deliberate, through DEV; a package change alone remakes nothing; Python stays at 3.15.2 until the scheduled upgrade | REQ-21; Z15; entries 930, 934; R-036; SF-C05 |
| (RAT-167 r1) A simple BAT stands alone; where real logic is needed, a thin BAT starts the Python program that does it; no placeholder Python program. So the four environment scripts are two BAT and Python pairs (`create_venv`, the dependency script) and two BATs alone; the list sits in the dependency script's Python program and is read as data from verified bytes, never by running the script | the owner, entry 945; 12 December 2026 (entries 1043, 1045), superseding the rule recorded in entry 946; the frame |
| DEV at the first install: not made afresh; its settings file is rewritten from the new example; its `.venv` brought to the list by the owner | REQ-24 |

## 1. The settings file: `ENVIRONMENT.ini`

```
[environment]
role = PROD
backup_root = D:\a_p_r_i_r_backups\PROD
; transfer_root = D:\a_p_r_i_r_transfer
; workers = 2
; spread = auto
; instance = i5
pc = I5-4670
```

- **The root** is the folder the entry point lies in, never the current folder. The folder's name must end in the
  role (`..._DEV`, `..._QA`, `..._PROD`): refused otherwise (today's guard, kept).
- **`backup_root`** is required; **`transfer_root`** is optional. Each must be a real local folder outside this tree:
  refused otherwise. Keeping them outside every other tree too is the owner's to see to (no program can know).
  `transfer_root` has one use: in DEV it is where `Make_Release` writes the release ZIP when no folder is named.
- **`workers`** and **`spread`** are optional, with today's defaults (2 workers; `auto`). **The owner's practice
  (entry 768) is to write both in every tree:** on the 3900X `workers = 10` and `spread = auto`; on the i5-4670
  `workers = 4` and `spread = auto`. The example file says so and the fresh-tree checklist includes it (S7): left at
  the default, a first job that calculates everything takes several times longer. Changing them remakes nothing.
- **`instance`** is optional: a short word of letters and digits.
- **`pc`** is the PC the file was written for. If it is not this PC (section 2), every ordinary command warns: check
  the workers, the backup folder and `.venv`. Never a refusal; the file is never rewritten by a program.
- **A file in today's form** (naming all three trees' folders) is refused, saying that it must be written afresh from
  `ENVIRONMENT.example.ini`. That is the one-off step for DEV at the first install (REQ-24); every new tree starts
  from the example anyway.
- **The example file** travels in every release with the report settings' example; the receiver puts both into a
  fresh tree (S7). Neither an install nor a copy ever writes `ENVIRONMENT.ini` or the report settings file.

## 2. Names, and the PC

- **The PC's name** is Windows' own (`COMPUTERNAME`), read when it is needed. It goes into each new computed line
  (S3), the job log, and every ZIP's name.
- **A backup's name:** `<ROLE>_<PC>[_<instance>]_<yyyymmdd>_<hhmmss>_<why>.zip`, for example
  `PROD_I5-4670_20261215_203000_after_job.zip`. A release's name is S7's (`RELEASE_<PC>_<yyyymmdd>_<hhmmss>.zip`).
- Nothing relies on a name for safety: a ZIP's role is read from inside it (section 3). No tree identity is kept.

## 3. Backups

- **What a backup holds:** the whole tree less `.venv`, the lock, Python's caches and any file being written; the
  settings file, the installed record, the results, the calculations, the reports and the logs included. It is the
  tree's own state, as today.
- **When:** on demand (`Backup.bat`), at a job's usual points, and before an install or a copy changes an
  established tree (S7, by the receiver's own copy of the same code). A backup makes only the first three steps of
  the start (settings, own Python, the lock; S1), so a tree whose software, environment or definitions are in
  trouble can still be backed up. If `.venv` cannot run, `Backup.bat` cannot run either: the owner keeps the tree by
  hand (copies the folder), and no second backup tool is built.
- **Never written over, never shown incomplete:** a backup is written under a temporary name of its own in the
  backup folder, closed, then given its final name by a rename that fails if that name is taken (Windows' own
  rename does not replace a file); if taken, a number is added and the rename tried again. A failed backup leaves no
  file under a final name.
- **Its facts, when it is used** (by the receiver, S7, or the restore checklist): its role from the settings file
  inside it; the release it held from the installed record inside it; each game's last draw from the results files
  inside it; the instance word from the settings file inside it; the PC that made it and the time from its name
  (what stands between the role and the date, less the instance word). A fact that cannot be read is shown
  as unknown. No facts file is written (RAT-167 r1: as the owner confirmed on 12 December 2026, entry 1036, L3),
  and nothing about a backup needs to be readable for it to be made.
- Backup ZIPs are the owner's: nothing deletes, moves or tidies one.

## 4. The environment scripts and the package list

(RAT-167 r1) Four BATs at the tree's root, two of them with the Python program of their name that does their work:
six files, all among the launchers in the installed record (S1):

| Script | Does |
|---|---|
| `create_venv` (BAT and Python program) | makes `.venv` in this tree with the PC's Python, only when the owner runs it; refuses, touching nothing, if that Python is not the version the list names, and says which is needed |
| `install_upgrade_dependencies_into_venv` (BAT and Python program) | installs into this tree's `.venv` the list: each package at its exact version, ready-made packages only, on every PC (today's exception for the 3900X goes); then checks that the `.venv` is at the list (RAT-167 r1: its Python the listed version, every listed package at its listed version, nothing inconsistent) and reports a failed install, a missing or wrong listed package, another Python or an inconsistency as a failure, never as done; **(RAT-167)** a package installed but not on the list is said as a warning and is not a failure; nothing removes it. Running it again brings a tree back to the list |
| `activate_venv`, `deactivate_venv` | act in the calling window, as today; BATs alone (RAT-167 r1: no Python program) |

- **The list** is one plain literal in `install_upgrade_dependencies_into_venv.py`: the exact Python version, and the
  exact version of every package the project and its tests use, with those they bring in. It is the only list. **The
  first list is the short list the owner decided (entry 836): `numpy`, `scipy`, `selenium` and `xlsxwriter`, with
  what they bring in** (and `threadpoolctl` if the kept processor probe is to run from a tree's environment), each
  at the exact version DEV's environment holds when this is built. Nothing is upgraded in order to make it, and the
  rest of today's general list of 39 is not in it (one of those has no ready-made package for this Python, which
  is why the script ended INCOMPLETE on the i5; entry 646). The script's Python program is run by the tree's own
  `.venv` Python (if there is none yet: run `create_venv` first).
- **The dependency script's words stay:** with no word, or with `INSTALL_UPGRADE`, `INSTALL` or `UPGRADE` (today's
  three names for one operation), it brings the tree to the list; `VERIFY` installs nothing and reports whether the
  tree's `.venv` is at the list (RAT-167 r1: as above; an extra package a warning). It still writes its plain record
  of what is installed, where it does today.
- **Others read it as data, never by running the script:** the start of every command (S1 step 5, from the tree's
  own script, a warning per difference, RAT-167 r1: naming the tree's own environment scripts as the remedy); DEV's
  release command (from DEV's own script; it refuses if DEV's environment is not at the list, RAT-167 r1); and the
  receiver (from the arriving software's verified script, S7). **(RAT-167, the owner,
  entry 1036)** A package installed but not on the list is a warning only, in all of them: never a reason for the
  receiver to pause, for the release command to refuse, or for the dependency script or its `VERIFY` to report
  failure. A missing or wrong listed package, or another Python, keeps its consequences (RAT-167 r1: so do an
  inconsistency and a failed install; nothing removes an extra package). The backup and transfer
  folders stay on a local drive (entry 1038). The reading takes the
  literal out of the file's text and checks its form; a script whose list cannot be read so is a fault, named.
- **Upgrading is deliberate:** DEV changes the list, tests, and releases it; a tree gets it when the owner installs
  that release and rebuilds `.venv`. A package change alone causes no recalculation; DEV judges whether it changes the
  science, and a recalculation follows only where it does. Python stays at 3.15.2 until the upgrade scheduled after
  the stock-take (R-036).
- **Nothing installs packages unattended.** Only the owner runs these scripts; (RAT-167 r1) no installer, copy or
  ordinary command makes, fills or deletes a `.venv` by itself. The same versions on every PC do not promise
  identical bits on different processors (accepted).

## 5. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S1 | step 1 reads the settings as section 1 says; step 5 reads the list as section 4 says; a backup makes steps 1 to 3 |
| S3 | the PC's name for each line and the job log; the job's backups as section 3 |
| S7 the receiver | the backup code (its own copy) before a change; the facts of a backup it is given; the list of the arriving software; the six environment files (RAT-167 r1) and the two example files it puts into a paused or fresh tree; it never writes the settings |
| S8 messages, the first install, tests | DEV's settings rewritten from the example; tests: each refusal of section 1; another PC warned; two backups in one second not written over; a backup of a tree whose software differs; a backup's facts read, and unknown where unreadable; the list read without running the script; a package difference warned; an install of packages that does not match reported as a failure |

## 6. Checked against the prior decisions

- Z13, REQ-30, SF-C04: section 1; no tree's folder named; root from the entry point; the role suffix; backup and
  transfer folders outside the tree; the PC written for, warned of and never rewritten; never written by an install or
  a copy.
- REQ-04: workers and spread with today's defaults.
- Z12, REQ-29: section 2; no identity; names carry kind, role, PC, instance word, time; the PC on lines and in the log.
- Z01, REQ-16: section 3; the whole tree less `.venv`, the lock and caches; made even when unhealthy.
- Z03, REQ-18 as amended (RAT-162), SF-C04: section 3; facts from contents and name; unknown never guessed; no
  overwrite, nothing shown incomplete; the owner's ZIPs never touched.
- Z15, REQ-21, entries 930 and 934, R-036, SF-C05: section 4; exact versions everywhere; ready-made only; failure
  never "done"; deliberate upgrades; no recalculation for a package change alone; Python 3.15.2 for now.
- The owner's BAT rule (945; RAT-167 r1: his clarification of 12 December 2026, entries 1043 and 1045, superseding
  the rule recorded in entry 946): two pairs whose Python programs do the work, two BATs alone; the list in the
  dependency script's Python program, read as data.
- REQ-24: DEV's settings rewritten from the example.

## 7. Points for the final cross-check

- **P9.** The PC's name is taken from `COMPUTERNAME`; names that Windows allows but a file name does not are not
  expected on these two PCs, and the code refuses such a name plainly rather than altering it.

END.
