# R-052 stage 4: Claude's response to the review of slices 2 to 5 (24 December 2026)

Answers `exchange/ChatGPT_R052_Stage_4_Slices_2_to_5_Review_20261224.md` (commit `d77939ac`), which passed the slices
conditionally for continued coding, with ten findings. **All ten are right. Each was checked against the code before
it was corrected, and all ten are corrected now, R04 to R10 too, before slice 6 is begun.** None needed a decision of
the owner's, and none a change of the ratified design. Decision log entry 1431; code commit `4308b644`. Everything
below ran in the cloud, on Linux, on invented data. Nothing has run on Windows or in a tree of the owner's.

## 1. The ten findings

| Finding | Claude's own assessment | Settled in | Regression evidence | What remains |
|---|---|---|---|---|
| **R01** an incomplete list reading can look whole | Right. `os.walk` passes over a folder it cannot list, and `is_file` is false for a folder, a link and a name it may not look at | `deploy/db_lists.py`, `read_list` and `files_of_entry`: only a name that is not there is absent; anything else in a list's place, and anything under a listed folder that cannot be listed or looked at, is a fault of the whole reading | `test_research_db_lists.py`: a nested folder that may not be listed; a file that cannot be looked at; for both lists a folder in the list's place, a link, and a list that cannot be looked at; true absence. 5 planted faults | "No partial ZIP" is slice 6's: `Make_Release.bat` refuses on any fault of a reading. A real denied folder is a Windows test |
| **R02** a half-saved database can enter a release | Right, and a serious one | `system/db_session.py`: the working name is `DB_<GAME>_SAVING_<stamp>.sqlite`, so the exclusions of the lists and of Git already cover it and its companions; it is not of the form that "latest" reads | `test_research_db_session.py`: a save cut off in a folder of the owner's list, its companions beside it: the list carries none of them. 1 planted fault | none |
| **R03** any `.exe` is allowed | Right, and Claude's own mistake: the general line (`6c98070f`) went against paper B 10.1, which allows the two by their exact paths | `deploy/file_form.py`: the two paths by name (`FORM_BY_PATH`), compared without regard to case; `.exe` is again a kind the standard does not name | `test_research_file_form.py`: the two paths; a third program in `tools`, one elsewhere in DEV, a bare name: each refused | The amendment of the standard itself, owed in slice 7, will name the two paths. The owner's own files stay outside the rule |
| **R04** one bad CSV can stop a game's build | Right, on every example | `system/db_report_files.py` and `db_report_fields.py`: the facts whose field may not be empty (a test holds the list against the definition); whole numbers a field can hold; a number too great is not taken for `inf`; scored and unscored tied to `scored`, both ways; every figure of luck, the fair rate and its expectation, as the very text the reporting part writes | `test_research_db_report_files.py` (each case); `test_research_db_build.py`: seven kinds of bad file through the real build, each time the two neighbours and the science are loaded; and a row that SQLite refuses from a file that passed still fails the build (N1). 10 planted faults | The checks on the finished database stay as they were |
| **R05** left-out names can come back into the database | Right; and there was a second way in that the review does not name: the reason of a stale report can name the method whose list changed | `db_report_files.FileFault` has two forms of words: which check failed (kept in `rcv_reason`, naming no method) and what was found (validation report alone); `db_report_state.Coverage.detail` does the same for a stale report. The report's head groups by reason, detail and the very kinds lost | `test_research_db_build.py`: a file that names a method unknown to the tree: its name is in no table of the database, and is in the report. `test_research_db_report_state.py`: the stale case; the grouping. 4 planted faults | none |
| **R06** cleaning up a file that is not one's own | Right, in all three places | `db_writer.claim` makes a file one's own, and only then may it be cleaned up; a name beside which a companion file lies is not free (`is_free`), for a working file, a build and a copy; a new database is refused such a name | Collisions planted at the look and in the moment after it, for a build, a save and a file of `DB_SAVE`, the other's bytes compared; companions compared; a new name beside a left-over `-wal`, `-shm` and `-journal`. 6 planted faults | none |
| **R07** what is said after the commit | Right | `db_query.Progress`: how far the run has come is known at each step, and every ending says what is so from it: undone; kept on disk ("do not run the file again before you have looked"); in memory and not saved; being saved; saved. Ctrl+C in the moment of the commit says that it cannot tell. The CSV is written and closed before the commit | `test_research_db_query.py`, class `WhatIsSaidAfterTheCommit`, on a file that adds a row at each run: Ctrl+C and a lost screen after the commit; Ctrl+C as it is made; a CSV that cannot be closed; a CSV that cannot be named, on disk and in memory; Ctrl+C before, in and after a save. 7 planted faults | Ctrl+C at a real Windows keyboard |
| **R08** a view made again escapes its trial | Right | `db_query.Refuser` notes each `CREATE VIEW` of the main database as SQLite asks leave for it; each such view that is still there is tried by its qualified name | The review's own case; with a temporary view of the same name; an unfinished view elsewhere still stops nothing; a view made and dropped again is not tried. 4 planted faults | none |
| **R09** `MINE` can lose a trigger; a parent key by a separate index | Both right. The second was refused by SQLite at the loading, so nothing was lost, but only then | `db_save.his_objects` compares kind and name. `leans_on_an_index`: a reference to fields that are unique only by a separate `CREATE UNIQUE INDEX` stops `MINE` by name, says why, and offers `ALL` | A trigger named `draw` carried to a newer build beside the owner's other work; six forms of parent key, three refused and three carried. 4 planted faults | Making such an index before the rows would let it be carried. That changes the ratified order, and Claude does not propose it: the case is rare, and `UNIQUE` in the table does the same |
| **R10** two gaps in validation | Right | `db_rows.sha256_text`, by the form in `research/reader.py`: every ledger line's digest, each digest copied from a forecast or a score line, and those of the science identity | `test_research_db_rows.py`: capitals, other letters, 63 characters, nothing. 3 planted faults. **The settings read back on each route:** `r052_build/show_the_settings_on_each_route.py`, 7 of 7 as paper A 4.5's table has them (loading; the helper on the file, read-only, in memory; `DB_QUERY` the same three ways) | The shell's are read back on Windows alone: the script and a test are ready |

## 2. The seven answers, taken in

1. **Main and Powerball matches:** one check added to both games' check files,
   `main_and_powerball_matches_agree_with_the_draw`, for both tickets, from the stored tickets and draws; the stored
   counts are kept. 31 checks now.
2. **E + 1, 4. the ledger, 5. foreign keys:** as they were. For the last, a test shows that a reference broken earlier
   stops a file that changes something, lets a repair through, and does not stop a question.
3. **Tall views:** the extras of the wide tables will be named in the field report and the guide (slice 7).
6. **Virtual tables:** as it was, refused whole.
7. **Examples:** 02 shows its three values, and a test runs the example's own words; 06 shows the size of each group
   and says why it can be under three; 07 no longer says "nearly always a rosier figure"; 11 and 12 are marked
   exploration; 12 looks for both programs and stops at the first that fails.

## 3. The readings the review qualifies

- **Slice 4, reading 8** ("a CSV row that SQLite refuses fails the build, not the file") was too broad, as R04 shows. It
  now holds only for a file that has passed checks that cover what the definition asks of its rows.
- **Slice 4, reading 9:** the dictionary's words for `dic_report_words` now say that they come from the reporting part's
  own list of columns, where the tree has the guide it writes from it.
- **Slice 5, reading 7** (a view made again under an old name is tried) was not true of one made again word for word. It
  is now.
- **Slice 5, reading 16** (the exit codes): 4 now means that the file was run whole and something after it failed or was
  cut off, or that it cannot be told whether it was; 3 is given only where nothing was kept.

## 4. Carried into slice 6, as the review asks

The installed record written by a real install and read by `db_software.py`; a takeover by a file of the owner's with
no project set in the delivery (the old approval's fingerprint kept, the build refused, the remainder not carried as a
project set); an old backup; a selection of none; a skipped obsolete path; a later recovery; one comparison of Windows
names for both sections; the build's own shallow reading of the record never used to decide what may be deleted; the
other parts' fingerprints and every method unchanged; the whole DEV suite before the commit; and the manual counted
among what INFRA approves.

**The owner's `.sql` question:** each `definition_<GAME>.sql` still makes its whole empty schema by itself; no program
adds to it. The test that runs each on an empty connection stands.

## 5. The checks and their printed outputs

In `exchange/CLAUDE_WEB_TOOLS/r052_build/`, each output's name ending `_after_the_review.txt`:

- `run_slice_5_checks.py --quick`: 21 of 21 checks ended with exit code 0 (the tests of the database's sixteen files,
  the form checker over every file of DEV, and the settings on each route among them).
- Planted faults: the lists 21 of 21, the report's state 27 of 27, the CSV reader 56 of 56, the rows 23 of 23, the
  checks 42 of 42, the build 49 of 49. The working tools: 129 of 130 in the whole run. The one missed showed a
  condition that SQLite makes needless (a view for the connection alone is another action to its authoriser); it was
  taken out, and the 36 faults of `db_query.py` were run again: 36 caught.
- One test was made stronger on the way (R06: the file that another takes between the last look and the making), and one
  planted fault was corrected (the link in a list's place: it had not taken the rule away, which stands twice).

**Not run:** the whole DEV suite (due before slice 6's commit), and anything on Windows.

## 6. Differences from what the owner decided or was shown

None. One rare case that `MINE` used to write, and that could not then be loaded, is now refused with the reason (R09).

## 7. How it went

The review found by reading what 364 planted faults had not, because a planted fault tries a rule that is there, and
most of these were rules that were not. The two that matter most in use are R04 and R07: one would have cost a whole
build for a single bad file, and the other could have led to work being done twice. One miss was plain
carelessness: R03 went against a line of the design that Claude had itself written.

END.
