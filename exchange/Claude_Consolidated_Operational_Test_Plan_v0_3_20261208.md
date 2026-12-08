# The consolidated operational test plan (v0.3, draft for the reviewer)

8 December 2026, 18:31. Written by the Claude web chat on Opus 5.5, as the owner asked (decision log entries 842,
844 and 849; reminder R-033) and in the structure the reviewer proposed (its build review `53a5e5de` section 4, its
consultation response `12865c90` section 6, its focused recheck `2e4f8c04` section 3). **A draft for the reviewer:
the two AIs agree it before it goes to the owner. It authorises no run, install or PC work: each executable step
needs the owner's own GO, and each task file is reviewed first.**

**v0.2 (the owner's question, 18:29, before v0.1 was sent to the reviewer):** phase C, the owner's real updater runs
in throwaway trees, now comes **before** phase B, the installs, and also shows the **catch-up** for real (F6), in a
second throwaway tree that holds the real results cut off before June 2026. The local runner prepares both trees in
phase A; it never runs the updater. Changed: the rows F5, F6 and F7; sections 3 (A4 added; C rewritten and moved
before B) and 4. v0.1 (`exchange/`, commit `3eabb10f`) was not sent to the reviewer.

**v0.3 (the owner, 18:32, before v0.2 was sent):** "item 5:e is a joint review with turns. item 4:d includes
installs of it." So phase E, the consolidation and gap review, is made by both AIs together, in turns in a shared
document, before it goes to him; and phase D, self-repair, is complete only when it is installed in DEV, QA and
PROD. Changed: section 3, phases D and E. v0.2 (commit `ca63e84f`) was not sent to the reviewer.

What it is for: one living list of every function of the system the owner relies on, in use or agreed, each marked
by what its evidence is today and what, if anything, must still be shown, and the order in which that is done. It
reuses earlier evidence wherever the code it rests on has not changed since; nothing is tested again only to fill a
row. It is kept up to date as the work goes on, the ZIP work included when it resumes.

## 1. The marks

| Mark | Meaning |
|---|---|
| Q | qualified: shown to work on Windows or in real use, and the code it rests on has not changed since |
| R | regression: it worked, but code it rests on has changed since it was last shown on Windows (RAT-157, or earlier) |
| N | new: RAT-157 (RAT-158) added it; shown so far only by the suite in the cloud |
| M | mandatory and still to be specified and built (self-repair, R-034) |
| U | requirements not settled (the ZIP work, parked); listed so that it is not lost, not designed here |

What RAT-157 changed, so what is regression for it (fingerprints of RAT-158: the engine `0938c84ea0ed`, the
updater `b8c1c4a1f929`, the launchers `7ec1774e2bdf`; the reporting part `db980cca4beb` unchanged): the updater (a
first fill, a catch-up, the checks of coverage, the state of a game, the path checks); the engine's reader (one
check of the ledger's last line, which the job, the reports, the checked copy, retirement and the comparison tool
all go through); the master file of game definitions (read by every program at start); the research job (when the
science identity is removed); the command program (a plain refusal of a faulty master file); the method template's
test tool; the manual. No method changed.

## 2. The functions

| # | Function | Mark | Evidence today | What is still to be shown, and where |
|---|---|---|---|---|
| F1 | The whole test suite, on Windows | R | 1207 tests, 1232 s, TASK_T042 (7 Dec); 1253 tests OK in the cloud on RAT-158's bytes (entry 850) | phase A, T046: the suite timed on Windows; the manual's count and time then set from it |
| F2 | The research job, `Run_Research.bat --no-update`: a rebuild after an engine change, at 10 placed workers | R | T042, T043 to T045 (real installs, 7 Dec); SAME against the backup before (entry 800) | phase A: on a scratch copy of DEV's real data, the rebuild made, then SAME against the copy as it was (MADE_LATER allowed); phase B: each install |
| F3 | The research job with the updater (the weekly run) | R | PROD after every draw since 25 Oct (updater 0.3; ledgers, entry 838) | phase B: the owner's first normal run after each install: `checked N overlapping draws (all matched)`, the ledger's new line from updater 0.4. Only the owner runs it |
| F4 | `Run_Results_Updater.bat` started by itself | R | owner's use (entries 399, 640) | phase B, only if the owner uses it; same acceptance as F3 |
| F5 | A first fill of an empty tree from the official site | N | the suite (invented pages); no real fill yet | phase C, before the installs: the owner's real first fill, in a throwaway tree the runner prepares in A4 |
| F6 | A catch-up of a tree more than five months behind | N | the suite only | phase C, before the installs: the owner's real catch-up, in a second throwaway tree holding the real results cut off before June 2026, which the runner prepares in A4 (no real tree is that far behind, and the PC's date is never changed) |
| F7 | The refusals: a tree that has lost its results; a results file without its ledger or the reverse; a link, a junction or an unreadable folder | N | the suite (planted faults, entries 843 and 850) | phase C, optional: after the fill, the owner moves a throwaway tree's results file aside and runs the updater again; it must stop before any search. Replaced by self-repair in phase D |
| F8 | One check of what is accepted: the job, the reports, the checked copy, retirement and the comparison tool refuse a ledger line cut short | N | the suite; all six real pairs pass it (entries 847 and 850) | phase A: every command of phases A and A2 reads DEV's real ledgers through it on Windows |
| F9 | The master file of game definitions, and the plain refusal of a faulty one | N | the suite (14 tests, planted faults) | phase A: every program loads it. The refusal stays the suite's: the runner's rulebook allows no planted refusal of that kind |
| F10 | `Run_Reports.bat` | R | real, 7 Dec; T039 (every report made again, compared) | phase A: the reports made on the scratch copy and compared with DEV's as T039 compared them; phase B: each install |
| F11 | `Make_Installable.bat`, `Install.bat` and its `--show` | Q | T038 (Windows scratch, 7 Dec); the real installs T044, T045 | used in phase B; nothing more |
| F12 | `Create_Tree.bat` | Q | T038 (7 Dec) | used in phase A2 only to make a scratch QA tree |
| F13 | `Backup.bat`, and the backups each command makes before and after | Q | every install of 7 Dec (`BACKUP CHECK: OK`) | none |
| F14 | `Restore.bat` | R | T030 only (27 Nov, scratch); never used for real; its code changed since (reporting S1, multiprocessing S2, S6) | phase A2: rehearsed in scratch trees; refusals of a tree set aside |
| F15 | `Retire.bat`, and the job's applying of a retirement | R | T030 only; its code changed since, and it now reads the results through F8 | phase A2 |
| F16 | `Copy_From_PROD.bat` software, data and both | R | real on 3 Dec (entry 647, on the owner's word); T030; its code changed since, and it now reads PROD's results through F8 | phase A2 |
| F17 | `Who_Uses.bat` | Q | T030; reads only; the suite | none (one line in A2 at no cost) |
| F18 | `compare_science_with_backup.py` | R | the real installs (entries 800, 806, 812) | it is phase A's tool, and phase B's |
| F19 | Worker processes and their spreading | Q | T042; the installs of 7 Dec | none: unchanged by RAT-157; in use in A and B |
| F20 | Ctrl+C and the job's stop | Q | T034 | none (the owner's earlier decision: no live Ctrl+C test) |
| F21 | The environment scripts `create_venv.bat`, `install_upgrade_dependencies_into_venv.bat` | Q now; U for ZIP | T038; the three real trees | none now; the owner's ZIP decision Q4 (a short package list, one installer, ready-made packages only) changes them later (E) |
| F22 | A new or changed method: the template, `diagnose.py` | R | E_45 to E_61 made with it; its test tool changed in RAT-158 (an invented ledger of the real form) | phase A2: `diagnose.py` run once on an installed method in the scratch DEV tree |
| F23 | `IN_PLACE_SINCE` and retirement boundaries kept across an install | Q | the installs of 7 Dec; no method's fingerprint changes in RAT-157 | checked in phase B: SAME reports `missing 0, changed 0` for every method |
| F24 | The manual's procedure "How to manually remove a lock" | not yet shown | written and ratified (RAT-156); never tried | phase A2: a stale lock planted in a scratch tree; the job refuses; the manual's steps followed; the job then runs |
| F25 | The manual's procedure "When the results updater says the results files do not agree" | R (words new in RAT-158) | its remedies are F14 and F16 | phase A2 shows the remedies; the owner reads the section once before phase B |
| F26 | The owner's full-project backup (USB) and its restore | Q for the making (entry 581); restore never tried | | outside this plan unless the owner asks |
| F27 | Self-repair of the accepted results | M | the principle settled (entries 848, 849, 851) | phase D |
| F28 | The ZIP functions and the i5-4670's own PROD | U | requirements discussion, parked (entries 821 to 836) | phase E |

## 3. The order of the work

Each phase begins only on the owner's GO, with a task file reviewed by the reviewer first. A STOP is a STOP.
**The order is A, C, B, D, E, F:** the owner's real updater runs (C) come before the installs (B), so that whether
today's site still shows the whole history, and whether the new updater reads today's pages, are known before any
real tree is given the new software. C needs no real tree installed: its trees carry DEV's committed software.

### Phase A: the Windows qualification, TASK_T046 (and T047), the local runner, scratch only (`D:\DELETE_ME`)

- **A1. The suite, timed** (F1), in a scratch DEV tree with its own Python, `TMP` and `TEMP` inside the task's folder.
  Pass: every test OK, the four Windows-only tests run (not skipped).
- **A2. Same input, same science** (F2, F8, F9, F10, F18): a scratch DEV tree from DEV's committed software, with
  DEV's real `source_data`, `results\research` and job log copied in by reading (rulebook 2A item 3); a backup of it
  as copied; `Run_Research.bat --no-update` at 10 placed workers (the engine changed, so `REBUILD: everything`);
  `compare_science_with_backup.py` against that backup: `RESULT: SAME`, with MADE_LATER allowed; `Run_Reports.bat`,
  its report files compared with the copied ones as T039 did. No updater, no website.
- **A3. The tree commands** (F12, F14, F15, F16, F17, F22, F24, F25), in the same task or a second one (TASK_T047;
  question 1 below), on the same scratch trees: `Make_Installable.bat ALL INFRA`; `Create_Tree.bat QA` and its own
  Python; `Copy_From_PROD.bat` data, software and both (the scratch DEV standing in for PROD, as T030 did);
  `Retire.bat` of one method, then the job; `Backup.bat`; `Restore.bat` and the refusals in the tree set aside;
  `Who_Uses.bat`; `diagnose.py` once; the stale-lock procedure. The two kinds of planted refusal the rulebook allows,
  and no others.
- **A4. The two throwaway trees for phase C** (the runner prepares; it never runs the updater): under
  `D:\DELETE_ME`, each from DEV's committed software with its own settings file (every path under `D:\DELETE_ME`)
  and its own Python environment. **Tree C-EMPTY** holds no results and no research. **Tree C-BEHIND** holds the
  real results of both games copied from DEV by reading and cut off at the last draw dated before 1 June 2026,
  each with a ledger of one INIT line (the 17 columns, CRLF) that names the cut file, written by a plain script of
  the task (not the updater's code); the task then shows, with the engine's reader, that each cut pair is accepted.
  Pass: both trees made; no updater run; the reader accepts C-BEHIND's pairs.
- Cost: about 25 minutes for A1, 40 for A2 (two Python environments, the rebuild, the reports), 40 for A3, 20 for
  A4 (two Python environments).
- Recovery: nothing outside `D:\DELETE_ME` is touched; a STOP leaves the folder as it is for the reviewer.

### Phase C: the owner's real updater runs, in the throwaway trees (before phase B)

- **Only the owner runs the updater**; the runner never does. Owner's steps in a task file, as for T043 to T045.
- **C1. The first fill (F5):** `Run_Results_Updater.bat` in C-EMPTY. Pass: `FIRST FILL` for both games (Powerball
  about 10 searches, Oz Lotto about 5); each `FIRST FILL done` line; the printed SHA-256s noted.
- **C2. The catch-up (F6):** `Run_Results_Updater.bat` in C-BEHIND, straight after C1. Pass: `CATCH-UP` for both
  games, searching from the cut-off draw (about 2 searches each); every overlapping draw matched; the missing draws
  added. **C-BEHIND's results files are then byte for byte C-EMPTY's** (both hold the same last draw), and so a real
  catch-up and a real first fill agree.
- **C3. Against PROD:** each file's SHA-256 equals the `master_sha256` of PROD's ledger for the same last draw (the
  manual's section 1 check); if PROD's last draw differs that day, the draws the files share are compared instead.
- **C4, optional (F7):** a throwaway tree's results file moved aside, the updater run again: it must stop before any
  search, and change nothing.
- If the site no longer shows the whole history, C1 STOPs and says so; nothing is accepted and nothing is worked
  around. That changes phases D and F (both rest on fetching the whole history), and it goes to the owner before
  any install.
- Recovery: none needed; the throwaway trees are deleted afterwards.

### Phase B: the installs (the owner; task files of owner's steps, as T043 to T045), after phase C

- Between two draws; DEV, then QA, then PROD, each on its own GO, as on 7 December.
- Each tree: preflight (no lock, the right folder, Git clean in DEV); the backup before; `Install.bat <tree>` (DEV:
  `Make_Installable.bat ALL INFRA` and DEV's own job, as T043); `REBUILD: everything`; 10 of 10 workers VERIFIED;
  `The job finished.`; `compare_science_with_backup.py` against the backup before: `RESULT: SAME`, MADE_LATER allowed;
  `Run_Reports.bat`: made and current; no lock left.
- Then, by the owner, the first normal `Run_Research.bat` with the updater (F3): every overlapping draw matched; the
  new ledger line written by updater 0.4; the reports.
- Also looked at: the two extra Powerball report files QA had against PROD after the last installs (entry 812), not
  yet explained (reports only; not science).
- Recovery: `Restore.bat <tree> <its backup before the install>`; PROD is installed last, so a fault found in DEV or
  QA never reaches it.

### Phase D: self-repair, MANDATORY (R-034)

- Its own focused specification, on Fable, after phases C and B; the reviewer's review; the owner's ratification;
  the build; the suite; the owner's exercises of the repairs in a throwaway tree with planted damage (the runner may
  not run the updater); **its installs in DEV, QA and PROD, as phase B: phase D is complete only when self-repair is
  installed in all three (the owner, 18:32).** It replaces F7's refusals with recovery under the owner's
  principle (entry 848): proved restoration and a baseline established again told apart by numbered warnings, no
  known accepted draw silently replaced, establishment and retirement boundaries kept.
- Its rows are added to section 2 when its specification is ratified.

### Phase E: the consolidation and gap review, MANDATORY (the owner's directions, entries 853 and 855)

- **After phases C, B and D are complete and qualified, self-repair installed in all three trees**, both AIs make a
  consolidation and gap review **together, in turns in one shared document** (the turns of entry 558): what was
  achieved against the aims, decisions and agreements of the recent discussions; omissions, shortcomings, unintended
  consequences, remaining limitations and chances to simplify; and how far the owner's "it just works" aim is met,
  subject to scientific correctness and reliability.
- **The reviewer opens it with its own independent review** (the owner's direction of entry 853 named it to make
  that review); Claude answers in the next turn; the turns go on until both agree, or set out plainly where they
  do not.
- It goes to the owner with its findings and recommendations. **It gives no authority for further work:** each
  recommendation is the owner's to take up or not.

### Phase F: the ZIP work and the i5-4670's own PROD (parked; U)

- Not designed here. When it resumes (Claude's turn 8 of the ZIP log), its rows are added: the bundle and its
  checks; a fresh no-data install on the i5 (a first fill, F5, and the time of a whole rebuild there); the Python
  environment made again on another PC; a second, independent PROD; releases kept apart from backups and data; the
  short project package list and the one installer (the owner's Q4); and only what is agreed.

## 4. Questions for the owner (after the two AIs agree the plan)

1. **Phase A as one task or two?** Recommended: two (T046 = A1 and A2; T047 = A3 and A4). Each is then short
   enough to read whole, and a STOP in the tree commands does not hold up the proof of the science.
2. **The stale-lock rehearsal (F24) in A3?** Recommended: yes. It is cheap, and the procedure has never been tried.
3. **The refusal check after the updater runs (F7, C4)?** Recommended: yes. One more command, the only real
   Windows showing of the guard before self-repair replaces it.
4. **The small wording corrections before phase A?** Entry 851's two editorial notes (the updater's lost-history
   message; "none of them accepts" narrowed to the ledger check) and the example settings file's comment behind
   RAT-155 (M65-03, entry 801). Recommended: yes, one wording-only commit, read by the reviewer with this plan, so
   that what is qualified and installed is final. The updater's fingerprint and the launchers' change; the engine's
   does not; no extra recalculation.
5. **The full-project USB backup's restore (F26)?** Recommended: outside this plan.
6. **Phase C before phase B (v0.2)?** Recommended: yes (section 3). The owner's real updater runs then come from
   DEV's committed software in throwaway trees, a few days before the installs at most.

## 5. Not in this plan

Any change to the science; any test made only to fill a row; any contact with the website by either AI or the
runner; the retired first system and its sealed Mode H records (of no interest to the design, the owner, entry 849).

END.
