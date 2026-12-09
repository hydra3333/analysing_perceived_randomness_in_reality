# Phase C r1 - the owner's real first fill and real catch-up, in the two throwaway trees of TASK_T047

**r1, 9 December 2026.** Written by the Claude web chat, on Opus. **For:** the project owner, who runs every command
himself on the 3900X, in a plain Command Prompt window, **one at a time**, looking at what each printed before typing
the next. **Not a local-runner task:** only the owner runs the results updater (rulebook rule 7(a)). **Authority:**
the consolidated operational test plan, RAT-159 (entry 857), phase C; the reviewer's directions in
`exchange/ChatGPT_TASK_T047_Report_Review_v0_1_20261209.md` and its CONDITIONAL PROCEDURE PASS of r0
(`exchange/ChatGPT_PHASE_C_Owner_Steps_r0_Review_v0_1_20261209.md`, commit `a96af315`); TASK_T047 PASSED (entries
873, 874). **Needs the reviewer's PASS of r1, then the owner's GO.**

**What r1 changes (the reviewer's C-B01 to C-C02):** P now checks the exact files used (the programs by their Git
blobs, DEV's commit, and C_behind's two pairs by their full SHA-256s) before either real run, each with an `EXIT`
line; the check program puts every results file to the reader's own whole-file check and checks the ledgers' grab
and backup files by SHA-256; the expected numbers are for 9 December and say what to do on another day; a warning
count above 0 is a PAUSE, apart from a STOP; the stop and shutdown words are the owner's.

**What it does.** The updater of the RAT-158 build has never fetched for real. Here it does, twice, in the two
throwaway trees TASK_T047 made under `D:\DELETE_ME\a_p_r_i_r\T047\`, from Lotterywest-GOV alone, as the owner's own
tool:

- **C1, a first fill** in `C_empty\c_DEV` (no results, no sign of an earlier history): each game is fetched from its
  first draw (POWERBALL 1144 of 19 April 2018; OZLOTTO 1474 of 17 May 2022). This alone shows that the website still
  serves the whole history.
- **C2, a catch-up** in `C_behind\c_DEV` (each game's real accepted results cut before 1 June 2026, with a one-line
  test ledger): the last accepted draw (POWERBALL 1567 of 28 May 2026, OZLOTTO 1684 of 26 May) lies before the
  usual window, so each game is fetched from it.
- **C3, the check:** `exchange/CLAUDE_WEB_TOOLS/phaseC/phase_c_check.py after` shows that each results file is a
  whole file of its game; that the two trees' results files are the same, byte for byte; that each ledger is what
  the updater should have written (one INIT line after the first fill; the test line unchanged and then one UPDATE
  line after the catch-up, whose backup is the cut), with its grab and backup files there by their SHA-256s; that
  the catch-up kept the cut byte for byte; and that PROD's results file has the same lines over every draw both hold.
  It reads only, and prints counts, draw numbers, dates and SHA-256s. It is a check of the evidence of these two
  runs, not an independent audit of every field of every draw (the updater checks each draw itself).

**What it does not do.** No program of this sheet writes in DEV, QA or PROD; the one write outside the two throwaway
trees is P1's `git pull`, into the repository, which is checked before anything else runs. PROD's two pairs are only
read, at C3. No research job, no report, no install. The two trees stay where they are afterwards. **Python stays
3.15.2** (R-036, entry 877).

**When.** **C1 and C2 on the same day, 9 December 2026 as planned**, a day without a draw (not a Tuesday, Oz Lotto;
not a Thursday, Powerball). The search counts and draws below are worked out for 9 December. **On another day,** ask
Claude first to refresh them (and to confirm that the cut is still before the usual window) before the GO. The PC's
date is never changed. **From P0 to C3, nothing else of the project runs** (no job, report or updater in DEV, QA or
PROD), and one tree at a time (never both updaters at once). About 15 to 25 minutes in all.

**STOP.** If anything is printed that is not as written here (above all `REFUSED`, `STOP`, `VERIFY FAIL`, `FILE
ERROR`, `[MASTER] WARNING` (a leftover of an interrupted update), `RESULTS UPDATER - END - it did not finish`, a
line ending `: NO`, or an `EXIT` other than the one written): run nothing further, change nothing (no file, no lock,
nothing deleted), and paste the lines to Claude. Nothing is run again in either tree without Claude's and the
reviewer's word and the owner's own; the updater is never simply rerun.

**PAUSE (a warning count above 0).** If C1 or C2 says `warnings <n>` with `<n>` above 0 for a game, its
`[MASTER]   warning: ...` lines name the draws whose dates look unusual; the run still finishes, and every game it
completed stands. Do not go on (not to C2, not to C3) and do not run anything again: paste the lines, and both AIs
look first. C3 may then be run, by agreement, as read-only evidence.

**Stopping the PC.** The owner may stop or shut down his PC at any moment, by his own act; nothing here asks for
Ctrl+C or stands in the way of an emergency shutdown. Any stop is a STOP of phase C.

**Keep the evidence.** Keep the whole console, warnings and the last lock lines included: after each part, select
everything in the window and paste it into a text file `D:\DELETE_ME\a_p_r_i_r\T047\kept\phase_C_console.txt`
(and into the chat with Claude at the end).

## P - preflight

P0. **First:** today is the planned day and not a draw day; nothing of the project is running, and nothing will be
    started elsewhere until C3 is done; Chrome is installed as for PROD's own runs (the updater drives it, hidden).

P1. Open a plain Command Prompt (no environment active). Go to the repository and bring it up to date:

        cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality
        git pull --ff-only
        echo EXIT %ERRORLEVEL%

    Expected: the pull succeeds; `EXIT 0`.

P2. The exact files used, and that nothing of them is changed on the PC:

        git status --short -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox exchange/CLAUDE_WEB_TOOLS/phaseC
        git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T047_gate.py
        git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
        git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/phaseC/phase_c_check.py
        git log -1 --format=%H -- a_p_r_i_r_DEV

    Expected: nothing from `git status`; then, in order, `1df05728a3fe5f39a9010a6ad4a49ac4a9356c58` (TASK_T047's
    program, r2), `cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (its helper),
    `d44a7299e313b78f7fa3c8764ba7e8f02ddcc7b4` (this sheet's check program, as the reviewer read it) and
    `14bfffffdc347361dab6af91c64ce9a090227033` (DEV's software, which the two trees hold).
    Any other value: STOP (for review; it does not by itself mean anything is wrong).

P3. Name the three programs used below (these lines only set names; they print nothing), and go to the evidence
    folder:

        set "PY=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe"
        set "GATE=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py"
        set "CHECK=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\phaseC\phase_c_check.py"
        cd /d D:\DELETE_ME\a_p_r_i_r\T047\kept

    (`PY` is DEV's Python, used as an interpreter only; nothing of DEV is run.)

P4. The two trees are as TASK_T047 left them. Type each line, then `echo EXIT %ERRORLEVEL%` after it:

        "%PY%" -I -B "%GATE%" identity D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV
        "%PY%" -I -B "%GATE%" identity D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV
        "%PY%" -I -B "%GATE%" settings D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV DEV
        "%PY%" -I -B "%GATE%" settings D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV DEV
        "%PY%" -I -B "%GATE%" fresh D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV
        "%PY%" -I -B "%GATE%" fresh D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV --results
        "%PY%" -I -B "%GATE%" pairs D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV
        "%PY%" -I -B "%CHECK%" preflight D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV

    Expected, in order, each followed by `EXIT 0`: `IDENTITY: PASS` twice (each after four lines `... (as
    expected)`, the launchers `107a2541816a...`); `SETTINGS CHECK: PASS` twice; `FRESH CHECK: PASS` twice;
    `POWERBALL: accepted (version 1, draws 1144 to 1567, 424 draws, ...)`, `OZLOTTO: accepted (version 1, draws
    1474 to 1684, 211 draws, ...)` and `PAIRS: AS EXPECTED`; then four lines ending `byte for byte (SHA-256 ...): yes`
    (each game's cut results file and test ledger, against TASK_T047's full SHA-256s) and `PREFLIGHT: PASS`.

P5. Each tree's own Python is there and is 3.15.2:

        D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV\.venv\Scripts\python.exe --version
        D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV\.venv\Scripts\python.exe --version

    Expected: `Python 3.15.2` twice.

## C1 - the first fill, in C_empty

C1.1. Go to the tree and check where you are:

        cd /d D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV
        cd

    Expected: `D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV`.

C1.2. **The first fill** (the owner's own run of the updater; about 10 to 20 minutes):

        Run_Results_Updater.bat
        echo EXIT %ERRORLEVEL%

    Expected (for 9 December):
    - `RESULTS UPDATER - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV`;
    - `[MASTER] POWERBALL: FIRST FILL: this tree holds no results; fetching from draw 1144 (2018-04-19) in 10
      searches`, then ten lines `[MASTER] POWERBALL: search <n> of 10: <date> to <date>`;
    - `[MASTER] POWERBALL: FIRST FILL done: draws 1144..<last> (<count> draws), no earlier results to compare,
      warnings 0`, where `<last>` is the newest draw the site shows and `<count>` is `<last>` - 1143 (PROD's own runs
      suggest 1594 on 9 December; that is not checked here); `[MASTER]   results file SHA-256: <64 hexadecimal
      characters>` (note it: C3 prints it again); `[MASTER]   grab kept: <file name>`;
    - the same for OZLOTTO: `... fetching from draw 1474 (2022-05-17) in 5 searches`, five search lines, `... FIRST
      FILL done: draws 1474..<last> (<count> draws) ..., warnings 0` (`<count>` = `<last>` - 1473), its SHA-256
      and grab;
    - `RESULTS UPDATER - END - done.`; `EXIT 0`.

    **Warnings expected: 0 for each game.** Above 0: the PAUSE above.

## C2 - the catch-up, in C_behind

C2.1. Go to the tree and check where you are:

        cd /d D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV
        cd

    Expected: `D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV`.

C2.2. **The catch-up** (the owner's own run of the updater; a few minutes):

        Run_Results_Updater.bat
        echo EXIT %ERRORLEVEL%

    Expected (for 9 December):
    - `RESULTS UPDATER - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV`;
    - `[MASTER] POWERBALL: CATCH-UP: the last accepted draw, 1567 (2026-05-28), is before the usual window;
      fetching from it in 1 search`; `[MASTER] POWERBALL: search 1 of 1: 2026-05-27 to <today>`;
    - `[MASTER] POWERBALL: checked 1 overlapping draws (all matched), added <n> (1568..<last>), warnings 0`, **the
      same `<last>` as C1** and `<n>` = `<last>` - 1567; `[MASTER]   grab kept: <file name>; backup: <file name>`;
    - the same for OZLOTTO: `... the last accepted draw, 1684 (2026-05-26), ... in 1 search`, `search 1 of 1:
      2026-05-25 to <today>`, `checked 1 overlapping draws (all matched), added <n> (1685..<last>), warnings 0`,
      **the same `<last>` as C1**; its grab and backup;
    - `RESULTS UPDATER - END - done.`; `EXIT 0`.

    **Warnings expected: 0 for each game.** Above 0: the PAUSE above. **A `<last>` different from C1's** (a draw
    published between the two runs): STOP, for review; nothing is rerun, and the plan's comparison of the draws in
    common is then the owner's choice, not an automatic SAME.

## C3 - the check, and the locks

C3.1. Back in the evidence folder, the check (it reads the two trees and PROD's two pairs; it writes nothing):

        cd /d D:\DELETE_ME\a_p_r_i_r\T047\kept
        "%PY%" -I -B "%CHECK%" after D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV G:\a_p_r_i_r_PROD
        echo EXIT %ERRORLEVEL%

    Expected, for each game: for the first fill, the catch-up and PROD, `... results file is a whole file of the
    game ...: yes`, for the first two `... ends every line with CRLF: yes`, a line with its draws, ledger version and
    SHA-256 (the first fill's SHA-256 that of C1.2), and `... pair is accepted ...: yes`; then every following line
    ending `: yes` (the first fill's ledger, note and grab; the catch-up's two ledger lines, note, backup, grab and
    kept cut; the two files the same); `PROD holds draws ...; ... draws in common, 0 of them with a different line`
    and its `: yes`; and, if PROD's last draw is the first fill's, `... the two results files are the same, byte for
    byte: yes` (if PROD has not yet fetched the newest draw, a line says the whole files are not compared: not a
    STOP). Then **`PHASE C CHECK: PASS`** and `EXIT 0`.

C3.2. Neither tree holds a lock:

        if exist D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV\records\TREE.lock (echo EMPTY LOCK PRESENT) else (echo EMPTY NO LOCK)
        if exist D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV\records\TREE.lock (echo BEHIND LOCK PRESENT) else (echo BEHIND NO LOCK)

    Expected: `EMPTY NO LOCK`, `BEHIND NO LOCK`.

**Then:** save the whole console to `phase_C_console.txt` in the evidence folder and paste it to Claude. Leave both
trees as they are (phase D, self-repair, may use them). Phase B, the installs, follows on its own reviewed steps and
the owner's GO.
