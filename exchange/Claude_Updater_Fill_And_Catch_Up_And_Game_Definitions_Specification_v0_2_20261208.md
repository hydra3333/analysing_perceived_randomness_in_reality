# The results updater fills a tree from nothing and catches up as far as needed; one master file of the fixed game definitions: specification (v0.2)

8 December 2026, 14:00. Written by the Claude web chat **on Fable 5.2**, on the owner's GO of 13:37 (decision log
entry 832). **v0.2 is v0.1 (beside it, commit `eef3750d`) with one change: the owner's choice O1, option (b), made
at 13:58 (entry 834): the website's own names for a game go into the master file too.** Each change is marked
**[O1]**; section 10 lists them. **Status: CANDIDATE for the reviewer's independent review. Nothing here is
ratified, and it authorises no code, build, install, run or PC work.** Basis: the owner's decisions (entries 827,
830, 832, 834); the requirements
both AIs agreed in `exchange/ZIP_Requirements_Joint_Discussion_v0_1_20261207.md`, turns 2 to 7 (rows UF-01 to UF-09);
the code at main `bc97b124`, read in full for this paper: `src/updater/results_updater.py`,
`src/methods/_common/game_profiles.py` and every use of its names, `src/research/research_job.py` (the fetch step,
`settle_infrastructure`, `run_game`), `src/research/reader.py` (`results_on_file`), `src/research_command.py`,
`src/research/code_identity.py`, `src/research/variant_lists.py`, `deploy/file_form.py`,
`tests/test_research_updater.py`, `tests/updater_fixtures.py`. Two things were computed in the cloud from the
updater's own pure functions (no website was reached, no browser started): the searches a full fill makes (section
2.7) and the text of the master file from today's definitions (section 3.1).

## 0. Summary

- **What the owner decided.** The updater "must be able to fill from nothing" and "catch-up needs to go back as far
  as it needs, including back to the original draw for each game", from Lotterywest-GOV alone (entry 827). The fixed
  game definitions move into "a master .json", read by "a dedicated reader", and used everywhere (entry 830). Both
  are done together, now, with the deferred README and manual corrections (entry 832).
- **Part A, the updater.** Before it fetches, it looks at what the tree holds for the game. With accepted results it
  fetches from the earlier of the usual start (five months back) and the date of the last accepted draw, however
  far back that is. With no results and no sign of an earlier history it fetches the whole history from the game's
  first draw and accepts it as version 1. A half-present or damaged history is reported and never rebuilt. Two
  checks are added to prove nothing is missing; every existing check stays. `--months-back` no longer limits how
  far back a catch-up reaches.
- **Part B, the master file.** One file, `src/methods/_common/GAME_DEFINITIONS.json`, holds the fixed definitions of
  both games. `game_profiles.py` becomes its reader: it reads the file once when it is loaded, checks it strictly,
  and builds exactly the objects it holds in code today. **[O1]** It also holds the official website's own names
  for each game, so that they are changed in one place. The 35 modules that use `get_profile` do not change. The
  updater takes its definitions from `get_profile` too, so its own copy (`ERAS`) is derived and the last duplicate
  is gone.
- **What it costs.** Part B is an engine change. Each tree makes everything again once at its install (measured on
  the 3900X at 10 workers: 872 s of calculation, task T042; reports and backup besides), and every forecast then on
  file for a draw already accepted is marked as made after its result. Originals stay in the backup made before
  the install. No forecast, score or series value changes; that is shown by comparison (section 7).
- **What cannot change.** The one source and every rule of honest automation; who runs the updater (the owner
  alone); the five things the engine uses of the updater; every public name of `game_profiles.py`; every method;
  the reporting part; the science.

## 1. Part A: what the updater does today, and the gap

From `results_updater.py` as it is:

- The dates asked for run from the first day of the month `months_back` months before this one, to today
  (`month_window`); `months_back` is 5 unless the owner gives `--months-back`, at most 60. A research job always
  passes 5. The dates are searched in overlapping parts of at most about a year (`split_windows`).
- With no results file it refuses ("copied in when the tree is created"). If nothing fetched is already in the
  results file it refuses ("the grab does not overlap the master (gap risk); widen --months-back").
- So a tree is never filled from nothing, and a tree more than five months behind is caught up only by hand, and
  not at all beyond 60 months. Powerball's first draw is 104 months back.

## 2. Part A: the rule

### 2.1 The state of a game, read before anything is fetched

For each game the updater first classifies what the tree holds. Nothing is fetched until this is done.

| Results file | Ledger | Signs of an earlier history | What the updater does |
|---|---|---|---|
| an ordinary file | an ordinary file | (not looked at) | as today: the file must be the one the ledger's last line names, hold consecutive valid draws from the first, and agree with the counts (`load_verified_master`, unchanged). Then an update (2.2). |
| absent | absent | none | a **first fill** (2.2, 2.4). |
| absent | absent | one or more | REFUSED, exit code 3. It names what it found. Nothing is fetched or written. |
| present | absent | (not looked at) | VERIFY FAIL, exit code 1. It names both paths. Nothing is fetched, written, repaired or deleted. |
| absent | present | (not looked at) | VERIFY FAIL, exit code 1, the same way. |
| either path exists but is not an ordinary file (a folder, a link) | any | (not looked at) | VERIFY FAIL, exit code 1, the same way. |

**The signs of an earlier history** (existence only; nothing is opened or parsed):

- S1: a file in `source_data/backups` whose name begins `<GAME>_master_draws_` (the updater's own backup of an
  earlier results file);
- S2: a file in `source_data` whose name begins `<GAME>_results_master.csv.part-` (a results file whose writing was
  interrupted);
- S3: any file anywhere under `results/research/<GAME>/` (the game's research: its science identity, its methods'
  lists, its series, its reports). Empty folders do not count.

A grab is not a sign: a grab is written before anything is accepted, so a first fill that failed leaves one, and
running again must be allowed. A folder that cannot be listed, or a link where one of these folders should be, is
treated as a sign (fail closed). The updater takes the folder name `results/research` from
`research.variant_lists.RESEARCH_FOLDER`, so that it is defined once.

Why S3 is "any file" and not only the science identity or a method's folder: it is one simple test, and it is the
safer one. A research job fetches before it removes the game's science identity (`run_game`), and an engine change
deletes the methods' lists and the series before the fetch but leaves the identity and the reports
(`settle_infrastructure`). So a tree that has ever worked the game still shows it, and a new tree shows nothing:
the only file a job writes under `results/research` before fetching is the engine's stored fingerprint,
`results/research/INFRASTRUCTURE`, which lies above the games' folders. One case is left, and it is accepted: a
game whose job failed before its identity was written, in a tree that has no reports of it, whose lists an engine
change then deleted, and whose results files and backups are then lost as well. Nothing of that game is left in
the tree to disagree with a fresh history, so a first fill there is right.

What the owner is told, for example:

    [MASTER] REFUSED: POWERBALL: this tree holds no results file and no ledger, but it has held this game before
    (found: results\research\POWERBALL\SCIENCE_IDENTITY.json). The updater does not rebuild a lost history by
    itself. Restore source_data from a backup; or, to start this game afresh on purpose, first move
    results\research\POWERBALL and the files named above out of the tree.

    [MASTER] VERIFY FAIL: POWERBALL: source_data\POWERBALL_results_master.csv is there but its ledger
    source_data\POWERBALL_results_master_ledger.csv is not. A first fill may have been interrupted, or the ledger
    was lost. Nothing was changed. Find out which before doing anything: see OPERATIONS_MANUAL.md section 9.

The manual's section 9 then says what the owner may do in each case. The updater itself never deletes or renames.

### 2.2 The dates asked for

- `usual_start`: the first day of the month `months_back` months before this one (today's `month_window`).
- **An update** (the game has accepted results): the start is the earlier of `usual_start` and the date of the last
  accepted draw, as the results file gives it; never earlier than the game's first date. So the usual overlap is
  checked as now, and a tree that is behind is reached however far back its last draw lies.
- **A first fill:** the start is the game's first date.
- The end is today (the PC's date), as now. If the last accepted draw is dated after today, the updater refuses
  (exit code 3): the PC's date is wrong or the file is not this game's.
- The dates are searched with `split_windows`, unchanged: overlapping parts of at most about a year, each under the
  site's limit of 100 draws; the first begins the day before the start.

`months_back` therefore means the least overlap to check, never a limit. `--months-back n` (0 to 60) stays, to ask
for more overlap; `DEFAULT_MONTHS_BACK = 5` and `MAX_MONTHS_BACK = 60` keep their names and values.

### 2.3 The checks

Every check of today stays, in today's order: the block-page and final-address checks on every page, the wait
until the page shows at least the draws expected between its dates, the parsing with its weekday and number
checks, disagreement between overlapping searches, the gap check over the draw numbers fetched, the equality of
every fetched draw the tree already holds with the tree's own, the new draws following the last with no gap, the
backup of the old file, the ledger line, the reading back.

Two checks are added, straight after the grab is written (so that what the site returned is kept, as it is today
for every failure after that point) and before anything else:

1. **The anchor.** For an update, the draws fetched must include the last accepted draw. For a first fill, the
   first draw fetched must be the game's first draw. Otherwise STOP (exit code 2): the searches did not return a
   draw they must contain. (Today any overlapping draw is enough, and with none it refuses and asks for a wider
   window. That refusal goes: the updater now reaches back by itself.)
2. **The top.** The newest draw fetched must be at least the newest draw that the weekly rule dates before today.
   Otherwise STOP (exit code 2), naming the draws that are missing.

Why these two are enough. The gap check already requires the draw numbers fetched to run upward by one. With the
anchor at the bottom, the draws fetched are therefore every draw from the anchor to the newest fetched; the only
draws that can still be missing are at the top. Check 2 is the page check's own expectation ("the draws dated
strictly between the dates asked for"), applied to the whole range and by draw number, so that a page cannot
satisfy it by count while lacking a draw. **It is not a new rule about the newest draw:** a draw dated today is
never required, as now; nothing is assumed about publication times or time zones; the weekday check and the date
warnings are unchanged.

### 2.4 A first fill

After the checks of 2.3, with nothing in the tree to compare:

1. The grab is written, as for any update (the folders under `source_data` are made as needed, as now).
2. The whole series is checked with `validate_series` (consecutive from the game's first draw, every draw valid),
   which gives the date warnings.
3. The results file is written under its temporary name and renamed into place (the existing way). If a results
   file has appeared since the state was read, the updater stops with VERIFY FAIL and writes nothing.
4. The ledger is created with its header line and one line: `version` 1, `action` INIT, the file's SHA-256,
   `first_draw`, `last_draw`, `draw_count`, `added_count` (all of them), `added_first`, `added_last`, the grab's name
   and SHA-256, no backup, the updater's version and SHA-256, and a note saying it is a first fill from the
   official source with no earlier results to compare.
5. The file is read back and checked against its ledger (`load_verified_master`).

INIT is the word the first system's ledgers already begin with. The engine's reader uses only the last line's
version, SHA-256 and last draw, so it reads such a tree as any other.

If the PC stops between steps 3 and 4, the tree holds a results file without a ledger. That is the fourth row of
2.1: the next run reports it and changes nothing. Nothing new is built to recover from it.

### 2.5 What it prints, and how it ends

- One line when a game starts, saying which of the three it is and why, for example:
  `[MASTER] POWERBALL: FIRST FILL: this tree holds no results; fetching from draw 1144 (2018-04-19) in 10 searches`,
  `[MASTER] OZLOTTO: CATCH-UP: the last accepted draw, 1650 (2025-09-30), is before the usual window; fetching from
  it in 2 searches`, or `[MASTER] OZLOTTO: UPDATE: fetching from 2026-07-01 in 1 search`.
- One line a search: `[MASTER] POWERBALL: search 3 of 10: 2020-03-30 to 2021-03-01`.
- **Each game's result is printed when that game is done**, not after all games, so that a failure in the second
  game cannot hide what the first one accepted. The existing result lines stay; a first fill says `FIRST FILL done:
  draws 1144..1594 (451 draws), no earlier results to compare, warnings 0` and prints the results file's SHA-256.
- Exit codes are unchanged: 0 done or nothing new; 1 a check failed; 2 STOP; 3 refused. The exception classes keep
  their names.
- In a research job nothing changes in the engine: a first fill or a catch-up happens in the job's fetch step, and
  the job then works the game. A STOP still means nothing more is fetched in that job, for either game. With
  `--no-update` the updater is not loaded, and a tree with no results stops that game as now.

### 2.6 What stays exactly

- **The source and the manners:** Lotterywest-GOV alone, `https` on exactly `www.lotterywest.wa.gov.au`, checked
  when the page is loaded and again before it is parsed; no second source and no cross-check; a real, unmodified,
  headless browser; at least 2 seconds between page loads; a block or challenge page is a STOP; no retry, no
  evasion. Only the owner runs the updater. Neither AI nor the local runner ever reaches the site; every test uses
  invented pages and a browser that refuses to start.
- **One game at a time, all or nothing:** every search of a game is fetched and checked before that game's results
  file is touched. A game that completed stands if a later game fails, as now.
- **The five things the engine uses of the updater** keep their names and meanings: `cmd_update(root, games,
  months_back, browser, pause)`, `DEFAULT_MONTHS_BACK`, `MIN_PAUSE_SECONDS`, the exception class named `Stop`, and
  `main(argv, root)`. So `research_job.py` does not change.
- The updater's version in the ledger becomes 0.4. The trees' existing ledgers simply continue.

### 2.7 Worked examples (computed with the updater's own `split_windows` and `derived_date`, for 8 December 2026)

| Case | Start | Searches | Draws expected |
|---|---|---|---|
| Powerball, first fill | 2018-04-19 | 10 (the first 2018-04-18 to 2019-04-01, the last 2026-07-30 to 2026-12-08) | 1144 to 1594: 451 |
| Oz Lotto, first fill | 2022-05-17 | 5 (the first 2022-05-16 to 2023-05-01, the last 2026-01-30 to 2026-12-08) | 1474 to 1711: 238 |
| Either game, a tree up to date | 2026-07-01 | 1 (2026-06-30 to 2026-12-08), as today | the usual overlap |

Oz Lotto's draw of 8 December is not expected on 8 December, as now. A first fill of both games is 15 page loads,
at least 2 seconds apart. **Whether the official search still serves results back to April 2018 is not known to
either AI** and cannot be tested by them; the owner's own acceptance settles it (section 7, step 4). If it does
not, the first fill STOPs truthfully and the existing trees are unaffected.

## 3. Part B: the master file of fixed game definitions

### 3.1 The file

`src/methods/_common/GAME_DEFINITIONS.json`, beside its reader. It is infrastructure, not a setting: it is the same
in every tree, it is never edited in a tree, and it is approved and installed with the engine. It needs no new
rule for that: every file under `src/methods/_common` is already in the engine's fingerprint and in what an install
copies (`code_identity.infrastructure_files`), and `.json` is already a kind the file-form standard knows (CRLF).
Its form is RAT-142's: UTF-8 without a signature, no NUL, CRLF; it holds ASCII characters only. Its exact text
(generated from today's definitions by a tool, not typed):

    {
      "format": "GAME_DEFINITIONS_V1",
      "games": {
        "POWERBALL": {
          "version": "POWERBALL_PROFILE_V1",
          "era_id": "POWERBALL_CURRENT_2018",
          "first_draw": 1144,
          "first_date": "2018-04-19",
          "barrels": [
            {
              "barrel_id": "MAIN",
              "low": 1,
              "high": 35,
              "selected": 7
            },
            {
              "barrel_id": "POWERBALL",
              "low": 1,
              "high": 20,
              "selected": 1
            }
          ],
          "raw_supplementary_count": 0,
          "holdout_first": 1577,
          "holdout_last": 1586,
          "nominal_draw_time": null,
          "timezone": null,
          "closing_time_utc": null,
          "lotterywest_gov": {
            "page_name": "powerball",
            "game_filter_code": 5132
          }
        },
        "OZLOTTO": {
          "version": "OZLOTTO_PROFILE_V2_FIXED_HOLDOUT",
          "era_id": "OZLOTTO_CURRENT_2022",
          "first_draw": 1474,
          "first_date": "2022-05-17",
          "barrels": [
            {
              "barrel_id": "MAIN",
              "low": 1,
              "high": 47,
              "selected": 7
            }
          ],
          "raw_supplementary_count": 3,
          "holdout_first": 1694,
          "holdout_last": 1703,
          "nominal_draw_time": null,
          "timezone": null,
          "closing_time_utc": null,
          "lotterywest_gov": {
            "page_name": "oz-lotto",
            "game_filter_code": 5130
          }
        }
      }
    }

Every field of today's `GameProfile` is there under its own name, the two that record the former holdout and the
three that are empty included. They are carried, not interpreted: moving the definitions is not a new profile
version, revives nothing of Mode H, and tidies nothing. `version` and `era_id` are written into every forecast's
record, so they must stay exactly these.

**[O1] `lotterywest_gov`** holds the two names the one official source uses for the game in the address of its
results search: `page_name` (`powerball`, `oz-lotto`) and `game_filter_code` (5132, 5130), today's values of the
updater. They are not part of a `GameProfile` and are written into no forecast, score or record. **Changing them
is easy to do and has a cost:** the file is an engine file, so a change to either value changes the engine's
fingerprint, goes through the usual commit, review and install, and makes every tree recalculate once.

### 3.2 The reader: `game_profiles.py`

- It reads the file once, when the module is loaded, by the path of the module's own folder; never by the current
  folder, never from another tree, never again while the program runs. Each worker process loads it the same way
  and then holds ordinary unchangeable objects.
- It reads strictly, with Python's standard JSON reader and nothing else: the top level has exactly the keys
  `format` and `games`; `format` is exactly `GAME_DEFINITIONS_V1`; `games` has exactly the two games the code knows,
  `POWERBALL` and `OZLOTTO`; each game has exactly the twelve keys above; each barrel exactly its four;
  `lotterywest_gov` exactly its two **[O1]**. A key
  twice, a key missing, a key more, a number where a text is wanted, `true` or `false` where a whole number is
  wanted, a number that is not a whole number, `NaN` or `Infinity`, a date that is not a real date in the form
  `YYYY-MM-DD`: each is refused, with the file's path and what is wrong. A missing or unreadable file is refused
  the same way. **There is no default and no built-in copy to fall back on.**
- It then builds `Barrel` and `GameProfile` objects with today's classes, whose own checks stay (a barrel's range,
  the holdout's bounds and the rest).
- **[O1] The website's names** are checked as strictly, because they become part of an address: `page_name` is 1
  to 40 characters, lower-case letters, digits and hyphens only, beginning with a letter (so it can only ever be
  one step of the address, never another site or path); `game_filter_code` is a whole number from 1 to 99999.
  They are given by three new public names, beside the old ones: an unchangeable `SourceNames(page_name,
  game_filter_code)`, the read-only `SOURCE_NAMES` by game, and `get_source_names(game_id)`, which refuses an
  unknown game as `get_profile` does. `GameProfile` itself is not changed.
- **Every public name stays, with today's meaning:** `Barrel`, `GameProfile` and its methods, `POWERBALL`, `OZLOTTO`,
  `PROFILES`, `get_profile`, `legacy_powerball_game_id`. No module that uses them changes.
- The module's header is rewritten to the coding practices, and no longer says that profiles are code or that the
  module reads no file.
- **A refusal is plain.** `src/research_command.py`, once it has entered the tree and before it starts a command,
  loads the definitions and turns a refusal into one line, `REFUSED: <path>: <what is wrong>`, with the exit code
  it uses for every refusal before a command runs (2); not a traceback. This is the one other engine file that
  changes. (Neither `research.settings` nor `research.tree_lock` uses the definitions, so nothing loads them
  earlier. DEV's own `deploy` commands are not changed: there a bad file ends the command with the same message at
  the foot of a traceback.)

### 3.3 The updater uses it

The updater imports `get_profile` (as the reader, the scoring and the methods do; both ways of starting the updater
already put this tree's `src` and `src/methods`, and nothing else of the project, first on Python's path). It builds
its read-only `ERAS` once, when it is loaded:

| The updater needs | Taken from the profile |
|---|---|
| the first draw and its date | `first_draw`, `first_date` |
| the weekday of a draw | the weekday of `first_date` |
| the main numbers: how many, and the highest | barrel `MAIN`: `selected`, `high` |
| the secondary numbers, a game with a second barrel (Powerball) | that barrel: `selected`, `high`; they may equal a main number |
| the secondary numbers, a game without one (Oz Lotto) | `raw_supplementary_count`; drawn from `MAIN`, so the highest is `MAIN`'s `high`, and none may equal a main number |

- It refuses to load if a profile is not of a shape it knows: no `MAIN` barrel, more than two barrels, a barrel
  whose `low` is not 1, or a second barrel together with supplementary numbers. It never infers a definition from
  fetched draws.
- **[O1] The website's own names for a game** (the page name and the code) are taken from the master file through
  `get_source_names`; the updater holds no copy of them.
- **What stays in the updater's code:** the host, `https` on exactly `www.lotterywest.wa.gov.au`, with both of its
  checks; the pattern of the address the two names are put into; the column names of the results file. The host
  is the project's one authorised source, not a name of a game: changing it would be a change of source, which is
  the owner's decision and a reviewed code change, never an edit of a data file (point R11).
- Nothing else in the updater names a number of the games.

## 4. What changes, and what cannot

| File | Change | Part of |
|---|---|---|
| `src/methods/_common/GAME_DEFINITIONS.json` | new | the engine |
| `src/methods/_common/game_profiles.py` | becomes the reader (3.2) | the engine |
| `src/research_command.py` | the plain refusal (3.2) | the engine |
| `src/updater/results_updater.py` | Part A; `ERAS` derived (3.3); its header brought up to date, the retired comparison tool's name removed | the updater |
| `tests/test_research_updater.py`, `tests/updater_fixtures.py`, a new `tests/test_research_game_definitions.py` | section 6 | DEV only |
| `OPERATIONS_MANUAL.md` | section 5 | a root file |
| `README.md` | section 5 | DEV only |

- **Not changed:** `research_job.py`, `reader.py`, every other engine file, every method and shared helper, the
  reporting part, `deploy/`, every launcher, the settings, the method template (its use of `get_profile` is
  untouched: impact assessed, none), the local runner's rulebook.
- **Fingerprints afterwards:** the engine's changes (so every tree makes everything again once); the updater's
  changes; the reporting part's stays `db980cca4beb`; the launchers' changes (the manual). **No method's fingerprint
  changes,** so every method's `IN_PLACE_SINCE` stays and the second OV-1 series counts each method from the same
  draw as before.
- **The science:** no forecast, score, series value or report figure changes. The definitions are the same values;
  only where they are kept changes.
- Coding practices: every new or changed statement meets `doc/CODING_PRACTICES_v0_1.md`. The updater's untouched
  statements keep the first system's layout, as its header already says.

**The cost, stated before the change as the standing rule asks.** One full recalculation in each of DEV, QA and
PROD at its install: 872 s of calculation at 10 workers on the 3900X (T042), then the reports (356 s there) and
the backup. Every forecast on file for a draw already accepted is then marked as made after its result; in PROD
those are the forecasts made since the install of 7 December. The fewer draws pass before the install, the fewer
marks turn. The originals are in the backup made before the install, and nothing is restamped.

## 5. The documents (the owner's UF-07)

- **`OPERATIONS_MANUAL.md`:** section 1 ("Catching up"), section 9 (Messages: the row for the old refusal, and new
  rows) and Appendix B's command reference of `Run_Results_Updater.bat`: the five-to-sixty-month window and "widen
  --months-back" give way to the rule of section 2 (what a first fill and a catch-up print; the new REFUSED,
  VERIFY FAIL and STOP lines and what the owner may do after each; that nothing is deleted for him). Section 3
  step 1: the suite's real count and time after this work, and the sentence about tests skipped without the first
  system removed (deferred, entry 822). A short note where the infrastructure is described: the fixed game
  definitions are in one file, are not a setting, and a change to them is a scientific change. **[O1]** And how
  the website's two names for a game are changed if the website ever changes them: in DEV's master file, through
  review and an install, with one recalculation in each tree; never by editing the file in a tree.
- **`README.md` (DEV):** the top level is no longer the first system kept for comparison; QA and PROD hold 64
  methods; `Run_Reports.bat`'s exit codes 0 to 5 (all deferred, entry 822); the updater's paragraph; the master
  file.
- Nothing else is rewritten.

## 6. Tests (in the suite; invented pages and invented trees only)

**The updater** (the existing fixtures, extended to serve several searches and an empty tree):

1. A tree far behind (beyond 60 months) is caught up in one run, in several searches; the ledger gains one UPDATE
   line; the usual case is unchanged, byte for byte, in what it writes.
2. A first fill of each game, of both, and of one game while the other has results: the results file, the ledger's
   one INIT line, the read-back; the engine's reader accepts the tree.
3. Each row of 2.1: the three signs S1, S2 and S3, one at a time; a results file without a ledger and the reverse;
   a folder or a link in place of a file. Each time nothing is fetched and nothing in the tree changes. An empty
   `results/research/<GAME>` folder and a leftover grab do not block a first fill.
4. The anchor: a page that omits the last accepted draw; a first fill whose first page begins after the first
   draw. The top: a page that omits a draw dated before today; a page that repeats a heading so that the count
   passes while a draw is missing; a draw dated today that is not yet there is no fault.
5. A gap between two searches; overlapping searches that disagree; a STOP in a later search or in the second game;
   a first fill interrupted after the results file and before the ledger, then run again. Each time the accepted
   files are as they were.
6. Each game's result is printed when it is done; the lines of 2.5; the exit codes.
7. The existing tests of the job's fetch step stay and pass unchanged (STOP in one game, `--no-update`, a change
   to the updater is not a change to the engine). The two tests that require the old refusals (a tree behind the
   window; a tree with no results file) are replaced by tests 1 and 2.

**The definitions:**

8. The approved values, typed into the test independently of the file and of the code: both games, every field.
   `PROFILES` equals them, and the updater's derived `ERAS` equals its own pinned values (first draw and date,
   weekday, the main and secondary counts and highest numbers). **[O1]** The website's names are pinned the same
   way (`powerball` 5132, `oz-lotto` 5130), and the address the updater builds for a game and two dates is, byte
   for byte, the one it builds today.
9. Each kind of bad file of 3.2 is refused with its path and reason; a missing file likewise; `research_command.py`
   prints the one REFUSED line and returns 2. **[O1]** Among them: a page name with a slash, a dot, a colon, a
   space, an upper-case letter or nothing in it; a code that is zero, negative, a text or `true`.
10. The file is in the engine's inventory, so its bytes are in the engine's fingerprint and an install copies it;
    the file-form check passes it; a worker process sees the same definitions as its job.

The suite's count and time are reported as measured after the build, not promised here.

## 7. Qualification and the owner's steps (a plan; each step needs its own GO)

1. **The build,** in DEV on GitHub, on the owner's build GO after ratification; the reviewer reads the commits.
   The suite passes in the cloud on Python 3.15.
2. **On Windows, by the local runner, in the scratch folder** (rulebook section 2A; every job with `--no-update`;
   the runner never runs the updater): the suite; then a scratch copy of DEV's results with the new software is
   made again in full and compared with the copy as it was by the existing tools, as task T042 did: the science
   SAME, the reports SAME. That is the proof that moving the definitions changed no figure.
3. **The owner's installs,** each by a reviewed step sheet: DEV (pull, its job, `Make_Installable.bat INFRA`), then
   QA, then PROD, with the backup before each as always; then one ordinary `Run_Research.bat`, which shows the new
   lines of an ordinary update.
4. **The owner's real acceptance of a first fill,** once, in a throwaway tree of his. Its step sheet says how the
   tree is made; that is not designed here, and it must allow for `Create_Tree.bat` copying results in.
   `Run_Results_Updater.bat` there fills both games from their first draws. **A simple check needs no second
   source:** a results file the updater writes is made from its draws alone (`to_csv_bytes`), so the SHA-256 the
   first fill prints should equal the `master_sha256` in PROD's own ledger for the same last draw. If it does not,
   that is a finding to look into (the two files are then compared), not a reason to trust either blindly. If the
   site no longer serves the whole history, the fill STOPs and the owner decides what then; the three trees go on
   working from the histories they hold.

## 8. Choices and questions

**For the owner:**

- **O1. Where the website's own names for a game live. DECIDED by the owner, 8 December 2026, 13:58 (entry 834):
  (b), in the master file,** "so they are easy to change if needs be". (v0.1 recommended (a), in the updater,
  because a change in the master file makes every tree recalculate once; he chose (b) knowing that.)
- **O2 (later, with the install GO). When to install.** Between two draws, and the sooner the fewer marks turn
  (section 4).

**For the reviewer** (each is my choice unless you object):

- R1. S3 is "any file under `results/research/<GAME>/`", a little wider than turn 6's "science identity or a
  method's folder", for the reasons in 2.1.
- R2. Check 2 of 2.3 is stated as "the newest draw fetched is at least the newest draw dated before today". With
  the gap check and the anchor it gives turn 6's membership for every draw from the anchor upward, which is all
  that can enter the results file. It does not separately require the overlap draws below the anchor in an
  ordinary update (the page check still expects them by count). I chose it because a membership test by derived
  dates at the lower edge could STOP wrongly on an old draw whose recorded date is off the weekly rule. Say if you
  want full membership instead.
- R3. Both half-present cases are VERIFY FAIL, exit code 1. (Today a ledger without a results file is REFUSED, 3.)
- R4. The old refusal "does not overlap ... widen --months-back" is removed; its case becomes the anchor's STOP.
- R5. `--months-back` and both constants are kept, as a request for more overlap only.
- R6. A search line is printed for every search, the usual single one included.
- R7. The updater imports two things of the engine: `get_profile` and `RESEARCH_FOLDER`.
- R8. `research_command.py` changes so that a refusal of the master file is one plain line (3.2); the `deploy`
  commands are left alone.
- R9. The updater refuses a last accepted draw dated after today (2.2).
- R10. The two new checks run after the grab is written, so that a grab is kept as evidence of what was returned.
- R11 **[O1]**. Only the two names move. The host and the pattern of the address stay in the updater's code
  (3.3), and the names are given by three new public names beside `GameProfile`, which is unchanged (3.2).

## 9. Not in this paper

The ZIP side project (parked; its shared log's turn 1 is revised for this updater when the owner resumes it);
`Create_Tree.bat`, which still copies DEV's accepted results into a new tree; any other setting or definition in
the master file; any change to a method, a report or the science; Scheduled Tasks; the i5.

## 10. The changes from v0.1 [O1]

One decision, the owner's O1 (b): the summary's Part B bullet; 3.1 (the `lotterywest_gov` key in each game, and
the paragraph under the file's text); 3.2 (twelve keys; the names' own checks; three new public names); 3.3
(what the updater takes from the master file and what stays in its code); section 5 (the manual's note); tests 8
and 9; section 8 (O1 decided; new point R11). Nothing else is changed: Part A, the files that change, the cost,
the qualification plan and points R1 to R10 are v0.1's, word for word.

END.
