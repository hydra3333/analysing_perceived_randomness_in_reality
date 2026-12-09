# Phase C r0 - the owner's real first fill and real catch-up, in the two throwaway trees of TASK_T047

**r0, 9 December 2026.** Written by the Claude web chat, on Opus. **For:** the project owner, who runs every command
himself on the 3900X, in a plain Command Prompt window, **one at a time**, looking at what each printed before typing
the next. **Not a local-runner task:** only the owner runs the results updater (rulebook rule 7(a)). **Authority:**
the consolidated operational test plan, RAT-159 (entry 857), phase C; the reviewer's direction for phase C in
`exchange/ChatGPT_TASK_T047_Report_Review_v0_1_20261209.md`; TASK_T047 PASSED (entries 873, 874). **Needs the
reviewer's PASS of this sheet, then the owner's GO.**

**What it does.** The updater of the RAT-158 build has never fetched for real. Here it does, twice, in the two
throwaway trees TASK_T047 made under `D:\DELETE_ME\a_p_r_i_r\T047\`, from Lotterywest-GOV alone, as the owner's own
tool:

- **C1, a first fill** in `C_empty\c_DEV` (no results, no sign of an earlier history): each game is fetched from its
  first draw (POWERBALL 1144 of 19 April 2018, in 10 searches; OZLOTTO 1474 of 17 May 2022, in 5). This alone shows
  that the website still serves the whole history.
- **C2, a catch-up** in `C_behind\c_DEV` (each game's real accepted results cut before 1 June 2026, with a one-line
  test ledger): the last accepted draw (POWERBALL 1567 of 28 May 2026, OZLOTTO 1684 of 26 May) lies before the
  usual window (from 1 July 2026 on 9 December), so each game is fetched from it, in one search each.
- **C3, the check:** `exchange/CLAUDE_WEB_TOOLS/phaseC/phase_c_check.py` shows that the two trees' results files are
  the same, byte for byte; that each ledger is what the updater should have written (one INIT line after the first
  fill; the test line unchanged and then one UPDATE line after the catch-up, whose backup is the cut itself); that
  the catch-up kept the cut byte for byte; and that PROD's results file has the same lines over every draw both
  hold. It reads only, and prints counts, draw numbers, dates and SHA-256s.

**What it does not do.** Nothing is written in DEV, QA or PROD; PROD's two results files are only read, at C3. No
research job, no report, no install. The two trees stay where they are afterwards. **Python stays 3.15.2** (the two
trees' environments were built from it; R-036, entry 877).

**When.** On a day without a draw (not a Tuesday, Oz Lotto; not a Thursday, Powerball), not while PROD's own job
runs, and one tree at a time (never both updaters at once). About 15 to 25 minutes in all, most of it C1's 15
searches with their pauses.

**STOP.** If anything is printed that is not as written here, above all a line with `REFUSED`, `STOP`, `VERIFY FAIL`,
`FILE ERROR` or `[MASTER] WARNING` (a leftover of an interrupted update), or `RESULTS UPDATER - END - it did not
finish`, or an exit code other than the one written: run nothing further, change nothing (no file, no lock, nothing
deleted), and paste the lines to Claude. The updater is never run again in either tree without Claude's and the
reviewer's word and the owner's own. Never press Ctrl+C while the updater runs; if the PC must stop, a Start-menu
shutdown, and that is a STOP too.

**Keep the evidence.** After each step, select everything in the window and paste it into the chat with Claude (or
into a text file under `D:\DELETE_ME\a_p_r_i_r\T047\kept\`, named `phase_C_console.txt`).

## P - preflight

P0. **First:** today is not a draw day; nothing of the project is running (DEV, QA, PROD, or either throwaway tree);
    Chrome is installed as for PROD's own runs (the updater drives it, hidden).

P1. Open a plain Command Prompt (no environment active). Go to the repository and bring it up to date:

        cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality
        git pull --ff-only
        git log -1 --format=%h -- exchange/CLAUDE_WEB_TOOLS/phaseC/phase_c_check.py

    Expected: the pull succeeds; the last line is `b918d83e` (the commit the reviewer read).

P2. Name the three programs used below (these lines only set names; they print nothing):

        set "PY=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe"
        set "GATE=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py"
        set "CHECK=E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\phaseC\phase_c_check.py"
        cd /d D:\DELETE_ME\a_p_r_i_r\T047\kept

    (`PY` is DEV's Python, used as an interpreter only; nothing of DEV is run.)

P3. The two trees are as TASK_T047 left them (its own reviewed checks, which only read):

        "%PY%" -I -B "%GATE%" identity D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV
        "%PY%" -I -B "%GATE%" identity D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV
        "%PY%" -I -B "%GATE%" settings D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV DEV
        "%PY%" -I -B "%GATE%" settings D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV DEV
        "%PY%" -I -B "%GATE%" fresh D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV
        "%PY%" -I -B "%GATE%" fresh D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV --results
        "%PY%" -I -B "%GATE%" pairs D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV

    Expected, in order: `IDENTITY: PASS` twice (each after four lines `... (as expected)`, the launchers
    `107a2541816a...`); `SETTINGS CHECK: PASS` twice; `FRESH CHECK: PASS` twice; then `POWERBALL: accepted (version
    1, draws 1144 to 1567, 424 draws, SHA-256 0ab708c6857b...)`, `OZLOTTO: accepted (version 1, draws 1474 to 1684,
    211 draws, SHA-256 e2a044e009d0...)` and `PAIRS: AS EXPECTED`.

P4. Each tree's own Python is there and is 3.15.2:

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

    Expected:
    - `RESULTS UPDATER - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV`;
    - `[MASTER] POWERBALL: FIRST FILL: this tree holds no results; fetching from draw 1144 (2018-04-19) in 10
      searches`, then ten lines `[MASTER] POWERBALL: search <n> of 10: <date> to <date>`;
    - `[MASTER] POWERBALL: FIRST FILL done: draws 1144..<last> (<count> draws), no earlier results to compare,
      warnings 0`, where `<last>` is the newest Powerball draw (1594 on 9 December) and `<count>` is `<last>` - 1143;
      `[MASTER]   results file SHA-256: <64 hexadecimal characters>`; `[MASTER]   grab kept: <file name>`;
    - the same for OZLOTTO: `... fetching from draw 1474 (2022-05-17) in 5 searches`, five search lines,
      `... FIRST FILL done: draws 1474..<last> (<count> draws) ...` (`<last>` the newest Oz Lotto draw, 1712 if it
      was drawn on 8 December; `<count>` = `<last>` - 1473), its SHA-256 and grab;
    - `RESULTS UPDATER - END - done.`; `EXIT 0`.

    If a game says `warnings <n>` with `<n>` above 0, its `[MASTER]   warning: ...` lines say which draw's date
    looks unusual; the run still finishes and writes its files. Paste them, and do not go on to C2 until Claude and
    the reviewer have looked.

## C2 - the catch-up, in C_behind

C2.1. Go to the tree and check where you are:

        cd /d D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV
        cd

    Expected: `D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV`.

C2.2. **The catch-up** (the owner's own run of the updater; a few minutes):

        Run_Results_Updater.bat
        echo EXIT %ERRORLEVEL%

    Expected:
    - `RESULTS UPDATER - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV`;
    - `[MASTER] POWERBALL: CATCH-UP: the last accepted draw, 1567 (2026-05-28), is before the usual window;
      fetching from it in 1 search`; `[MASTER] POWERBALL: search 1 of 1: 2026-05-27 to <today>`;
    - `[MASTER] POWERBALL: checked 1 overlapping draws (all matched), added <n> (1568..<last>), warnings 0`, the
      same `<last>` as C1 and `<n>` = `<last>` - 1567; `[MASTER]   grab kept: <file name>; backup: <file name>`;
    - the same for OZLOTTO: `... the last accepted draw, 1684 (2026-05-26), ... in 1 search`, `search 1 of 1:
      2026-05-25 to <today>`, `checked 1 overlapping draws (all matched), added <n> (1685..<last>), warnings 0`,
      the same `<last>` as C1; its grab and backup;
    - `RESULTS UPDATER - END - done.`; `EXIT 0`.

## C3 - the check

C3.1. Back in the folder for the evidence, the check (it reads PROD's two results files and ledgers; it writes
nothing anywhere):

        cd /d D:\DELETE_ME\a_p_r_i_r\T047\kept
        "%PY%" -I -B "%CHECK%" D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV G:\a_p_r_i_r_PROD
        echo EXIT %ERRORLEVEL%

    Expected, for each game: the three pairs (first fill, catch-up, PROD) each with its draws, ledger version and
    SHA-256, and each `accepted ...: yes`; every following line ending `: yes`; `the catch-up added draws 1568 to
    <last>` (POWERBALL) and `1685 to <last>` (OZLOTTO); `PROD holds draws ...; ... draws in common, 0 of them with a
    different line`; and, if PROD's last draw is the first fill's, `... the two results files are the same, byte
    for byte: yes` (if PROD has not yet fetched the newest draw, a line says the whole files are not compared, and
    that is not a STOP). Then **`PHASE C CHECK: PASS`** and `EXIT 0`.

C3.2. Both trees should now hold no lock:

        if exist D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV\records\TREE.lock (echo EMPTY LOCK PRESENT) else (echo EMPTY NO LOCK)
        if exist D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV\records\TREE.lock (echo BEHIND LOCK PRESENT) else (echo BEHIND NO LOCK)

    Expected: `EMPTY NO LOCK`, `BEHIND NO LOCK`.

**Then:** paste everything to Claude. Leave both trees as they are (phase D, self-repair, may use them). Phase B, the
installs, follows on its own reviewed steps and the owner's GO.
