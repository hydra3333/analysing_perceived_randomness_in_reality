# a_p_r_i_r_DEV - the living research system (DEV tree)

This folder is the DEV tree of the research system as the simple scheme describes it
(`exchange/Claude_The_Simple_Scheme_v0_2_20261126.md`, agreed by the project owner on 26 November 2026). It has the
same shape as the QA tree (`G:\a_p_r_i_r_QA`) and the PROD tree (`G:\a_p_r_i_r_PROD`), plus
`infrastructure\installer\`, `infrastructure\deploy\` and `tests\`. The first system, which this one replaced and was
compared with, was retired at the tidy of 1 December 2026 (RAT-108): it is no longer at the top of the repository, and
can be read from the Git tag `before_tidy_20261201`. Where the steps below speak of "the frozen engine", they mean that
system as it was then.

## Where the work stands

- **Step 1 (done):** the engine, its 40 methods in 12 families and its tests copied here byte for byte.
- **Step 2 (done): the engine simplified.** Nothing is sealed, chained or refused because it differs: the
  research job makes again whatever is out of date. The science is the frozen engine's: the reader and the
  permitted view, the readout and its tie order, one target's forecast, scoring, the divisions and the OV-1
  arithmetic are the same programs (shown by the comparison with the frozen engine, below).
- **Step 3 (done): the results updater in this tree** (`src\updater\results_updater.py`,
  `Run_Results_Updater.bat`): the first system's reviewed updater with every Mode H state taken out and nothing
  else changed. The research job runs it at its start unless `--no-update`.
- **Step 4a (done): what touches only its own tree.** The settings file in its new form and the four rules by
  which a folder is, or is not, the tree its file says; one lock for every command; a backup at the end of every
  job; `Backup.bat`; and in DEV `Make_Installable.bat` and `Who_Uses.bat`.
- **Step 4b (done; replaced): the commands that touched another tree,** run from DEV (`Create_Tree.bat`,
  `Install.bat`, `Retire.bat`, `Copy_From_PROD.bat`, `Restore.bat`). Removed in build stage B1 of the integrated
  design (RAT-163) with the new settings file; their work passed in build stage B2 to the release and its receiver
  (below).
- **Steps 5 and 6 (done, 27 and 28 November 2026):** the rehearsal on the owner's PC (TASK_T029 to T031, the last
  comparing this engine with the frozen one: SAME), then the real trees: DEV filled, QA and PROD created, every
  tree giving the same results from the same accepted results. **The system is in production.**
- **Step 7 (done, RAT-71): the how-to** is `OPERATIONS_MANUAL.md` in this folder, the one master; every release
  carries a copy to the root of QA and PROD.
- **The reporting work, phase 1 (done, RAT-74 and RAT-80):** the reporting part `src\reporting\` and
  `Run_Reports.bat` (below), in five slices, each passed by the reviewer. On 29 November 2026 the owner rebuilt
  DEV with it, `infrastructure\deploy\compare_science_with_backup.py` showed the science unchanged (SAME), he measured
  the reports, and he installed it in PROD and QA.
- **Phase 2 (done, RAT-92 with amendment A1, RAT-95):** MR16, the method table, the shading of each Z, At a glance
  and the Draw detail sheets; installed in DEV, QA and PROD on 30 November 2026.
- **The method template (done, RAT-101 and RAT-102):** `method_template\`, the starting point of every new method
  (below).
- **Phase 3 (RAT-105; accepted, RAT-107):** MR12, the main barrel's information gain, and MR8, the longest run of
  draws with three or more main hits; the other measures R3 lists are deferred. Installed in DEV, QA and PROD on
  1 and 2 December 2026 (with E_45). The owner's focused review of the reports, and the rest of `doc\ROADMAP.md`,
  follow.
- **The first new method from the template (RAT-113): E_45,** the owner's Method B (delay-embedded nearest
  analogues), `src\methods\E_045\`, two variants, reviewed (FINAL PASS, 1 December 2026); installed in all three
  trees (2 December 2026).
- **The second (RAT-117): E_58 and E_59,** the coupled latent-wave field (de Broglie-Bohm pilot-wave inspired),
  `src\methods\E_058\` and `src\methods\E_059\` with the shared helper `src\methods\_shared\wave_fit_v1.py`,
  three variants, reviewed (FINAL PASS, 2 December 2026).
- **A block of three (RAT-121 to RAT-123): E_22** (lagged event-trigger matrices), **E_41** (context-tree
  weighting) and **E_61** (guided-particle circulation on the ring of the numbers, de Broglie-Bohm pilot-wave
  inspired), `src\methods\E_022\`, `E_041\` and `E_061\`, two variants each, reviewed (FINAL PASS, 2 December
  2026).
- **E_57 (RAT-124),** the fixed-size determinantal seven-set model (fermion-style; de Broglie-Bohm pilot-wave
  inspired), `src\methods\E_057\`, two variants: a dynamic, predictive one and a static test of rival groups,
  reviewed (FINAL PASS, 2 December 2026). All 53 were installed in DEV, QA and PROD on 2 December 2026.
- **E_46 and E_48 (RAT-130 and RAT-131),** the chaos-theory pair: the S-map (a restricted likeness-coordinate
  S-map-inspired regression) and cross-mapping inside one barrel, `src\methods\E_046\` and `E_048\`, two
  variants each, reviewed (FINAL PASS, 3 December 2026). E_47 is not built (a finding, recorded in their
  specification).
- **E_12, E_28 and E_31 (RAT-132 to RAT-134):** hidden regimes in a direct, exact spectral form (no fitted model),
  Markov transitions of three draw summaries, and the first method on the drawn order (the exit order carried to
  the next draw, on the owner's assumption that the published sequence is the drawn order), `src\methods\E_012\`,
  `E_028\` and `E_031\`, seven variants, reviewed (FINAL PASS, 3 December 2026). DEV, QA and PROD all hold 64
  methods in 24 families (installed on 3 December 2026).
- **The research job and the reports on several worker processes (RAT-140 to RAT-149), each placed on its own
  processor core (RAT-154):** built, proved to change no figure, and installed in DEV, QA and PROD on 7 December
  2026. `OPERATIONS_MANUAL.md` section 8 has the settings (`workers`, `spread`) and the measured times.
- **The results updater fills a tree from nothing and catches up as far as needed, and the games' fixed
  definitions are in one master file (RAT-157, 8 December 2026):** below, under "The results updater" and "The
  master file of game definitions". In a tree once it has been installed there.
- **Roadmap stage 6, the next methods (RAT-172 to RAT-175, 14 December 2026):** E_011 (change points), E_033 (each
  number's own rhythm) and E_037 (splines), released into QA and PROD on 14 December 2026; E_013 (state-space drift),
  E_035 (singular spectrum analysis) and E_072 (the gap-sequence spline), released on 14 December 2026; E_027
  (nearest neighbour of historical draw sets, RAT-176), released on 14 December 2026.
- **E_073, the path-memory field on the ring of the numbers (RAT-177, 15 December 2026):** three variants, built,
  reviewed and released on 15 December 2026. `OPERATIONS_MANUAL.md` Appendix B lists every method, and its guide
  before section 1 gives the order of the helper BATs (`exchange\OWNER_SCRIPTS\`) that put a release into the trees.
- **E_040, pulse-coupled clocks (RAT-178, 15 December 2026):** three variants, released on 15 December 2026.
- **E_074, avalanche susceptibility (RAT-180, 16 December 2026):** the first idea of the R-040 programme (RAT-179),
  one variant, released on 16 December 2026.
- **E_075, time's arrow (RAT-181, 16 December 2026):** the second idea of the R-040 programme, three variants (the
  circulation of appearances between consecutive draws with the last hand-on left out, its strongest whirl, and
  the circulation with the last hand-on in), released on 16 December 2026.
- **E_056, the fortunes of simple predictors (RAT-182, 16 December 2026):** the third idea of the R-040 programme,
  four variants (three simple rules weighted by their fortunes over a memory of 1 draw, of 13 draws and of every
  draw, and the direct first-order control), released on 16 December 2026.
- **E_076, reflection memory (RAT-184, 16 December 2026):** the fourth idea of the R-040 programme, three variants
  (each earlier draw a reflection of the space of the numbers; the product of the last 2, of the last 8 and of
  every older draw, read against the last earlier draw; both routes exact), released on 17 December 2026.
- **E_077, Mobius memory (RAT-185, 17 December 2026):** the fifth idea of the R-040 programme, from the owner's Smith
  chart question; four variants (each number a point in a disk, turned each draw by one rotation and moved by the
  disk's own moves, at memory scales 26 and 52; the fading linear control at 52; and what Mobius 52 holds beyond
  the control), released on 17 December 2026.
- **E_029 and E_030, the exit order (RAT-191, 20 December 2026):** RAT-187's B; two families on the drawn-order view as
  E_031: E_029 `FIRST_OUT_V1` (is any ball a favourite to leave first? its accumulated first-out excess) and E_030
  `EXIT_LINK_V1` (does where one ball left change another ball's next chance? a slope for each ordered pair, learnt from
  the first ball's exit weights and whether the second is in the next draw; a ball's score adds up each other last-draw
  ball's slope times its exit weight); both routes exact; built in DEV, code review PASS (21 December 2026). DEV holds
  106 methods in 40 families.

## The settings file, and how a tree knows which tree it is

`ENVIRONMENT.ini`, at the tree's root, has the same form in every tree: this tree's `role`, its `backup_root`, the PC
it was written for, and the optional lines that `ENVIRONMENT.example.ini` explains (the workers; where experiments
keep their databases, `experiment_db_root`; and others). It is written from that example; Git ignores DEV's. Every
command works on the folder its own launcher lies in, and first checks that folder: the role must be the ending of
the folder's name, and the backup folder must lie outside the tree. A folder that fails any of this runs nothing.

Then the command takes the tree's one lock, `records\TREE.lock`. While it exists every other command in that tree
refuses. A lock left by a command that was killed is deleted by hand, once nothing of the tree is running. The one
exception is `Who_Uses.bat`, which only reads and prints: it makes the same check of the folder but takes no lock.

## What the research job does (`Run_Research.bat`)

`Run_Research.bat [--game POWERBALL|OZLOTTO|BOTH] [--no-update] [--rebuild family/variant ...] [--rebuild-all]`

For each game: fetch new official results with the tree's updater (unless `--no-update`); read the results on
file; delete what is out of date and only that; forecast every draw a method has no line for, the next draw
included; score every forecast whose result is on file; make both OV-1 series again; start the reporting part
(below); add one line to `records\JOB_LOG.jsonl`; make a backup. What is out of date:

| What changed | What is made again |
|---|---|
| the engine (any file under `src\` outside the method families, `src\updater\` and `src\reporting\`), or `--rebuild-all` | everything, both games (stored results of methods the tree has no software for included) |
| a method's files (its fingerprint is not the one in the first line of its stored lists), or `--rebuild` names it | that method |
| a list that cannot be read or does not follow on | that method |
| a draw's result corrected at the source | that draw's scores, and every forecast computed from it |
| a method retired | what it held for its retirement draw or a later one is dropped |
| a report the records no longer give (a draw no longer on file, say) | it is removed |

If the updater does not finish (the site is down, a page cannot be read, a draw disagrees), the job says so
loudly, goes on with the results the tree holds, and ends with exit code 1. A method whose calculation fails
writes no line; it is reported, and the job goes on with the others (exit code 1 again). An ordinary
job leaves alone the stored results of a method the tree has no software for, and counts them nowhere.

## The studies (`Run_Studies.bat`, `src\reporting\studies\`; RAT-188)

A study is not a method: it makes no forecast for the rankings, but measures one declared question over the
draws and reports its evidence. Each lives in `src\reporting\studies\<study>\` (its program, its small BAT and its
README) and is listed, one line each, in the root's `Run_Studies.bat`, which `Run_Research.bat` calls after every
clean job (and which can be run at any time). Each study writes only under `results\studies\<study>\` of its own
tree. Today there is one, E_68 (`src\reporting\studies\E_068\README_E68_STUDY.md`). A study rides on the
reporting part's approval (`Make_Installable.bat INFRA`) and travels in every release with it.

## The reports (`Run_Reports.bat`, `src\reporting\`)

`Run_Reports.bat [LAST | DRAW <n> | ALL [--workbooks]] [--game POWERBALL|OZLOTTO|BOTH]`

The reporting part makes every report from what the tree has stored, and nothing reads a report back: no
forecast, score or OV-1 value depends on one. The research job starts it at the end of each game's work (`LAST`);
`Run_Reports.bat` runs it alone, under the tree's lock, and computes no forecast and no score. For each game, in
`results\research\<GAME>\reports\`:

- **the ranking reports** of a draw, in `rankings\d<draw>\`: every track (one method's TOP or its WORST) as it stood
  at that draw, against the exact chances under fair draws. One text report for each sort switched on; the CSV,
  which holds every measure and a rank for every sort; the hit-rate CSV (MR16) and the method CSV (MR5, MR5.FROZEN,
  MR10, MR10.BOTTOM, MR11, one row a method); and the Excel workbook (At a glance, Rankings, Methods, Hit rates,
  Legends, Fair reference, the numbers sheet and the two Draw detail sheets; on At a glance, Rankings and Methods
  each Z is shaded by one fixed rule; XlsxWriter writes it, and no cell holds a formula). The chances come from each
  measure's exact law under fair draws, evaluated numerically; MR1's and MR12's are brackets where their bounds
  differ, a tail below 1e-290 is a bound, MR0 and MR1-T have no Z, and MR5, MR10 and MR10.BOTTOM have approximate
  figures (normal figures, not calibrated). `LAST` makes the draws scored since the last run and always the latest;
  `DRAW n` one draw, and keeps it; `ALL` every scored draw, and keeps them all current from then on. A workbook is
  kept for the latest draw and for each draw asked for, while the workbook format is on.
- the next-draw and OV-1 print-outs, the README, `made_times.csv` (when each file was made, and whether it is
  current) and `REPORT_INVENTORY.json` (which draws have ranking reports, and what they were made from; read
  only to keep the reports current, never for a figure).

A report is made again when what it was made from changes (the inventory's staleness check), and a missing file that
the settings and the draws held still ask for is made again. `REPORT_SETTINGS.ini`, at the tree's root, chooses the
formats and which sorts have a text report; `REPORT_SETTINGS.example.ini` explains every setting and gives its
default. A switch chooses outputs only, never a computation. Each tree keeps its own settings file: no install or copy
replaces it. A workbook that Excel holds open is left as it is, listed `NOT CURRENT`, and put right by the next run
once Excel lets go.

The reporting part has its own fingerprint, outside the engine's: a change to it makes the reports again and no
forecast or score. Exit codes of `Run_Reports.bat`: 0 every report asked for is made and current; 1 incomplete:
some output asked for was not made or is not current, or one game was refused while the other was worked; 2
refused, nothing written; 3 its worker processes failed; 4 stopped by the owner (Ctrl+C); 5 a worker process was
not proved to have ended, and the tree's lock is kept (`OPERATIONS_MANUAL.md` section 9 has all of them, and
section 8 says what to do after a 5). How to read the reports: `OPERATIONS_MANUAL.md` section 2.

## New methods (`method_template\`)

A new method starts from the method template: its specification first, then the template's inert payload copied
into `src\methods\E_0nn\`, adapted, and given its own test; `method_template\diagnose.py E_0nn/<VARIANT>` checks its
interface with the engine. `method_template\README.md` says how, and the operations manual's section 4 in short.
The folder is outside every fingerprint and install; nothing in it runs in a job.

## The three small files beside a method (`src\methods\<family>\<variant>\`)

Plain text, one `key = value` a line; none is part of any fingerprint. All three are kept in Git (the owner,
decision log entry 352).

- `I_AM_INSTALLABLE`: written by "make installable" (step 4).
- `I_AM_RETIRED`: `retired_from_POWERBALL = 1601`, `retired_from_OZLOTTO = 1712`, `reason = ...`. The method makes
  no forecast for those draws or later ones; its results for earlier draws stay, and anything it held for those
  draws or later is dropped (so a retired method and the same method rebuilt hold the same history). An empty file
  made by hand retires it from the next draw (the job writes the draw in). Deleting the file brings the method
  back.
- `IN_PLACE_SINCE`: written by the job: the method's fingerprint, and for each game the last draw the tree held
  when this version of the method was first used here. Bookkeeping only: the second OV-1 series counts a method
  from the draw after it. A file that cannot be read never stops its method: the job writes it afresh and says so.

## Backups (`Backup.bat`, and the end of every job)

A backup is one plain ZIP of the tree, without what the owner's own `BACKUP_EXCLUDE.ini` leaves out (databases and
other files of `DB`, and reports; the manual, section 7), in the tree's backup folder, named with the
role, the date and time and why it was made (`PROD_20261201_201012_after_job.zip`). It leaves out `.venv` (rebuilt
by the two environment scripts; the job log records the versions) and the lock file. Any ZIP program opens it.
None is ever written over or deleted by this project. If the backup at the end of a job cannot be made, the job
says so loudly and ends with exit code 1; what it computed stands. A folder or file of the tree that cannot be
read fails the backup: none is ever made that silently lacks part of the tree.

## DEV's own commands

- `Make_Installable.bat family/variant ... | ALL | INFRA | DB` writes the flag `I_AM_INSTALLABLE` beside each method
  named (ALL: every method) with the method's fingerprint, and for INFRA once in `src\` with the engine's
  fingerprint, the updater's, the reporting part's, the root files', that of `infrastructure\shared\` with
  `infrastructure\backup\`, and the installer's, and for DB once in `DB\system\` with the fingerprint of the project's
  database software, an approval of its own. A flag is out of date as soon as a file it vouches for changes. (Only the
  engine's fingerprint makes results again, and the reporting part's the reports; the others only decide what may be
  installed.)
- `Who_Uses.bat helper_file` lists every method that uses a helper file. It changes nothing and takes no lock.
- `Make_Release.bat [folder]` writes one release ZIP of DEV's approved software
  (`infrastructure\deploy\release_tools.py`).
- `infrastructure\deploy\compare_science_with_backup.py <backup>`, run with DEV's own Python
  (`.venv\Scripts\python.exe -I -B`), compares DEV's methods (the roster, and each one's `IN_PLACE_SINCE` and
  `I_AM_RETIRED`) and every forecast, score and OV-1 line of DEV with one of DEV's backups, and names everything
  missing, unexpected or changed; only five fields that making a record again must change are allowed to differ, each in
  one direction (`OPERATIONS_MANUAL.md` section 3). It writes nothing. Exit 0 SAME, 1 DIFFERENT, 2 not compared.

## The release and its receiver (build stage B2)

Software moves from DEV to QA and PROD only as a release: `Make_Release.bat` in DEV writes one ZIP; the owner
unpacks it whole outside every tree and runs its start programs from there. `infrastructure\installer\` is their code
(the integrated design, S7): `layout.py` (what a release is), `release_check.py` (the release's own check, before
anything of a tree is read), `receiver.py` (the common contract of installs and copies, and the install), `planner.py`
(the plan of an install, formerly `deploy\install_tools.py`), `copying.py` (`Copy_From_Backup`), `zip_check.py` (the
path-and-CRC check of a backup), and `start\` (the two start programs, which lie at a release's top). It runs in two
stages: stage 1 on the PC's own Python with the standard library alone (the release's check, the target, the
environment, and the pause when the environment is not ready); stage 2 on the target's own `.venv` Python, started by
stage 1, for the rest. It never runs from inside the tree it changes, and it is the only writer of a QA's or a PROD's
installed record. How to use it: `OPERATIONS_MANUAL.md` section 11 and Appendix A.

## The results updater (`Run_Results_Updater.bat`)

`Run_Results_Updater.bat [--games POWERBALL,OZLOTTO] [--months-back 5] [--browser chrome|firefox] [--pause 2]`

It fetches results from the one official source (Lotterywest's own results search on
`www.lotterywest.wa.gov.au`, https, a headless real browser, at least 2 seconds between pages, a block page means
STOP), requires every fetched draw the tree already holds to agree with the tree's file, and appends the new
draws to this tree's `source_data` only. It keeps what it fetched (`source_data\grabs`) and, when it replaces a
results file, the file as it was (`source_data\backups`), and adds one line to the game's ledger. Started by
itself it holds the tree's lock, so it never runs while a research job does. **Only the project owner ever runs
it against the real site;** every test reads invented pages.

**How far back it asks (RAT-157).** It first looks at what the tree holds for the game:

- **results on file:** it asks from the earlier of the usual start (the first day of the month five months back)
  and the date of the tree's last accepted draw, however far back that is, in searches of about a year each. So a
  tree that is behind catches up by itself; `--months-back` (0 to 60) only asks for more overlap to be checked and
  never limits a catch-up;
- **no results file, no ledger, and no sign of an earlier history** (none of its own saved copies in
  `source_data\backups`, no interrupted results file, nothing of the game under `results\research`): **a first
  fill**, from the game's first draw. The results file and a new ledger (version 1, `INIT`) are written
  create-only, and the new file's SHA-256 is printed;
- **anything else** (one of the two files without the other, a sign of an earlier history without the files, a
  link or an unreadable path): it stops, names the paths, and fetches nothing. It never repairs, rolls back or
  deletes; `OPERATIONS_MANUAL.md` section 9 says what the owner may do.

**One check of what is accepted.** A game's results are accepted only if the ledger's last line is a whole line
(its 17 columns, ending CRLF) that names the results file: its SHA-256, first draw, last draw and count. That
check is one function, `accepted_last_line` in `src/research/reader.py`, used by the updater and by the engine's
reader alike, so the research job (with or without `--no-update`), the reports and the copies between trees
refuse every ledger the updater refuses for its last line (the updater's other checks are its own). A ledger line
cut short by an interrupted update is accepted by none of them, however much of it is on the disk.

Before anything is accepted, what was fetched must include the tree's last accepted draw (or begin at the game's
first draw), include every accepted draw whose recorded date lies in the days asked for, run upward by one with no
gap, and reach the newest draw that the weekly rule dates before today (never a draw dated today). What was
fetched is kept as a grab before those checks are made. Each game is fetched and checked whole before its results
file is touched, and its result is printed as soon as it is done.

It is not part of the engine's fingerprint: a change to the updater makes no research again. Since RAT-157 it
takes the games' definitions from the master file below, through the engine's own reader. That it began as the
first system's reviewed updater with its Mode H states out was shown definition by definition, and by running
both on the same invented pages (decision log entry 357: SAME), with a tool retired at the tidy of 1 December
2026 (RAT-108; readable from the tag `before_tidy_20261201`). Its tests' helpers are in
`tests\updater_fixtures.py`.

## The master file of game definitions (`src\methods\_common\GAME_DEFINITIONS.json`)

What is fixed about each game since its present rules began is in this one file: its first draw and that draw's
date, each barrel's lowest and highest number and how many are drawn, how many supplementary numbers, the names
of its profile (written into every forecast's record), the fields carried from the first system, and the two
names the official website uses for the game in the address of its results search. `game_profiles.py`, beside it,
is its only reader: it reads the file once, when a program starts, checks it strictly (exact keys, exact types, no
key twice, real dates), and gives every other program the same unchangeable objects as before (`get_profile`, and
`get_source_names` for the website's names). There is no default and no second copy: a missing or faulty file is
refused with its path, the place in it and the reason, in one plain line from `Run_Research.bat`,
`Run_Reports.bat` and `Run_Results_Updater.bat`. `Backup.bat` does not need the file.

The file is **infrastructure, not a setting**: it is in the engine's fingerprint, the same in every tree, and
never edited in a tree. A change to any value in it is made here in DEV, reviewed, and installed; like every
engine change it makes each tree calculate everything again once. The shape of a game (its barrels and how many
numbers are drawn from each) is fixed in the reader's code, because the results files and the checks are built
on it: a file of another shape is refused.

## Tests

In this folder, with this tree's Python:

    set PYTHONPATH=src;src\methods;tests
    .venv\Scripts\python.exe -B -m unittest discover -s tests -p "test_research_*.py"

Everything runs on invented draws and toy methods.

## The comparison with the frozen engine (made, and passed)

This engine was compared with the frozen engine by `deploy\compare_with_frozen.py`, each run in its own Python
process: every forecast, every score, both OV-1 series line by line, and the next-draw and OV-1 print-outs byte for
byte (the reports' wording changed on purpose by a declared list, nothing else forgiven). It said SAME on invented
results (decision log entry 348) and on the owner's PC in equivalent environments (TASK_T031, entry 384). The tool
and its tests were retired at the tidy of 1 December 2026 (RAT-108), with the frozen engine it compared with; both
can be read from the tag `before_tidy_20261201`.

## Not kept in Git

This tree's `ENVIRONMENT.ini`, `REPORT_SETTINGS.ini`, `.venv`, `source_data`, `results`, `records`, `scratch` and
`transitory_data` (see `.gitignore` here).

## Its Python environment

Built in this folder by the two scripts that lie in it, run in a plain CMD window with no environment active:
`create_venv.bat`, then `install_upgrade_dependencies_into_venv.bat`. Each works on the folder it lies in.
