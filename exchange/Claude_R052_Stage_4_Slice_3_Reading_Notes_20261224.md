# R-052 stage 4, slice 3 (the loader, science): reading notes, kept as the reading goes

**By:** the Claude web chat. **Begun:** 24 December 2026, after entry 1419. **Status:** working notes, so that the
build can be picked up by this chat after a break or by another chat. They decide nothing and authorise nothing.
The ratified papers govern: paper A section 7 (the loader) and the coverage paper v0.5 sections 2 and 6.

## 1. Read so far for this slice, and not yet

- **Read whole:** S3 of the integrated design (the research job, v0.5); the coverage paper's section 6 (when a game
  is accepted) and sections 2.0 to 2.6 (what the science part holds, source by source); paper A 7.1 and 7.2 again.
- **Read beside the code:** `reporting/report_inputs.py` (`load_game`); `research/game_state.py` (the classes and
  `load_variant_state`); `research/reader.py` (`ResultsOnFile`, `sound_last_line`, `accepted_last_line`,
  `results_on_file`); `research/research_job.py` (how a game's ending, the job's `failed` list and the job log's
  line are made); outlines (signatures and the start of each docstring) of `variant_lists.py`,
  `variant_folders.py`, `method_flags.py`, `science_identity.py`, `scoring.py`, `method_table.py`, and of the tests'
  `research_fixtures.py`.
- **Seen as files:** one invented tree made with the tests' own fixtures and one job for both games: every file a
  loader reads, in the form the job writes it (section 2).
- **STILL OWED before the code that rests on it, and not to be shown as done:** S1 (the start of every command;
  the lock; the tree's own Python), S2 (the updater; the ledger), S5 (retire and reinstate) and the relevant
  parts of S6 (settings, names) of the integrated design; the bodies of `research_command.py` (`start`,
  `enter_tree`), `tree_lock.py`, `settings.py`, `installed_record.py`, `code_identity.py`, `ov1_ledger.py`
  (`draw_line`, `Blocked`), `method_table.py` (`BarrelDraw`, `MethodHistory`), `variant_lists.py` (`read_list`,
  `check_lists`), `method_status.py` and `look_first.py`.

## 2. The files, as the job writes them (seen on an invented tree; the names are the code's own)

- **`source_data/<GAME>_results_master.csv`:** a heading line (`reader.header_for(game)`: `Draw_Number`, `Date`,
  `Drawn_1` to `Drawn_7`, then `Supp_1` to `Supp_3` for Oz Lotto, or the Powerball), one line a draw.
  `reader.results_on_file` gives `ResultsOnFile(game_id, raw, sha256, first_draw, last_draw, version)` after the
  shared acceptance check (`accepted_last_line`). `scoring.read_outcome` gives a draw's mains SORTED, so the loader
  reads the published order from `raw` itself, after `check_results_bytes` has passed. The Date is never stored.
- **`..._results_master_ledger.csv`:** `reader.LEDGER_COLUMNS` (17), one line a version, CRLF. Only the last line is
  checked against the file; earlier lines are evidence as found. The `utc` column and the file-name, digest, tool
  and note columns are not stored (coverage 2.2).
- **`results/research/<GAME>/variants/<family>/<variant>/forecasts.jsonl`** (`variant_lists.read_list(path,
  FORECASTS_KIND)`): a header `{family, first_target, format, game, line: HEADER, list: FORECASTS, variant,
  variant_fingerprint}`, then one line a target: `{content: {barrels: {<barrel>: {label_low, label_high, ranking
  [every number, best first], scores [in label order], selected_count, top, worst}}, configuration:
  {variant_fingerprint}, family, game, permitted_view_digest, seed, status, target, variant}, content_digest,
  envelope: {computed_in: {pc, role, tree_root}, results_sha256, results_version, target_result_on_file, time},
  line: TARGET}`. A NO_FORECAST carries its reason, and a METHOD_FAILED its detail in the envelope. An older
  line can lack `pc`. `time` is barred.
- **`.../scores.jsonl`:** a header (no first target), then `{content: {divisions: {top, worst}, drawn: {<barrel>:
  [sorted]}, forecast_content_digest, matches: {<barrel>: {top, worst}}, supplementary_matches: {top, worst} (Oz
  Lotto only), target}, envelope: {computed_in, results_sha256, results_version, time}, line: SCORE}`.
- **`.../ov1/exploratory.jsonl`, `prevailing.jsonl`:** a header `{bar, format, game, kernel_version, lambdas [six
  fractions as text], line: HEADER, list}`, then `{audit: {computed_in: {<role>: count}, counted_after_result,
  counted_before_result}, content: {cohort: [{state, variant, reason?}], crossed, draw, factor_is_one, log_factors
  [six texts], running_logs [six texts], score_lower_bound (text), variance [p, q], weights [one a main number], x,
  z (text, or none)}, line}`. A file with a header alone is legitimate.
- **`.../SCIENCE_IDENTITY.json`** (`science_identity.read_identity`, `identity_of`, `differences`):
  `{engine_fingerprint, format, game, methods: [{identity, fingerprint, first_target, counted_from, last_target,
  last_scored, retired_from, retired_reason, forecasts [size, sha], scores [size, sha]}], not_installed: [],
  prevailing_blocked, results: {last_draw, sha256, version}, series: {exploratory [size, sha], prevailing [size,
  sha]}}`. `differences` leaves `prevailing_blocked` out, so the loader checks it directly (coverage 2.6).
- **`records/JOB_LOG.jsonl`:** one line a job: `{started, ended, time_utc, how, computed_in, games: [...],
  no_update, infrastructure_fingerprint, rebuilt, failed: [...], warnings, endings: [...], written, ...}`; and,
  after a failed backup, a separate line `{started, note}` that names no game.
- **Beside a method (`src/methods/<family>/<variant>/`):** `VARIANT.json`; `IN_PLACE_SINCE` (`fingerprint`,
  `in_place_since_<GAME>`); `I_AM_RETIRED` (`retired_from_<GAME>`, a reason); `I_AM_INSTALLABLE`. Read with
  `method_flags.read_flag` and `status_of` (a `FlagFault` is a failure for the loader, never an omission).
- **`results/research/INFRASTRUCTURE`:** the engine's fingerprint kept beside the results
  (`code_identity.stored_fingerprint`; now: `code_identity.infrastructure_fingerprint`).

## 3. What the job log says, for conditions 3 and 4 of acceptance (coverage, section 6)

- `how` is `finished`; `finished, but not cleanly: the updater or a method did not finish`; `at least one game did
  not finish`; or what the ending after a worker failure writes (still to be read).
- An ending for a game is `<GAME>: finished. Results on file through draw <N>; written: ...`, or `<GAME>: finished
  with <n> methods failed. ...`, or `<GAME>: STOPPED: ...`, or `<GAME>: STOPPED by a fault; ...`.
- `failed` holds one text for each failure. Those that begin `<GAME>: `: `the results updater did not finish
  normally`; `<variant>: passed over: ...`; `<variant>: its forecast for draw <d> failed: ...`; `the second OV-1
  series stops early: ...`; `the reports were not made: ...` (the one that choice 7 sets aside). Those that name no
  game: `<folder>: passed over: <why>` (a refusal at discovery: it stops BOTH games) and `the backup after the job
  was not made: ...` (added after the log line is written, so it is in the separate note line, not in the entry).
- So a game is accepted on this evidence when the LAST line that has `games` naming it has exactly one ending for
  it that begins `<GAME>: finished. Results on file through draw <N>;` with N the accepted last draw, and its
  `failed` holds nothing for this game but `the reports were not made`, and nothing that names no game.
  Anything else, or anything unclear, is refused and the entry's own words are shown.

## 4. What the reviewed code gives the loader

- **`report_inputs.load_game(tree_root, game)`** returns `(GameRecords, exploratory lines)` or refuses
  (`InputsRefused`): results not readable; the engine not the one the stored results were made with; a method's
  lists stale; no science identity, or one that differs from the files; a series file not readable. It passes over
  a method whose flag files are at fault and takes no notice of refusals at discovery, so **the loader makes the
  roster itself first** (paper A 7.1 step 3) with `variant_folders.find_variants` (which returns the variants and
  the refused folders), `method_flags`, and in a QA or a PROD the installed record.
- **`GameRecords.states`** are `VariantState`s whose lines are summarised (`TargetFacts`: status, reason, digests,
  the TOP and WORST sets, result on file, rerun, role) and whose full lines are dropped. **The loader therefore
  reads each list itself** with `variant_lists.read_list` for every key of every line (each key stored, validated
  or left out by name; an unknown key stops the build), and uses `load_game`'s records for acceptance and for the
  method figures.
- **`method_table.MethodHistory(records)`** gives each method's scored draws and, for each, `{barrel:
  BarrelDraw}` (`rank_total`, `rank_variance`, `place_total`, `gains`), the source of `method_draw_figure`
  (choice 6). The means are "as the workbook shows it"; the check `method_figure_means` assumes total over count.
- **`fair_laws.laws_of_game`**, `method_reports.pair_chances_of` and `expected_of`, `measures.measures_of` and the
  rest give the fair reference and the registry tables (`measure`, `sort`, `event`).
- **The tests' fixtures** (`tests/research_fixtures.py`: `JobCase`, `make_tree`, `write_results`,
  `add_toy_variant`, `run_job`) make an invented tree and run a real job in it without the updater: the rows the
  loader's tests need, made by the real code on invented draws (paper A section 12).

## 5. The shape proposed for slice 3 (the build's own; nothing here is a decision)

1. **3a, reading and accepting, no database yet:** the roster; the five conditions of acceptance; each source
   file read whole into plain records with every key accounted for; what is omitted, named for the validation
   report. Tests on fixture trees, each refusal with its planted fault.
2. **3b, writing:** a new database from the definition under a working name; the rows, parents before children;
   `supplied_object`, the dictionary and the `build` row; the 25 checks, SQLite's own two, and the checks that need
   the files; the read-only reopening; the name. A failed build leaves no database and a report of its own.
3. **3c, the command's own start and end:** S1's start (the tree's own Python, the lock), the validation report,
   BOTH, the exit code. `DB_BUILD.bat` itself is slice 5's.
- The report tables stay empty until slice 4 (`bld_report_inventory_state` and the coverage rows are slice 4's).

## 6. Read after entry 1420, for the reading of the files into rows

- **Built since these notes began:** `DB/system/db_acceptance.py` (the roster and the acceptance; entry 1420).
- **`variant_lists.read_list(path, kind)`** returns a `ListOnFile(path, header, lines, torn_bytes)` or None (no
  file, or no complete line); it refuses (`ListFault`) a line that is not a record, a wrong header, a line of the
  wrong kind. `check_lists` holds the lines to follow on. A list's lines are `{content, content_digest, envelope,
  line}` (TARGET) and `{content, envelope, line}` (SCORE).
- **The digest of a TARGET line's content, afresh:** `research.forecast_engine.content_digest(content)` (paper A
  7.2: "by the engine's own function").
- **`Variant`** (`variant_folders`): `family`, `variant`, `folder`, `declaration` (the parsed `VARIANT.json`: title,
  description, games, minimum earlier draws, observation view), `fingerprint`; `identity`, `supports(game)`,
  `minimum_earlier_draws(game)`.
- **`game_profiles.get_profile(game)`:** `version`, `era_id`, `first_draw`, `barrels` (each `barrel_id`, `low`,
  `high`, `selected`), `raw_supplementary_count`; its dates and times are barred.
- **`fair_laws.laws_of_game(game)`** is a `GameLaws(game_id, main, powerball, division_chances)`: `main` the exact
  chance of 0, 1, ... main hits; `powerball` a fraction or None; `division_chances` division 1 first.
  `method_reports.expected_of(laws, measure)` (MR5: (S + 1) / 2; MR11: nought; None for MR10) and
  `pair_chances_of(laws, measure)` (TOP wins, WORST wins, a tie; exact). `measures.measures_of`, `sorts_of`,
  `method_measures_of`, `method_sorts_of` give `Measure(identity, title, ..., tested, ...)` and `Sort(identity,
  measure, kind, title, ...)`; `hit_rates.events_of(laws)` gives `Event(identity, title, measure, new_test)`.
- **`method_table.MethodHistory(records)`:** `items[identity]` is a list, in the order of the method's scored draws
  (`by_method[identity][0]`), of `{barrel: BarrelDraw(rank_total, rank_variance, place_total, gains, difference)}`;
  `gains` is `{False: (gain, fair mean, fair variance) of MR10, True: the same of MR10.BOTTOM}`;
  `sizes[barrel]` is (the barrel's size, the numbers drawn). **The means, as the workbook shows them**
  (`reporting/draw_detail.py`): `rank_total / picked` and `Fraction(place_total, picked)`, `picked` the numbers
  drawn. Stored as `float` of those, the check `method_figure_means` holds exactly (both are the correctly rounded
  quotient of the same two numbers).
- **`ov1_ledger.series_header`** gives `bar` (a whole number), `kernel_version` and six `lambdas` as `p/q`.
- **Every key of every line has a known place (paper A 7.1).** The plan for the code: for each kind of record
  (a list's header, a TARGET line, its content, its barrel, its envelope, a SCORE line, an OV-1 header and line,
  the cohort's member, the audit) one tuple of the keys known, each stored, validated or left out by name (`time`
  is the one barred key); a record with a key outside its tuple stops the build, naming the file, the line and
  the key.
- **A reading recorded with the acceptance (entry 1420):** an unreadable `IN_PLACE_SINCE` is "not known", not a
  fault; `var_established_drw_number` and `var_in_place_fingerprint` are then both empty.

## 7. Where slice 3 stands after entry 1422, and what the writer still needs

- **Built and pushed, each with tests, planted faults and an entry:** `db_acceptance.py` (1420), `db_rows.py`
  (1421), `db_reference.py` (1422). Together they give, for an accepted game, every row of the science and of
  the game itself as plain records, `{table: [{field: value}]}`, parents before children; nothing is written yet.
  The tests put those rows into a database of the game's own definition, references enforced, and all 25 checks
  pass in both games.
- **The writer, still to build** (paper A 7.1 steps 4 to 8), in the order it works:
  1. does the software fit: the reporting part's columns against the definition's wide tables, heading for
     heading (the rule is `db_report_fields`; a database made from the definition gives the fields by `PRAGMA
     table_info`), and the reviewed functions tried on small invented inputs with known answers (paper B, 9);
  2. a new database file under a working name that carries the build's stamp, made from `definition_<GAME>.sql`
     with SQLite's acceptance of double-quoted strings switched off, and the owner's settings of paper A 4.5;
  3. the rows: `db_reference.reference_rows`, then `db_rows.science_rows`, in table order; the report tables are
     slice 4's;
  4. `supplied_object` (every table and view, with its acronym and what one row is, from the dictionary source's
     `@` lines) and `dictionary` (every field: its place and type from the database itself, the rest from the
     source; `dic_report_words` from the reporting part's own words for a column), then the `build` row;
  5. the checks: the 25 of `check_<GAME>.sql` through `db_checks`, and SQLite's own two;
  6. `PRAGMA optimize`, close, open once more read-only and confirm; then the name
     `DB_<GAME>_d<N>_<yyyymmdd>_<hhmmssmmm>.sqlite` by a rename that fails if the name exists; the validation
     report beside it; on any failure the working file is removed and a report of the failure is left.
- **Not yet read for the writer, and owed:** paper A 4.5, 7.3 and 7.4; paper B sections 4, 7 and 9; S1, S2 and
  the relevant parts of S6 of the integrated design; `research_command.start` and `enter_tree`, `tree_lock.py`,
  `settings.py`.
- **For the `build` row:** `bld_report_inventory_state` needs the inventory looked at (READ, ABSENT or
  UNREADABLE) even before slice 4 loads the reports; `bld_database_fingerprint` and `bld_database_release` rest
  on paper B's sections 6 and 7 (the DB part's own fingerprint and `records/INSTALLED_DB.json`), which slice 6
  builds: until then the writer needs a fingerprint of the project's DB files worked out in DEV's way.
- **The evidence scripts** are in `exchange/CLAUDE_WEB_TOOLS/r052_build/`: `run_slice_3_checks.py` (`--quick`
  leaves out the two long sets of planted faults, about 4 and 8 minutes), and one `plant_db_*_faults.py` for each
  module.

## 8. What was read for the writer and the command, and the readings taken in building them

**Read in full before the code was written:** paper A 4.5 (types and the owner's settings), 7.1 again (the steps),
7.3 (the validation report) and 7.4 (the comparisons at opening); paper B section 3 (the folder and the two lists),
section 4 command 1 (`DB_BUILD.bat`), section 7 (DB's own installed record), section 8 and the end of section 9 (what
a build checks of what it depends on), 10.2 (Git); of the integrated design S1 (the start of every command; the
installed record), S2 (the results updater) and S6 (settings, names, backups, the environment), each whole; and
beside them the code: `src/research_command.py`, `research/tree_lock.py`, `research/settings.py`,
`research/installed_record.py`, `research/backup.put_in_place`, `reporting/inventory.py`, `reporting/method_table.py`
and the E_68 study's program and launcher, which paper B names as the pattern.

**What the code does where the papers leave the detail to the build** (each is a reading, for the reviewer to weigh;
none changes a ratified rule that I can see):

1. **The working name** is `DB_<GAME>_BUILDING_<stamp>.sqlite`. It ends `.sqlite`, so Git ignores it and no list can
   carry it (paper B 3.2, 10.2); it is not of the built form, so it is never "the latest database" (paper B 4).
2. **Names never replaced.** Before the new file is made, a stamp is looked for whose three names (working, database,
   report) are all free, up to five times a millisecond apart. The last rename is one that cannot replace a file
   (as a backup's: Windows' own rename; elsewhere a link, then the working name removed). If the name is taken at
   that moment the build fails and says so. The `build` row's stamp is the one in the file's name.
3. **DEV's fingerprint** is one SHA-256 over the lines `<path><TAB><sha256><LF>` of the files the project's list
   resolves to, in path order, paths from `DB` with forward slashes: "made as the engine's is". The list itself is
   among them; the approval flag `system/I_AM_INSTALLABLE` is left out of its own fingerprint (paper B 6.2).
4. **The project's list exists from now** (`DB/DB_INSTALL_PROJECT.ini`): the folder `system`, `DB_BUILD.bat` and the
   list itself. It names only what is there (a named file that is missing is a fault of the list); the other
   launchers, the guide, the field reports and `examples` are added as their slices bring them.
5. **DB's own installed record, as the build reads it** (`records/INSTALLED_DB.json`, paper B section 7): the form
   name `INSTALLED-DB-1`; a section `project` (the release's name and time, the fingerprint, each file with its
   SHA-256) or null where no release has brought the set; a section `owner`, which no build reads. **The installer
   that writes it is slice 6's:** until then no QA or PROD has one, and a build there refuses, naming the remedy (a
   release that carries DB). The tests make the record themselves.
6. **Whether the software fits** (`db_fit.py`): the columns are compared as sets with their types, table by table;
   the reviewed functions tried are the fair laws (against the game's own rules, worked afresh with binomial
   coefficients: each count of main hits, division 1, luck's hits a draw, luck's mean rank, TOP against WORST) and
   `method_table.barrel_draw` on an invented barrel of four numbers with a tie, its answers worked by hand in the
   module. **`report_inputs.load_game` is not tried on an invented input:** it reads a whole tree, and a build
   writes only inside `DB`; what it gives is held against the stored lines by the loader's own reading and by the
   25 checks. Said in the module's header.
7. **The kinds in a failed build's report.** Paper A 7.3 names five (a hole; a contradiction; an unexpected key; a
   value that is not valid; evidence that is missing or unclear): each of the 25 refusals of `db_rows.py` now says
   which it is. Four more name what is not a finding in a source file: the stored science is not accepted; the
   software does not fit this tree; a check on the finished database; the build itself.
8. **The validation report's head** says plainly that this version loads the science only and the report tables
   are empty. Slice 4 replaces those two lines with the "RANKING REPORTS LOADED / NOT LOADED" block of 7.3.
9. **`dic_report_words` is left empty for now:** the guide's words come from a file of the reports
   (`rank_<GAME>_csv_columns.txt`), which slice 4 reads.
10. **`source_file` also lists the science identity and the job log** (kinds `SCIENCE_IDENTITY`, `JOB_LOG`), each
    with its size and SHA-256 as read: both are files the build read, and neither path names a variant. Nothing of
    their content is stored but the identity's digest and the game's ending (paper A 2.8).
11. **`bld_report_only_failure`** holds the loader's own fixed sentence, never the job's free text (which could name
    an omitted variant); a test plants such a name and looks for it in the row.
12. **Exit codes:** 0 every game asked for was built; 2 refused before any game's work (the word, the settings, the
    Python, the lock, the installed software, the database software); 3 a game was not built. Ctrl+C ends with one
    plain line, the working file removed and the lock released, and exit code 3.
13. **The settings in force are printed in every validation report** (paper A 4.5: "stage 4 prints them on each
    route"): while loading, and on the closed file opened again read-only.
14. **The rows are handed over a source at a time** (`db_rows.science_parts`), so a large game is never held in
    memory whole; each source file is still read and checked whole before a row of it is written.
15. **What the start says about how long it takes** is "from seconds to some minutes, by the size of its stored
    science". Paper B asks for "about how long" from the trial's measurements; there is no trial yet (it needs his
    GO), so the words are provisional. A cloud run on invented data (453 draws, 40 toy variants, 1.4 million rows,
    a file of 123 MB) took 54 seconds while another program shared the two processors: not a measurement of his PCs.

**A question S2 raises about entry 1421's reading (for the reviewer; it holds nothing).** S2 section 4 step 4 lets
the updater continue a ledger whose header and last line are sound "whatever" its earlier lines are ("no audit or
salvage of older history"), and the research job checks only the last line. The loader stores every ledger line and
stops the build at an earlier line it cannot store (another count of fields, a version that is no number, a version
twice). So a tree could run research cleanly and still be refused a database, by a damaged line that science never
reads. Kept as it is for now, because nothing is dropped silently; the alternative is to leave such a line out and
say so in the validation report. It needs a decision only if the reviewer or the owner prefers the alternative.

END.
