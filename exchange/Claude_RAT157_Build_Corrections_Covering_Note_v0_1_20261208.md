# RAT-157 build: the focused corrections after the build review - covering note (v0.1)

8 December 2026, 18:13. Written by the Claude web chat **on Fable 5.2**, for the reviewer's recheck. The
corrections the reviewer asked for in its CONDITIONAL BUILD PASS
(`exchange/ChatGPT_RAT157_Build_Review_v0_1_20261208.md`, commit `53a5e5de`), as the owner decided them (decision
log entries 845 and 849) and as the consultation settled them
(`exchange/ChatGPT_RAT157_Self_Repair_Consultation_Response_v0_1_20261208.md`, commit `12865c90`): **R157-B01,
R157-C01, R157-C02 and the wording of R157-B02's accepted limitation. Nothing else.** Built in the cloud and
committed to `a_p_r_i_r_DEV/` on main (commit `a1e63ab5`); nothing ran on the owner's PC, no website was reached, no
browser was started. It authorises no install or run.

**Coding practices met** (`doc/CODING_PRACTICES_v0_1.md`), with the one standing exception the updater's header
states (the statements carried from the first system's reviewed updater keep that program's names and layout).
Every changed file is UTF-8 without a signature, no NUL, CRLF; the code is ASCII.

## 1. What changed

| File | Blob | Part of | What |
|---|---|---|---|
| `src/research/reader.py` | `c5f6487a` | the engine | B01: `LEDGER_COLUMNS` (the 17, defined once), `LedgerFault`, `accepted_last_line`; `results_on_file` uses it; `LEDGER_FIRST_COLUMNS` and the old lenient reading are gone |
| `src/updater/results_updater.py` | `9e487f07` | the updater | B01: `load_verified_master` uses the reader's check; its own copy (`ledger_rows`, `SHA_FORM`, its `LEDGER_COLUMNS`) is removed. C01: `names_if_folder`, `Store.research_folder`, the named folders checked in every state, a backup's own kind. C02: `load_verified_master(read_back=True)` says that the run had written |
| `tests/research_fixtures.py` | `7ca4a6ae` | DEV only | B01: `ledger_bytes` writes the updater's real form (17 columns, CRLF); `write_results` uses it |
| `method_template/diagnostic_cases.py` | `b9ce5cf1` | DEV only | its `write_rows` wrote a ledger of its own in the old seven-column form; it now uses `ledger_bytes` (point 8 below) |
| `tests/test_research_forecasts.py` | `94d29a5b` | DEV only | 21 tests become 23 |
| `tests/test_research_updater.py` | `130cbd7d` | DEV only | 49 tests become 53; one table widened |
| `tests/updater_fixtures.py` | `15858739` | DEV only | `ledger_lines`, for the tests' own reading of a ledger |
| `tests/test_research_reporting_job.py` | `1be5df48` | DEV only | 48 tests become 49 |
| `tests/test_research_tree_moves.py` | `6c275c4b` | DEV only | one test widened (the checked copy) |
| `tests/test_research_compare_science.py` | `cbd37d8a` | DEV only | a set-up that rewrote the ledger as text now does it in bytes (point 9) |
| `OPERATIONS_MANUAL.md` | `42a09070` | a root file | C02, B02's wording, B01's words, the test count |
| `README.md` | `300d53dd` | DEV only | one paragraph: one check of what is accepted |
| `doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md` | `03f6d881` | the specification | a new section 13 and three pointers to it (point 10) |

**Not changed:** every method and shared helper (`src/methods/`, the master file of game definitions included);
`research_job.py`, `research_command.py`, `science_identity.py`, `game_profiles.py` and every other engine file;
the reporting part; `deploy/`; every launcher and environment script; the settings; the local runner's rulebook.

**Fingerprints, computed from the files by the project's own functions:**

| Part | The build (`8d640379`) | Now |
|---|---|---|
| the engine (32 files) | `5e5ab380648f` | `0938c84ea0ed` |
| the updater | `cca98c3b7451` | `b8c1c4a1f929` |
| the reporting part | `db980cca4beb` | `db980cca4beb` (unchanged) |
| the launchers (the manual) | `b6d99625bcee` | `7ec1774e2bdf` |

No method's fingerprint changes, so every `IN_PLACE_SINCE` stays. **Cost: none beyond what was already stated.**
The build already changed the engine; each tree still makes everything again once, at its install.

## 2. How each finding is corrected

**R157-B01.** One function in `reader.py`:

    accepted_last_line(ledger_raw: bytes, master_raw: bytes) -> dict

It takes the two files' bytes, already read by its caller, and returns the ledger's last line as
`{column: text}`, or raises `LedgerFault` with the fault alone. In order: ASCII text with no NUL; ends CRLF;
strict CSV; the first line exactly the 17 columns; a line after it; the last line of exactly 17 fields; the
version, first draw, last draw and count whole numbers in plain form (no sign, space or leading zero), the
version at least 1, the SHA-256 of 64 lower-case hexadecimal characters; that SHA-256 equal to the results
bytes'; the first draw, last draw and count equal to the results bytes' (the number that begins their first line
of draws, the number that begins their last, the number of such lines). Earlier lines are not examined. It
writes nothing.

- `results_on_file` (the reader) calls it after its own `check_results_bytes` and turns a `LedgerFault` into its
  `ResultsRefused`, naming the ledger and pointing to the manual's section 9.
- `Store.load_verified_master` (the updater) calls it before it parses the draws, and turns a `LedgerFault` into
  its `VerifyFail`; then `from_csv_bytes` and `validate_series` as before.
- Both therefore refuse the same ledgers for the same stated reason. A test asserts exactly that, ledger by
  ledger (section 3).

**R157-B02.** No code. The limitation is stated, in the reviewer's substance, in the specification (section 13,
BR-B02, with a pointer from 2.1) and in the manual (section 9, "A stated limit of that guard", with a pointer
from section 1). It is called an owner-accepted limitation, not a correction and not a passed test.

**R157-C01.** `Store.state` now checks, in every state and before anything is fetched, that `source_data`, its
`backups` and `grabs`, and `results`, `results/research` and `results/research/<GAME>` are each, where they
exist, a real folder that can be listed (`names_if_folder`, which replaces `real_folder_or_absent`). With a pair
nothing below the game's research folder is looked at. In the search for signs, every name that would count as
the updater's backup of the game's results file must be an ordinary file: a folder is a named VERIFY FAIL, and a
link is `kind_of`'s VERIFY FAIL, where before it counted as a sign (REFUSED).

**R157-C02.** The manual's section 9: the recipe for starting a game afresh by moving files is replaced by "ask
Claude first", with the two reasons (the message names only the first thing of each kind; `IN_PLACE_SINCE` lies
beside the method's software and is not reset); the pair row of the message table no longer says "nothing was
fetched" of a failure that follows a fetch, and tells the two messages apart; a new row gives the job's, the
reports' and the copy's wording of the same check; a game already finished in the same run is said to stand.
In the code, a failure of the reading back says "This run has just written to these files and is reading them
back: keep them as they are" and no longer "Nothing was fetched or changed".

**R157-C03.** Waived by the owner (entry 845). Nothing was changed for it; section 13 records that no proof of
the refusal of a real Windows junction is claimed.

## 3. Tests

- **The whole suite on the final bytes, in the cloud (Python 3.15.0b4, Linux):**
  1253 tests OK (4 skipped, the Windows-only ones), 968 s. It was run three times in all (points 8 and 12).
- **New tests (7), each named for the rule it proves:**
  - `test_research_forecasts.ResultsOnFile`: the ledger's columns are the updater's seventeen and the whole last
    line is returned; a ledger whose last line is not a whole line naming the results file refuses (25 planted
    ledgers: the six surviving fields with and without a line ending, no CRLF, a bare LF, a blank last line, 18
    fields, a NUL, a byte above 127, an unclosed quote, a wrong header, the fixtures' former seven-column form in
    both line endings, a header alone, an empty file, a version of 0, "two", "+2" and "02", an empty count, an
    upper-case and a short SHA-256, another file's SHA-256, a wrong first draw, last draw and count);
  - `test_research_updater.TheLedgerCheck`: the existing table gains six ledgers and now asserts, for each of
    its 24, that **the engine's reader refuses it with the same words** and changes nothing; an update cut off
    while writing its ledger line (its first six fields on the disk, naming the new file's SHA-256 and last
    draw) is accepted by neither the updater nor the reader, for an UPDATE line and for a NO_CHANGE line;
  - `test_research_updater.TheJobFetchesFirst`: a job takes no results whose ledger line was cut short, with
    `--no-update` and as an ordinary job, and makes, changes or removes nothing of the game (every file under
    the game's research and under `source_data` is compared byte for byte; the identity is kept);
  - `test_research_reporting_job.TheScienceIdentity`: the same through the job and `Run_Reports` (refused; no
    report or series line made);
  - `test_research_tree_moves.CopyFromProd`: PROD's results with such a ledger are not copied to another tree;
  - `test_research_updater.AnUpdate`: with a pair the named folders are still checked before anything is fetched
    (six folders that cannot be listed, two that cannot be examined, a file and a link in a folder's place; and
    with a pair the game's science is not searched);
  - `test_research_updater.AFirstFill`: what is named as a backup of the results file must be an ordinary file to
    count as a sign (a folder, a link, a link that leads nowhere).
- **Planted faults: 31 of 31 caught** (one fault at a time in a copy of the tree, the named tests run, the copy
  restored): 12 in `accepted_last_line`; the reader put back to its old reading, caught separately by the
  reader's test, the agreement test, the job's, the reports' and the checked copy's; the updater skipping the
  shared check or a reading back; the read-back message; 7 for C01; 3 that the signs S1 and S2 and another
  game's backup still behave as ratified.
- **The existing tests of a valid pair used after the updater did not finish** (a website STOP, a fetch failure,
  a disagreement in one game) pass unchanged: their trees are written by the updater's own functions.
- **The owner's copies of the three trees' `source_data`** (entries 838 and 847; read in the cloud, nothing
  committed, no drawn number printed): for all six pairs the corrected updater's `state` is a pair and
  `load_verified_master` verifies it, the corrected reader accepts it, and both return the same last line.
  This is the author's evidence, not the reviewer's.

## 4. Points for the reviewer's judgement

1. **The shared check takes the two files' bytes, not the callers' numbers.** The reviewer wrote "already-read
   master/ledger bytes and known count/draw bounds". I let the function take the first draw, last draw and count
   from the results bytes itself. Reason: the updater must know that the file is the one the ledger names
   before it parses the draws (as it did before), so at that point it has no parsed numbers to pass; and a
   function that derives them cannot be handed wrong ones. What it does not do is validate the draws: that
   stays `check_results_bytes` in the reader and `validate_series` in the updater, and its docstring says so.
2. **Whole numbers in plain form.** `int()` accepts "+1", " 1" and "01"; the check does not. Every line of the
   three real trees passes.
3. **The words of the refusals.** The fault's words are the shared function's; each caller adds the file's name
   and its advice. The updater's former `missing or empty` is now `it is empty: it holds no line after its
   first`; its `does not match the last ledger entry` and `disagrees with its ledger counts` keep those words and
   now give the two SHA-256 beginnings and the two sets of numbers. The reader's two former messages are
   replaced by these, and its advice changes from "restore it from a backup" to the manual's section 9.
4. **`ResultsOnFile` is unchanged** in its fields and values: `sha256` is the line's (equal to the file's by the
   check), `first_draw` the profile's, `version` the line's. No view, digest or scientific value changes.
5. **`load_verified_master(read_back=True)`** at the three places where the updater reads back what it has just
   written (C02's truthfulness, in the code and not only in the manual).
6. **C01 is one uniform rule:** every named folder that exists must be a real folder that can be listed,
   `results` and `results/research` included (the specification's RC1 asked that they be checked for links). In
   the empty state every matching backup's kind is checked, not only the first.
7. **The invented results files stay as they were** (LF line endings in `research_fixtures.results_bytes`): the
   check concerns the ledger, the reader has always accepted either ending in the results file, and changing
   them would move every pinned digest in the tests for no gain. The updater's own fixtures write CRLF results
   files with the updater's functions.
8. **Template impact: one, in its test tool only.** `method_template/diagnostic_cases.py` wrote an invented
   ledger of its own in the old seven-column form, so every method's generic cases failed against the stricter
   reader until it was changed to the fixtures' `ledger_bytes` (found by the first full run: 116 failures, all
   from that and point 9). The method-facing interface is untouched. Without this change `diagnose.py` would
   have failed for the next new method.
9. **`test_research_compare_science.MadeLater.setUp`** rewrote the ledger with `write_text`, which turned CRLF
   into LF on this system and replaced every run of 64 zeros. It now changes the one field in bytes.
10. **The specification is amended in place** (`doc/`, section 13 and three pointers), on the owner's decisions
    of entries 845 and 849, since the built code would otherwise contradict its section 4 ("Not changed:
    `reader.py`"). If the owner or the reviewer would rather it carried its own ratification number, that is
    the owner's to say; the text is marked as added afterwards.
11. **The manual's test count** is now 1253; its time stays the Windows time of 7 December with "allow a little
    more now", to be replaced by T046's measurement, as agreed.
12. **A fault of my own, found by the second full run and corrected.** The new test of the named folders made
    its "other place" beside its tree, and that class's tree is the temporary folder itself, so the folder was
    made outside it and left there; the next run found it and the test stopped (1252 of 1253 passed). The test
    now makes a temporary folder of its own. The seven C01 planted faults were run again against the corrected
    test, and the whole suite was run a third time on the final bytes (section 3 gives that run).
13. **Not done, on purpose:** self-repair (its own specification after the installs, entry 849); numbered
    warnings (they come with it); any junction proof; any change for B02.

## 5. Next

The reviewer's recheck of these corrections. Then, as the owner directed (entry 849): the reviewer's acceptance of
the build, and the consolidated operational test plan agreed by both AIs and put to him before T046 or any
install. No PC work is authorised.

END.
