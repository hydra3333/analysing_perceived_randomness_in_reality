# Stock-take: multiprocessing and worker spreading (7 December 2026)

**Written by:** the Claude web chat, on Opus, 7 December 2026, 21:45 (decision log entry 819), at the close of the
work the owner set in entry 790: "installed and working" in DEV, QA and PROD, then the full handovers and a
stock-take. Facts are taken from the decision log, the task files and the owner's consoles kept in `exchange/`;
nothing here is new evidence.

## 1. What was asked, and why

Long research and reporting jobs on one processor core were becoming the project's bottleneck as more methods
arrived. The owner asked for the work to run on several cores (the multiprocessing design, RAT-140 to RAT-142,
4 December), built in six reviewed slices (RAT-149, 5 December) and proved on real data (C05: TASK_T035 to T037,
T039). Watching his Ryzen 9 3900X he then saw Windows put every worker on one chiplet (CCD #0 up to about 99 C at 4
workers, T036), so he held the installs until the workers could be spread over the processor. That became worker
spreading: a standalone probe (entries 745 to 751), the decision of one worker per physical core with 10 workers on
the 3900X and 4 on the i5-4670 (entry 751), the production specification (RAT-154), its build and the manual's words
(RAT-155, RAT-156).

## 2. What was delivered

| Part | Where it stands |
|---|---|
| Multiprocessing build (slices S1 to S6) | RAT-149; passed slice by slice; proof C05 SAME (T035 to T037) |
| Worker spreading (`spread = auto`) | RAT-154; build `b133e8d`, FINAL BUILD PASS (entry 767) |
| Qualification on Windows and real data | T042 (10 placed workers, SAME, reports SAME) and T038 part A (real launchers, own environments, an install) |
| The manual's words | RAT-155 (entry 794); the lock-removal section and pointer RAT-156 (entries 816 to 818) |
| DEV installed | T043: INFRA flag `afde996`; rebuild by the new engine; `RESULT: SAME` (entry 800); 10/auto proved (803) |
| QA installed, full normal run | T044 (entries 806, 807, 810): rebuild at 10 placed workers; normal run added POWERBALL 1594 |
| PROD installed, normal run | T045 (entries 812 to 815): the same; normal run added POWERBALL 1594 |
| Every tree's settings | `workers = 10`, `spread = auto` with the full comments (entries 801, 806, 812); old files kept outside the trees |

## 3. What it gained

| Measure | Before | After | Source |
|---|---|---|---|
| Rebuild of both games by a new engine | 2003 s at 4 workers, unplaced (T035) | 872 s at 10 placed (T042) | entries 771 to 774 |
| Every report with every workbook | 1041 s at 4 (T037); 579 s at 8 unplaced (T039) | 356 s at 10 placed (T042) | entries 771 to 774 |
| A tree's install with its rebuild, reports and backups | (not measured before) | about 19 minutes in QA and in PROD (T044, T045) | entries 806, 812 |
| The hotter chiplet under full load | about 99 C at 4 unplaced (T036, stopped) | 80.5 C logged (T042); 73 C observed (QA); 78.5 C logged, attribution inferred (PROD) | entries 773, 807, 813, 814 |
| The fixed 4 GHz clock | | held throughout (T042; PROD log 3973 to 4004 MHz) | entries 773, 813 |

For scale: DEV's rebuild ran at 2 workers by mistake (its settings lines were missing) and took 50 minutes (entry
799); its science was still SAME, as the build guarantees at any count.

## 4. The trees now (3900X)

- **Fingerprints:** engine `dd4a3727f37d`, updater `69f204cea1c2`, reporting `db980cca4beb` in all three. Launchers:
  QA and PROD `ffc68b25e2b8` (RAT-155's manual); DEV `ac7575b5be0c` (RAT-156's manual), so DEV's INFRA flag is out of
  date by design (option (a), entry 816): the next `Make_Installable.bat INFRA` before any install carries the new
  manual to QA and PROD, with no rebuild on its account.
- **Methods:** 64 a game in 24 families in each tree.
- **Results:** POWERBALL through 1594 in QA and PROD, 1593 in DEV (its next ordinary job fetches 1594); OZLOTTO
  through 1711 in all three. Each tree's second (prevailing) OV-1 series counts from its own first use (the manual,
  section 2).
- **Settings:** 10/auto read from each tree's `ENVIRONMENT.ini`. The old files:
  `E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.DEV_before_T043`, `...QA_before_T044`, `...PROD_before_T045`.
- **Backups:** each install's before-install and after-job ZIPs (entries 800, 806, 812), and the owner's own
  `Backup.bat` in each tree, begun at 20:26 on 7 December (their lines not reported to Claude).

## 5. Open by design, or not proved

- **The i5-4670's final acceptance** (C7) is deferred until PROD runs there; `spread = auto` leaves a single-cache
  processor alone, `workers = 4` is its recommendation.
- **Ctrl+C and a workbook held in Excel** were proof-read by both AIs, not run on the final build (entries 777, 778,
  780); the manual says to press Ctrl+C once and wait, never during Install, Copy or Restore.
- **The split by chiplet** stays UNVERIFIED: Windows gives no die records on the 3900X; 10 workers are 5 and 5 if
  the cache groups pair as AMD builds the part.
- **POWERBALL report-write counts** in the rebuilds differ by tree (DEV 13026, QA 13024, PROD 13022): they count
  physical writes, not reports held; DEV's extra two follow its longer prevailing series; the QA-PROD two are
  unexplained (reports are not science; a read-only comparison only if the owner wants it).
- **PROD's temperature log** is matched to its install by inference (entry 814), accepted by the owner (816).

## 6. Housekeeping the owner may do, when he chooses (his own acts; none is needed)

- Delete the scratch folders under `D:\DELETE_ME\a_p_r_i_r\` (those H-1 v42 section 6 lists, and T038's) and the
  probe folders (`D:\DELETE_ME\probe_3900X_S`, `probe_3900X_C`; on the i5 `D:\DELETE_ME_probe_i5`, `..._C`).
- Delete the three `ENVIRONMENT.ini.*_before_*` files once content with the new settings.
- Keep `E:\SOFTWARE-Win11\powerball\first_system_contract_runs_20261207.zip` (entries 792, 793).
- Prune older tree backups in `T:\a_p_r_i_r_backups\` if space is wanted, keeping the latest few of each tree.

## 7. How the process went (Claude's note)

- **What worked:** owner-run step sheets with every expected line written down, typed one block at a time; the STOP
  discipline (the launcher-fingerprint stop at T043 A2 was a real catch of Claude's error); the reviewer's turns
  sharpening each task before the run; handing over from the record when a reviewer chat ended (twice).
- **Claude's slips, all caught before harm:** the launcher fingerprint covers the manual (entry 797); the DEV
  settings step was not checked before the run (entry 799; QA's and PROD's tasks then read the settings back
  first); a placeholder left in a command (refused harmlessly); three recording scripts that committed before their
  checks had passed (records completed in the next commit; the scripts now stop first).
- **For next time:** read back any hand-written setting with the program's own reader before a job that depends on
  it; keep HWMonitor's CSV for every loaded run, named for the run.

## 8. What comes next (the owner's choice, `doc/ROADMAP.md`)

- The full handovers: H-1 v43 (Claude, with this stock-take); H-2 by the reviewer when the owner asks.
- A fresh Claude chat, at the owner's word (entry 790).
- Then the science, as he chooses: roadmap stage 6 (further methods; E_68's study build on his GO, RAT-127),
  stage 1.5 (his review of the reports), stage 7 (the research itself). Parked: the two-PC and ZIP work (entry 649),
  R-032 (timestamped workbook names).
