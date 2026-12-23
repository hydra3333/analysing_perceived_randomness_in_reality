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

END.
