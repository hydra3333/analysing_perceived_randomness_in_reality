# The results updater fills a tree from nothing and catches up as far as needed; one master file of the fixed game definitions: specification (v0.3, as ratified: RAT-157)

8 December 2026, 14:38. Written by the Claude web chat **on Fable 5.2**, on the owner's GO of 13:37 (decision log
entry 832). **v0.3 is v0.2 (beside it, commit `13d3170d`) with the focused corrections the reviewer asked for in
its CONDITIONAL DESIGN PASS of v0.2**
(`exchange/ChatGPT_Updater_Fill_And_Game_Definitions_Specification_Review_v0_1_20261208.md`,
commit `a5322a70`, blob `ae8d87fd`): findings UFV-B01 to UFV-B04 and UFV-C01. Each change is
marked, for example **[B01]**; section 11 lists them by finding. v0.2's own change, the owner's choice O1 (b)
(entry 834: the website's names for a game in the master file), stays, marked **[O1]**. **Status: RATIFIED as
RAT-157 by the owner (8 December 2026, 14:55; decision log entry 839), after the reviewer's DESIGN PASS of v0.3
(the focused recheck
`exchange/ChatGPT_Updater_Fill_And_Game_Definitions_Specification_Focused_Recheck_v0_1_20261208.md`,
commit `753853c8`, blob `fb44cc8f`). As the owner ratified it, this text is the candidate v0.3
(`exchange/`, commit `2765cfa8`, blob `5dfa40fc`) with the status words changed, the reviewer's four bounded
clarifications of that recheck carried in, and one sentence corrected from the evidence of entry 838; each such
change is marked **[RC1]** to **[RC4]** and section 12 lists them. It authorises no code, build, install, run or
PC work by itself.** **Section 13 was added afterwards, on the owner's decisions and GO of 8 December 2026 (decision
log entries 845 and 849): the corrections that followed the reviewer's review of the build. After the
reviewer's BUILD PASS of them (entry 851), the owner accepted the corrected build and section 13: RAT-158
(entry 852).** Basis: the
owner's decisions (entries 827, 830, 832, 834); the requirements
both AIs agreed in `exchange/ZIP_Requirements_Joint_Discussion_v0_1_20261207.md`, turns 2 to 7 (rows UF-01 to UF-09);
the code at main `bc97b124`, read in full for this paper: `src/updater/results_updater.py`,
`src/methods/_common/game_profiles.py` and every use of its names, `src/research/research_job.py` (the fetch step,
`settle_infrastructure`, `run_game`), `src/research/reader.py` (`results_on_file`), `src/research_command.py`,
`src/research/code_identity.py`, `src/research/variant_lists.py`, `deploy/file_form.py`,
`tests/test_research_updater.py`, `tests/updater_fixtures.py`; and, for v0.3, `src/research/science_identity.py`,
`src/reporting/report_inputs.py` (how the reports use the science identity) and `src/research/backup.py`. Two
things were computed in the cloud from the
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
  first draw and accepts it as version 1. A half-present or damaged history is reported and never rebuilt.
  Three checks are added to prove nothing is missing **[B01]**; every existing check stays. The research job no
  longer removes the evidence the new guard relies on when a game's results cannot be read **[B02]**.
  `--months-back` no longer limits how far back a catch-up reaches.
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

**The paths first [B03].** `source_data`, `source_data/backups`, `source_data/grabs` and
`results/research/<GAME>`, where they exist, must be real folders; the results file and the ledger, where they
exist, must be ordinary files. A symbolic link, a junction, a link that leads nowhere, or anything that cannot be
read or listed, at any of these, is VERIFY FAIL (exit code 1) naming the path. The tree's own folder was checked
when the command entered the tree. It is not a general audit of the disk.

**[RC1] "Absent" means found to be absent, and nothing else.** Python's convenient tests (`is_file`, `is_dir`,
`exists`) can answer "no" when the truth is that the path could not be examined. So the build asks without
following links (an explicit `lstat` or directory listing) and treats only a genuine "not found" as absent; any
other error is VERIFY FAIL naming the path. The same holds for the folders above the game's research (`results`
and `results/research`) and for every folder the search for signs passes through: a link or a junction among
them is refused. The results file and the ledger must each be an ordinary file with one name only (a hard-linked
file is refused, as the engine's reader already refuses it). This is limited to the named paths and the search
for signs; it adds no general hardening against files changing while they are read.

| Results file | Ledger | Signs of an earlier history | What the updater does |
|---|---|---|---|
| an ordinary file | an ordinary file | (not looked at) | the pair is verified: the ledger is well formed (2.3, the ledger check), the file is the one the ledger's last line names, holds consecutive valid draws from the first, and agrees with the counts (`load_verified_master`). Then an update (2.2). |
| absent | absent | none | a **first fill** (2.2, 2.4). |
| absent | absent | one or more | REFUSED, exit code 3. It names what it found. Nothing is fetched or written. |
| present | absent | (not looked at) | VERIFY FAIL, exit code 1. It names both paths. Nothing is fetched, written, repaired or deleted. |
| absent | present | (not looked at) | VERIFY FAIL, exit code 1, the same way. |

**The signs of an earlier history** (existence only; nothing is opened or parsed):

- S1: a file in `source_data/backups` whose name begins `<GAME>_master_draws_` (the updater's own backup of an
  earlier results file);
- S2: a file in `source_data` whose name begins `<GAME>_results_master.csv.part-` (a results file whose writing was
  interrupted). The updater makes no temporary file for a ledger, so there is no ledger counterpart;
- S3: any file anywhere under `results/research/<GAME>/` (the game's research: its science identity, its methods'
  lists, its series, its reports);
- S4 **[B02]**: a method's folder, `results/research/<GAME>/variants/<family>/<variant>`, even an empty one (turn
  6's sign, kept beside S3). Other empty folders do not count.

A grab is not a sign: a grab is written before anything is accepted, so a first fill that failed leaves one, and
running again must be allowed. A folder that cannot be listed is VERIFY FAIL as above, never "no sign". The
updater takes the folder names from `research.variant_lists` (`RESEARCH_FOLDER`, `VARIANTS_FOLDER`), so that they
are defined once.

**A leftover temporary file beside a verified pair [B03].** If the results file and its ledger verify and a file
`<GAME>_results_master.csv.part-<number>` lies beside them, an earlier update was interrupted before its rename:
the accepted pair is whole (that is what the verification shows) and the leftover is debris. The updater says so
on every run, loudly, naming the file (`[MASTER] WARNING: ... was left by an interrupted update; it is not part of
the accepted results; look at it, then delete it yourself`), and goes on. It never deletes it. In every other
state a leftover is a sign (S2) or lies beside a pair that already fails. **[RC1]** A leftover is never taken
as accepted data. One that is not an ordinary file, or cannot be examined, is VERIFY FAIL like any other path.
And if the temporary name an update needs already exists (a leftover that happens to carry the same process
number), its create-only write fails, as today: the updater ends with a named file failure and writes over
nothing. (Point N1, section 8: the review asked
for leftovers to be refused "rather than silently proceed"; a warning on every run is not silent, and refusing a
verified pair would stop every update until the owner deleted a file by hand, with no gain in safety.)

Why S3 is "any file" and not only the science identity or a method's folder: it is one simple test, and it is the
safer one. An engine change deletes the methods' lists and the series before the fetch but leaves the identity and
the reports (`settle_infrastructure`), and the only file a job writes under `results/research` before fetching is
the engine's stored fingerprint, `results/research/INFRASTRUCTURE`, which lies above the games' folders. So a tree
that has worked the game still shows it, and a new tree shows nothing, **provided the research job itself does
not remove the evidence: today it can, and 2.8 corrects that [B02].**

**The limit of the guard [B02].** If a tree has lost its results files, its backups of them and every trace of the
game's research, nothing is left to tell it from a new tree, and the updater will make a first fill. That cannot
be avoided, and it is a limitation, not proof that a fresh history is right for such a tree. The printed FIRST
FILL lines and the ledger's INIT line say plainly what was done. (Section 13, BR-B02, states one more case of
this limit, which the owner has accepted: an engine rebuild can remove the last sign before the updater looks.)

What the owner is told, for example:

    [MASTER] REFUSED: POWERBALL: this tree holds no results file and no ledger, but it has held this game before
    (found: results\research\POWERBALL\SCIENCE_IDENTITY.json). The updater does not rebuild a lost history by
    itself. Restore source_data from a backup; or, to start this game afresh on purpose, first move
    results\research\POWERBALL and the files named above out of the tree.

    [MASTER] VERIFY FAIL: POWERBALL: source_data\POWERBALL_results_master.csv is there but its ledger
    source_data\POWERBALL_results_master_ledger.csv is not. A first fill may have been interrupted, or the ledger
    was lost. Nothing was changed. Find out which before doing anything: see OPERATIONS_MANUAL.md section 9.

The manual's section 9 then says what the owner may do in each case, keeping every file as evidence until he has
decided. The updater itself never deletes or renames.

### 2.2 The dates asked for

- `usual_start`: the first day of the month `months_back` months before this one (today's `month_window`).
- **An update** (the game has accepted results): the start is the earlier of `usual_start` and the date of the last
  accepted draw, as the results file gives it; never earlier than the game's first date. So the usual overlap is
  checked as now, and a tree that is behind is reached however far back its last draw lies.
- **A first fill:** the start is the game's first date.
- The end is today (the PC's date), as now. If the last accepted draw is dated after today, the updater refuses
  (exit code 3) and says only that: the last accepted draw's date is after this PC's date. It guesses no cause,
  and nothing ever changes the PC's date.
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

**The ledger check [B03]** is added to the verification of a pair, so before anything is fetched and before any
line is added. The ledger's bytes must be ASCII; its first line must be exactly the ledger's columns (as now); it
must end with a line ending; and its last line, read strictly, must have exactly as many fields as the first,
with whole numbers in `version`, `last_draw` and `draw_count`. **[RC2]** Every field of that last line that
acceptance rests on must be valid and must agree with the results file: `version` a whole number of at least 1;
`master_sha256` 64 hexadecimal characters, equal to the file's; `first_draw`, `last_draw` and `draw_count` whole
numbers equal to the file's first draw, last draw and count. Otherwise VERIFY FAIL naming the file and what is
wrong: a named failure, never a traceback or an uncaught fault of reading or type, and never a repair, a
tidying of the line, or a line added after a line cut short. The ledger's form is not otherwise changed: lines
are written as now (CRLF), nothing already there is rewritten, and a run that finds nothing new still adds its
NO_CHANGE line with today's fields, read back like any other. Earlier lines are not examined again: this is not
a check of the ledger's whole history. (Today the ledger is read leniently and added to at its end, so a last
line cut short could be accepted, or have the next line joined to it.) Every line the present updater has added
is a whole line ending CRLF, so the ledgers of trees it has updated pass.

**Three checks are added [B01],** straight after the one grab is written (so that what the site returned is kept,
as it is today for every failure after that point) and before anything else:

1. **The anchor.** For an update, the draws fetched must include the last accepted draw. For a first fill, the
   first draw fetched must be the game's first draw. Otherwise STOP (exit code 2): the searches did not return a
   draw they must contain. (Today any overlapping draw is enough, and with none it refuses and asks for a wider
   window. That refusal goes: the updater now reaches back by itself.)
2. **The accepted draws in range [B01].** For an update, every accepted draw whose date, as the results file
   records it, is on or after the start and before today must be among the draws fetched. Otherwise STOP (exit
   code 2), naming the draw numbers. The recorded date is used, not the weekly rule's, so that an old draw whose
   recorded date is off the weekly rule (a warning, by design) is asked for where the site will show it. This is a
   comparison with the results file already verified; it adds no fetch and no clock. Each of those draws is then
   compared in full with the tree's own, as now.
3. **The top.** The newest draw fetched must be at least the newest draw that the weekly rule dates before today.
   Otherwise STOP (exit code 2), naming the draws that are missing.

Why these are enough. The gap check already requires the draw numbers fetched to run upward by one. Check 2
requires the whole overlap asked for, across every search and every seam between searches, by draw number, so a
page cannot pass by showing a heading twice while an accepted draw is missing. With the anchor, the draws fetched
are every draw from the anchor to the newest fetched, so nothing can be missing among the new draws but at the
top, which check 3 covers. For a first fill, where the tree has nothing to compare, the anchor, the gap check and
the top give the same coverage by number. **Check 3 is the page check's own expectation** ("the draws dated
strictly between the dates asked for", by the weekly rule), applied to the whole range and by number. **It is not
a new rule about the newest draw and no proof of what the site has published:** a draw dated today is never
required, as now; nothing is assumed about publication times or time zones; the weekday check and the date
warnings are unchanged. If a real draw's recorded date ever made checks 2 and 3 disagree, the updater STOPs and
says which draw; the meaning of a date is not quietly changed.

### 2.4 The order of the writes, for an update and for a first fill [B03]

1. Every search is fetched and parsed; overlapping searches must agree; the draws are kept to the dates asked
   for; the gap check.
2. **The grab is written, once** (create-only, as now; the folders under `source_data` are made as needed).
3. The three checks of 2.3. For an update, the equality of the overlap and the consecutive new draws, as now.

Up to here nothing accepted has been touched: after any failure so far the results file and the ledger are byte
for byte as they were, and the grab is kept.

**An update** then goes on as today: the old file is copied to `source_data/backups` (create-only), the new file
is written beside the old and renamed over it, one UPDATE line is added to the ledger, and the pair is read back.

**A first fill** then goes on differently, because nothing may be replaced:

4. The whole series is checked with `validate_series` (consecutive from the game's first draw, every draw valid),
   which gives the date warnings.
5. The results file is written **create-only** (the existing `write_new`, which fails if the file is there). It is
   never renamed over anything: a first fill uses no replacing step at all. If a results file has appeared since
   the state was read, the write fails, the updater stops with VERIFY FAIL and nothing is replaced.
6. The ledger is written **create-only** too, its header line and its one line in a single write: `version` 1,
   the time in UTC **[RC2]**, `action` INIT, the file's SHA-256, `first_draw`, `last_draw`, `draw_count`,
   `added_count` (all of them), `added_first`, `added_last`, the grab's name and SHA-256, no backup, the
   updater's version and SHA-256, and a
   note saying it is a first fill from the official source with no earlier results to compare. **[RC2]** Every
   column of the existing ledger is filled as an UPDATE line fills it; the two backup columns are left empty,
   because there was no earlier file: no backup is invented. A ledger that has appeared meanwhile is never added
   to: VERIFY FAIL.
7. The pair is read back and checked (`load_verified_master`).

The tree's lock is what keeps two programs from doing this at once; the create-only writes are a second fence,
not a new transaction system. INIT is the word already used for a ledger's first line. **[RC4]** That is now
checked on real files (decision log entry 838; a copy of PROD's `source_data` attached by the owner and read by
Claude with the updater's own functions; no production data is committed): both of PROD's ledgers begin with
version 1, action INIT, and are well formed throughout (9 whole lines each, 17 fields, CRLF), so the ledger check
of 2.3 passes them as they stand; both results files pass `validate_series` with no date warning and no draw
dated off the weekly rule, and each is reproduced byte for byte by `to_csv_bytes`; the three checks of 2.3,
replayed on the 12 real grabs on file, all pass. This is evidence from Claude's reading, welcomed by the reviewer
and not independently qualified by it. The engine's reader uses only the last line's version, SHA-256 and last
draw, so it reads a first-filled tree as any other.

**After an interruption, evidence may remain, and that is intended.** A PC that stops during step 5 or between
steps 5 and 6 leaves a results file (perhaps cut short) without a ledger; during step 6, perhaps a ledger cut
short as well. For an update, a stop between the rename and the ledger line leaves a new results file that the
ledger's last line does not name, with the old file safe in `source_data/backups`. In each case the next run
finds a state of 2.1 that is not a verified pair, reports it with the paths, and changes nothing. Nothing new is
built to recover: the owner decides, with the manual's section 9, and every file is kept until he has.
**[RC3]** One interruption is different: an update stopped before its rename leaves the accepted pair whole and
a leftover temporary file; the next run verifies the pair, gives 2.1's warning and goes on.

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
- **The last line of `Run_Results_Updater.bat` is made honest [B03].** Today, after any failure,
  `research_command.py` ends with "The results file is as it was unless an update was reported". That is untrue
  when a failure comes after a results file was put in place and before its ledger line or its reading back. The
  line becomes: it did not finish (exit code n); see above; **do not assume the results files are unchanged**: the
  next run checks each against its ledger before anything else and says what it finds. It asserts no rollback.
- In a research job the fetch step is as it was: a first fill or a catch-up happens there, and the job then works
  the game (the one change to the job is 2.8). A STOP still means nothing more is fetched in that job, for either
  game. With `--no-update` the updater is not loaded, and a tree with no results stops that game as now.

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
  `main(argv, root)`. The job's use of the updater does not change (its one change, 2.8, is elsewhere).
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

### 2.8 The research job keeps the evidence [B02]

**The fault, in today's code.** `run_game` calls the fetch step, which lets the job go on when the updater does
not finish, a refusal included; it then removes the game's science identity without condition; only then does
`open_game` read the results (`results_on_file`). So in a tree whose results files are lost and whose only trace
of the game is its science identity, the first job is refused a first fill (sign S3), removes the identity, and
stops the game because there are no results; the second job finds no sign and fills silently. The job destroys
the evidence the guard needs.

**The correction.** The removal moves to the first moment the job is about to change the game's stored science:
inside `open_game`, immediately after `results_on_file` has succeeded and before anything else there. `open_game`
has one caller, `run_game`, and `remove_identity` has this one use. With readable results nothing changes: the
identity is removed before the job alters anything and written again only when all is done, exactly as now. With
results that cannot be read, the game stops as now and the identity stays.

**Why keeping it is safe.** An identity left in place can never pass stale science off as current: the reports
read the accepted results before they look at the identity, and refuse when the results cannot be read
(`report_inputs.py`); with readable results they compare the stored identity with the one worked out afresh and
refuse on any difference.

**The file changed:** `src/research/research_job.py`, an engine file. It adds nothing to the cost: the engine's
fingerprint changes once in any case.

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
- **Every field has one type [B04]:** `version` and `era_id` are non-empty ASCII texts; `first_draw` a whole number
  of at least 1; `first_date` a date; `barrels` a list of objects; `raw_supplementary_count` a whole number of at
  least 0; `holdout_first` and `holdout_last` whole numbers or both `null`; `nominal_draw_time`, `timezone` and
  `closing_time_utc` each a text or `null`. Every fault is reported the same way: the file's path, the place in it
  (for example `games.OZLOTTO.barrels[0].high`) and the reason.
- **The shape of each game is the one the programs are written for, and nothing else is accepted [B04].** The
  reader holds, in code, the shape of the two games, and checks the file against it:

  | Game | Barrels, in this order | `low` | `selected` | `raw_supplementary_count` | Besides |
  |---|---|---|---|---|---|
  | `POWERBALL` | `MAIN`, then `POWERBALL` | 1 and 1 | 7 and 1 | 0 | |
  | `OZLOTTO` | `MAIN` | 1 | 7 | 3 | 7 + 3 must not exceed `MAIN`'s `high` |

  A third barrel, a barrel of another name, another order, six or eight main numbers, a `low` other than 1: each
  is refused by the reader, in every program, before anything else runs. Why: the results file has seven main
  columns and each game's own secondary columns, and the updater's draw check and the engine's reader of draws
  are written for exactly that; a file that passed general checks with another shape would make them disagree.
  This is not a general framework for new games, and **it repeats no value**: the highest numbers, the first
  draw and its date, the versions and the website's names are in the file alone. A game of another shape would
  be a new era: an owner's decision and a code change, never an edit of the file.
- It then builds `Barrel` and `GameProfile` objects with today's classes, whose own checks stay (a barrel's range,
  the holdout's bounds and the rest).
- **[O1] The website's names** are checked as strictly, because they become part of an address: `page_name` is 1
  to 40 characters, lower-case letters, digits and hyphens only, beginning with a letter (so it can only ever be
  one step of the address, never another site or path); `game_filter_code` is a whole number from 1 to 99999.
  They are given by three new public names, beside the old ones: an unchangeable `SourceNames(page_name,
  game_filter_code)`, the read-only `SOURCE_NAMES` by game, and `get_source_names(game_id)`, which refuses an
  unknown game as `get_profile` does. `GameProfile` itself is not changed. **[B04]** The page name must match the
  rule from its first character to its last, and the two games must have different page names and different
  codes, so that one game can never be fetched as the other. These checks say the names are well formed and
  distinct; they do not, and cannot, say that the website still uses them.
- **Every public name stays, with today's meaning:** `Barrel`, `GameProfile` and its methods, `POWERBALL`, `OZLOTTO`,
  `PROFILES`, `get_profile`, `legacy_powerball_game_id`. No module that uses them changes.
- The module's header is rewritten to the coding practices, and no longer says that profiles are code or that the
  module reads no file.
- **A refusal is plain, for the commands that use the definitions [C01].** `src/research_command.py`, once it has
  entered the tree, loads the definitions before it starts `research`, `reports` or `update`, and turns that
  refusal, and no other fault, into one line, `REFUSED: <path>: <what is wrong>`, with the exit code it uses for
  every refusal before a command runs (2); not a traceback. So a bad file is refused before any job starts, any
  lock is taken for it, or any page is fetched. **[RC1]** The reader raises a refusal of its own, distinct from
  every other fault and carrying the path and the reason, and only that refusal is turned into the plain line;
  an unexpected fault is never dressed up as one.
- **`Backup.bat` does not depend on the file [C01].** A backup is how the owner preserves a tree that is in
  trouble, so the `backup` command does not load the definitions and must work with the file bad or missing.
  Checked in today's code by importing them in a fresh Python: `research.settings`, `research.tree_lock` and
  `research.backup` load nothing of `game_profiles`; `research.research_job` and `reporting.report_job` do. The
  build keeps it so, and a test holds it (section 6). (A backup still needs what it always needs: a tree it can
  read and a place to write.) DEV's own `deploy` commands are not changed: there a bad
  file ends the command with the same message at the foot of a traceback.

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

- **[B04] The shape is already assured by the reader (3.2), for both programs alike.** The updater adds one check
  of its own when it is loaded: its results file has seven main columns, a fixed part of the file's form that
  stays written in the updater (`header`, `validate_draw`, the reading of a file); it refuses to load unless
  `MAIN`'s `selected` is that same seven. The seven is not derived from the master file and `Era` gains no field
  for it. It never infers a definition from fetched draws.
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
| `src/research_command.py` | the plain refusal for three commands, not for `backup` (3.2) **[C01]**; the updater's honest last line (2.5) **[B03]** | the engine |
| `src/research/research_job.py` | the science identity is removed only once the results have been read (2.8) **[B02]** | the engine |
| `src/updater/results_updater.py` | Part A; `ERAS` derived (3.3); its header brought up to date, the retired comparison tool's name removed | the updater |
| `tests/test_research_updater.py`, `tests/updater_fixtures.py`, a new `tests/test_research_game_definitions.py`, and the job's and the command's existing test files where section 6 adds to them | section 6 | DEV only |
| `OPERATIONS_MANUAL.md` | section 5 | a root file |
| `README.md` | section 5 | DEV only |

- **Not changed** (for `reader.py` see section 13, BR-B01, which replaces this for that file): `reader.py`,
  `science_identity.py`, `backup.py`, every other engine file, every method and
  shared helper, the reporting part, `deploy/`, every launcher, the settings, the method template (its use of
  `get_profile` is untouched: impact assessed, none), the local runner's rulebook.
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
  VERIFY FAIL, STOP and WARNING lines and what the owner may do after each, keeping every file as evidence
  until he has decided; that nothing is deleted for him **[B03]**). Section 3
  step 1: the suite's real count after this work, its time **as measured on Windows by the qualification task
  (section 7 step 2), not carried over from the cloud [C01]**, and the sentence about tests skipped without the
  first system removed (deferred, entry 822). A short note where the infrastructure is described: the fixed game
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
   line. In the usual case the results file's bytes and the ledger line's fields of substance (action, SHA-256,
   draws, counts, added range) are what today's updater gives for the same pages **[C01]**; the time, the
   updater's version and its own SHA-256 differ, as they must.
2. A first fill of each game, of both, and of one game while the other has results: the results file, the ledger's
   one INIT line, the read-back; the engine's reader accepts the tree.
3. Each row of 2.1: the four signs S1 to S4, one at a time (S4 an empty method folder) **[B02]**; a results file
   without a ledger and the reverse; a folder, a link, a junction or a link that leads nowhere in place of a file
   or of one of the folders **[B03]**. Each time nothing is fetched and nothing in the tree changes. An empty
   `results/research/<GAME>` folder, an empty `variants` folder and a leftover grab do not block a first fill. A
   leftover temporary file beside a verified pair gives the WARNING and the update goes on; the file is still
   there afterwards.
4. The anchor: a page that omits the last accepted draw; a first fill whose first page begins after the first
   draw. **The accepted draws in range [B01]:** an ordinary update whose page omits the earliest accepted draws
   asked for while repeating a heading so that the count passes (the review's example); the same at a seam
   between two searches; an accepted old draw whose recorded date is off the weekly rule, near the lower edge,
   present (no fault) and then absent (STOP). The top: a page that omits a draw dated before today; a draw dated
   today that is not yet there is no fault.
5. A gap between two searches; overlapping searches that disagree; a STOP in a later search: each time the
   accepted files of the game that failed are byte for byte as they were. **[RC3]** A STOP or a failure in the
   second game leaves the first game's completed update standing, its result line already printed; only the
   failing game's accepted files are unchanged, and nothing printed suggests that the first game was undone.
   **Interruptions [B03],** each by a planted failure: an update stopped before its rename (accepted files
   unchanged; **[RC3]** the next run verifies the pair, gives the WARNING and goes on with its update); an update
   stopped between the rename and the ledger line; a first fill stopped while the results file is written,
   between the results file and the ledger, and while the ledger is written. After each of those four, what
   remains is as 2.4 says (evidence may remain), and the next run reports the state with its paths, fetches
   nothing and changes nothing. A results file or a ledger that appears during a first fill is never written
   over or added to. **[RC1]** Where the test platform allows it: a path or a folder above it that cannot be
   read, and a link that leads nowhere, are VERIFY FAIL and never taken as absent.
5a. **The ledger check [B03]:** a ledger whose last line is cut short, has a field too few or too many, lacks its
   line ending, or holds a byte that is not ASCII: VERIFY FAIL naming the file, no traceback, nothing added to it.
   **[RC2]** Likewise a last line whose version is zero or not a number, whose SHA-256 is not 64 hexadecimal
   characters, or whose first draw, last draw or count disagrees with the results file. After every acceptance
   write, a NO_CHANGE line included, the pair is read back whole.
6. Each game's result is printed when it is done; the lines of 2.5; the exit codes.
7. The existing tests of the job's fetch step stay and pass unchanged (STOP in one game, `--no-update`, a change
   to the updater is not a change to the engine). The two tests that require the old refusals (a tree behind the
   window; a tree with no results file) are replaced by tests 1 and 2.
7a. **The job keeps the evidence [B02]:** a tree with a game's science identity and neither results file nor
   ledger: two research jobs one after the other, with an injected updater; neither fetches nor fills, the game
   stops both times, and the identity is still there, byte for byte. A tree with readable results: the identity
   is removed before the job changes anything and written again at the end, as now. A new tree with nothing: a
   first fill.
7b. **A whole job on invented pages [C01]:** in an empty invented tree, one research job with an injected updater
   makes the first fill of a game and then works it to the end (forecasts, scores, both series, the identity);
   the same job run again finds no new draw: **[RC3]** the updater adds its NO_CHANGE line to the ledger, as
   today, and no new forecast, score or series line is written.
7c. **The honest last line [B03]:** started by itself, an updater that fails after a results file was put in place
   ends with the new line of 2.5 and never says the file is as it was.

**The definitions:**

8. The approved values, typed into the test independently of the file and of the code: both games, every field.
   `PROFILES` equals them, and the updater's derived `ERAS` equals its own pinned values (first draw and date,
   weekday, the main and secondary counts and highest numbers). **[O1]** The website's names are pinned the same
   way (`powerball` 5132, `oz-lotto` 5130), and the address the updater builds for a game and two dates is, byte
   for byte, the one it builds today.
9. Each kind of bad file of 3.2 is refused with its path, the place in the file and the reason; a missing file
   likewise. **[B04]** Among them, files that are well formed in general and of the wrong shape: a third barrel;
   a barrel named otherwise; the two barrels in the other order; `MAIN` with six selected; a `low` of 2; Oz Lotto
   with a `high` of 9; Powerball with supplementary numbers; a wrong type in each field in turn, the nullable
   ones included; the two games given the same page name, or the same code. Each is refused the same way in both
   programs: when the engine's modules load, and when the updater is loaded, before any page is asked for.
   **[C01]** With such a file, `research`, `reports` and `update` each print the one REFUSED line and return 2,
   and `backup` makes its backup. **[O1]** Among them: a page name with a slash, a dot, a colon, a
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
   SAME, the reports SAME. **[C01] SAME is those tools' established meaning:** every forecast, score and series
   value equal on the same accepted results (one snapshot, copied once; nothing fetched), with the differences
   they already recognise and report (what was made after its result, the times of making, the engine's
   fingerprint). That is the proof that moving the definitions changed no figure. The suite's time on Windows is
   taken from this task for the manual.
3. **The owner's installs,** each by a reviewed step sheet: DEV (pull, its job, `Make_Installable.bat INFRA`), then
   QA, then PROD, with the backup before each as always; then one ordinary `Run_Research.bat`, which shows the new
   lines of an ordinary update.
4. **The owner's real acceptance of a first fill,** once, in a throwaway tree of his. Its step sheet says how the
   tree is made; that is not designed here, and it must allow for `Create_Tree.bat` copying results in.
   `Run_Results_Updater.bat` there fills both games from their first draws. **A simple check needs no second
   source:** a results file the updater writes is made from its draws alone (`to_csv_bytes`), so the SHA-256 the
   first fill prints should equal the `master_sha256` in PROD's own ledger for the same last draw. If it does not,
   that is a finding to look into (the two files are then compared), not a reason to trust either blindly.
   **[C01]** If PROD's ledger has no line for that same last draw (PROD is ahead or behind on the day), that is
   said, and the draws the two files have in common are compared instead. This compares two of the owner's own
   files; it fetches nothing from a second source. **[RC4]** Entry 838 showed that PROD's two files today are
   exactly what `to_csv_bytes` gives for their draws, so the comparison is sound. It shows nothing about the
   website: whether the official search still serves the whole history stays unverified until this step. If the
   site no longer serves the whole history, the fill STOPs and the owner decides what then; the three trees go on
   working from the histories they hold.

## 8. Choices and questions

**For the owner:**

- **O1. Where the website's own names for a game live. DECIDED by the owner, 8 December 2026, 13:58 (entry 834):
  (b), in the master file,** "so they are easy to change if needs be". (v0.1 recommended (a), in the updater,
  because a change in the master file makes every tree recalculate once; he chose (b) knowing that.)
- **O2 (later, with the install GO). When to install.** Between two draws, and the sooner the fewer marks turn
  (section 4).

**For the reviewer.** The review's dispositions of R1 to R11, and where each condition is met:

| Point | The review | In v0.3 |
|---|---|---|
| R1 (S3 any file) | ACCEPT, subject to B02 and B03; keep actual method folders; fail closed | S4 added; the paths first; 2.8 |
| R2 (completeness) | CONDITIONAL, B01 | check 2 of 2.3, by recorded dates; anchor, gap and top kept |
| R3, R4, R5, R6, R9 | ACCEPT | unchanged; R9's refusal guesses no cause (2.2) |
| R7 (two imports) | ACCEPT; own-tree paths; no path changes at run time | now three names: `get_profile`, `get_source_names`, and `RESEARCH_FOLDER` with `VARIANTS_FOLDER` from the same module |
| R8 (plain refusal) | ACCEPT with C01 | three commands; `backup` independent (3.2) |
| R10 (grab first) | ACCEPT; B03: exactly one grab | 2.4 |
| R11 (website names) | ACCEPT; B04 strict shape | 3.2 |

**New points of v0.3. All six were ACCEPTED by the reviewer in the focused recheck, with the bounded
clarifications that section 12 records:**

- N1 **[B03]**. A leftover temporary file beside a pair that verifies is a loud WARNING on every run, not a
  refusal (2.1). In every other state it refuses, as you asked. Say if you want the refusal there too.
- N2 **[B03]**. A first fill writes its results file and its ledger create-only with the existing `write_new`,
  with no temporary name and no rename (2.4). A stop during the write leaves a file cut short without a ledger,
  which the next run reports like any other half-present state.
- N3 **[B03]**. The ledger check looks at the first line, the last line and the file's end only (2.3).
- N4 **[B04]**. The two games' shapes are a small table in the reader's code; the updater keeps its seven main
  columns as a fixed part of the file's form and refuses to load if `MAIN`'s `selected` is not seven (3.2, 3.3).
- N5 **[B02]**. The identity's removal moves into `open_game`, straight after `results_on_file` (2.8), as you
  suggested; I found no other caller of either function.
- N6 **[C01]**. How `research_command.py` knows the definitions' refusal from any other fault is left to the build
  (by the class's name, as the job already knows the updater's `Stop`, is one way), with the rule that nothing
  else is turned into the plain line.

**For the owner, to know (no decision asked):**

- **What "easy to change" means for the master file, after B04.** The values are in one place and easy to edit:
  the highest numbers, the first draw and date, the versions, the website's two names. The shape of a game (which
  barrels, seven main numbers, three supplementaries) is fixed in the programs, because the results files and
  the checks are built on it; the file is refused if it says otherwise. Any change to the file is an engine
  change with one recalculation in each tree, and a change to a game's numbers would be a new era, his decision.
- **A leftover from an interrupted update does not block him (N1):** the updater warns every time and carries on,
  so that "it just works" holds where the accepted results are provably whole.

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

## 11. The changes from v0.2, by finding

| Finding | What changed | Where |
|---|---|---|
| UFV-B01, the overlap asked for | a third check: every accepted draw in the dates asked for, by its recorded date, must be fetched; the reasoning rewritten; the top stated as the existing expectation, not proof of publication | 0; 2.3; test 4; R2 |
| UFV-B02, the evidence | the job removes the science identity only after the results have been read; sign S4; the residual case stated as a limitation | 0; 2.1; 2.8 (new); 4; tests 3, 7a |
| UFV-B03, interruptions and endings | the paths first (links, junctions); a leftover beside a verified pair; the ledger check; one grab; create-only first fill; what remains after an interruption; the updater's honest last line; the manual keeps evidence | 2.1; 2.3; 2.4 (rewritten); 2.5; 4; 5; tests 3, 5, 5a, 7c |
| UFV-B04, strict definitions | every field typed; the two games' shapes fixed in the reader; names full-matched and distinct; the updater's seven columns stated as the file's form | 3.2; 3.3; test 9 |
| UFV-C01, recovery and qualification | `backup` independent of the file; test 1's comparison; SAME defined; a whole job on invented pages; the SHA comparison when no line matches; Windows time measured | 3.2; 5; tests 1, 7b, 9; 7 |

Also: R9's refusal guesses no cause (2.2); `research_job.py` and `research_command.py`'s ending join the files
changed (4). Nothing else is changed: the dates asked for, the master file's text, the cost, the owner's
decisions and the parked ZIP work are v0.2's.

## 12. The ratification record: what was carried in when the owner ratified [RC1 to RC4]

The owner ratified v0.3 "with the reviewer's four clarifications and entry 838's correction carried into the
ratified copy" (entry 839). The reviewer's focused recheck calls them bounded clarifications for the build and
its tests, not new design. They bind the build as the rest of this text does.

| Mark | The reviewer's clarification (focused recheck, `753853c8`) | Where it is carried |
|---|---|---|
| RC1 | Fail closed means actual absence only: explicit tests that follow no link, only a genuine "not found" is absent; the folders above the game's research and every folder of the search for signs checked for links and junctions; hard-linked results file or ledger refused; scope limited to the named paths; tests of an unreadable path or ancestor and of a dangling link where supported. With N1: a suspicious leftover or a collision of temporary names is refused truthfully. With N6: only the reader's own distinct refusal becomes the plain line | 2.1; 3.2; test 5 |
| RC2 | The last ledger line: every acceptance field valid and agreeing with the file, exact field count, complete and terminated; no normalising, no line added to a torn line; the existing form and the NO_CHANGE behaviour kept; INIT fills the time in UTC and every existing column, with no invented backup; a malformed line is a named VERIFY FAIL; the pair read back after every acceptance write | 2.3; 2.4 step 6; test 5a |
| RC3 | Consistency of the tests' wording: a STOP in the second game leaves the first game's accepted update standing; after an update stopped before its rename the next run warns and goes on (N1); a repeated job writes no new forecast, score or series line, while the updater still adds its NO_CHANGE line; no message implies a rollback | 2.4; tests 5, 7b |
| RC4 | Entry 838's evidence from a copy of PROD's files replaces the candidate's sentence that the real ledgers had not been read; it is evidence from Claude's reading, not the reviewer's own qualification; the owner's real first fill stays the only test of the website; no production source data is committed | 2.4; 7 step 4 |

Nothing else differs from the candidate v0.3. A build needs the owner's separate GO.

## 13. Corrections after the review of the build [BR]

Added on 8 December 2026 on the owner's decisions and GO (decision log entries 845 and 849), after the reviewer's
CONDITIONAL BUILD PASS of the build of this specification
(`exchange/ChatGPT_RAT157_Build_Review_v0_1_20261208.md`, commit `53a5e5de`) and its answer to the consultation
(`exchange/ChatGPT_RAT157_Self_Repair_Consultation_Response_v0_1_20261208.md`, commit `12865c90`). Where this
section and an earlier one differ, this section holds. Nothing else of the text above is changed.

| Mark | Finding | What is corrected |
|---|---|---|
| BR-B01 | R157-B01: the engine's reader accepted a ledger whose last line was cut short after its first six fields, which the updater refuses | **The check of the ledger's last line (2.3) is one function, held in `src/research/reader.py` (`accepted_last_line`) and applied by the updater and by the reader alike.** So everything that reads the accepted results (the research job with or without `--no-update`, the reports, the copies between trees) refuses every ledger the updater refuses for its last line, in the same words, and repairs nothing; the updater's other checks (its folders, what it fetched, every draw of the series) stay its own [editorial, entry 857]. The check is 2.3's, with two things made explicit: a NUL is refused as a byte above 127 is, and the four whole numbers must be in their plain form (no sign, space or leading zero). The ledger's 17 columns are defined once, in `reader.py`. The results file's first draw, last draw and count are taken from its bytes (the number beginning its first line of draws, the number beginning its last, the number of such lines); that the lines are valid draws running upward by one stays each caller's own check. **This replaces section 4's "Not changed: `reader.py`" for that file and for the tests' fixtures:** `tests/research_fixtures.py` now writes the ledger in the updater's real form (17 columns, CRLF). No ledger of DEV, QA or PROD is refused by it (entry 847: every one is ASCII, CRLF, 17 fields on every line). No scientific value, view or digest changes. No cost beyond the one recalculation section 4 already states: the engine was already changed by this build |
| BR-B02 | R157-B02: an engine rebuild can delete the last sign (S3, S4) that a tree has held a game, before the updater looks | **An owner-accepted limitation; no code is changed** (the owner, entry 845: "why not simply re-calculate results and they will be the same"). It replaces the last sentence of 2.1's "Why S3 is any file" and widens "The limit of the guard": on an engine rebuild (a changed engine, `--rebuild-all`, or no recorded engine fingerprint while methods' folders exist) the job may discard the methods' lists and OV-1 files of **both** games before the updater runs, the game not worked included. If a game's results file, its ledger, the updater's backups and leftovers and every other sign of that game (its science identity and reports included) are already absent, those lists or folders could have been its last evidence. The updater can then treat that game as empty, in that job or a later one, and make a first fill, announced as FIRST FILL. The owner accepts this and the recalculation that follows. It cannot be shown that the new history equals a lost accepted one, and the times at which the deleted lists were first computed are not recreated. The scientific values are reproducible from the same official draws, methods, settings and establishment and retirement boundaries; valid method flags stay; no known accepted draw is silently replaced. The job's REBUILD line and the updater's FIRST FILL lines make the actions visible. This is a stated limitation, not a correction and not a passed test |
| BR-C01 | R157-C01: with a pair the named folders were checked for their kind but not that they can be listed, and the research path was not looked at; a matching backup's own kind was not checked | 2.1's "The paths first" is applied in every state, a pair included, before anything is fetched: `source_data`, its `backups` and `grabs`, and `results`, `results/research` and `results/research/<GAME>` must each, where it exists, be a real folder that can be listed. With a pair nothing below the game's research folder is looked at. Something named as the updater's backup of the game's results file (S1) that is not an ordinary file is VERIFY FAIL, not a sign |
| BR-C02 | R157-C02: the manual's section 9 said that moving a game's research out of a tree makes the tree count its methods from that day; said "nothing was fetched" of failures that can follow a fetch | The manual is corrected. A method's `IN_PLACE_SINCE` flag lies beside the method's software and is not reset by moving research; a deliberate restart of a game in a tree that has held it is "ask first", and no flag is edited by hand. A failure of the reading back, or a file that appeared during a first fill, says that the run had already written, and no longer that nothing was fetched or changed (`load_verified_master` says which) |
| BR-C03 | R157-C03: a real Windows junction is not shown to be refused by the suite on a PC where a symbolic link can be made | Waived by the owner (entry 845: he uses no junctions). The check stays as built and its tests stay; T046 makes no junction proof, and it is not claimed that the refusal of a real Windows junction was proved |

**Not in this specification:** the owner's self-repair of the accepted results (decision log entries 845, 846, 848
and 849; reminder R-034). Its principle is settled; it has its own focused specification after this one's
installs and the first-fill qualification. Until then a pair that does not agree stops, as written above.

END.
