# RAT-157 build: the updater's first fill and catch-up, and the master file of game definitions - covering note (v0.1)

8 December 2026, 16:02. Written by the Claude web chat **on Fable 5.2**, for the reviewer's code review. The
build of `doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md` (RAT-157, decision log
entry 839), on the owner's GO of entry 841. **Built in the cloud and committed to `a_p_r_i_r_DEV/` on main; nothing
ran on the owner's PC, no website was reached, no browser was started.** It authorises no install or run: the
Windows qualification (T046), the installs and the owner's real first fill each need his own GO.

**Coding practices met** (`doc/CODING_PRACTICES_v0_1.md`), with the one standing exception the updater's header
already states: the statements carried from the first system's reviewed updater keep that program's names and
layout. Everything this build added to the updater, and all of the reader, is in the project's own style. Every
changed file is UTF-8 without a signature, no NUL, CRLF (checked with `deploy/file_form.py`: 0 faults); the code
and the master file are ASCII.

## 1. What changed

| File | Blob | Part of | What |
|---|---|---|---|
| `src/methods/_common/GAME_DEFINITIONS.json` | `08c48859` | the engine (new) | the master file; its text is the ratified specification's, character for character (checked by a script against section 3.1); generated from the old code's values, not typed |
| `src/methods/_common/game_profiles.py` | `4c3c8eb6` | the engine | becomes the file's strict reader; `Barrel`, `GameProfile` and their methods unchanged in every statement; new `DefinitionsRefused`, `SourceNames`, `SOURCE_NAMES`, `get_source_names`, `GameShape`, `GAME_SHAPES`, `read_definitions` |
| `src/research_command.py` | `50b56c26` | the engine | loads the definitions before `research`, `reports` and `update`, never before `backup`; the updater's honest last line |
| `src/research/research_job.py` | `e125309b` | the engine | the science identity is removed in `open_game`, straight after `results_on_file` succeeds (one statement moved; comments) |
| `src/updater/results_updater.py` | `003eb62d` | the updater | Part A; `ERAS` derived; header brought up to date; version 0.4 |
| `tests/test_research_updater.py` | `8a14dd14` | DEV only | 25 tests become 49 |
| `tests/updater_fixtures.py` | `0acc83a4` | DEV only | pages for several searches; trees for some games only; a draw recorded a week late |
| `tests/test_research_game_definitions.py` | `22c553f2` | DEV only (new) | 14 tests |
| `tests/test_research_reporting_job.py` | `a909614f` | DEV only | one test replaced by two (section 4, point 1) |
| `OPERATIONS_MANUAL.md` | `ea357a60` | a root file | section 5 of the specification |
| `README.md` | `5c703ee3` | DEV only | section 5 of the specification |

**Not changed:** every method and shared helper; the reporting part; `reader.py`, `science_identity.py`,
`backup.py` and every other engine file; `deploy/`; every launcher and environment script; the settings; the
method template; the local runner's rulebook. **Template impact: none.**

**Fingerprints, computed from the committed files by the project's own functions:**

| Part | Before | After |
|---|---|---|
| the engine (now 32 files: the 31 and the master file) | `dd4a3727f37d` | `5e5ab380648f` |
| the updater | `69f204cea1c2` | `cca98c3b7451` |
| the reporting part | `db980cca4beb` | `db980cca4beb` (unchanged) |
| the launchers (the manual is one of them) | `ac7575b5be0c` | `b6d99625bcee` |

No method's fingerprint changes. **The cost stands as told:** one full recalculation in each tree at its install.

## 2. Where each rule is in the code, and which test proves it

Tests are in `tests/test_research_updater.py` unless marked (D) for `tests/test_research_game_definitions.py` or
(R) for `tests/test_research_reporting_job.py`. Section numbers are the specification's.

| Rule | In the code | Proved by |
|---|---|---|
| 2.1 the paths first; absence is found, never assumed [RC1] | `kind_of` (`os.lstat`, no link followed; only `FileNotFoundError` is ABSENT), `real_folder_or_absent`, `names_in` | `AFirstFill.test_a_link_a_second_name_or_a_folder_where_a_file_must_be_is_never_taken_as_absent`; `..._a_path_that_cannot_be_examined_or_a_folder_that_cannot_be_listed_is_never_taken_as_absent` |
| 2.1 the state of a game; half pairs; hard links | `Store.state` | `AFirstFill.test_a_results_file_without_its_ledger_or_a_ledger_without_its_file_is_reported_and_left_alone`; the link test above |
| 2.1 the signs S1 to S4; what is no sign | `Store.signs_of_earlier_history`, `first_sign_under`, `Store.temporary_leftovers` | `AFirstFill.test_each_sign_of_an_earlier_history_refuses_the_fill_and_nothing_is_fetched_or_changed`; `..._empty_folders_and_a_grab_left_by_a_failed_fill_do_not_stand_in_the_way` |
| 2.1 a leftover beside a verified pair warns every run [N1]; a collision of names refuses [RC1] | `update_game` (the WARNING); `replace_atomically` | `AnInterruption.test_an_update_stopped_before_its_rename_leaves_the_pair_whole_and_the_next_run_warns_and_goes_on` |
| 2.2 the dates asked for; the catch-up; `--months-back` as overlap only | `update_game` (`start`, `mode`), `month_window`, `split_windows` (unchanged) | `AnUpdate.test_a_tree_far_behind_is_caught_up_in_one_run_however_far_back_its_last_draw_lies`; `..._the_usual_update_asks_for_the_usual_window_in_one_search_and_says_so` |
| 2.2 a last accepted draw dated after today | `update_game` | `AnUpdate.test_a_draw_dated_today_is_never_required_and_a_last_draw_dated_after_today_is_refused` |
| 2.3 the ledger check [B03, RC2] | `Store.ledger_rows`, `Store.load_verified_master` | `TheLedgerCheck` (3 tests: 18 faulty ledgers; earlier lines not examined; the read-back after a NO_CHANGE line) |
| 2.3 check 1, the anchor | `check_coverage` | `AnUpdate.test_each_fault_changes_neither_the_results_file_nor_the_ledger_and_says_why`; `AFirstFill.test_a_first_fill_must_begin_at_the_games_first_draw_and_reach_the_newest_draw_due` |
| 2.3 check 2, the accepted draws in range, by recorded date [B01] | `check_coverage` | the each-fault test; `AnUpdate.test_every_accepted_draw_in_the_dates_asked_for_must_come_back_by_its_recorded_date`; `..._a_page_that_repeats_a_heading_cannot_hide_a_missing_accepted_draw` (the real fetcher's own `fetch`, driven by a stand-in browser) |
| 2.3 check 3, the top; a draw dated today never required | `check_coverage`, `newest_draw_due` | the each-fault test; the dated-today test; the first-fill test above |
| 2.4 one grab, before the checks | `update_game` (one `write_new` of the grab, then `check_coverage`) | `AFirstFill.test_a_tree_with_no_results_is_filled_from_each_games_first_draw_as_version_1` ("exactly one grab"); the first-fill-must-begin test (each grab kept) |
| 2.4 the first fill: create-only, version 1 INIT, UTC, no invented backup, read back [RC2] | `first_fill`, `Store.create_ledger`, `ledger_line` | the filled-as-version-1 test; `..._one_game_is_filled_while_the_other_is_updated`; `AnInterruption.test_a_results_file_or_a_ledger_that_appears_during_a_first_fill_is_never_written_over_or_added_to` |
| 2.4 what an interruption leaves, and the next run [RC3] | (no code to recover: `Store.state` and the ledger check report it) | `AnInterruption` (4 tests: before the rename; between the new file and its ledger line; the first fill at each of its three writes; a file that appears) |
| 2.5 the start line, a line a search, each game's result when it is done [RC3] | `update_game`, `say_result`, `cmd_update` | the usual-update test; `AnUpdate.test_a_stop_in_the_second_game_leaves_the_first_games_update_standing_and_reported` |
| 2.5 the honest last line | `research_command.update_alone` | `TheCommandLine.test_started_by_itself_an_updater_that_does_not_finish_never_says_the_results_file_is_as_it_was` |
| 2.6 the five things the engine uses; the source and its manners | unchanged statements | the existing tests of `TheRules`, `TheCommandLine` and `TheJobFetchesFirst`, all passing unchanged |
| 2.8 the job keeps the evidence [B02] | `research_job.open_game` | `TheJobFetchesFirst.test_a_job_keeps_the_evidence_that_a_tree_has_held_a_game_when_its_results_cannot_be_read` (two jobs running); `..._with_readable_results_the_identity_is_removed_before_the_job_changes_anything_and_written_again`; (R) the two tests of section 4, point 1 |
| section 6, 7b: a whole job fills an empty tree and a repeat adds nothing but a NO_CHANGE line | (no new code) | `TheJobFetchesFirst.test_a_job_in_an_empty_tree_fills_the_game_first_and_works_it_and_run_again_adds_nothing`; `..._fills_both_games_one_after_the_other` |
| 3.1 the file's form; in the engine's inventory, fingerprint and install | (the file; no code change to `code_identity`) | (D) `TheFile` (2 tests) |
| 3.2 the approved values, pinned independently | `read_definitions`, `PROFILES`, `SOURCE_NAMES` | (D) `TheApprovedValues.test_the_profiles_and_the_source_names_are_exactly_the_approved_ones` |
| 3.2 strict reading: keys, types, strict JSON, no default | `read_definitions`, `_keyed`, `_whole`, `_text`, `_strict_object`, `_no_constant` | (D) `TheReaderRefuses` (first five tests) |
| 3.2 the two games' shapes [B04] | `GAME_SHAPES`, `_profile_of` | (D) `TheReaderRefuses.test_a_game_of_any_shape_but_the_one_the_programs_are_written_for` |
| 3.2 the website's names: one step of an address; distinct [O1, B04] | `PAGE_NAME_FORM`, `_source_names_of`, `read_definitions` | (D) `TheReaderRefuses.test_the_websites_names_can_only_be_one_step_of_an_address_and_each_game_has_its_own` |
| 3.2 one plain REFUSED line for three commands; a backup still made; no other fault dressed up [C01, N6] | `research_command.definitions_refusal`, `run_command` | (D) `BothProgramsAndTheCommands` (3 tests) |
| 3.3 the updater derives `ERAS`; holds no copy; the address unchanged; the seven columns | `era_of`, `ERAS`, `gov_url` (unchanged) | (D) `TheApprovedValues.test_the_updater_derives_its_games_from_the_same_definitions_and_holds_no_copy_of_them` |
| section 6, 10: a new process reads the same definitions | (none) | (D) `TheApprovedValues.test_a_new_process_such_as_a_worker_reads_the_same_definitions` |

## 3. What was run

- **The whole suite, in the cloud, on Python 3.15.0b4** (NumPy 2.5.5, SciPy 1.18.1, XlsxWriter 3.3.5, selenium
  installed so that the fetcher-driven tests run): **1246 tests, all OK, 4 skipped (the four
  for Windows only), in 772 seconds**, on the committed bytes. Before the build the same environment gave
  1207 tests in 786 seconds. 1207 + 24 (updater) + 14 (definitions) + 1 (reporting job) = 1246.
- **Planted faults: 57 of 57 caught.** Each is one changed statement in a copy of the tree, with the tests that
  must catch it run against it, then restored (`/home/claude/tools/planted_faults.py` in this chat's workspace;
  its list is in section 6 below, so that it can be made again). Among them: the job removing the identity
  before the results are read (the reviewer's B02, exactly as the code stood); each of the three coverage checks
  removed; the weekly date used in place of the recorded one; an unreadable path taken as absent; each sign
  dropped; a first fill that replaces; a wrong value typed into the master file.
- **`pyflakes`:** clean on every changed Python file.
- **The old and the new definitions compared before the old code was replaced:** every field of both profiles
  and every field of both of the updater's eras, equal.
- **Not run, and why:** anything on Windows (a junction can only be made there; the tests make one where a
  symbolic link is not allowed, so T046 exercises it); a real browser; the real site. The unreadable-path tests
  plant the refusal in `os.lstat` and `os.listdir`, because the cloud runs as an account that no permission
  stops.

## 4. Points for the reviewer (my choices in the build; say if you object)

1. **An existing test asserted the opposite of section 2.8 and was replaced.**
   `test_research_reporting_job.TheScienceIdentity.test_a_game_that_stops_leaves_no_identity` made the results
   file unreadable and required the identity to be gone. Under RAT-157 that is the case in which it must stay. It
   is now two tests: a game that stops after its results were read leaves no identity, and the reports are then
   refused; a game whose results cannot be read keeps its identity, and the reports are refused all the same,
   with no report file made or changed. The second is the proof of the specification's sentence that keeping the
   identity is safe.
2. **`DefinitionsRefused` is an `Exception` of its own, not a `ValueError`,** so that nothing that catches
   `ValueError` can swallow it. `research_command.py` knows it by its class name and its module's name (it cannot
   import the class when the module itself fails to load) and re-raises anything else.
3. **The reader does not itself insist on CRLF** in the master file: line endings are not part of JSON, and the
   file-form check (`deploy/file_form.py`, and the test `TheFile`) holds the form. It does insist on ASCII bytes
   with no NUL and no signature.
4. **The profiles are built in the order POWERBALL, OZLOTTO whatever the file's order,** so that nothing depends
   on the order of keys in a file.
5. **`Era` keeps its two fields for the website's names,** now filled from the master file, so that `gov_url`
   is the first system's statement unchanged. The test parses the updater's code and requires that no value of
   a game stands in it as a constant.
6. **Three small constants in the updater** besides those the specification names: `GAMES` (the order the games
   are worked), `MAIN_BARREL` and `MAIN_NUMBERS` (for `era_of`'s check of the seven columns).
7. **`append_ledger` no longer makes a ledger;** only `create_ledger` does (create-only). The fixtures' invented
   trees are made with `create_ledger`.
8. **A NO_CHANGE line is now read back too** (RC2). Before, only an UPDATE was.
9. **At most one sign of each kind is named in the refusal,** the first in sorted order, so that the message
   stays short and does not depend on the disk's own order.
10. **Python's strict CSV reader accepts a quotation mark inside an unquoted field.** A ledger line with one is
    read as text, not refused (found while writing the tests; the test uses an unclosed quoted field instead).
    Nothing rests on it: the acceptance fields are checked one by one.
11. **The start is never before the game's first date** (the specification's 2.2), which only matters for a tree
    whose last accepted draw is among the game's first.
12. **Test time stamps:** the watched updates of the tests are given distinct time stamps, because two updates
    of one tree within one second would ask for the same grab name; the owner's runs are minutes apart. The
    updater's own `utc_stamp` is unchanged.
13. **The manual's recovery advice names only the ordinary, checked ways** (`Backup.bat` first; `Restore.bat`,
    `Copy_From_PROD.bat data`; moving the leftover of a first fill out of the tree; asking first). It does not
    tell the owner to edit or copy a results file or a ledger by hand.
14. **Left for a later editorial pass, not changed here:** the manual still says "about 49 minutes" for a full
    recalculation in five places (the serial time of November; the measured times at 10 workers are in its section
    8). The specification's section 5 does not list it, so it is not touched; I suggest it rides with the next
    edit of the manual.
15. **The manual's test line** gives the count (1246) and the last time measured on Windows (1232 seconds for the
    1207 tests of 7 December, TASK_T042), labelled as that; T046 measures this build's own.

## 5. What comes next

The reviewer's code review of this commit; then, each on the owner's own GO: TASK_T046 on Windows by the local
runner (the suite, timed; a scratch copy of DEV's results made again in full by this software and compared by the
existing tools, science SAME and reports SAME); his installs of DEV, QA and PROD between two draws; his one real
first fill in a throwaway tree. The owner has also asked for a consolidated operational test plan as a pause-point
after RAT-157 is complete and accepted (entry 842); this build does not touch that.

## 6. The planted faults (each one statement; "caught" means a named test failed)

The job removes the identity before the results are read; the job never removes it; the anchor not checked; the
accepted draws in range not checked; the weekly date used for them; the top not checked; a draw dated today
required; a first fill need not begin at the first draw; no catch-up; a last draw dated after today not refused;
an unreadable path taken as absent; a folder that cannot be listed taken as empty; a link followed; a hard-linked
file accepted; each of S1, S2, S3 and S4 dropped; any folder taken as a sign; another game's backup taken as a
sign; a half pair taken as empty; signs that do not refuse; a first fill that replaces a results file that
appeared; a first fill that adds to a ledger that appeared; a collision of temporary names not named; a leftover
not warned of; a ledger without its line ending, with a byte that is not ASCII, with a wrong field count, with a
version of zero, with a first draw not compared; every ledger line examined; a line added to a ledger that is
not there; a NO_CHANGE line not read back; the results printed after all games; the updater keeping its own copy
of a website's code; the seven columns not checked; a key twice accepted; NaN accepted; true taken as a whole
number; unknown keys accepted; the count of numbers, the barrels' names, the supplementary count, a low other than
1, and the fit of main and supplementary numbers not checked; a page name matched from its start only; two games
sharing a name; a date of any form; the format not checked; text that is not ASCII accepted; a wrong highest
number and a wrong website code typed into the master file; a backup held up by the definitions; the commands not
loading the definitions first; any fault dressed up as the refusal; the updater's last line saying the file is as
it was.

END.
