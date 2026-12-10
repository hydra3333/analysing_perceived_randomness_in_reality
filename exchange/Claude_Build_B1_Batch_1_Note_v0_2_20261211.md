# Build B1, batch 1: what was built overnight, for the reviewer (v0.2)

11 December 2026, 01:25. By the Claude web chat, on Opus 5.5 (High). The owner, going to bed at 00:36, asked for
"as much coding as is reasonably possible tonight" so that a decent chunk can be reviewed in the morning, and said
"if there is more coding after B1 please feel free to commence them as well". That is his GO for writing and
committing code only: nothing was run on his PC, no lottery website was contacted, nothing was installed.
**v0.2, 01:46: a fourth commit (the PC on each line, S3 section 5) is added to section 2, and a question about S4
item 3 to section 5; nothing else changed.**

## 1. How the work was shaped

- **Independent pieces first,** so that a fault the reviewer finds in one does not spoil the others: S5 (retire and
  reinstate), S4 (two changes to the reports), S2 (the updater's repair). Each is its own commit with its own tests.
- **The new settings form (S6) is deliberately not started:** it touches almost every test and every command, and is
  better begun after this batch has been read. S1 (the start of every command, the installed record), S3 (the job's
  look-before-change, the PC on each line) and S7 (B2: the release and the receiver) are not started either.
- **Tests ran in the cloud workspace** (Linux, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, xlsxwriter 3.2.9; selenium
  absent, as no test lets the real updater run). The whole suite passed after S5 (1272 tests, 7 skipped), after
  S2 (1283) and after the PC (1286). It has not
  been run on the owner's PC, nor on Python 3.15.2; the local runner does that on his GO.
- **Before each piece,** what the affected commands do today was read in the code and the manual (the lesson of
  10 and 11 December), and the section's design was followed as ratified.

## 2. The three commits

| Commit | Piece | What it does |
|---|---|---|
| `848ed8f6` | **S5** retire and reinstate | `Retire_Method.bat`, `Reinstate_Method.bat` (today's launcher form) and `src/research/method_status.py`: everything S5 v0.4 sections 1 and 2 say (next draw per game; a game with no results gets its draw later; unreadable results refuse the whole command; a valid boundary and its own reason are never moved; written even with no results; garbled settled; unreachable stops; a family planned whole, refused whole, one backup; reinstate removes the file, asks nothing of the results, keeps the start file; `--show`; the lock; exit 0, 1 part-way, 2 refused). `plan_retire`, `plan_reinstate` and `apply_changes` are what the receiver will call under its own lock and backup. The two launchers are added to `ROOT_FILES`. 19 tests. |
| `e17c0cc2` | **S4** the reports, items 1 and 2 | The tree's folder is noted in the inventory but no longer compared (the role still is): a moved tree's ranking reports stay current. A missing or unreadable inventory with evidence on disk (a ranking report, a workbook alone, or the status file) makes ALL and a workbook again for each draw that had one; with no evidence, what was asked for is made and the run names `Run_Reports.bat ALL`, `ALL --workbooks` and `DRAW n` for the game. 7 tests; one existing test changed (below). |
| `f092b1c2` | **S3 section 5** the PC on each line | `research.settings.pc_name` (Windows' `COMPUTERNAME`; elsewhere the host's name) is added to each new forecast and score line's `computed_in`, and to the job log. Old lines are read as they are; nothing is made again because of a PC. DEV's comparison tool: its COMPUTED_IN allowance names this tree's role, folder and PC; its other four allowances and every exact comparison are unchanged; another PC is a difference (the reviewer's reading of X-01). 3 tests. Not yet: the tool reading a backup's role from the new settings form (with S6). |
| `6ca3c129` | **S2** the updater's repair | The five states of S2 v0.5 section 2 (`Store.condition`); the repair of section 4 (the whole history fetched again; a credible held file compared draw by draw, a difference STOPS, nothing replaced; the held file kept before it is replaced; the ledger continued with a `REPAIR` line if its last line is sound, otherwise written afresh at version 1); warning W1 with its comparison (row 3: the held file; row 4: the newest credible earlier accepted file kept, which draws differ, which could not be compared, or none left); the tidying of section 6 (five earlier accepted files, the newest download, half-written results files removed once a line is accepted). The shared ledger check is split: `research.reader.sound_last_line` is its structural part, used by the repair; `accepted_last_line` calls it first and is otherwise unchanged. The research job keeps a repair's W1 to say again at its end. 2 new tests and 12 rewritten. |

## 3. Choices made while coding (each small; please confirm or correct)

1. **The two new launchers are in today's form** (a BAT starting `src\research_command.py` with a word). The pair of
   a thin BAT and its own Python program is S1's change for every launcher at once, and comes with S1.
2. **"Installed" means, for now, a valid variant folder of the tree.** The check against a QA's or a PROD's
   installed record comes with S1, which builds the record.
3. **A new retirement without a reason writes no reason line,** as a hand-made file does today; the reports then
   show today's default, "no reason was written".
4. **After a lost inventory, the latest draw's workbook is not counted as asked for:** it is made at every run anyway,
   and counting it would keep it for ever once a newer draw arrives.
5. **After a move, the next-draw and OV-1 print-outs and the README name the new place.** They are written at every
   run, as today (the manual's Appendix B says so); the ranking reports are untouched. The test checks the ranking
   reports alone.
6. **Something named as a half-written results file that is not an ordinary file is now left alone,** where today it
   was a VERIFY FAIL. The tidying must never fail a run (S2 v0.5 section 6), and such a thing is not the updater's own.
7. **W1 said again at the end:** the updater by itself prints "said again: WARNING: ..." after the last game; in a
   job the warning is kept with the job's warnings (said at its end) without being printed twice at once.
8. **A conflict found by a repair is a VERIFY FAIL (exit 1),** as an ordinary update's conflict is today. Its words
   are S2 section 5's: held value and fetched value, "not proof that the official results changed", nothing
   replaced, the download kept, the three choices.
9. **A repair line's `added_count`** is the number of draws the tree did not hold before (row 3: the new draws; row 4:
   all of them).

## 4. Existing tests changed, and why

Each encoded today's behaviour where the ratified design changes it on purpose. Each changed test says so in a
comment naming the section.

- **Reports (1):** a damaged inventory with reports on disk now makes ALL, not LAST (S4 v0.4 section 2; REQ-12).
- **Updater (12):** a trace of an earlier history now repairs rather than refuses; a results file without its
  ledger, or a ledger without its file, is repaired; an interrupted first fill is put right by the next run; an
  update stopped between its new file and its ledger line is repaired by the next run; a ledger whose last line is
  not whole or valid is still refused by the reader (R157-B01 kept, case by case) and is now repaired by the updater
  (continued at the next version where its last line is sound, otherwise written afresh at version 1); a torn
  ledger line likewise; only the newest download is kept; a half-written file is removed and said, not warned of on
  every run; an edited results file is compared with the official history and STOPS on its difference; and the two
  job tests: an ordinary job repairs and works the game, while a job with `--no-update` still computes nothing from
  a pair that is not accepted.

## 5. Not done in this batch (to come)

- S4 item 3 (a lost status file rewritten with the time "unknown" for files kept). **Held back on purpose, with a
  question for the reviewer:** S4 v0.4 says an *unreadable* status file (`made_times.csv`) is written afresh, but
  the UTF-8 amendment (RAT-142, the reviewer's S6-C03) made today's reports refuse, before writing anything, a
  status file that is not project text, and a test holds that. Does the ratified S4 replace that refusal for this
  one derived file (it would be removed and written afresh, with a warning), or should an unreadable file still
  refuse and only a missing one be written afresh? Claude's lean: write it afresh, as S4 says (it is a derived
  file the system makes; REQ-12 asks for it to be rebuilt; nothing is appended to the bad file); but it touches a
  ratified standard, so it waits for the reviewer's word.
- S1, the rest of S3 (look before change and its notices), S6 (B1) and S7 (B2).
- The manual: the two new commands, the repair and its warning, the reports' new behaviour. Today's manual still
  says the updater refuses a lost history; it is revised when the batch has been read (S8 v0.5 section 5).
- One test (an unreadable retirement file) runs only on a POSIX system as a user who is not root, so it was skipped
  here and will be skipped on Windows: the behaviour it proves (stop, change nothing) is the one `read_retirement`
  takes on any `OSError`.

## 6. For the reviewer

Please read the three commits against S2 v0.5, S4 v0.4 and S5 v0.4, your readings, and what the commands do today;
say whether each may stand, and number anything to correct. Nothing is authorised on the owner's PC; the suite on
his PC (Python 3.15.2, Windows) is the local runner's, on his GO, once the batch is read.

END.
