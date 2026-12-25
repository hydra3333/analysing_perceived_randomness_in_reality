# The field report of POWERBALL's results database

Definition version 4: 38 tables, 17 supplied views, 1,231 fields. Made by DEV's tool `deploy/db_documents.py` from
`system/definition_POWERBALL.sql` and `system/dictionary_POWERBALL.txt`; never edited by hand. The same words are in
every built database: `SELECT * FROM v_dictionary_report`. The keys and references are drawn in
`DB_DIAGRAMS_POWERBALL.md`, whose numbers (R01 ...) are used here. The fields that are easy to misread are in
`DB_README.md`.

**How a field is written:** its name and type; "key n of m" if it is in the primary key; "may be empty" with what
empty (NULL) means, or nothing if it never is; its origin and source; its meaning; its unit where that is not plain;
the rule it must satisfy. No field has a default: the build writes every value.

IN: copied. CALC: worked out at the build by reviewed code. LOADER: set by the build. VIEW: derived.

**The short names of sources:**

```text
GD        src/methods/_common/GAME_DEFINITIONS.json
laws      reporting/fair_laws.py, laws_of_game, and the reviewed code it calls
ledger    the game's results ledger beside the results file: one line a results version (research/reader.py)
results   source_data/<GAME>_results_master.csv
DECL      a variant's VARIANT.json
FH, SH    the forecast list's header, the score list's header
T, TE     a TARGET line's content, and its envelope;   S, SE  a SCORE line's content, and its envelope
SI        results/research/<GAME>/SCIENCE_IDENTITY.json
INV       results/research/<GAME>/reports/REPORT_INVENTORY.json
TRK, MTH, HIT   the three ranking CSVs of a draw; what follows the colon is the CSV's own column heading
OVH, OVL  an OV-1 series file's header, and one of its lines
registry  reporting/measures.py (measures_of, sorts_of) and reporting/hit_rates.py (events_of)
```

## A. the build, the game and its fair reference

### `build`

A table held to one row; its fields begin `bld_`. **One row is** this database's build: what it was built from; one
row only.
Primary key (bld_id).
Refers to: R01, (bld_gam_id) = `game` (gam_id); R02, (bld_last_drw_number) = `draw` (drw_number).
Rules across its fields: `(bld_report_inventory_state = 'READ') = (bld_report_inventory_sha256 IS NOT NULL)`.

- `bld_id` INTEGER, key 1 of 1. LOADER. Always 1: the table has one row. Must satisfy: `bld_id = 1`.
- `bld_gam_id` TEXT. LOADER, from the command. The game this database is of.
- `bld_tree_role` TEXT. LOADER, from ENVIRONMENT.ini. The role of the tree the build ran in. Must satisfy:
  `bld_tree_role IN ('DEV', 'QA', 'PROD')`.
- `bld_tree_root` TEXT. LOADER, from ENVIRONMENT.ini. That tree's folder.
- `bld_pc` TEXT. LOADER, from the PC's name. The PC the build ran on.
- `bld_last_drw_number` INTEGER. LOADER, from ledger, last line. N: the last accepted draw this database holds.
- `bld_rsv_version` INTEGER. LOADER, from ledger, last line. The accepted results' version at the build: compared at
  opening.
- `bld_results_sha256` TEXT. LOADER, from results. SHA-256 of the results file as read: compared at opening. Must
  satisfy: `length(bld_results_sha256) = 64`.
- `bld_science_identity_sha256` TEXT. LOADER, from SI. SHA-256 of the science identity as read: compared at opening.
  Must satisfy: `length(bld_science_identity_sha256) = 64`.
- `bld_report_inventory_state` TEXT. LOADER, from INV. READ, ABSENT or UNREADABLE: whether the tree's report inventory
  could be read at the build. Without one, what is held, pending or asked is not known (the rep_ fields are NULL).
  Must satisfy: `bld_report_inventory_state IN ('READ', 'ABSENT', 'UNREADABLE')`.
- `bld_report_inventory_sha256` TEXT, may be empty (no inventory could be read (it is absent, or unreadable)). LOADER,
  from INV. SHA-256 of the inventory as read: compared at opening. Must satisfy: `length(bld_report_inventory_sha256)
  = 64`.
- `bld_engine_fingerprint` TEXT. LOADER, from research/code_identity. The engine's fingerprint at the build.
- `bld_reporting_fingerprint` TEXT. LOADER, from research/code_identity. The reporting part's fingerprint, whose code
  made the CALC values: compared at opening even when no CSV is loaded.
- `bld_definition_version` INTEGER. LOADER, from the SQL definition. The version of the definition this database was
  made from.
- `bld_loader_version` TEXT. LOADER, from the loader. The loader's own version.
- `bld_stamp` TEXT. LOADER, from the PC's clock. The stamp of the BUILD that made the data, yyyymmdd_hhmmssmmm, as in
  the built file's name: an identifier only; nothing is ordered by it. A copy saved later under a new name keeps this
  stamp. Must satisfy: `length(bld_stamp) = 18`.
- `bld_sqlite_version` TEXT. LOADER, from SQLite. The version of SQLite that built the file.
- `bld_database_fingerprint` TEXT. LOADER, from DB's supplied files. The fingerprint of the project's DB files that
  ran the build: in a QA or a PROD the installed, approved set; in DEV the working files as they stood, approved or
  not, and bld_database_release is then NULL: compared at opening. Must satisfy: `length(bld_database_fingerprint) =
  64`.
- `bld_database_release` TEXT, may be empty (DEV). LOADER, from records/INSTALLED_DB.json. The release the database
  software came from.
- `bld_tree_release` TEXT, may be empty (DEV). LOADER, from records/INSTALLED.json. The release last applied to the
  tree: context.
- `bld_job_ending` TEXT. IN, from records/JOB_LOG.jsonl, latest entry. How the latest job that covered this game
  ended.
- `bld_report_only_failure` TEXT, may be empty (there was none). LOADER, from that entry. The loader's own note of a
  report-only failure set aside (choice 7).

### `game`

A table; its fields begin `gam_`. **One row is** the game's definition, and what fair draws give; one row only.
Primary key (gam_id).
Referred to by: `build` (R01).

- `gam_id` TEXT, key 1 of 1. IN, from GD. The game. Must satisfy: `gam_id IN ('POWERBALL', 'OZLOTTO')`.
- `gam_profile_version` TEXT. IN, from GD. The profile's version: an identifier only.
- `gam_era_id` TEXT. IN, from GD. The era.
- `gam_first_drw_number` INTEGER. IN, from GD. The game's first draw of the era. Must satisfy: `gam_first_drw_number >
  0`.
- `gam_supplementary_count` INTEGER. IN, from GD. How many supplementary numbers a draw has (0 or 3). Must satisfy:
  `gam_supplementary_count IN (0, 3)`.
- `gam_fair_any_prize` REAL. CALC, from laws. The fair chance of any prize for one ticket at one draw. Unit: a chance.
- `gam_fair_any_prize_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.
- `gam_fair_bits_a_draw` REAL. CALC, from laws. The bits of surprise fair draws give a draw (MR1's expectation). Unit:
  bits.

### `barrel`

A table; its fields begin `bar_`. **One row is** a barrel that is drawn from.
Primary key (bar_id).
Referred to by: `drawn_number` (R06), `forecast_number` (R10), `method_draw_figure` (R15).
Rules across its fields: `bar_low <= bar_high AND bar_drawn_count BETWEEN 1 AND bar_high - bar_low + 1`.

- `bar_id` TEXT, key 1 of 1. IN, from GD. The barrel. Must satisfy: `bar_id IN ('MAIN', 'POWERBALL')`.
- `bar_low` INTEGER. IN, from GD. Its lowest number.
- `bar_high` INTEGER. IN, from GD. Its highest number.
- `bar_drawn_count` INTEGER. IN, from GD. How many numbers are drawn from it.
- `bar_fair_hits_a_draw` REAL. CALC, from laws. Luck's hits a draw for one ticket in this barrel. Unit: hits a draw.
- `bar_fair_hits_a_draw_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.
- `bar_fair_mean_rank` REAL. CALC, from laws. Luck's mean rank of a drawn number, (S + 1) / 2 (MR5, MR5.FROZEN). Unit:
  a rank.
- `bar_fair_top_wins` REAL. CALC, from method_reports.pair_chances_of. MR11: the fair chance a draw that TOP has more
  hits than WORST. Unit: a chance.
- `bar_fair_top_wins_FRACTION` TEXT. CALC, from method_reports.pair_chances_of. The same, exactly, as text p/q.
- `bar_fair_worst_wins` REAL. CALC, from method_reports.pair_chances_of. MR11: the fair chance a draw that WORST has
  more hits. Unit: a chance.
- `bar_fair_worst_wins_FRACTION` TEXT. CALC, from method_reports.pair_chances_of. The same, exactly, as text p/q.
- `bar_fair_tie` REAL. CALC, from method_reports.pair_chances_of. MR11: the fair chance a draw of a tie. Unit: a
  chance.
- `bar_fair_tie_FRACTION` TEXT. CALC, from method_reports.pair_chances_of. The same, exactly, as text p/q.

### `main_hit_chance`

A table; its fields begin `mhc_`. **One row is** a count of main hits by one ticket, with its fair chance.
Primary key (mhc_hits).

- `mhc_hits` INTEGER, key 1 of 1. CALC, from laws. A count of main hits by one ticket at one draw. Must satisfy:
  `mhc_hits BETWEEN 0 AND 7`.
- `mhc_fair_chance` REAL. CALC, from laws. Its fair chance. Unit: a chance.
- `mhc_fair_chance_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.

### `division`

A table; its fields begin `dvn_`. **One row is** a prize division of this game.
Primary key (dvn_number).

- `dvn_number` INTEGER, key 1 of 1. CALC, from evaluation/divisions. A prize division of this game. Must satisfy:
  `dvn_number BETWEEN 1 AND 9`.
- `dvn_fair_chance` REAL. CALC, from laws. Its fair chance for one ticket at one draw. Unit: a chance.
- `dvn_fair_chance_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.
- `dvn_fair_bits` REAL. CALC, from laws. Its bits of surprise. Unit: bits.

### `measure`

A table; its fields begin `mea_`. **One row is** a measure of the reports.
Primary key (mea_id); also unique: (mea_field_stem).
Referred to by: `sort` (R03), `event` (R04).

- `mea_id` TEXT, key 1 of 1. CALC, from registry. A measure, as the reports name it.
- `mea_level` TEXT. CALC, from registry. Whether it is of a track or of a whole method. Must satisfy: `mea_level IN
  ('TRACK', 'METHOD')`.
- `mea_title` TEXT. CALC, from registry. Its title in the reports.
- `mea_is_tested` INTEGER. CALC, from registry. 1 if it has a test against luck (tails and Z); 0 if it is descriptive.
  Must satisfy: `mea_is_tested IN (0, 1)`.
- `mea_is_approximate` INTEGER. CALC, from registry. 1 if its test is approximate: its eight tail fields are then
  empty by design. Must satisfy: `mea_is_approximate IN (0, 1)`.
- `mea_field_stem` TEXT. LOADER, from the naming rule. Its part of a field's name.

### `sort`

A table; its fields begin `srt_`. **One row is** a ranking (sort) of a measure.
Primary key (srt_id); also unique: (srt_field_stem).
Refers to: R03, (srt_mea_id) = `measure` (mea_id).

- `srt_id` TEXT, key 1 of 1. CALC, from registry. A ranking (sort) of a measure, as the reports name it.
- `srt_mea_id` TEXT. CALC, from registry. The measure it ranks.
- `srt_title` TEXT. CALC, from registry. Its title.
- `srt_field_stem` TEXT. LOADER, from the naming rule. Its part of a field's name.

### `event`

A table; its fields begin `evt_`. **One row is** a kind of success of the hit rates (MR16).
Primary key (evt_id).
Refers to: R04, (evt_same_test_as_mea_id) = `measure` (mea_id).
Referred to by: `hit_rate` (R27).

- `evt_id` TEXT, key 1 of 1. CALC, from registry. A kind of success of the hit rates (MR16).
- `evt_title` TEXT. CALC, from registry; HIT heading event_title, checked the same. Its title.
- `evt_same_test_as_mea_id` TEXT. CALC, from registry; HIT heading same_test_as, checked the same. The measure whose
  test this event's is.
- `evt_fair_rate` REAL. CALC, from laws. Its fair chance a draw. Unit: a chance.
- `evt_fair_rate_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.

## B. the accepted results

### `results_version`

A table; its fields begin `rsv_`. **One row is** a line of the results ledger.
Primary key (rsv_version); also unique: (rsv_version, rsv_master_sha256).

- `rsv_version` INTEGER, key 1 of 1. IN, from ledger: version. A version of the accepted results. Must satisfy:
  `rsv_version >= 1`.
- `rsv_action` TEXT. IN, from ledger: action. What made it.
- `rsv_master_sha256` TEXT. IN, from ledger: master_sha256. SHA-256 of the results file at that version. Must satisfy:
  `length(rsv_master_sha256) = 64`.
- `rsv_first_drw_number` INTEGER. IN, from ledger: first_draw. The first draw it held.
- `rsv_last_drw_number` INTEGER. IN, from ledger: last_draw. The last draw it held.
- `rsv_draw_count` INTEGER. IN, from ledger: draw_count. How many draws it held.
- `rsv_added_count` INTEGER, may be empty (not recorded). IN, from ledger: added_count. How many draws that version
  added. Unit: draws.
- `rsv_added_first_drw_number` INTEGER, may be empty (none, or not recorded). IN, from ledger: added_first. The first
  draw it added.
- `rsv_added_last_drw_number` INTEGER, may be empty (none, or not recorded). IN, from ledger: added_last. The last
  draw it added.
- `rsv_is_latest` INTEGER. LOADER, from ledger. 1 for the last line, the only one checked against the results file;
  earlier lines are evidence as found. Must satisfy: `rsv_is_latest IN (0, 1)`.

### `draw`

A table; its fields begin `drw_`. **One row is** a draw record, from the game's first through N + 1.
Primary key (drw_number).
Referred to by: `build` (R02), `drawn_number` (R05), `forecast` (R08), `report_endpoint` (R17), `track_ranking` (R19),
`method_ranking` (R22), `hit_rate` (R25), `ov1_line` (R30), `source_file` (R37).

- `drw_number` INTEGER, key 1 of 1. IN, from results; N + 1 by the loader. A draw: the only scientific time axis (the
  owner's "draw record", whether drawn or yet to be drawn). Must satisfy: `drw_number > 0`.
- `drw_has_drawn_results` INTEGER. LOADER, from results against N. 1 through N; 0 for N + 1, which is pending (the
  owner's field). Must satisfy: `drw_has_drawn_results IN (0, 1)`.

### `drawn_number`

A table; its fields begin `dnm_`. **One row is** an official drawn number, in its drawn order within its kind.
Primary key (dnm_drw_number, dnm_role, dnm_drawn_order); also unique: (dnm_drw_number, dnm_bar_id, dnm_number).
Refers to: R05, (dnm_drw_number) = `draw` (drw_number); R06, (dnm_bar_id) = `barrel` (bar_id).
Rules across its fields: `dnm_is_supplementary = (dnm_role = 'SUPPLEMENTARY')`; `dnm_is_powerball = (dnm_role =
'POWERBALL')`; `dnm_is_powerball = (dnm_bar_id = 'POWERBALL')`; `dnm_drawn_order <= CASE dnm_role WHEN 'MAIN' THEN 7
WHEN 'SUPPLEMENTARY' THEN 3 ELSE 1 END`.

- `dnm_drw_number` INTEGER, key 1 of 3. IN, from results. The draw.
- `dnm_role` TEXT, key 2 of 3. IN, from results. MAIN, POWERBALL or SUPPLEMENTARY. Must satisfy: `dnm_role IN ('MAIN',
  'POWERBALL', 'SUPPLEMENTARY')`.
- `dnm_drawn_order` INTEGER, key 3 of 3. IN, from results. Its place in the published order of its own kind (the mains
  1 to 7; Oz Lotto's supplementaries 1 to 3; the Powerball 1), taken as the operator's drawn order by the owner's
  decision; not verified as physical order, and no order ACROSS the kinds is recorded. Must satisfy: `dnm_drawn_order
  >= 1`.
- `dnm_is_supplementary` INTEGER. LOADER, from the role. 1 for a supplementary number, else 0: the owner's flag; a
  CHECK ties it to the role. Must satisfy: `dnm_is_supplementary IN (0, 1)`.
- `dnm_is_powerball` INTEGER. LOADER, from the role. 1 for the Powerball, else 0: the owner's flag; a CHECK ties it to
  the role. Must satisfy: `dnm_is_powerball IN (0, 1)`.
- `dnm_bar_id` TEXT. LOADER, from the role. The barrel it came from: a supplementary comes from MAIN and is not a main
  hit.
- `dnm_number` INTEGER. IN, from results. The number drawn (the owner's "official as-drawn draw results"; never a
  predicted number, which is in ticket_number). Must satisfy: `dnm_number > 0`.

## C. the variants (active ones only)

### `variant`

A table; its fields begin `var_`. **One row is** an active per-method variant that supports this game.
Primary key (var_identity); also unique: (var_family, var_name).
Referred to by: `variant_game` (R07), `forecast` (R09), `track_result` (R21), `method_result` (R24), `hit_rate` (R26),
`source_file` (R36).
Rules across its fields: `var_identity = var_family || '/' || var_name`; `(var_established_drw_number IS NULL) =
(var_in_place_fingerprint IS NULL)`.

- `var_identity` TEXT, key 1 of 1. IN, from DECL. Family/variant: the same in every build and tree (the owner's
  "per-method variant" and its unique key).
- `var_family` TEXT. IN, from DECL: family. The family.
- `var_name` TEXT. IN, from DECL: variant. The variant's name within its family.
- `var_title` TEXT. IN, from DECL: title. The one-line description.
- `var_description` TEXT. IN, from DECL: description. The longer description.
- `var_observation_view` TEXT. IN, from DECL: observation_view. Which view of earlier draws it is permitted.
- `var_fingerprint` TEXT. IN, from the software; FH, SH and SI checked the same. The fingerprint of this version's
  software. For a variant with no forecast due yet there is no list, so no header: it is the software's, checked
  against SI. Must satisfy: `length(var_fingerprint) = 64`.
- `var_list_format` TEXT. IN, from FH: format; SH checked the same. The format of its two lists. For a variant with no
  forecast due yet there is no list: it is then the format this tree's software writes, read from no file.
- `var_first_target_drw_number` INTEGER. IN, from FH: first_target; checked against SI and the declaration. F: the
  first draw it is due a forecast for. For a variant with no forecast due yet there is no list: it is then SI's,
  checked against the declaration, and lies beyond the pending draw.
- `var_established_drw_number` INTEGER, may be empty (not known: the file is absent, cannot be read, or names no draw
  for this game). IN, from IN_PLACE_SINCE: in_place_since_<this game>. E: the last draw the tree held for THIS game
  when this version was first used there; it differs between trees. The other game's E is in that game's database.
- `var_in_place_fingerprint` TEXT, may be empty (not known, as for E). IN, from IN_PLACE_SINCE: fingerprint. The
  fingerprint that file was written for; checked equal to var_fingerprint. Must satisfy:
  `length(var_in_place_fingerprint) = 64`.
- `var_counted_from_drw_number` INTEGER, may be empty (the identity records none). IN, from SI: counted_from. The draw
  it counts from in the prevailing OV-1 series, as the science identity records it; checked equal to E + 1 where E is
  known; a different draw from F.
- `var_last_target_drw_number` INTEGER, may be empty (none). IN, from SI: last_target; checked against the list. Its
  last TARGET line's draw.
- `var_last_scored_drw_number` INTEGER, may be empty (none). IN, from SI: last_scored; checked against the list. Its
  last scored draw.

### `variant_game`

A table; its fields begin `vgm_`. **One row is** a game a variant's declaration supports, with its minimum.
Primary key (vgm_var_identity, vgm_game).
Refers to: R07, (vgm_var_identity) = `variant` (var_identity).

- `vgm_var_identity` TEXT, key 1 of 2. IN, from DECL. The variant.
- `vgm_game` TEXT, key 2 of 2. IN, from DECL: games. A game its declaration supports (either game, whichever database
  this is). Must satisfy: `vgm_game IN ('POWERBALL', 'OZLOTTO')`.
- `vgm_minimum_earlier_draws` INTEGER. IN, from DECL: minimum_earlier_draws. The earlier draws it needs in that game.
  Unit: draws. Must satisfy: `vgm_minimum_earlier_draws >= 0`.

## D. forecasts and what became of them

### `forecast`

A table; its fields begin `fct_`. **One row is** a TARGET line: a variant's prediction for a draw, or why none.
Primary key (fct_drw_number, fct_var_identity).
Refers to: R08, (fct_drw_number) = `draw` (drw_number); R09, (fct_var_identity) = `variant` (var_identity).
Referred to by: `forecast_number` (R11), `scoring` (R13).
Rules across its fields: `(fct_status = 'FORECAST') = (fct_reason IS NULL)`.

- `fct_drw_number` INTEGER, key 1 of 2. IN, from T: target. The draw the forecast is for.
- `fct_var_identity` TEXT, key 2 of 2. IN, from T: family, variant. The variant.
- `fct_status` TEXT. IN, from T: status. FORECAST or NO_FORECAST. A forecast is a variant's prediction for a draw: its
  ranking of every number, from which its TOP and WORST predictions (its tickets) are read. NO_FORECAST: it made no
  prediction for that draw. Must satisfy: `fct_status IN ('FORECAST', 'NO_FORECAST')`.
- `fct_reason` TEXT, may be empty (it is a FORECAST). IN, from T: reason. Why there is no forecast. Must satisfy:
  `fct_reason IN ('INSUFFICIENT_HISTORY', 'METHOD_FAILED')`.
- `fct_failure_detail` TEXT, may be empty (no failure). IN, from TE: detail. The failure's own words, for
  METHOD_FAILED.
- `fct_view_digest` TEXT. IN, from T: permitted_view_digest. The digest of the earlier draws the method was shown.
  Must satisfy: `length(fct_view_digest) = 64`.
- `fct_content_digest` TEXT. IN, from the line: content_digest. The digest of the line's content; a score names it.
  Must satisfy: `length(fct_content_digest) = 64`.
- `fct_var_fingerprint` TEXT. IN, from T: configuration.variant_fingerprint. The software version that made it.
- `fct_seed` TEXT, may be empty (none: no method uses one today). IN, from T: seed. The seed.
- `fct_rsv_version` INTEGER. IN, from TE: results_version. The results version it was made from (a logical link to the
  ledger).
- `fct_results_sha256` TEXT. IN, from TE: results_sha256. That version's digest; version and digest link together.
- `fct_computed_role` TEXT. IN, from TE: computed_in.role. The role of the tree that computed it.
- `fct_computed_tree_root` TEXT. IN, from TE: computed_in.tree_root. That tree's folder.
- `fct_computed_pc` TEXT, may be empty (an older line that recorded none). IN, from TE: computed_in.pc. The PC.
- `fct_result_was_on_file` INTEGER. IN, from TE: target_result_on_file. The tree's bookkeeping when the line was
  written; it proves neither foreknowledge nor ignorance. Must satisfy: `fct_result_was_on_file IN (0, 1)`.
- `fct_rerun_name` TEXT, may be empty (not written by a rerun: every line of today's job). IN, from TE: rerun. The
  name of a historical walk-forward rerun that wrote the line. The key is read by research/game_state.py; no program
  in the tree writes it today.

### `forecast_number`

A table; its fields begin `fnm_`. **One row is** any number of a barrel, with its score and place in a FORECAST.
Primary key (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number); also unique: (fnm_drw_number,
fnm_var_identity, fnm_bar_id, fnm_frozen_place).
Refers to: R10, (fnm_bar_id) = `barrel` (bar_id); R11, (fnm_drw_number, fnm_var_identity) = `forecast`
(fct_drw_number, fct_var_identity).
Referred to by: `ticket_number` (R12).

- `fnm_drw_number` INTEGER, key 1 of 4. IN, from T. The draw.
- `fnm_var_identity` TEXT, key 2 of 4. IN, from T. The variant.
- `fnm_bar_id` TEXT, key 3 of 4. IN, from T: barrels. The barrel.
- `fnm_number` INTEGER, key 4 of 4. IN, from T: barrels.<barrel>.ranking. A number of that barrel.
- `fnm_forecast_score` REAL. IN, from T: barrels.<barrel>.scores. The method's own score of the number before the
  draw, in the method's own units: not comparable between variants.
- `fnm_frozen_place` INTEGER. IN, from T: barrels.<barrel>.ranking, its order. The number's place in the stored
  ranking, 1 the best; ties were broken once and are frozen. Unit: a place. Must satisfy: `fnm_frozen_place >= 1`.

### `ticket_number`

A table; its fields begin `tkn_`. **One row is** a predicted number: of a TOP or a WORST ticket (a prediction).
Primary key (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position); also unique: (tkn_drw_number,
tkn_var_identity, tkn_bar_id, tkn_type, tkn_number).
Refers to: R12, (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_number) = `forecast_number` (fnm_drw_number,
fnm_var_identity, fnm_bar_id, fnm_number).

- `tkn_drw_number` INTEGER, key 1 of 5. IN, from T. The draw.
- `tkn_var_identity` TEXT, key 2 of 5. IN, from T. The variant.
- `tkn_bar_id` TEXT, key 3 of 5. IN, from T. The barrel.
- `tkn_type` TEXT, key 4 of 5. IN, from T: top or worst. TOP or WORST: which of the variant's two tickets. A ticket is
  a prediction, never the numbers drawn: the TOP ticket is the numbers its forecast ranks highest, the WORST ticket
  those it ranks lowest. Must satisfy: `tkn_type IN ('TOP', 'WORST')`.
- `tkn_position` INTEGER, key 5 of 5. IN, from T: its order in top or worst. The number's place in the ticket as
  recorded; WORST runs from the last place backwards. Must satisfy: `tkn_position >= 1`.
- `tkn_number` INTEGER. IN, from T: top, worst. The number: one of the owner's "predicted numbers".

### `scoring`

A table; its fields begin `scg_`. **One row is** a SCORE line: a FORECAST (prediction) scored against its draw.
Primary key (scg_drw_number, scg_var_identity).
Refers to: R13, (scg_drw_number, scg_var_identity) = `forecast` (fct_drw_number, fct_var_identity).
Referred to by: `ticket_result` (R14), `method_draw_figure` (R16).

- `scg_drw_number` INTEGER, key 1 of 2. IN, from S: target. The draw whose prediction was scored against its official
  results.
- `scg_var_identity` TEXT, key 2 of 2. IN, from S. The variant.
- `scg_fct_content_digest` TEXT. IN, from S: forecast_content_digest. The digest of the forecast it scored: checked
  equal to the forecast's own, which is checked against a digest worked out afresh from the line's content.
- `scg_rsv_version` INTEGER. IN, from SE: results_version. The results version it was scored against.
- `scg_results_sha256` TEXT. IN, from SE: results_sha256. That version's digest.
- `scg_computed_role` TEXT. IN, from SE: computed_in.role. The role of the tree that scored it.
- `scg_computed_tree_root` TEXT. IN, from SE: computed_in.tree_root. That tree's folder.
- `scg_computed_pc` TEXT, may be empty (an older line that recorded none). IN, from SE: computed_in.pc. The PC.

### `ticket_result`

A table; its fields begin `tkr_`. **One row is** how a TOP or a WORST ticket (a prediction) did at its draw.
Primary key (tkr_drw_number, tkr_var_identity, tkr_type).
Refers to: R14, (tkr_drw_number, tkr_var_identity) = `scoring` (scg_drw_number, scg_var_identity).

- `tkr_drw_number` INTEGER, key 1 of 3. IN, from S. The draw.
- `tkr_var_identity` TEXT, key 2 of 3. IN, from S. The variant.
- `tkr_type` TEXT, key 3 of 3. IN, from S: top or worst. TOP or WORST: which of the variant's two tickets (its TOP
  prediction or its WORST prediction) was scored against the draw. Must satisfy: `tkr_type IN ('TOP', 'WORST')`.
- `tkr_main_matches` INTEGER. IN, from S: matches.MAIN. The ticket's main numbers that were drawn. Unit: hits. Must
  satisfy: `tkr_main_matches BETWEEN 0 AND 7`.
- `tkr_powerball_matches` INTEGER, may be empty (the game is Oz Lotto). IN, from S: matches.POWERBALL. 1 if its
  Powerball was drawn. Unit: hits. Must satisfy: `tkr_powerball_matches IN (0, 1)`.
- `tkr_supplementary_matches` INTEGER, may be empty (the game is Powerball). IN, from S: supplementary_matches. How
  many of its numbers were supplementaries. Unit: matches. Must satisfy: `tkr_supplementary_matches BETWEEN 0 AND 3`.
- `tkr_division` INTEGER. IN, from S: divisions. The prize division; 0 means scored, and no prize. Must satisfy:
  `tkr_division BETWEEN 0 AND 9`.

### `method_draw_figure`

A table; its fields begin `mdf_`. **One row is** a variant's figures at a scored draw, for a barrel (choice 6).
Primary key (mdf_drw_number, mdf_var_identity, mdf_bar_id).
Refers to: R15, (mdf_bar_id) = `barrel` (bar_id); R16, (mdf_drw_number, mdf_var_identity) = `scoring` (scg_drw_number,
scg_var_identity).

- `mdf_drw_number` INTEGER, key 1 of 3. CALC, from method_table.MethodHistory. The scored draw.
- `mdf_var_identity` TEXT, key 2 of 3. CALC, from method_table.MethodHistory. The variant.
- `mdf_bar_id` TEXT, key 3 of 3. CALC, from method_table.MethodHistory. The barrel.
- `mdf_mid_rank_total` REAL. CALC, from method_table.MethodHistory. The total of the drawn numbers' mid-ranks in the
  method's ranking. Unit: ranks.
- `mdf_mid_rank_fair_variance` REAL. CALC, from method_table.MethodHistory. Luck's variance of that TOTAL, given the
  ranking's ties.
- `mdf_mid_rank_fair_variance_FRACTION` TEXT. CALC, from method_table.MethodHistory. The same, exactly, as text p/q.
- `mdf_mean_mid_rank` REAL. CALC, from method_table.MethodHistory. That total over the numbers drawn, as the workbook
  shows it. Unit: a rank.
- `mdf_frozen_place_total` INTEGER. CALC, from method_table.MethodHistory. The total of the drawn numbers' frozen
  places. Unit: places.
- `mdf_mean_frozen_place` REAL. CALC, from method_table.MethodHistory. That total over the numbers drawn. Unit: a
  place.
- `mdf_mr10_gain` REAL. CALC, from method_table.MethodHistory. MR10's gain at the draw.
- `mdf_mr10_fair_gain` REAL. CALC, from method_table.MethodHistory. Luck's expected gain, from the method's own ties.
- `mdf_mr10_fair_variance` REAL. CALC, from method_table.MethodHistory. Luck's variance of the gain.
- `mdf_mr10_bottom_gain` REAL. CALC, from method_table.MethodHistory. MR10.BOTTOM's gain at the draw.
- `mdf_mr10_bottom_fair_gain` REAL. CALC, from method_table.MethodHistory. Luck's expected gain for it.
- `mdf_mr10_bottom_fair_variance` REAL. CALC, from method_table.MethodHistory. Luck's variance of it.
- `mdf_top_less_worst_hits` INTEGER. CALC, from method_table.MethodHistory. D: the TOP ticket's hits less the WORST
  ticket's, in this barrel. Unit: hits.

## E. the ranking reports, as reported through a draw

### `report_inventory`

A table held to one row; its fields begin `rin_`. **One row is** what the tree's report inventory says; one row, or
none.
Primary key (rin_id).

- `rin_id` INTEGER, key 1 of 1. LOADER. Always 1. Must satisfy: `rin_id = 1`.
- `rin_format` TEXT. IN, from INV: format. The inventory's format.
- `rin_made_in_role` TEXT, may be empty (not noted). IN, from INV: made_from.tree. The role of the tree the reports
  were made in.
- `rin_made_in_tree_root` TEXT, may be empty (not noted). IN, from INV: made_from.tree. That tree's folder: where, not
  a reason to remake.
- `rin_reporting_fingerprint` TEXT, may be empty (not noted). IN, from INV: made_from.reporting. The reporting part
  that made them.
- `rin_engine_fingerprint` TEXT, may be empty (not noted). IN, from INV: made_from.engine. The engine they were made
  from.
- `rin_reported_to_drw_number` INTEGER, may be empty (none yet). IN, from INV: reported_to. The draw the reports were
  last brought to, as found: it need not be a draw of this database, so it is no foreign key.
- `rin_is_complete` INTEGER. IN, from INV: complete. 1 once ALL has established complete coverage. Must satisfy:
  `rin_is_complete IN (0, 1)`.

### `report_setting`

A table; its fields begin `rst_`. **One row is** a report setting in force NOW: context, never history.
Primary key (rst_name).

- `rst_name` TEXT, key 1 of 1. IN, from the effective report settings. A report setting in force NOW: context, never
  evidence of the past.
- `rst_value` TEXT. IN, from the effective report settings. Its value now.

### `report_endpoint`

A table; its fields begin `rep_`. **One row is** a draw of this database, as an endpoint of ranking reports.
Primary key (rep_drw_number).
Refers to: R17, (rep_drw_number) = `draw` (drw_number).
Referred to by: `report_coverage` (R18).
Rules across its fields: `(rep_is_held IS NULL) = (rep_is_pending IS NULL)`; `(rep_is_held IS NULL) =
(rep_workbook_was_asked IS NULL)`.

- `rep_drw_number` INTEGER, key 1 of 1. LOADER, from draw. A draw of this database, as an endpoint a ranking report
  could run to.
- `rep_is_eligible` INTEGER. LOADER, from reporting/report_job.scored_draws. 1 if a ranking report can run to this
  draw: some track of the report's population has a score for it and it lies below any results-not-current marker;
  else 0. Must satisfy: `rep_is_eligible IN (0, 1)`.
- `rep_is_held` INTEGER, may be empty (no inventory could be read: not known). IN, from INV: held. 1 if the inventory
  holds reports for it, 0 if not. Must satisfy: `rep_is_held IN (0, 1)`.
- `rep_is_pending` INTEGER, may be empty (no inventory could be read: not known). IN, from INV: pending. 1 if its
  reports must still be made, 0 if not. Must satisfy: `rep_is_pending IN (0, 1)`.
- `rep_workbook_was_asked` INTEGER, may be empty (no inventory could be read: not known). IN, from INV:
  workbooks_asked. 1 if its workbook was asked for; it says nothing about a CSV. Must satisfy: `rep_workbook_was_asked
  IN (0, 1)`.

### `report_coverage`

A table; its fields begin `rcv_`. **One row is** such a draw and a kind of ranking CSV, whatever was kept.
Primary key (rcv_drw_number, rcv_kind).
Refers to: R18, (rcv_drw_number) = `report_endpoint` (rep_drw_number).
Rules across its fields: `(rcv_is_loaded = 1) = (rcv_reason IS NULL)`; `rcv_is_loaded = 0 OR (rcv_file_is_present = 1
AND rcv_is_current IS 1 AND rcv_is_valid IS 1)`.

- `rcv_drw_number` INTEGER, key 1 of 2. LOADER. The draw.
- `rcv_kind` TEXT, key 2 of 2. LOADER. TRACKS, METHODS or HIT_RATES. Must satisfy: `rcv_kind IN ('TRACKS', 'METHODS',
  'HIT_RATES')`.
- `rcv_file_is_present` INTEGER. LOADER, from the reports folder. 1 if the CSV file is there. Must satisfy:
  `rcv_file_is_present IN (0, 1)`.
- `rcv_is_current` INTEGER, may be empty (the evidence cannot say: no inventory, a draw the inventory does not hold, a
  pending draw, or the format switched off). LOADER, from the inventory, reporting/inventory.staleness. 1 current: the
  draw is held, not pending and not stale by the reviewed rule, and the tables format is switched on now; 0 stale.
  Must satisfy: `rcv_is_current IN (0, 1)`.
- `rcv_is_valid` INTEGER, may be empty (not examined). LOADER, from the loader's checks. 1 passed its checks, 0
  failed. Must satisfy: `rcv_is_valid IN (0, 1)`.
- `rcv_is_loaded` INTEGER. LOADER. 1 if its rows are in this database. Must satisfy: `rcv_is_loaded IN (0, 1)`.
- `rcv_made_times_status` TEXT, may be empty (none). IN, from made_times.csv: status. The status that file gives it:
  it corroborates only.
- `rcv_file_tree_role` TEXT, may be empty (not loaded). IN, from the CSV: tree_role. The role the loaded file says it
  was made in.
- `rcv_reason` TEXT, may be empty (it is loaded). LOADER. Why it is not loaded, in plain words.

### `track_ranking`

A table; its fields begin `trr_`. **One row is** a track CSV's own facts: one row for each draw with it loaded.
Primary key (trr_drw_number).
Refers to: R19, (trr_drw_number) = `draw` (drw_number).
Referred to by: `track_result` (R20).

- `trr_drw_number` INTEGER, key 1 of 1. IN, from TRK: draw. The draw the report runs through.
- `trr_tree_root` TEXT. IN, from TRK: tree_root. The tree folder the file says it was made in.
- `trr_results_not_current_from` TEXT, may be empty (none). IN, from TRK: results_not_current_from. The report's
  results-not-current marker.
- `trr_tracks` INTEGER. IN, from TRK: tracks. The report's own population of tracks, variants since retired included.
- `trr_tracks_with_scores` INTEGER. IN, from TRK: tracks_with_scores. Those with a score.
- `trr_tests_a_track` INTEGER. IN, from TRK: tests_a_track. How many distinct tests against luck one track has in this
  game.
- `trr_tests_in_scope` INTEGER. IN, from TRK: tests_in_scope. Every distinct test of the GAME in scope: the tracks'
  tests for each track with a score AND the methods' tests for each method with one
  (reporting/measures.tests_in_scope). The track CSV's own guide words say less; they are kept as they are in
  dic_report_words. Unit: tests.
- `trr_yardstick_illustrative` REAL, may be empty (not defined at that draw). IN, from TRK: yardstick_illustrative. A
  reference line for Z (the report's guide has its definition). Unit: sigmas.
- `trr_yardstick_list_one_end` REAL, may be empty (not defined at that draw). IN, from TRK: yardstick_list_one_end.
  The yardstick for one end of this list. Unit: sigmas.
- `trr_yardstick_list_both_ends` REAL, may be empty (not defined at that draw). IN, from TRK:
  yardstick_list_both_ends. For both ends of this list. Unit: sigmas.
- `trr_yardstick_game_both_ends` REAL, may be empty (not defined at that draw). IN, from TRK:
  yardstick_game_both_ends. For both ends across the game's tests. Unit: sigmas.

### `track_result`

A table; its fields begin `trk_`. **One row is** a track (its TOP or WORST tickets) reported as at a draw; WIDE.
Primary key (trk_drw_number, trk_var_identity, trk_type).
Refers to: R20, (trk_drw_number) = `track_ranking` (trr_drw_number); R21, (trk_var_identity) = `variant`
(var_identity).

- `trk_drw_number` INTEGER, key 1 of 3. IN, from TRK: draw. The draw the report runs through, the owner's "as at" a
  draw (not a draw the track forecast).
- `trk_var_identity` TEXT, key 2 of 3. IN, from TRK: line. The variant.
- `trk_type` TEXT, key 3 of 3. IN, from TRK: readout. TOP or WORST: which of the variant's two tracks. A track is one
  variant's TOP tickets (its TOP predictions), or its WORST ones, followed through the draws. Must satisfy: `trk_type
  IN ('TOP', 'WORST')`.
- `trk_scored` INTEGER. IN, from TRK: scored. Its scored draws through that draw: the denominator of its rates. Unit:
  draws.
- `trk_first_scored` INTEGER, may be empty (no scored draw). IN, from TRK: first_scored. Its first scored draw. Unit:
  a draw.
- `trk_last_scored` INTEGER, may be empty (no scored draw). IN, from TRK: last_scored. Its last scored draw through
  that draw. Unit: a draw.
- `trk_expected_targets` INTEGER. IN, from TRK: expected_targets. Targets expected of it from its first due draw.
  Unit: draws.
- `trk_missing` INTEGER. IN, from TRK: missing. Expected targets with no score. Unit: draws.
- `trk_missing_reasons` TEXT, may be empty (none ("-")). IN, from TRK: missing_reasons. Why, with counts, as reported.
- `trk_grid_tag` TEXT. IN, from TRK: grid_tag. "grid as declared" or "selection unverified".
- `trk_low_n` INTEGER. IN, from TRK: low_n. 1 if it has fewer than 30 scored draws. Must satisfy: `trk_low_n IN (0,
  1)`.
- `trk_main_hits` INTEGER. IN, from TRK: main_hits. Its main hits over its scored draws. Unit: hits.
- `trk_main_luck` REAL, may be empty (no scored draw). IN, from TRK: main_luck. What luck gives over the same draws.
  Unit: hits.
- `trk_main_a_draw` REAL, may be empty (no scored draw). IN, from TRK: main_a_draw. Its main hits a scored draw. Unit:
  hits a draw.
- `trk_main_excess_a_draw` REAL, may be empty (no scored draw). IN, from TRK: main_excess_a_draw. Its main hits less
  what luck gives, a scored draw. Unit: hits a draw.
- `trk_pb_hits` INTEGER. IN, from TRK: pb_hits. How often its ticket's Powerball was the one drawn, over its scored
  draws. Unit: hits.
- `trk_pb_luck` REAL, may be empty (no scored draw). IN, from TRK: pb_luck. What luck gives over the same draws. Unit:
  hits.
- `trk_pb_a_draw` REAL, may be empty (no scored draw). IN, from TRK: pb_a_draw. Its Powerball hits a scored draw.
  Unit: hits a draw.
- `trk_pb_excess_a_draw` REAL, may be empty (no scored draw). IN, from TRK: pb_excess_a_draw. Its Powerball hits less
  what luck gives, a scored draw. Unit: hits a draw.
- `trk_prizes` INTEGER. IN, from TRK: prizes. Its scored draws at which the ticket would have won a prize of any
  division. Unit: draws.
- `trk_prize_luck` REAL, may be empty (no scored draw). IN, from TRK: prize_luck. What luck gives over the same draws.
  Unit: draws.
- `trk_divisions` TEXT, may be empty (none ("-")). IN, from TRK: divisions. Its wins by division in short, as
  reported: "7x1 8x4" is one win of Division 7 and four of Division 8.
- `trk_last_ten` TEXT, may be empty (none ("-")). IN, from TRK: last_ten. Main hits at each of its latest ten scored
  draws, oldest first, one digit each: text, leading noughts kept.
- `trk_made_before` INTEGER. IN, from TRK: made_before. Its scored forecasts that were made before their result was on
  file. Unit: forecasts.
- `trk_made_after` INTEGER. IN, from TRK: made_after. Its scored forecasts that were made after it (a look back).
  Unit: forecasts.
- `trk_ov1_from` INTEGER, may be empty (it is counted from none). IN, from TRK: ov1_from. The first draw from which
  the method is counted in the prevailing OV-1 series. Unit: a draw.
- `trk_tags` TEXT, may be empty (none ("-")). IN, from TRK: tags. Its tags, joined as reported.
- `trk_MR0_W1` INTEGER. IN, from TRK: MR0.W1. Its wins of exactly Division 1, over its scored draws. Unit: wins.
- `trk_MR0_W2` INTEGER. IN, from TRK: MR0.W2. Its wins of exactly Division 2, over its scored draws. Unit: wins.
- `trk_MR0_W3` INTEGER. IN, from TRK: MR0.W3. Its wins of exactly Division 3, over its scored draws. Unit: wins.
- `trk_MR0_W4` INTEGER. IN, from TRK: MR0.W4. Its wins of exactly Division 4, over its scored draws. Unit: wins.
- `trk_MR0_W5` INTEGER. IN, from TRK: MR0.W5. Its wins of exactly Division 5, over its scored draws. Unit: wins.
- `trk_MR0_W6` INTEGER. IN, from TRK: MR0.W6. Its wins of exactly Division 6, over its scored draws. Unit: wins.
- `trk_MR0_W7` INTEGER. IN, from TRK: MR0.W7. Its wins of exactly Division 7, over its scored draws. Unit: wins.
- `trk_MR0_W8` INTEGER. IN, from TRK: MR0.W8. Its wins of exactly Division 8, over its scored draws. Unit: wins.
- `trk_MR0_W9` INTEGER. IN, from TRK: MR0.W9. Its wins of exactly Division 9, over its scored draws. Unit: wins.
- `trk_MR0_best_division` INTEGER, may be empty (it has won none). IN, from TRK: MR0.best_division. The best division
  it has won. Unit: a division.
- `trk_MR0_side_reference_P_up_low` REAL, may be empty (it has won no division; or the chance is too small to write as
  a number). IN, from TRK: MR0.side_reference.P_up_low. A side reference only: by luck, the chance of at least one win
  of that division or better in its scored draws, lower bound. It is not the p-value of MR0's order. Unit: a chance.
- `trk_MR0_side_reference_P_up_high` REAL, may be empty (it has won no division; or the chance is too small to write
  as a number). IN, from TRK: MR0.side_reference.P_up_high. The upper bound of the same chance. Unit: a chance.
- `trk_MR1_bits` REAL, may be empty (no scored draw). IN, from TRK: MR1.bits. The total bits of surprise of the prizes
  it won. Unit: bits.
- `trk_MR1_bits_a_draw` REAL, may be empty (no scored draw). IN, from TRK: MR1.bits_a_draw. Those bits a scored draw.
  Unit: bits a draw.
- `trk_MR1_expected_bits_a_draw` REAL, may be empty (no scored draw). IN, from TRK: MR1.expected_bits_a_draw. What
  fair draws give in bits a draw. Unit: bits a draw.
- `trk_MR1_T` REAL, may be empty (no scored draw). IN, from TRK: MR1-T. The owner's declared preference, a scored
  draw: 0.90 x Division 1 wins + 0.07 x Division 2 wins + 0.03 x Division 3 wins. It has no chance and no Z.
- `trk_MR8_run_first_draw` INTEGER, may be empty (it has no such run). IN, from TRK: MR8.run_first_draw. The first
  draw of its first longest run of scored draws with 3 or more main hits. Unit: a draw.
- `trk_MR8_run_last_draw` INTEGER, may be empty (it has no such run). IN, from TRK: MR8.run_last_draw. The last draw
  of that run. Unit: a draw.
- `trk_MR8_stretches` INTEGER, may be empty (no scored draw). IN, from TRK: MR8.stretches. How many stretches of
  consecutive draw numbers its scored draws fall in: a draw without a score ends a stretch, and a run. Unit:
  stretches.
- `trk_MR17_EQ_main_part` REAL, may be empty (no scored draw). IN, from TRK: MR17.EQ.main_part. The main barrel's part
  of MR17.EQ's figure E. Unit: sigmas.
- `trk_MR17_EQ_powerball_part` REAL, may be empty (no scored draw). IN, from TRK: MR17.EQ.powerball_part. The
  Powerball barrel's part of E. Unit: sigmas.

**The other 552 fields follow 19 patterns,** one for each part of a measure and two for a sort. In a field's name the
measure's or sort's own name has "_" for each "." and "-".

- `trk_RANKING_<sort>` INTEGER, may be empty (unranked in that sort). IN, from TRK: <sort>.rank. Its competition rank
  (1, 1, 3) in that sort AS REPORTED, among the report's own population at that draw; gaps and ties are kept; never
  renumbered. Unit: a rank. Must satisfy: `trk_RANKING_<sort> >= 1`.
- `trk_RANKTAGS_<sort>` TEXT, may be empty (none ("-")). IN, from TRK: <sort>.tags. That sort's tags for it (for
  example "order not resolved"), joined as reported.
- `trk_<measure>_observed` REAL, may be empty (no scored draw). IN, from TRK: <measure>.observed. The track's figure
  over all its scored draws, in the measure's own unit: winning draws (MR4), hits (MR7, MR17.SUM), bits of surprise
  (MR1, MR12), draws with at least that many main hits (MR16), the longest run in draws (MR8), the score E (MR17.EQ).
- `trk_<measure>_expected` REAL, may be empty (no scored draw). IN, from TRK: <measure>.expected. What fair draws give
  for the same figure over the same draws, in the same unit (for MR8 the mean longest run; for MR17.EQ nought).
- `trk_<measure>_kind` TEXT, may be empty (no scored draw). IN, from TRK: <measure>.kind. How the two tails are known,
  in the report's own words: "exact"; "bracket" (MR1, MR12: a lower and an upper end enclose the true tail); or
  "bound" (only an upper end is known).
- `trk_<measure>_P_up_low` REAL, may be empty (no scored draw; or its lower end is not known; or the chance is too
  small to write as a number (its logarithm holds it)). IN, from TRK: <measure>.P_up_low. P_up is the chance under
  fair draws of at least the observed figure, the observed included; this is its lower end (the same as the upper for
  an exact tail). Unit: a chance.
- `trk_<measure>_P_up_high` REAL, may be empty (no scored draw; or the chance is too small to write as a number (its
  logarithm holds it)). IN, from TRK: <measure>.P_up_high. The upper end of P_up; where only a bound is known it is
  that bound, and the end to go by. Unit: a chance.
- `trk_<measure>_log_P_up_low` REAL, may be empty (no scored draw; or its lower end is not known). IN, from TRK:
  <measure>.log_P_up_low. The natural logarithm of P_up_low: the value the reports hold.
- `trk_<measure>_log_P_up_high` REAL, may be empty (no scored draw). IN, from TRK: <measure>.log_P_up_high. The
  natural logarithm of P_up_high: the value the reports hold.
- `trk_<measure>_P_lo_low` REAL, may be empty (no scored draw; or its lower end is not known; or the chance is too
  small to write as a number (its logarithm holds it)). IN, from TRK: <measure>.P_lo_low. P_lo is the chance under
  fair draws of at most the observed figure, the observed included; this is its lower end (the same as the upper for
  an exact tail). Unit: a chance.
- `trk_<measure>_P_lo_high` REAL, may be empty (no scored draw; or the chance is too small to write as a number (its
  logarithm holds it)). IN, from TRK: <measure>.P_lo_high. The upper end of P_lo; where only a bound is known it is
  that bound, and the end to go by. Unit: a chance.
- `trk_<measure>_log_P_lo_low` REAL, may be empty (no scored draw; or its lower end is not known). IN, from TRK:
  <measure>.log_P_lo_low. The natural logarithm of P_lo_low.
- `trk_<measure>_log_P_lo_high` REAL, may be empty (no scored draw). IN, from TRK: <measure>.log_P_lo_high. The
  natural logarithm of P_lo_high.
- `trk_<measure>_excess_sigma_low` REAL, may be empty (no scored draw). IN, from TRK: <measure>.excess_sigma_low. P_up
  as a one-sided normal sigma, nought where P_up is a half or more: its lower end. Unit: sigmas.
- `trk_<measure>_excess_sigma_high` REAL, may be empty (no scored draw). IN, from TRK: <measure>.excess_sigma_high.
  Its upper end; inf where P_up has no known lower end. Unit: sigmas.
- `trk_<measure>_deficit_sigma_low` REAL, may be empty (no scored draw). IN, from TRK: <measure>.deficit_sigma_low.
  P_lo as a one-sided normal sigma, nought where P_lo is a half or more: its lower end. Unit: sigmas.
- `trk_<measure>_deficit_sigma_high` REAL, may be empty (no scored draw). IN, from TRK: <measure>.deficit_sigma_high.
  Its upper end; inf where P_lo has no known lower end. Unit: sigmas.
- `trk_<measure>_Z_low` REAL, may be empty (no scored draw). IN, from TRK: <measure>.Z_low. The signed Z, the excess
  sigma less the deficit sigma, lower end: positive is more than luck gives; it can be -inf. Unit: sigmas.
- `trk_<measure>_Z_high` REAL, may be empty (no scored draw). IN, from TRK: <measure>.Z_high. The upper end of the
  signed Z; it can be inf. Unit: sigmas.

**Each measure, with what it measures in the reports' own words, and each sort; and its fields:**

- **MR0**, prizes by division, best division first. Fields: `trk_RANKING_MR0`, `trk_RANKTAGS_MR0`.
- **MR1**, prize rarity. Each prize is worth the bits of surprise of its division under fair draws (about 6 bits for
  the commonest prize, 26 or 27 for Division 1); MR1 is their total, shown a draw. Its Z says how unusual that total
  is under fair draws, and is given as a bracket where the two bounds differ. Fields: `trk_MR1_observed`,
  `trk_MR1_expected`, `trk_MR1_kind`, `trk_MR1_P_up_low`, `trk_MR1_P_up_high`, `trk_MR1_log_P_up_low`,
  `trk_MR1_log_P_up_high`, `trk_MR1_P_lo_low`, `trk_MR1_P_lo_high`, `trk_MR1_log_P_lo_low`, `trk_MR1_log_P_lo_high`,
  `trk_MR1_excess_sigma_low`, `trk_MR1_excess_sigma_high`, `trk_MR1_deficit_sigma_low`, `trk_MR1_deficit_sigma_high`,
  `trk_MR1_Z_low`, `trk_MR1_Z_high`.
- **MR1.RAW**, prize rarity a draw. Fields: `trk_RANKING_MR1_RAW`, `trk_RANKTAGS_MR1_RAW`.
- **MR1.Z**, prize rarity against luck. Fields: `trk_RANKING_MR1_Z`, `trk_RANKTAGS_MR1_Z`.
- **MR1-T**, the owner's top-division score a draw. Fields: `trk_RANKING_MR1_T`, `trk_RANKTAGS_MR1_T`.
- **MR4.C.1**, Division 1 or better. How often the ticket won Division 1 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_1_observed`, `trk_MR4_C_1_expected`, `trk_MR4_C_1_kind`, `trk_MR4_C_1_P_up_low`, `trk_MR4_C_1_P_up_high`,
  `trk_MR4_C_1_log_P_up_low`, `trk_MR4_C_1_log_P_up_high`, `trk_MR4_C_1_P_lo_low`, `trk_MR4_C_1_P_lo_high`,
  `trk_MR4_C_1_log_P_lo_low`, `trk_MR4_C_1_log_P_lo_high`, `trk_MR4_C_1_excess_sigma_low`,
  `trk_MR4_C_1_excess_sigma_high`, `trk_MR4_C_1_deficit_sigma_low`, `trk_MR4_C_1_deficit_sigma_high`,
  `trk_MR4_C_1_Z_low`, `trk_MR4_C_1_Z_high`.
- **MR4.C.1.Z**, Division 1 or better against luck. Fields: `trk_RANKING_MR4_C_1_Z`, `trk_RANKTAGS_MR4_C_1_Z`.
- **MR4.C.2**, Division 2 or better. How often the ticket won Division 2 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_2_observed`, `trk_MR4_C_2_expected`, `trk_MR4_C_2_kind`, `trk_MR4_C_2_P_up_low`, `trk_MR4_C_2_P_up_high`,
  `trk_MR4_C_2_log_P_up_low`, `trk_MR4_C_2_log_P_up_high`, `trk_MR4_C_2_P_lo_low`, `trk_MR4_C_2_P_lo_high`,
  `trk_MR4_C_2_log_P_lo_low`, `trk_MR4_C_2_log_P_lo_high`, `trk_MR4_C_2_excess_sigma_low`,
  `trk_MR4_C_2_excess_sigma_high`, `trk_MR4_C_2_deficit_sigma_low`, `trk_MR4_C_2_deficit_sigma_high`,
  `trk_MR4_C_2_Z_low`, `trk_MR4_C_2_Z_high`.
- **MR4.C.2.Z**, Division 2 or better against luck. Fields: `trk_RANKING_MR4_C_2_Z`, `trk_RANKTAGS_MR4_C_2_Z`.
- **MR4.C.3**, Division 3 or better. How often the ticket won Division 3 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_3_observed`, `trk_MR4_C_3_expected`, `trk_MR4_C_3_kind`, `trk_MR4_C_3_P_up_low`, `trk_MR4_C_3_P_up_high`,
  `trk_MR4_C_3_log_P_up_low`, `trk_MR4_C_3_log_P_up_high`, `trk_MR4_C_3_P_lo_low`, `trk_MR4_C_3_P_lo_high`,
  `trk_MR4_C_3_log_P_lo_low`, `trk_MR4_C_3_log_P_lo_high`, `trk_MR4_C_3_excess_sigma_low`,
  `trk_MR4_C_3_excess_sigma_high`, `trk_MR4_C_3_deficit_sigma_low`, `trk_MR4_C_3_deficit_sigma_high`,
  `trk_MR4_C_3_Z_low`, `trk_MR4_C_3_Z_high`.
- **MR4.C.3.Z**, Division 3 or better against luck. Fields: `trk_RANKING_MR4_C_3_Z`, `trk_RANKTAGS_MR4_C_3_Z`.
- **MR4.C.4**, Division 4 or better. How often the ticket won Division 4 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_4_observed`, `trk_MR4_C_4_expected`, `trk_MR4_C_4_kind`, `trk_MR4_C_4_P_up_low`, `trk_MR4_C_4_P_up_high`,
  `trk_MR4_C_4_log_P_up_low`, `trk_MR4_C_4_log_P_up_high`, `trk_MR4_C_4_P_lo_low`, `trk_MR4_C_4_P_lo_high`,
  `trk_MR4_C_4_log_P_lo_low`, `trk_MR4_C_4_log_P_lo_high`, `trk_MR4_C_4_excess_sigma_low`,
  `trk_MR4_C_4_excess_sigma_high`, `trk_MR4_C_4_deficit_sigma_low`, `trk_MR4_C_4_deficit_sigma_high`,
  `trk_MR4_C_4_Z_low`, `trk_MR4_C_4_Z_high`.
- **MR4.C.4.Z**, Division 4 or better against luck. Fields: `trk_RANKING_MR4_C_4_Z`, `trk_RANKTAGS_MR4_C_4_Z`.
- **MR4.C.5**, Division 5 or better. How often the ticket won Division 5 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_5_observed`, `trk_MR4_C_5_expected`, `trk_MR4_C_5_kind`, `trk_MR4_C_5_P_up_low`, `trk_MR4_C_5_P_up_high`,
  `trk_MR4_C_5_log_P_up_low`, `trk_MR4_C_5_log_P_up_high`, `trk_MR4_C_5_P_lo_low`, `trk_MR4_C_5_P_lo_high`,
  `trk_MR4_C_5_log_P_lo_low`, `trk_MR4_C_5_log_P_lo_high`, `trk_MR4_C_5_excess_sigma_low`,
  `trk_MR4_C_5_excess_sigma_high`, `trk_MR4_C_5_deficit_sigma_low`, `trk_MR4_C_5_deficit_sigma_high`,
  `trk_MR4_C_5_Z_low`, `trk_MR4_C_5_Z_high`.
- **MR4.C.5.Z**, Division 5 or better against luck. Fields: `trk_RANKING_MR4_C_5_Z`, `trk_RANKTAGS_MR4_C_5_Z`.
- **MR4.C.6**, Division 6 or better. How often the ticket won Division 6 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_6_observed`, `trk_MR4_C_6_expected`, `trk_MR4_C_6_kind`, `trk_MR4_C_6_P_up_low`, `trk_MR4_C_6_P_up_high`,
  `trk_MR4_C_6_log_P_up_low`, `trk_MR4_C_6_log_P_up_high`, `trk_MR4_C_6_P_lo_low`, `trk_MR4_C_6_P_lo_high`,
  `trk_MR4_C_6_log_P_lo_low`, `trk_MR4_C_6_log_P_lo_high`, `trk_MR4_C_6_excess_sigma_low`,
  `trk_MR4_C_6_excess_sigma_high`, `trk_MR4_C_6_deficit_sigma_low`, `trk_MR4_C_6_deficit_sigma_high`,
  `trk_MR4_C_6_Z_low`, `trk_MR4_C_6_Z_high`.
- **MR4.C.6.Z**, Division 6 or better against luck. Fields: `trk_RANKING_MR4_C_6_Z`, `trk_RANKTAGS_MR4_C_6_Z`.
- **MR4.C.7**, Division 7 or better. How often the ticket won Division 7 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_7_observed`, `trk_MR4_C_7_expected`, `trk_MR4_C_7_kind`, `trk_MR4_C_7_P_up_low`, `trk_MR4_C_7_P_up_high`,
  `trk_MR4_C_7_log_P_up_low`, `trk_MR4_C_7_log_P_up_high`, `trk_MR4_C_7_P_lo_low`, `trk_MR4_C_7_P_lo_high`,
  `trk_MR4_C_7_log_P_lo_low`, `trk_MR4_C_7_log_P_lo_high`, `trk_MR4_C_7_excess_sigma_low`,
  `trk_MR4_C_7_excess_sigma_high`, `trk_MR4_C_7_deficit_sigma_low`, `trk_MR4_C_7_deficit_sigma_high`,
  `trk_MR4_C_7_Z_low`, `trk_MR4_C_7_Z_high`.
- **MR4.C.7.Z**, Division 7 or better against luck. Fields: `trk_RANKING_MR4_C_7_Z`, `trk_RANKTAGS_MR4_C_7_Z`.
- **MR4.C.8**, Division 8 or better. How often the ticket won Division 8 or better, against the exact chance of that
  many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_C_8_observed`, `trk_MR4_C_8_expected`, `trk_MR4_C_8_kind`, `trk_MR4_C_8_P_up_low`, `trk_MR4_C_8_P_up_high`,
  `trk_MR4_C_8_log_P_up_low`, `trk_MR4_C_8_log_P_up_high`, `trk_MR4_C_8_P_lo_low`, `trk_MR4_C_8_P_lo_high`,
  `trk_MR4_C_8_log_P_lo_low`, `trk_MR4_C_8_log_P_lo_high`, `trk_MR4_C_8_excess_sigma_low`,
  `trk_MR4_C_8_excess_sigma_high`, `trk_MR4_C_8_deficit_sigma_low`, `trk_MR4_C_8_deficit_sigma_high`,
  `trk_MR4_C_8_Z_low`, `trk_MR4_C_8_Z_high`.
- **MR4.C.8.Z**, Division 8 or better against luck. Fields: `trk_RANKING_MR4_C_8_Z`, `trk_RANKTAGS_MR4_C_8_Z`.
- **MR4.ANY**, prizes of any division. How often the ticket won prizes of any division, against the exact chance of
  that many wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_ANY_observed`, `trk_MR4_ANY_expected`, `trk_MR4_ANY_kind`, `trk_MR4_ANY_P_up_low`, `trk_MR4_ANY_P_up_high`,
  `trk_MR4_ANY_log_P_up_low`, `trk_MR4_ANY_log_P_up_high`, `trk_MR4_ANY_P_lo_low`, `trk_MR4_ANY_P_lo_high`,
  `trk_MR4_ANY_log_P_lo_low`, `trk_MR4_ANY_log_P_lo_high`, `trk_MR4_ANY_excess_sigma_low`,
  `trk_MR4_ANY_excess_sigma_high`, `trk_MR4_ANY_deficit_sigma_low`, `trk_MR4_ANY_deficit_sigma_high`,
  `trk_MR4_ANY_Z_low`, `trk_MR4_ANY_Z_high`.
- **MR4.ANY.RATE**, prizes of any division a draw above luck. Fields: `trk_RANKING_MR4_ANY_RATE`,
  `trk_RANKTAGS_MR4_ANY_RATE`.
- **MR4.ANY.Z**, prizes of any division against luck. Fields: `trk_RANKING_MR4_ANY_Z`, `trk_RANKTAGS_MR4_ANY_Z`.
- **MR4.X.2**, exactly Division 2. How often the ticket won exactly Division 2, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_2_observed`, `trk_MR4_X_2_expected`, `trk_MR4_X_2_kind`, `trk_MR4_X_2_P_up_low`, `trk_MR4_X_2_P_up_high`,
  `trk_MR4_X_2_log_P_up_low`, `trk_MR4_X_2_log_P_up_high`, `trk_MR4_X_2_P_lo_low`, `trk_MR4_X_2_P_lo_high`,
  `trk_MR4_X_2_log_P_lo_low`, `trk_MR4_X_2_log_P_lo_high`, `trk_MR4_X_2_excess_sigma_low`,
  `trk_MR4_X_2_excess_sigma_high`, `trk_MR4_X_2_deficit_sigma_low`, `trk_MR4_X_2_deficit_sigma_high`,
  `trk_MR4_X_2_Z_low`, `trk_MR4_X_2_Z_high`.
- **MR4.X.2.Z**, exactly Division 2 against luck. Fields: `trk_RANKING_MR4_X_2_Z`, `trk_RANKTAGS_MR4_X_2_Z`.
- **MR4.X.3**, exactly Division 3. How often the ticket won exactly Division 3, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_3_observed`, `trk_MR4_X_3_expected`, `trk_MR4_X_3_kind`, `trk_MR4_X_3_P_up_low`, `trk_MR4_X_3_P_up_high`,
  `trk_MR4_X_3_log_P_up_low`, `trk_MR4_X_3_log_P_up_high`, `trk_MR4_X_3_P_lo_low`, `trk_MR4_X_3_P_lo_high`,
  `trk_MR4_X_3_log_P_lo_low`, `trk_MR4_X_3_log_P_lo_high`, `trk_MR4_X_3_excess_sigma_low`,
  `trk_MR4_X_3_excess_sigma_high`, `trk_MR4_X_3_deficit_sigma_low`, `trk_MR4_X_3_deficit_sigma_high`,
  `trk_MR4_X_3_Z_low`, `trk_MR4_X_3_Z_high`.
- **MR4.X.3.Z**, exactly Division 3 against luck. Fields: `trk_RANKING_MR4_X_3_Z`, `trk_RANKTAGS_MR4_X_3_Z`.
- **MR4.X.4**, exactly Division 4. How often the ticket won exactly Division 4, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_4_observed`, `trk_MR4_X_4_expected`, `trk_MR4_X_4_kind`, `trk_MR4_X_4_P_up_low`, `trk_MR4_X_4_P_up_high`,
  `trk_MR4_X_4_log_P_up_low`, `trk_MR4_X_4_log_P_up_high`, `trk_MR4_X_4_P_lo_low`, `trk_MR4_X_4_P_lo_high`,
  `trk_MR4_X_4_log_P_lo_low`, `trk_MR4_X_4_log_P_lo_high`, `trk_MR4_X_4_excess_sigma_low`,
  `trk_MR4_X_4_excess_sigma_high`, `trk_MR4_X_4_deficit_sigma_low`, `trk_MR4_X_4_deficit_sigma_high`,
  `trk_MR4_X_4_Z_low`, `trk_MR4_X_4_Z_high`.
- **MR4.X.4.Z**, exactly Division 4 against luck. Fields: `trk_RANKING_MR4_X_4_Z`, `trk_RANKTAGS_MR4_X_4_Z`.
- **MR4.X.5**, exactly Division 5. How often the ticket won exactly Division 5, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_5_observed`, `trk_MR4_X_5_expected`, `trk_MR4_X_5_kind`, `trk_MR4_X_5_P_up_low`, `trk_MR4_X_5_P_up_high`,
  `trk_MR4_X_5_log_P_up_low`, `trk_MR4_X_5_log_P_up_high`, `trk_MR4_X_5_P_lo_low`, `trk_MR4_X_5_P_lo_high`,
  `trk_MR4_X_5_log_P_lo_low`, `trk_MR4_X_5_log_P_lo_high`, `trk_MR4_X_5_excess_sigma_low`,
  `trk_MR4_X_5_excess_sigma_high`, `trk_MR4_X_5_deficit_sigma_low`, `trk_MR4_X_5_deficit_sigma_high`,
  `trk_MR4_X_5_Z_low`, `trk_MR4_X_5_Z_high`.
- **MR4.X.5.Z**, exactly Division 5 against luck. Fields: `trk_RANKING_MR4_X_5_Z`, `trk_RANKTAGS_MR4_X_5_Z`.
- **MR4.X.6**, exactly Division 6. How often the ticket won exactly Division 6, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_6_observed`, `trk_MR4_X_6_expected`, `trk_MR4_X_6_kind`, `trk_MR4_X_6_P_up_low`, `trk_MR4_X_6_P_up_high`,
  `trk_MR4_X_6_log_P_up_low`, `trk_MR4_X_6_log_P_up_high`, `trk_MR4_X_6_P_lo_low`, `trk_MR4_X_6_P_lo_high`,
  `trk_MR4_X_6_log_P_lo_low`, `trk_MR4_X_6_log_P_lo_high`, `trk_MR4_X_6_excess_sigma_low`,
  `trk_MR4_X_6_excess_sigma_high`, `trk_MR4_X_6_deficit_sigma_low`, `trk_MR4_X_6_deficit_sigma_high`,
  `trk_MR4_X_6_Z_low`, `trk_MR4_X_6_Z_high`.
- **MR4.X.6.Z**, exactly Division 6 against luck. Fields: `trk_RANKING_MR4_X_6_Z`, `trk_RANKTAGS_MR4_X_6_Z`.
- **MR4.X.7**, exactly Division 7. How often the ticket won exactly Division 7, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_7_observed`, `trk_MR4_X_7_expected`, `trk_MR4_X_7_kind`, `trk_MR4_X_7_P_up_low`, `trk_MR4_X_7_P_up_high`,
  `trk_MR4_X_7_log_P_up_low`, `trk_MR4_X_7_log_P_up_high`, `trk_MR4_X_7_P_lo_low`, `trk_MR4_X_7_P_lo_high`,
  `trk_MR4_X_7_log_P_lo_low`, `trk_MR4_X_7_log_P_lo_high`, `trk_MR4_X_7_excess_sigma_low`,
  `trk_MR4_X_7_excess_sigma_high`, `trk_MR4_X_7_deficit_sigma_low`, `trk_MR4_X_7_deficit_sigma_high`,
  `trk_MR4_X_7_Z_low`, `trk_MR4_X_7_Z_high`.
- **MR4.X.7.Z**, exactly Division 7 against luck. Fields: `trk_RANKING_MR4_X_7_Z`, `trk_RANKTAGS_MR4_X_7_Z`.
- **MR4.X.8**, exactly Division 8. How often the ticket won exactly Division 8, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_8_observed`, `trk_MR4_X_8_expected`, `trk_MR4_X_8_kind`, `trk_MR4_X_8_P_up_low`, `trk_MR4_X_8_P_up_high`,
  `trk_MR4_X_8_log_P_up_low`, `trk_MR4_X_8_log_P_up_high`, `trk_MR4_X_8_P_lo_low`, `trk_MR4_X_8_P_lo_high`,
  `trk_MR4_X_8_log_P_lo_low`, `trk_MR4_X_8_log_P_lo_high`, `trk_MR4_X_8_excess_sigma_low`,
  `trk_MR4_X_8_excess_sigma_high`, `trk_MR4_X_8_deficit_sigma_low`, `trk_MR4_X_8_deficit_sigma_high`,
  `trk_MR4_X_8_Z_low`, `trk_MR4_X_8_Z_high`.
- **MR4.X.8.Z**, exactly Division 8 against luck. Fields: `trk_RANKING_MR4_X_8_Z`, `trk_RANKTAGS_MR4_X_8_Z`.
- **MR4.X.9**, exactly Division 9. How often the ticket won exactly Division 9, against the exact chance of that many
  wins or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_X_9_observed`, `trk_MR4_X_9_expected`, `trk_MR4_X_9_kind`, `trk_MR4_X_9_P_up_low`, `trk_MR4_X_9_P_up_high`,
  `trk_MR4_X_9_log_P_up_low`, `trk_MR4_X_9_log_P_up_high`, `trk_MR4_X_9_P_lo_low`, `trk_MR4_X_9_P_lo_high`,
  `trk_MR4_X_9_log_P_lo_low`, `trk_MR4_X_9_log_P_lo_high`, `trk_MR4_X_9_excess_sigma_low`,
  `trk_MR4_X_9_excess_sigma_high`, `trk_MR4_X_9_deficit_sigma_low`, `trk_MR4_X_9_deficit_sigma_high`,
  `trk_MR4_X_9_Z_low`, `trk_MR4_X_9_Z_high`.
- **MR4.X.9.Z**, exactly Division 9 against luck. Fields: `trk_RANKING_MR4_X_9_Z`, `trk_RANKTAGS_MR4_X_9_Z`.
- **MR4.B.2-3**, Division 2 or 3. How often the ticket won Division 2 or 3, against the exact chance of that many wins
  or more, and of that many or fewer, under fair draws over the same number of draws. Fields:
  `trk_MR4_B_2_3_observed`, `trk_MR4_B_2_3_expected`, `trk_MR4_B_2_3_kind`, `trk_MR4_B_2_3_P_up_low`,
  `trk_MR4_B_2_3_P_up_high`, `trk_MR4_B_2_3_log_P_up_low`, `trk_MR4_B_2_3_log_P_up_high`, `trk_MR4_B_2_3_P_lo_low`,
  `trk_MR4_B_2_3_P_lo_high`, `trk_MR4_B_2_3_log_P_lo_low`, `trk_MR4_B_2_3_log_P_lo_high`,
  `trk_MR4_B_2_3_excess_sigma_low`, `trk_MR4_B_2_3_excess_sigma_high`, `trk_MR4_B_2_3_deficit_sigma_low`,
  `trk_MR4_B_2_3_deficit_sigma_high`, `trk_MR4_B_2_3_Z_low`, `trk_MR4_B_2_3_Z_high`.
- **MR4.B.2-3.Z**, Division 2 or 3 against luck. Fields: `trk_RANKING_MR4_B_2_3_Z`, `trk_RANKTAGS_MR4_B_2_3_Z`.
- **MR7.MAIN**, main hits. Every main-barrel number of the ticket that was drawn, prize or not, in total; against the
  exact fair-draw law of that total over the same number of draws. Fields: `trk_MR7_MAIN_observed`,
  `trk_MR7_MAIN_expected`, `trk_MR7_MAIN_kind`, `trk_MR7_MAIN_P_up_low`, `trk_MR7_MAIN_P_up_high`,
  `trk_MR7_MAIN_log_P_up_low`, `trk_MR7_MAIN_log_P_up_high`, `trk_MR7_MAIN_P_lo_low`, `trk_MR7_MAIN_P_lo_high`,
  `trk_MR7_MAIN_log_P_lo_low`, `trk_MR7_MAIN_log_P_lo_high`, `trk_MR7_MAIN_excess_sigma_low`,
  `trk_MR7_MAIN_excess_sigma_high`, `trk_MR7_MAIN_deficit_sigma_low`, `trk_MR7_MAIN_deficit_sigma_high`,
  `trk_MR7_MAIN_Z_low`, `trk_MR7_MAIN_Z_high`.
- **MR7.MAIN.RATE**, main hits a draw above luck. Fields: `trk_RANKING_MR7_MAIN_RATE`, `trk_RANKTAGS_MR7_MAIN_RATE`.
- **MR7.MAIN.RAW**, main hits in total above luck. Fields: `trk_RANKING_MR7_MAIN_RAW`, `trk_RANKTAGS_MR7_MAIN_RAW`.
- **MR7.MAIN.Z**, main hits against luck. Fields: `trk_RANKING_MR7_MAIN_Z`, `trk_RANKTAGS_MR7_MAIN_Z`.
- **MR16.M2**, draws with 2 or more main hits. How many of the ticket's scored draws had at least 2 of its main
  numbers drawn, against the exact chance of that many such draws or more, and of that many or fewer, under fair draws
  over the same number of draws. Every ticket has the same chance of it at every draw. Fields: `trk_MR16_M2_observed`,
  `trk_MR16_M2_expected`, `trk_MR16_M2_kind`, `trk_MR16_M2_P_up_low`, `trk_MR16_M2_P_up_high`,
  `trk_MR16_M2_log_P_up_low`, `trk_MR16_M2_log_P_up_high`, `trk_MR16_M2_P_lo_low`, `trk_MR16_M2_P_lo_high`,
  `trk_MR16_M2_log_P_lo_low`, `trk_MR16_M2_log_P_lo_high`, `trk_MR16_M2_excess_sigma_low`,
  `trk_MR16_M2_excess_sigma_high`, `trk_MR16_M2_deficit_sigma_low`, `trk_MR16_M2_deficit_sigma_high`,
  `trk_MR16_M2_Z_low`, `trk_MR16_M2_Z_high`.
- **MR16.M2.Z**, draws with 2 or more main hits against luck. Fields: `trk_RANKING_MR16_M2_Z`,
  `trk_RANKTAGS_MR16_M2_Z`.
- **MR16.M3**, draws with 3 or more main hits. How many of the ticket's scored draws had at least 3 of its main
  numbers drawn, against the exact chance of that many such draws or more, and of that many or fewer, under fair draws
  over the same number of draws. Every ticket has the same chance of it at every draw. Fields: `trk_MR16_M3_observed`,
  `trk_MR16_M3_expected`, `trk_MR16_M3_kind`, `trk_MR16_M3_P_up_low`, `trk_MR16_M3_P_up_high`,
  `trk_MR16_M3_log_P_up_low`, `trk_MR16_M3_log_P_up_high`, `trk_MR16_M3_P_lo_low`, `trk_MR16_M3_P_lo_high`,
  `trk_MR16_M3_log_P_lo_low`, `trk_MR16_M3_log_P_lo_high`, `trk_MR16_M3_excess_sigma_low`,
  `trk_MR16_M3_excess_sigma_high`, `trk_MR16_M3_deficit_sigma_low`, `trk_MR16_M3_deficit_sigma_high`,
  `trk_MR16_M3_Z_low`, `trk_MR16_M3_Z_high`.
- **MR16.M3.Z**, draws with 3 or more main hits against luck. Fields: `trk_RANKING_MR16_M3_Z`,
  `trk_RANKTAGS_MR16_M3_Z`.
- **MR16.M4**, draws with 4 or more main hits. How many of the ticket's scored draws had at least 4 of its main
  numbers drawn, against the exact chance of that many such draws or more, and of that many or fewer, under fair draws
  over the same number of draws. Every ticket has the same chance of it at every draw. Fields: `trk_MR16_M4_observed`,
  `trk_MR16_M4_expected`, `trk_MR16_M4_kind`, `trk_MR16_M4_P_up_low`, `trk_MR16_M4_P_up_high`,
  `trk_MR16_M4_log_P_up_low`, `trk_MR16_M4_log_P_up_high`, `trk_MR16_M4_P_lo_low`, `trk_MR16_M4_P_lo_high`,
  `trk_MR16_M4_log_P_lo_low`, `trk_MR16_M4_log_P_lo_high`, `trk_MR16_M4_excess_sigma_low`,
  `trk_MR16_M4_excess_sigma_high`, `trk_MR16_M4_deficit_sigma_low`, `trk_MR16_M4_deficit_sigma_high`,
  `trk_MR16_M4_Z_low`, `trk_MR16_M4_Z_high`.
- **MR16.M4.Z**, draws with 4 or more main hits against luck. Fields: `trk_RANKING_MR16_M4_Z`,
  `trk_RANKTAGS_MR16_M4_Z`.
- **MR12**, main-hit information. Each scored draw is worth the bits of surprise of its count of main hits under fair
  draws, -log2 of the chance of at least that many: 0 bits for none, about 3 bits for three hits and 23 for seven in
  Powerball (4 and 26 in Oz Lotto), prize or not. MR12 is their total. It weights the draws with many hits far more
  than main hits (MR7) does, and mostly follows it. Its Z says how unusual that total is under fair draws, given as a
  bracket where the two bounds differ. The main barrel only: the Powerball form would repeat MR7.PB. Fields:
  `trk_MR12_observed`, `trk_MR12_expected`, `trk_MR12_kind`, `trk_MR12_P_up_low`, `trk_MR12_P_up_high`,
  `trk_MR12_log_P_up_low`, `trk_MR12_log_P_up_high`, `trk_MR12_P_lo_low`, `trk_MR12_P_lo_high`,
  `trk_MR12_log_P_lo_low`, `trk_MR12_log_P_lo_high`, `trk_MR12_excess_sigma_low`, `trk_MR12_excess_sigma_high`,
  `trk_MR12_deficit_sigma_low`, `trk_MR12_deficit_sigma_high`, `trk_MR12_Z_low`, `trk_MR12_Z_high`.
- **MR12.Z**, main-hit information against luck. Fields: `trk_RANKING_MR12_Z`, `trk_RANKTAGS_MR12_Z`.
- **MR8**, longest run of good draws. The longest run of consecutive draws, by draw number, at each of which the
  ticket had 3 or more main hits; a draw without a score ends a run. Against the exact chance under fair draws of a
  longest run at least (or at most) this long over the track's own stretches of scored draws, each draw taken as
  independent. It sees bursts that totals miss; it assumes no period and says nothing of whether a run will go on. It
  is coarse: only a striking burst stands out. A negative Z means an unusually short longest run, not by itself
  inverse skill. Its "luck" is fair draws' mean longest run over the same stretches. Fields: `trk_MR8_observed`,
  `trk_MR8_expected`, `trk_MR8_kind`, `trk_MR8_P_up_low`, `trk_MR8_P_up_high`, `trk_MR8_log_P_up_low`,
  `trk_MR8_log_P_up_high`, `trk_MR8_P_lo_low`, `trk_MR8_P_lo_high`, `trk_MR8_log_P_lo_low`, `trk_MR8_log_P_lo_high`,
  `trk_MR8_excess_sigma_low`, `trk_MR8_excess_sigma_high`, `trk_MR8_deficit_sigma_low`, `trk_MR8_deficit_sigma_high`,
  `trk_MR8_Z_low`, `trk_MR8_Z_high`.
- **MR8.Z**, longest run of good draws against luck. Fields: `trk_RANKING_MR8_Z`, `trk_RANKTAGS_MR8_Z`.
- **MR7.PB**, Powerball hits. How often the ticket's Powerball was the one drawn, against the exact chance of that
  under fair draws. Fields: `trk_MR7_PB_observed`, `trk_MR7_PB_expected`, `trk_MR7_PB_kind`, `trk_MR7_PB_P_up_low`,
  `trk_MR7_PB_P_up_high`, `trk_MR7_PB_log_P_up_low`, `trk_MR7_PB_log_P_up_high`, `trk_MR7_PB_P_lo_low`,
  `trk_MR7_PB_P_lo_high`, `trk_MR7_PB_log_P_lo_low`, `trk_MR7_PB_log_P_lo_high`, `trk_MR7_PB_excess_sigma_low`,
  `trk_MR7_PB_excess_sigma_high`, `trk_MR7_PB_deficit_sigma_low`, `trk_MR7_PB_deficit_sigma_high`, `trk_MR7_PB_Z_low`,
  `trk_MR7_PB_Z_high`.
- **MR7.PB.RATE**, Powerball hits a draw above luck. Fields: `trk_RANKING_MR7_PB_RATE`, `trk_RANKTAGS_MR7_PB_RATE`.
- **MR7.PB.RAW**, Powerball hits in total above luck. Fields: `trk_RANKING_MR7_PB_RAW`, `trk_RANKTAGS_MR7_PB_RAW`.
- **MR7.PB.Z**, Powerball hits against luck. Fields: `trk_RANKING_MR7_PB_Z`, `trk_RANKTAGS_MR7_PB_Z`.
- **MR17.SUM**, whole-ticket hits. Main hits plus Powerball hits, each hit counted once. The main barrel supplies
  about 95 per cent of its fair-draw variance, so it mostly follows main hits. Fields: `trk_MR17_SUM_observed`,
  `trk_MR17_SUM_expected`, `trk_MR17_SUM_kind`, `trk_MR17_SUM_P_up_low`, `trk_MR17_SUM_P_up_high`,
  `trk_MR17_SUM_log_P_up_low`, `trk_MR17_SUM_log_P_up_high`, `trk_MR17_SUM_P_lo_low`, `trk_MR17_SUM_P_lo_high`,
  `trk_MR17_SUM_log_P_lo_low`, `trk_MR17_SUM_log_P_lo_high`, `trk_MR17_SUM_excess_sigma_low`,
  `trk_MR17_SUM_excess_sigma_high`, `trk_MR17_SUM_deficit_sigma_low`, `trk_MR17_SUM_deficit_sigma_high`,
  `trk_MR17_SUM_Z_low`, `trk_MR17_SUM_Z_high`.
- **MR17.SUM.RATE**, whole-ticket hits a draw above luck. Fields: `trk_RANKING_MR17_SUM_RATE`,
  `trk_RANKTAGS_MR17_SUM_RATE`.
- **MR17.SUM.Z**, whole-ticket hits against luck. Fields: `trk_RANKING_MR17_SUM_Z`, `trk_RANKTAGS_MR17_SUM_Z`.
- **MR17.EQ**, both barrels with an equal say. E: each barrel's total on its own fair-draw scale, the two added, so
  that each barrel contributes equally to the fair-draw variance. That is not equal hits, prizes or information. E
  itself is not Z. Fields: `trk_MR17_EQ_observed`, `trk_MR17_EQ_expected`, `trk_MR17_EQ_kind`, `trk_MR17_EQ_P_up_low`,
  `trk_MR17_EQ_P_up_high`, `trk_MR17_EQ_log_P_up_low`, `trk_MR17_EQ_log_P_up_high`, `trk_MR17_EQ_P_lo_low`,
  `trk_MR17_EQ_P_lo_high`, `trk_MR17_EQ_log_P_lo_low`, `trk_MR17_EQ_log_P_lo_high`, `trk_MR17_EQ_excess_sigma_low`,
  `trk_MR17_EQ_excess_sigma_high`, `trk_MR17_EQ_deficit_sigma_low`, `trk_MR17_EQ_deficit_sigma_high`,
  `trk_MR17_EQ_Z_low`, `trk_MR17_EQ_Z_high`.
- **MR17.EQ.RAW**, the equal-say score E. Fields: `trk_RANKING_MR17_EQ_RAW`, `trk_RANKTAGS_MR17_EQ_RAW`.
- **MR17.EQ.Z**, both barrels with an equal say against luck. Fields: `trk_RANKING_MR17_EQ_Z`,
  `trk_RANKTAGS_MR17_EQ_Z`.

**Only here.** The tall views `v_track_measure` and `v_track_rank` give the parts that every measure has, and the
ranks. These are read in this table alone: `trk_scored`, `trk_first_scored`, `trk_last_scored`,
`trk_expected_targets`, `trk_missing`, `trk_missing_reasons`, `trk_grid_tag`, `trk_low_n`, `trk_main_hits`,
`trk_main_luck`, `trk_main_a_draw`, `trk_main_excess_a_draw`, `trk_pb_hits`, `trk_pb_luck`, `trk_pb_a_draw`,
`trk_pb_excess_a_draw`, `trk_prizes`, `trk_prize_luck`, `trk_divisions`, `trk_last_ten`, `trk_made_before`,
`trk_made_after`, `trk_ov1_from`, `trk_tags`, `trk_MR0_W1`, `trk_MR0_W2`, `trk_MR0_W3`, `trk_MR0_W4`, `trk_MR0_W5`,
`trk_MR0_W6`, `trk_MR0_W7`, `trk_MR0_W8`, `trk_MR0_W9`, `trk_MR0_best_division`, `trk_MR0_side_reference_P_up_low`,
`trk_MR0_side_reference_P_up_high`, `trk_MR1_bits`, `trk_MR1_bits_a_draw`, `trk_MR1_expected_bits_a_draw`,
`trk_MR1_T`, `trk_MR8_run_first_draw`, `trk_MR8_run_last_draw`, `trk_MR8_stretches`, `trk_MR17_EQ_main_part`,
`trk_MR17_EQ_powerball_part`.

### `method_ranking`

A table; its fields begin `mtr_`. **One row is** a methods CSV's own facts: one row for each draw with it loaded.
Primary key (mtr_drw_number).
Refers to: R22, (mtr_drw_number) = `draw` (drw_number).
Referred to by: `method_result` (R23).

- `mtr_drw_number` INTEGER, key 1 of 1. IN, from MTH: draw. The draw the report runs through.
- `mtr_methods` INTEGER. IN, from MTH: methods. The report's own population of methods.
- `mtr_methods_with_scores` INTEGER. IN, from MTH: methods_with_scores. Those with a score.
- `mtr_tests_a_method` INTEGER. IN, from MTH: tests_a_method. Distinct tests a method.
- `mtr_tests_in_scope` INTEGER. IN, from MTH: tests_in_scope. The same count as trr_tests_in_scope: every distinct
  test of the game in scope, which the game's yardstick is shared over. Unit: tests.
- `mtr_approximate_tests` INTEGER. IN, from MTH: approximate_tests. How many of them are approximate.
- `mtr_yardstick_illustrative` REAL, may be empty (not defined at that draw). IN, from MTH: yardstick_illustrative.
  The illustrative yardstick, in sigmas. Unit: sigmas.
- `mtr_yardstick_list_one_end` REAL, may be empty (not defined at that draw). IN, from MTH: yardstick_list_one_end.
  For one end of this list. Unit: sigmas.
- `mtr_yardstick_list_both_ends` REAL, may be empty (not defined at that draw). IN, from MTH:
  yardstick_list_both_ends. For both ends of this list. Unit: sigmas.
- `mtr_yardstick_game_both_ends` REAL, may be empty (not defined at that draw). IN, from MTH:
  yardstick_game_both_ends. For both ends across the game's tests. Unit: sigmas.

### `method_result`

A table; its fields begin `mth_`. **One row is** a whole variant (ranking, TOP, WORST) reported as at a draw; WIDE.
Primary key (mth_drw_number, mth_var_identity).
Refers to: R23, (mth_drw_number) = `method_ranking` (mtr_drw_number); R24, (mth_var_identity) = `variant`
(var_identity).

- `mth_drw_number` INTEGER, key 1 of 2. IN, from MTH: draw. The draw the report runs through, the owner's "as at" a
  draw.
- `mth_var_identity` TEXT, key 2 of 2. IN, from MTH: line. The variant (the whole method: its ranking, not one ticket;
  so both its predictions together, where a track is one of them).
- `mth_scored` INTEGER. IN, from MTH: scored. Its scored draws through that draw. Unit: draws.
- `mth_first_scored` INTEGER, may be empty (no scored draw). IN, from MTH: first_scored. Its first scored draw. Unit:
  a draw.
- `mth_last_scored` INTEGER, may be empty (no scored draw). IN, from MTH: last_scored. Its last scored draw through
  that draw. Unit: a draw.
- `mth_expected_targets` INTEGER. IN, from MTH: expected_targets. Targets expected of it from its first due draw.
  Unit: draws.
- `mth_missing` INTEGER. IN, from MTH: missing. Expected targets with no score. Unit: draws.
- `mth_missing_reasons` TEXT, may be empty (none ("-")). IN, from MTH: missing_reasons. Why, with counts, as reported.
- `mth_grid_tag` TEXT. IN, from MTH: grid_tag. "grid as declared" or "selection unverified".
- `mth_low_n` INTEGER. IN, from MTH: low_n. 1 if it has fewer than 30 scored draws. Must satisfy: `mth_low_n IN (0,
  1)`.
- `mth_top_main_hits` INTEGER, may be empty (no scored draw). IN, from MTH: top_main_hits. Its TOP ticket's main hits
  over its scored draws: context. Unit: hits.
- `mth_worst_main_hits` INTEGER, may be empty (no scored draw). IN, from MTH: worst_main_hits. Its WORST ticket's main
  hits over its scored draws: context. Unit: hits.
- `mth_tags` TEXT, may be empty (none ("-")). IN, from MTH: tags. Its tags, as its tracks have them, joined as
  reported.

**The other 190 fields follow 20 patterns,** one for each part of a measure and two for a sort. In a field's name the
measure's or sort's own name has "_" for each "." and "-".

- `mth_<measure>_observed_a_draw` REAL, may be empty (no scored draw). IN, from MTH: <measure>.observed_a_draw. The
  method's figure, in the measure's own unit: for MR5 the mean rank, and for MR5.FROZEN the mean frozen place, of the
  numbers drawn (a mean over numbers, not draws); for MR10 and MR10.BOTTOM the mean gain a draw; for MR11 the mean of
  TOP's hits less WORST's, in hits a draw.
- `mth_<measure>_expected_a_draw` REAL, may be empty (no scored draw). IN, from MTH: <measure>.expected_a_draw. Luck's
  figure beside it, in the same unit (for MR10 worked from the method's own ties; for MR11 nought).
- `mth_<measure>_excess` REAL, may be empty (no scored draw). IN, from MTH: <measure>.excess. The TOTAL above luck
  over its scored draws, positive in the favourable direction; the second key of its Z sort. MR5 and MR5.FROZEN:
  luck's total of the ranks (or places) of the numbers drawn less the method's, so a LOWER rank counts in its favour.
  MR10 and MR10.BOTTOM: its total gain less luck's. MR11: the draws TOP won less those WORST won. It is not the
  difference of the two figures beside it, and for MR11 not in their unit: one win by three hits and one loss by one
  give a mean of +1 hit and an excess of 0 draws.
- `mth_<measure>_kind` TEXT, may be empty (no scored draw). IN, from MTH: <measure>.kind. "exact", "bound" (only an
  upper end of a tail is known) or "approximate" (MR5, MR10, MR10.BOTTOM: a normal figure, not calibrated).
- `mth_<measure>_P_up_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its
  lower end is not known; or the chance is too small to write as a number (its logarithm holds it)). IN, from MTH:
  <measure>.P_up_low. P_up is the chance under fair draws of a result at least as FAVOURABLE as the observed, the
  observed included; this is its lower end (the same as the upper for an exact tail). Unit: a chance.
- `mth_<measure>_P_up_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or the
  chance is too small to write as a number (its logarithm holds it)). IN, from MTH: <measure>.P_up_high. The upper end
  of P_up; where only a bound is known it is that bound, and the end to go by. Unit: a chance.
- `mth_<measure>_log_P_up_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its
  lower end is not known). IN, from MTH: <measure>.log_P_up_low. The natural logarithm of P_up_low: the value the
  reports hold.
- `mth_<measure>_log_P_up_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design)). IN,
  from MTH: <measure>.log_P_up_high. The natural logarithm of P_up_high: the value the reports hold.
- `mth_<measure>_P_lo_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its
  lower end is not known; or the chance is too small to write as a number (its logarithm holds it)). IN, from MTH:
  <measure>.P_lo_low. P_lo is the chance under fair draws of a result at least as UNFAVOURABLE as the observed, the
  observed included; this is its lower end (the same as the upper for an exact tail). Unit: a chance.
- `mth_<measure>_P_lo_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or the
  chance is too small to write as a number (its logarithm holds it)). IN, from MTH: <measure>.P_lo_high. The upper end
  of P_lo; where only a bound is known it is that bound, and the end to go by. Unit: a chance.
- `mth_<measure>_log_P_lo_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its
  lower end is not known). IN, from MTH: <measure>.log_P_lo_low. The natural logarithm of P_lo_low.
- `mth_<measure>_log_P_lo_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design)). IN,
  from MTH: <measure>.log_P_lo_high. The natural logarithm of P_lo_high.
- `mth_<measure>_Z_low` REAL, may be empty (no scored draw; or undefined, and Z_note says why). IN, from MTH:
  <measure>.Z_low. The signed Z, positive in the FAVOURABLE direction, lower end; it can be -inf. For an approximate
  measure it is the normal figure, the total above luck over its fair spread, the same in both Z fields, and does not
  follow from the tail fields. Unit: sigmas.
- `mth_<measure>_Z_high` REAL, may be empty (no scored draw; or undefined, and Z_note says why). IN, from MTH:
  <measure>.Z_high. The upper end of the signed Z; it can be inf; equal to Z_low for an exact or an approximate
  figure. Unit: sigmas.
- `mth_<measure>_Z_note` TEXT, may be empty (no scored draw; or Z is defined). IN, from MTH: <measure>.Z_note. Why Z
  is undefined, where it is, in the report's own words (for example "no variance: every number was scored equally").
  An empty note alone does not say that there is a Z: look at Z itself.
- `mth_RANKING_<sort>` INTEGER, may be empty (unranked in that sort). IN, from MTH: <sort>.rank. Its rank in that sort
  as reported; never renumbered. Unit: a rank. Must satisfy: `mth_RANKING_<sort> >= 1`.
- `mth_RANKTAGS_<sort>` TEXT, may be empty (none ("-")). IN, from MTH: <sort>.tags. That sort's tags for it.
- `mth_<measure>_top_wins` INTEGER, may be empty (the measure has no figure for the method at that draw). IN, from
  MTH: <measure>.top_wins. The scored draws at which TOP's ticket had more hits than WORST's (MR11 only). Unit: draws.
- `mth_<measure>_worst_wins` INTEGER, may be empty (the measure has no figure for the method at that draw). IN, from
  MTH: <measure>.worst_wins. The scored draws at which WORST's ticket had more hits than TOP's (MR11 only). Unit:
  draws.
- `mth_<measure>_ties` INTEGER, may be empty (the measure has no figure for the method at that draw). IN, from MTH:
  <measure>.ties. The scored draws at which both had as many hits; left out of the sign test (MR11 only). Unit: draws.

**Each measure, with what it measures in the reports' own words, and each sort; and its fields:**

- **MR5.MAIN**, mean rank of the drawn numbers. Where the numbers drawn stood in the method's whole ranking: the mean
  of their places, 1 being the method's favourite; numbers it scored equally share the middle of their places. Lower
  is better; positive Z means the drawn numbers stood nearer the top than luck gives. Approximate: a normal figure,
  not calibrated (R3's simulation reference for it is not built). Fields: `mth_MR5_MAIN_observed_a_draw`,
  `mth_MR5_MAIN_expected_a_draw`, `mth_MR5_MAIN_excess`, `mth_MR5_MAIN_kind`, `mth_MR5_MAIN_P_up_low`,
  `mth_MR5_MAIN_P_up_high`, `mth_MR5_MAIN_log_P_up_low`, `mth_MR5_MAIN_log_P_up_high`, `mth_MR5_MAIN_P_lo_low`,
  `mth_MR5_MAIN_P_lo_high`, `mth_MR5_MAIN_log_P_lo_low`, `mth_MR5_MAIN_log_P_lo_high`, `mth_MR5_MAIN_Z_low`,
  `mth_MR5_MAIN_Z_high`, `mth_MR5_MAIN_Z_note`.
- **MR5.MAIN.RAW**, mean rank of the drawn numbers, least first. Fields: `mth_RANKING_MR5_MAIN_RAW`,
  `mth_RANKTAGS_MR5_MAIN_RAW`.
- **MR5.MAIN.Z**, mean rank of the drawn numbers against luck. Fields: `mth_RANKING_MR5_MAIN_Z`,
  `mth_RANKTAGS_MR5_MAIN_Z`.
- **MR5.PB**, mean rank of the drawn numbers, the Powerball. Where the numbers drawn stood in the method's whole
  ranking: the mean of their places, 1 being the method's favourite; numbers it scored equally share the middle of
  their places. Lower is better; positive Z means the drawn numbers stood nearer the top than luck gives. Approximate:
  a normal figure, not calibrated (R3's simulation reference for it is not built). Fields:
  `mth_MR5_PB_observed_a_draw`, `mth_MR5_PB_expected_a_draw`, `mth_MR5_PB_excess`, `mth_MR5_PB_kind`,
  `mth_MR5_PB_P_up_low`, `mth_MR5_PB_P_up_high`, `mth_MR5_PB_log_P_up_low`, `mth_MR5_PB_log_P_up_high`,
  `mth_MR5_PB_P_lo_low`, `mth_MR5_PB_P_lo_high`, `mth_MR5_PB_log_P_lo_low`, `mth_MR5_PB_log_P_lo_high`,
  `mth_MR5_PB_Z_low`, `mth_MR5_PB_Z_high`, `mth_MR5_PB_Z_note`.
- **MR5.PB.RAW**, mean rank of the drawn numbers, the Powerball, least first. Fields: `mth_RANKING_MR5_PB_RAW`,
  `mth_RANKTAGS_MR5_PB_RAW`.
- **MR5.PB.Z**, mean rank of the drawn numbers, the Powerball against luck. Fields: `mth_RANKING_MR5_PB_Z`,
  `mth_RANKTAGS_MR5_PB_Z`.
- **MR5.FROZEN.MAIN**, mean place of the drawn numbers, frozen order. The same in the frozen ranking as stored, in
  which ties were put in an order before the draw by the ratified tie rule: the places of the numbers drawn are then a
  fair draw of places, the same law at every draw, so the figure is exact. Lower is better; positive Z means nearer
  the top. Fields: `mth_MR5_FROZEN_MAIN_observed_a_draw`, `mth_MR5_FROZEN_MAIN_expected_a_draw`,
  `mth_MR5_FROZEN_MAIN_excess`, `mth_MR5_FROZEN_MAIN_kind`, `mth_MR5_FROZEN_MAIN_P_up_low`,
  `mth_MR5_FROZEN_MAIN_P_up_high`, `mth_MR5_FROZEN_MAIN_log_P_up_low`, `mth_MR5_FROZEN_MAIN_log_P_up_high`,
  `mth_MR5_FROZEN_MAIN_P_lo_low`, `mth_MR5_FROZEN_MAIN_P_lo_high`, `mth_MR5_FROZEN_MAIN_log_P_lo_low`,
  `mth_MR5_FROZEN_MAIN_log_P_lo_high`, `mth_MR5_FROZEN_MAIN_Z_low`, `mth_MR5_FROZEN_MAIN_Z_high`,
  `mth_MR5_FROZEN_MAIN_Z_note`.
- **MR5.FROZEN.MAIN.Z**, mean place of the drawn numbers, frozen order against luck. Fields:
  `mth_RANKING_MR5_FROZEN_MAIN_Z`, `mth_RANKTAGS_MR5_FROZEN_MAIN_Z`.
- **MR5.FROZEN.PB**, mean place of the drawn numbers, frozen order, the Powerball. The same in the frozen ranking as
  stored, in which ties were put in an order before the draw by the ratified tie rule: the places of the numbers drawn
  are then a fair draw of places, the same law at every draw, so the figure is exact. Lower is better; positive Z
  means nearer the top. Fields: `mth_MR5_FROZEN_PB_observed_a_draw`, `mth_MR5_FROZEN_PB_expected_a_draw`,
  `mth_MR5_FROZEN_PB_excess`, `mth_MR5_FROZEN_PB_kind`, `mth_MR5_FROZEN_PB_P_up_low`, `mth_MR5_FROZEN_PB_P_up_high`,
  `mth_MR5_FROZEN_PB_log_P_up_low`, `mth_MR5_FROZEN_PB_log_P_up_high`, `mth_MR5_FROZEN_PB_P_lo_low`,
  `mth_MR5_FROZEN_PB_P_lo_high`, `mth_MR5_FROZEN_PB_log_P_lo_low`, `mth_MR5_FROZEN_PB_log_P_lo_high`,
  `mth_MR5_FROZEN_PB_Z_low`, `mth_MR5_FROZEN_PB_Z_high`, `mth_MR5_FROZEN_PB_Z_note`.
- **MR5.FROZEN.PB.Z**, mean place of the drawn numbers, frozen order, the Powerball against luck. Fields:
  `mth_RANKING_MR5_FROZEN_PB_Z`, `mth_RANKTAGS_MR5_FROZEN_PB_Z`.
- **MR10.MAIN**, top-weighted gain. Each place r counts 1 / log2(1 + r), so the very top counts far more (place 1
  counts 1.0, place 35 about 0.19); a draw's gain is the count of the numbers drawn. Positive Z means the drawn
  numbers stood nearer the very top than luck gives. Approximate: a normal figure, not calibrated. Fields:
  `mth_MR10_MAIN_observed_a_draw`, `mth_MR10_MAIN_expected_a_draw`, `mth_MR10_MAIN_excess`, `mth_MR10_MAIN_kind`,
  `mth_MR10_MAIN_P_up_low`, `mth_MR10_MAIN_P_up_high`, `mth_MR10_MAIN_log_P_up_low`, `mth_MR10_MAIN_log_P_up_high`,
  `mth_MR10_MAIN_P_lo_low`, `mth_MR10_MAIN_P_lo_high`, `mth_MR10_MAIN_log_P_lo_low`, `mth_MR10_MAIN_log_P_lo_high`,
  `mth_MR10_MAIN_Z_low`, `mth_MR10_MAIN_Z_high`, `mth_MR10_MAIN_Z_note`.
- **MR10.MAIN.RATE**, top-weighted gain a draw above luck. Fields: `mth_RANKING_MR10_MAIN_RATE`,
  `mth_RANKTAGS_MR10_MAIN_RATE`.
- **MR10.MAIN.Z**, top-weighted gain against luck. Fields: `mth_RANKING_MR10_MAIN_Z`, `mth_RANKTAGS_MR10_MAIN_Z`.
- **MR10.PB**, top-weighted gain, the Powerball. Each place r counts 1 / log2(1 + r), so the very top counts far more
  (place 1 counts 1.0, place 35 about 0.19); a draw's gain is the count of the numbers drawn. Positive Z means the
  drawn numbers stood nearer the very top than luck gives. Approximate: a normal figure, not calibrated. Fields:
  `mth_MR10_PB_observed_a_draw`, `mth_MR10_PB_expected_a_draw`, `mth_MR10_PB_excess`, `mth_MR10_PB_kind`,
  `mth_MR10_PB_P_up_low`, `mth_MR10_PB_P_up_high`, `mth_MR10_PB_log_P_up_low`, `mth_MR10_PB_log_P_up_high`,
  `mth_MR10_PB_P_lo_low`, `mth_MR10_PB_P_lo_high`, `mth_MR10_PB_log_P_lo_low`, `mth_MR10_PB_log_P_lo_high`,
  `mth_MR10_PB_Z_low`, `mth_MR10_PB_Z_high`, `mth_MR10_PB_Z_note`.
- **MR10.PB.RATE**, top-weighted gain, the Powerball a draw above luck. Fields: `mth_RANKING_MR10_PB_RATE`,
  `mth_RANKTAGS_MR10_PB_RATE`.
- **MR10.PB.Z**, top-weighted gain, the Powerball against luck. Fields: `mth_RANKING_MR10_PB_Z`,
  `mth_RANKTAGS_MR10_PB_Z`.
- **MR10.BOTTOM.MAIN**, bottom-weighted gain. The same counted from the bottom of the ranking. Positive Z means the
  drawn numbers stood nearer the very bottom than luck gives: an inverse placement. Approximate: a normal figure, not
  calibrated. Fields: `mth_MR10_BOTTOM_MAIN_observed_a_draw`, `mth_MR10_BOTTOM_MAIN_expected_a_draw`,
  `mth_MR10_BOTTOM_MAIN_excess`, `mth_MR10_BOTTOM_MAIN_kind`, `mth_MR10_BOTTOM_MAIN_P_up_low`,
  `mth_MR10_BOTTOM_MAIN_P_up_high`, `mth_MR10_BOTTOM_MAIN_log_P_up_low`, `mth_MR10_BOTTOM_MAIN_log_P_up_high`,
  `mth_MR10_BOTTOM_MAIN_P_lo_low`, `mth_MR10_BOTTOM_MAIN_P_lo_high`, `mth_MR10_BOTTOM_MAIN_log_P_lo_low`,
  `mth_MR10_BOTTOM_MAIN_log_P_lo_high`, `mth_MR10_BOTTOM_MAIN_Z_low`, `mth_MR10_BOTTOM_MAIN_Z_high`,
  `mth_MR10_BOTTOM_MAIN_Z_note`.
- **MR10.BOTTOM.MAIN.RATE**, bottom-weighted gain a draw above luck. Fields: `mth_RANKING_MR10_BOTTOM_MAIN_RATE`,
  `mth_RANKTAGS_MR10_BOTTOM_MAIN_RATE`.
- **MR10.BOTTOM.MAIN.Z**, bottom-weighted gain against luck. Fields: `mth_RANKING_MR10_BOTTOM_MAIN_Z`,
  `mth_RANKTAGS_MR10_BOTTOM_MAIN_Z`.
- **MR10.BOTTOM.PB**, bottom-weighted gain, the Powerball. The same counted from the bottom of the ranking. Positive Z
  means the drawn numbers stood nearer the very bottom than luck gives: an inverse placement. Approximate: a normal
  figure, not calibrated. Fields: `mth_MR10_BOTTOM_PB_observed_a_draw`, `mth_MR10_BOTTOM_PB_expected_a_draw`,
  `mth_MR10_BOTTOM_PB_excess`, `mth_MR10_BOTTOM_PB_kind`, `mth_MR10_BOTTOM_PB_P_up_low`,
  `mth_MR10_BOTTOM_PB_P_up_high`, `mth_MR10_BOTTOM_PB_log_P_up_low`, `mth_MR10_BOTTOM_PB_log_P_up_high`,
  `mth_MR10_BOTTOM_PB_P_lo_low`, `mth_MR10_BOTTOM_PB_P_lo_high`, `mth_MR10_BOTTOM_PB_log_P_lo_low`,
  `mth_MR10_BOTTOM_PB_log_P_lo_high`, `mth_MR10_BOTTOM_PB_Z_low`, `mth_MR10_BOTTOM_PB_Z_high`,
  `mth_MR10_BOTTOM_PB_Z_note`.
- **MR10.BOTTOM.PB.RATE**, bottom-weighted gain, the Powerball a draw above luck. Fields:
  `mth_RANKING_MR10_BOTTOM_PB_RATE`, `mth_RANKTAGS_MR10_BOTTOM_PB_RATE`.
- **MR10.BOTTOM.PB.Z**, bottom-weighted gain, the Powerball against luck. Fields: `mth_RANKING_MR10_BOTTOM_PB_Z`,
  `mth_RANKTAGS_MR10_BOTTOM_PB_Z`.
- **MR11.MAIN**, TOP against WORST. At each draw both tickets are scored, the TOP ticket's hits less the WORST
  ticket's. Under fair draws neither is likelier to win a draw, so the count of TOP's wins among the draws that are
  not tied is an exact sign test. Positive Z: the favoured numbers beat the least favoured more often than luck gives;
  negative: an inverse signal. Fields: `mth_MR11_MAIN_observed_a_draw`, `mth_MR11_MAIN_expected_a_draw`,
  `mth_MR11_MAIN_excess`, `mth_MR11_MAIN_kind`, `mth_MR11_MAIN_P_up_low`, `mth_MR11_MAIN_P_up_high`,
  `mth_MR11_MAIN_log_P_up_low`, `mth_MR11_MAIN_log_P_up_high`, `mth_MR11_MAIN_P_lo_low`, `mth_MR11_MAIN_P_lo_high`,
  `mth_MR11_MAIN_log_P_lo_low`, `mth_MR11_MAIN_log_P_lo_high`, `mth_MR11_MAIN_Z_low`, `mth_MR11_MAIN_Z_high`,
  `mth_MR11_MAIN_Z_note`, `mth_MR11_MAIN_top_wins`, `mth_MR11_MAIN_worst_wins`, `mth_MR11_MAIN_ties`.
- **MR11.MAIN.RAW**, TOP against WORST, the mean difference. Fields: `mth_RANKING_MR11_MAIN_RAW`,
  `mth_RANKTAGS_MR11_MAIN_RAW`.
- **MR11.MAIN.Z**, TOP against WORST against luck. Fields: `mth_RANKING_MR11_MAIN_Z`, `mth_RANKTAGS_MR11_MAIN_Z`.
- **MR11.PB**, TOP against WORST, the Powerball. At each draw both tickets are scored, the TOP ticket's hits less the
  WORST ticket's. Under fair draws neither is likelier to win a draw, so the count of TOP's wins among the draws that
  are not tied is an exact sign test. Positive Z: the favoured numbers beat the least favoured more often than luck
  gives; negative: an inverse signal. Fields: `mth_MR11_PB_observed_a_draw`, `mth_MR11_PB_expected_a_draw`,
  `mth_MR11_PB_excess`, `mth_MR11_PB_kind`, `mth_MR11_PB_P_up_low`, `mth_MR11_PB_P_up_high`,
  `mth_MR11_PB_log_P_up_low`, `mth_MR11_PB_log_P_up_high`, `mth_MR11_PB_P_lo_low`, `mth_MR11_PB_P_lo_high`,
  `mth_MR11_PB_log_P_lo_low`, `mth_MR11_PB_log_P_lo_high`, `mth_MR11_PB_Z_low`, `mth_MR11_PB_Z_high`,
  `mth_MR11_PB_Z_note`, `mth_MR11_PB_top_wins`, `mth_MR11_PB_worst_wins`, `mth_MR11_PB_ties`.
- **MR11.PB.Z**, TOP against WORST, the Powerball against luck. Fields: `mth_RANKING_MR11_PB_Z`,
  `mth_RANKTAGS_MR11_PB_Z`.

**Only here.** The tall views `v_method_measure` and `v_method_rank` give the parts that every measure has, and the
ranks. These are read in this table alone: `mth_scored`, `mth_first_scored`, `mth_last_scored`,
`mth_expected_targets`, `mth_missing`, `mth_missing_reasons`, `mth_grid_tag`, `mth_low_n`, `mth_top_main_hits`,
`mth_worst_main_hits`, `mth_tags`, `mth_MR11_MAIN_top_wins`, `mth_MR11_MAIN_worst_wins`, `mth_MR11_MAIN_ties`,
`mth_MR11_PB_top_wins`, `mth_MR11_PB_worst_wins`, `mth_MR11_PB_ties`.

### `hit_rate`

A table; its fields begin `hit_`. **One row is** a track's rate of an event through a draw; the hit-rate CSV, whole.
Primary key (hit_drw_number, hit_var_identity, hit_type, hit_evt_id).
Refers to: R25, (hit_drw_number) = `draw` (drw_number); R26, (hit_var_identity) = `variant` (var_identity); R27,
(hit_evt_id) = `event` (evt_id).
Rules across its fields: `(hit_successes IS NULL) = (hit_fair_rate IS NULL)`; `(hit_successes IS NULL) =
(hit_k_3_is_attainable IS NULL)`; `(hit_k_3_is_attainable IS 1) = (hit_k_3 IS NOT NULL)`; `(hit_k_3 IS NULL) =
(hit_needed_rate IS NULL) AND (hit_k_3 IS NULL) = (hit_needed_ratio IS NULL)`; `(hit_k_3 IS NULL) = (hit_power_1_5x IS
NULL) AND (hit_k_3 IS NULL) = (hit_power_2x IS NULL)`.

- `hit_drw_number` INTEGER, key 1 of 4. IN, from HIT: draw. The draw the report runs through, the owner's "as at" a
  draw.
- `hit_var_identity` TEXT, key 2 of 4. IN, from HIT: line. The variant.
- `hit_type` TEXT, key 3 of 4. IN, from HIT: readout. TOP or WORST: which of the variant's two tracks (its TOP
  predictions or its WORST). Must satisfy: `hit_type IN ('TOP', 'WORST')`.
- `hit_evt_id` TEXT, key 4 of 4. IN, from HIT: event. The kind of success.
- `hit_scored` INTEGER. IN, from HIT: scored. The track's scored draws: the denominator; a track with none still has
  rows. Unit: draws.
- `hit_grid_tag` TEXT. IN, from HIT: grid_tag. The track's grid tag.
- `hit_low_n` INTEGER. IN, from HIT: low_n. 1 if the track has fewer than 30 scored draws. Must satisfy: `hit_low_n IN
  (0, 1)`.
- `hit_successes` INTEGER, may be empty (no scored draw). IN, from HIT: successes. Scored draws at which the event
  happened. Unit: draws.
- `hit_rate` REAL, may be empty (no scored draw). IN, from HIT: rate. Successes over scored draws. Unit: a rate.
- `hit_fair_rate` REAL, may be empty (the track has no scored draw: the file writes "-"). IN, from HIT: fair_rate.
  Luck's chance a draw AS THE FILE HAS IT; where present it is checked against evt_fair_rate, which holds the chance
  for every event whether or not a track is scored. Unit: a chance.
- `hit_expected` REAL, may be empty (no scored draw). IN, from HIT: expected. What luck gives over the same draws.
  Unit: draws.
- `hit_interval_low` REAL, may be empty (undefined). IN, from HIT: interval_low. The lower end of the interval for the
  true rate. Unit: a rate.
- `hit_interval_high` REAL, may be empty (undefined). IN, from HIT: interval_high. Its upper end. Unit: a rate.
- `hit_P_up` REAL, may be empty (too small to write, or undefined). IN, from HIT: P_up. The chance under fair draws of
  at least that many successes. Unit: a chance.
- `hit_log_P_up` REAL, may be empty (undefined). IN, from HIT: log_P_up. Its natural logarithm.
- `hit_P_lo` REAL, may be empty (too small to write, or undefined). IN, from HIT: P_lo. The chance under fair draws of
  at most that many successes. Unit: a chance.
- `hit_log_P_lo` REAL, may be empty (undefined). IN, from HIT: log_P_lo. Its natural logarithm.
- `hit_excess_sigma` REAL, may be empty (undefined). IN, from HIT: excess_sigma. The upper tail as sigmas. Unit:
  sigmas.
- `hit_deficit_sigma` REAL, may be empty (undefined). IN, from HIT: deficit_sigma. The lower tail as sigmas. Unit:
  sigmas.
- `hit_Z` REAL, may be empty (undefined). IN, from HIT: Z. Z: positive is better than luck. Unit: sigmas.
- `hit_RANKING_Z` INTEGER, may be empty (unranked). IN, from HIT: Z.rank. Its rank by Z as reported; never renumbered.
  Unit: a rank. Must satisfy: `hit_RANKING_Z >= 1`.
- `hit_RANKTAGS_Z` TEXT, may be empty (none ("-")). IN, from HIT: Z.tags. That sort's tags.
- `hit_k_3_is_attainable` INTEGER, may be empty (the track has no scored draw: all five are "-"). LOADER, from HIT:
  k_3 and the four cells after it. 1 if those five cells are numbers; 0 if all five say "not attainable at this n"
  (even k = n does not reach 3 sigma). Must satisfy: `hit_k_3_is_attainable IN (0, 1)`.
- `hit_k_3` INTEGER, may be empty (not attainable (hit_k_3_is_attainable is 0), or no scored draw (that field is NULL
  too)). IN, from HIT: k_3. The least number of successes that reaches 3 sigma over the track's scored draws. Unit:
  successes.
- `hit_needed_rate` REAL, may be empty (as for hit_k_3). IN, from HIT: needed_rate. K_3 over the scored draws: the
  rate a result must reach. Unit: a rate.
- `hit_needed_ratio` REAL, may be empty (as for hit_k_3). IN, from HIT: needed_ratio. How many times luck's rate that
  is. Unit: a ratio.
- `hit_power_1_5x` REAL, may be empty (as for hit_k_3). IN, from HIT: power_1.5x. The chance of reaching k_3 if the
  true rate were constantly 1.5 times the fair rate. Unit: a chance.
- `hit_power_2x` REAL, may be empty (as for hit_k_3). IN, from HIT: power_2x. The same if the true rate were
  constantly twice the fair rate. Unit: a chance.
- `hit_RANKING_interval_low` INTEGER, may be empty (unranked). IN, from HIT: interval_low.rank. Its rank by the
  interval's lower end as reported. Unit: a rank. Must satisfy: `hit_RANKING_interval_low >= 1`.

## F. the two OV-1 series, whole and exact

### `ov1_series`

A table; its fields begin `ovs_`. **One row is** an OV-1 series.
Primary key (ovs_id).
Referred to by: `ov1_lambda` (R28), `ov1_line` (R29).

- `ovs_id` TEXT, key 1 of 1. IN, from the file. EXPLORATORY or PREVAILING. Must satisfy: `ovs_id IN ('EXPLORATORY',
  'PREVAILING')`.
- `ovs_kernel_version` TEXT. IN, from OVH: kernel_version. The kernel's version.
- `ovs_bar` TEXT. IN, from OVH: bar. The bar, as text exactly as supplied.

### `ov1_lambda`

A table; its fields begin `ovd_`. **One row is** one of a series' six lambdas.
Primary key (ovd_ovs_id, ovd_index).
Refers to: R28, (ovd_ovs_id) = `ov1_series` (ovs_id).
Referred to by: `ov1_log` (R32).

- `ovd_ovs_id` TEXT, key 1 of 2. IN, from OVH. The series.
- `ovd_index` INTEGER, key 2 of 2. IN, from OVH: lambdas, its place. Which of the six lambdas. Must satisfy:
  `ovd_index BETWEEN 1 AND 6`.
- `ovd_lambda` REAL. LOADER, from ovd_lambda_FRACTION. The lambda as a number.
- `ovd_lambda_FRACTION` TEXT. IN, from OVH: lambdas. The lambda exactly as the header has it, as text p/q.

### `ov1_line`

A table; its fields begin `ovl_`. **One row is** a draw of a series.
Primary key (ovl_ovs_id, ovl_drw_number).
Refers to: R29, (ovl_ovs_id) = `ov1_series` (ovs_id); R30, (ovl_drw_number) = `draw` (drw_number).
Referred to by: `ov1_log` (R31), `ov1_weight` (R33), `ov1_member` (R34), `ov1_computed_in` (R35).

- `ovl_ovs_id` TEXT, key 1 of 2. IN, from the file. The series.
- `ovl_drw_number` INTEGER, key 2 of 2. IN, from OVL: content.draw. The draw.
- `ovl_x` INTEGER. IN, from OVL: content.x. X for the draw in that series.
- `ovl_variance` REAL. LOADER, from ovl_variance_FRACTION. The variance as a number.
- `ovl_variance_FRACTION` TEXT. IN, from OVL: content.variance. The exact variance pair as stored, written p/q (0/1
  when it is nought).
- `ovl_factor_is_one` INTEGER. IN, from OVL: content.factor_is_one. 1 if the factor is exactly one. Must satisfy:
  `ovl_factor_is_one IN (0, 1)`.
- `ovl_z_text` TEXT, may be empty (undefined, as supplied). IN, from OVL: content.z. Z exactly as supplied, as text.
- `ovl_score_lower_bound_text` TEXT. IN, from OVL: content.score_lower_bound. The lower bound, as text exactly as
  supplied.
- `ovl_crossed` INTEGER. IN, from OVL: content.crossed. 1 if the bar was crossed. Must satisfy: `ovl_crossed IN (0,
  1)`.
- `ovl_counted_before_result` INTEGER. IN, from OVL: audit.counted_before_result. Counted forecasts made before their
  result.
- `ovl_counted_after_result` INTEGER. IN, from OVL: audit.counted_after_result. Counted forecasts made after it.

### `ov1_log`

A table; its fields begin `ovg_`. **One row is** a lambda's log-factor and running sum at a draw.
Primary key (ovg_ovs_id, ovg_drw_number, ovg_ovd_index).
Refers to: R31, (ovg_ovs_id, ovg_drw_number) = `ov1_line` (ovl_ovs_id, ovl_drw_number); R32, (ovg_ovs_id,
ovg_ovd_index) = `ov1_lambda` (ovd_ovs_id, ovd_index).

- `ovg_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovg_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovg_ovd_index` INTEGER, key 3 of 3. IN, from OVL: its place in the six. Which lambda.
- `ovg_log_factor_text` TEXT. IN, from OVL: content.log_factors. That lambda's log-factor, a large whole number as
  text.
- `ovg_running_log_text` TEXT. IN, from OVL: content.running_logs. Its running sum, likewise as text.

### `ov1_weight`

A table; its fields begin `ovw_`. **One row is** a main number's weight at a draw.
Primary key (ovw_ovs_id, ovw_drw_number, ovw_number).
Refers to: R33, (ovw_ovs_id, ovw_drw_number) = `ov1_line` (ovl_ovs_id, ovl_drw_number).

- `ovw_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovw_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovw_number` INTEGER, key 3 of 3. IN, from OVL: content.weights, its place. A number of the main barrel.
- `ovw_weight` INTEGER. IN, from OVL: content.weights. Its weight.

### `ov1_member`

A table; its fields begin `ovm_`. **One row is** a member of a draw's cohort, as stored.
Primary key (ovm_ovs_id, ovm_drw_number, ovm_variant_identity).
Refers to: R34, (ovm_ovs_id, ovm_drw_number) = `ov1_line` (ovl_ovs_id, ovl_drw_number).

- `ovm_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovm_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovm_variant_identity` TEXT, key 3 of 3. IN, from OVL: content.cohort.variant. A member of the cohort AS STORED: it
  can name a variant since retired, which has no other row here (the owner's express exception).
- `ovm_state` TEXT. IN, from OVL: content.cohort.state. Its state in the cohort.
- `ovm_reason` TEXT, may be empty (it has none). IN, from OVL: content.cohort.reason. The reason for that state.

### `ov1_computed_in`

A table; its fields begin `ovc_`. **One row is** an audit count of counted forecasts by tree role.
Primary key (ovc_ovs_id, ovc_drw_number, ovc_role).
Refers to: R35, (ovc_ovs_id, ovc_drw_number) = `ov1_line` (ovl_ovs_id, ovl_drw_number).

- `ovc_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovc_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovc_role` TEXT, key 3 of 3. IN, from OVL: audit.computed_in. A tree role.
- `ovc_count` INTEGER. IN, from OVL: audit.computed_in. Counted forecasts computed in that role.

## G. tracing, and the dictionary

### `source_file`

A table; its fields begin `sfl_`. **One row is** a file the build read.
Primary key (sfl_path).
Refers to: R36, (sfl_var_identity) = `variant` (var_identity); R37, (sfl_drw_number) = `draw` (drw_number).

- `sfl_path` TEXT, key 1 of 1. LOADER, from the tree. A file the build read, from the tree's folder; never a file of
  an omitted variant.
- `sfl_kind` TEXT. LOADER. What kind of file it is.
- `sfl_size` INTEGER. LOADER, from the file. Its size in bytes as read. Unit: bytes.
- `sfl_sha256` TEXT, may be empty (not hashed). LOADER, from the file. Its SHA-256 as read; checked against SI where
  SI records one. Must satisfy: `length(sfl_sha256) = 64`.
- `sfl_var_identity` TEXT, may be empty (it belongs to no one variant). LOADER. The variant it belongs to.
- `sfl_drw_number` INTEGER, may be empty (it is of no one draw). LOADER. The draw it is of.

### `supplied_object`

A table; its fields begin `sob_`. **One row is** an object the build made; all else in the file is the owner's.
Primary key (sob_name).
Referred to by: `dictionary` (R38).
Rules across its fields: `(sob_type IN ('table', 'view')) = (sob_acronym IS NOT NULL)`; `(sob_acronym IS NULL) =
(sob_description IS NULL)`.

- `sob_name` TEXT, key 1 of 1. LOADER, from sqlite_master, before the build's final checks. An object the build made.
- `sob_type` TEXT. LOADER, from the same. Table, index, view or trigger. Must satisfy: `sob_type IN ('table', 'index',
  'view', 'trigger')`.
- `sob_acronym` TEXT, may be empty (an index or a trigger). LOADER, from the dictionary's source. The three letters
  every field of that table or view begins with.
- `sob_description` TEXT, may be empty (an index or a trigger). LOADER, from the dictionary's source. What one row of
  that table or view is.

### `dictionary`

A table; its fields begin `dic_`. **One row is** a field of a supplied table or view: the field report, as rows.
Primary key (dic_table, dic_field); also unique: (dic_table, dic_position).
Refers to: R38, (dic_table) = `supplied_object` (sob_name).

- `dic_table` TEXT, key 1 of 2. LOADER, from the definition. A supplied table or view.
- `dic_field` TEXT, key 2 of 2. LOADER, from the definition. One of its fields.
- `dic_position` INTEGER. LOADER, from the definition. The field's place among its table's fields. Must satisfy:
  `dic_position >= 1`.
- `dic_type` TEXT. LOADER, from the definition; for a view's field the dictionary's source. INTEGER, REAL or TEXT.
  Must satisfy: `dic_type IN ('INTEGER', 'REAL', 'TEXT')`.
- `dic_meaning` TEXT. LOADER, from the dictionary's source. What the field means.
- `dic_unit` TEXT, may be empty (plain from the meaning). LOADER, from the dictionary's source. Its unit.
- `dic_null_means` TEXT, may be empty (it is never NULL, or plain from the meaning). LOADER, from the dictionary's
  source. What NULL means in it.
- `dic_origin` TEXT. LOADER, from the dictionary's source. IN, CALC, VIEW or LOADER. Must satisfy: `dic_origin IN
  ('IN', 'CALC', 'VIEW', 'LOADER')`.
- `dic_source` TEXT. LOADER, from the dictionary's source. The file and its exact heading or key.
- `dic_report_words` TEXT, may be empty (the tree has no guide, or the field is not a report column). IN, from the
  reporting part's own list of columns, where the tree has the guide it writes from it. The reporting part's own words
  for a report column, as they are.

## H. supplied views (each derived; none stores)

### `v_draw_wide`

A view; its fields begin `vdw_`. **One row is** a draw record on one row, with its official as-drawn numbers.
Its own key: (vdw_drw_number). Reads: draw, drawn_number. Rows: every draw, a pending one too, with its numbers
gathered onto the one row.

- `vdw_drw_number` INTEGER. VIEW, from draw. The draw.
- `vdw_has_drawn_results` INTEGER. VIEW, from draw. The owner's stored field: 1 if the draw has results, 0 if it is
  pending.
- `vdw_as_drawn_ball_1` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The main number drawn
  first.
- `vdw_as_drawn_ball_2` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The main number drawn
  second.
- `vdw_as_drawn_ball_3` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The third.
- `vdw_as_drawn_ball_4` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The fourth.
- `vdw_as_drawn_ball_5` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The fifth.
- `vdw_as_drawn_ball_6` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The sixth.
- `vdw_as_drawn_ball_7` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The seventh.
- `vdw_powerball_ball` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The Powerball.

### `v_draw_sorted`

A view; its fields begin `vds_`. **One row is** a drawn main number, in rising order, as a score line has them.
Its own key: (vds_drw_number, vds_sorted_place). Reads: drawn_number. Rows: the main numbers only, numbered in rising
order within a draw.

- `vds_drw_number` INTEGER. VIEW, from drawn_number. The draw.
- `vds_sorted_place` INTEGER. VIEW, from drawn_number. The number's place among the mains in rising order, as a score
  line has them.
- `vds_number` INTEGER. VIEW, from drawn_number. The number drawn.

### `v_target_coverage`

A view; its fields begin `vtc_`. **One row is** every variant at every draw: forecast, score and state, holes too.
Its own key: (vtc_drw_number, vtc_var_identity). Reads: variant, draw, forecast, scoring. Rows: EVERY pair of an
included variant and a draw, with its forecast and its scoring joined on where they exist; nothing is left out, so the
rows are the variants times the draws.

- `vtc_drw_number` INTEGER. VIEW, from draw. The draw.
- `vtc_var_identity` TEXT. VIEW, from variant. The variant.
- `vtc_state` TEXT. VIEW, from forecast, scoring. The owner's "holes" made visible. What there is for it: not yet due;
  scored; NO_FORECAST and its reason; pending; a hole; a contradiction. Never NULL.

### `v_forecast_number_hit`

A view; its fields begin `vfh_`. **One row is** every number of every FORECAST, and whether it was drawn.
Its own key: (vfh_drw_number, vfh_var_identity, vfh_bar_id, vfh_number). Reads: forecast_number, draw, drawn_number.
Rows: every number of every FORECAST, with the drawn numbers joined on twice (as a number of its own barrel; as a
supplementary); neither join can match more than one row.

- `vfh_drw_number` INTEGER. VIEW, from forecast_number. The draw the forecast is for.
- `vfh_var_identity` TEXT. VIEW, from forecast_number. The variant.
- `vfh_bar_id` TEXT. VIEW, from forecast_number. The barrel.
- `vfh_number` INTEGER. VIEW, from forecast_number. A number of the forecast: every label, picked for a ticket or not.
- `vfh_frozen_place` INTEGER. VIEW, from forecast_number. Its frozen place.
- `vfh_was_drawn` INTEGER, may be empty (the draw is pending: not known). VIEW, from drawn_number. 1 if it was drawn
  in its own barrel, 0 if not; a supplementary is not a main hit.
- `vfh_supplementary_drawn_order` INTEGER, may be empty (the draw is pending: not known). VIEW, from drawn_number.
  Which supplementary it was, by its drawn order (1 to 3); 0 if none.

### `v_ticket_number_hit`

A view; its fields begin `vth_`. **One row is** a predicted number of a TOP or WORST ticket, in order, and its hit.
Its own key: (vth_drw_number, vth_var_identity, vth_bar_id, vth_type, vth_position). Reads: ticket_number,
v_forecast_number_hit. Rows: every number of every ticket, in its order.

- `vth_drw_number` INTEGER. VIEW, from ticket_number. The draw.
- `vth_var_identity` TEXT. VIEW, from ticket_number. The variant.
- `vth_bar_id` TEXT. VIEW, from ticket_number. The barrel.
- `vth_type` TEXT. VIEW, from ticket_number. TOP or WORST: which of the variant's two tickets (its TOP prediction or
  its WORST).
- `vth_position` INTEGER. VIEW, from ticket_number. The number's place in the ticket.
- `vth_number` INTEGER. VIEW, from ticket_number. The predicted number.
- `vth_was_drawn` INTEGER, may be empty (pending: not known). VIEW, from v_forecast_number_hit. 1 if drawn in its own
  barrel, 0 if not.
- `vth_supplementary_drawn_order` INTEGER, may be empty (pending: not known). VIEW, from v_forecast_number_hit. Which
  supplementary it was; 0 if none.

### `v_forecast_number_rank`

A view; its fields begin `vfr_`. **One row is** a number of a FORECAST with its mid-rank among tied scores.
Its own key: (vfr_drw_number, vfr_var_identity, vfr_bar_id, vfr_number). Reads: forecast_number. Rows: every number of
every FORECAST, ranked within its forecast and barrel.

- `vfr_drw_number` INTEGER. VIEW, from forecast_number. The draw the forecast is for.
- `vfr_var_identity` TEXT. VIEW, from forecast_number. The variant.
- `vfr_bar_id` TEXT. VIEW, from forecast_number. The barrel.
- `vfr_number` INTEGER. VIEW, from forecast_number. A number of the forecast.
- `vfr_forecast_score` REAL. VIEW, from forecast_number. The method's own score of it.
- `vfr_frozen_place` INTEGER. VIEW, from forecast_number. Its frozen place: ties broken once and kept. Unit: a place.
- `vfr_mid_rank` REAL. VIEW, from forecast_number. Its mid-rank: numbers scored exactly equally share the middle of
  the places they occupy, best (highest score) first; exact halves. A different quantity from the frozen place: MR5
  uses this one, MR5.FROZEN the other. Unit: a rank.

### `v_track_division_running`

A view; its fields begin `vdr_`. **One row is** a track (TOPs, WORSTs) at a scored draw, by division: wins SO FAR.
Its own key: (vdr_var_identity, vdr_type, vdr_drw_number, vdr_dvn_number). Reads: ticket_result, division. Rows: every
scored ticket with every division of the game, counted in draw order within the track: each row counts that draw and
earlier ones, never later. The scored tickets are multiplied by the divisions.

- `vdr_var_identity` TEXT. VIEW, from ticket_result. The variant.
- `vdr_type` TEXT. VIEW, from ticket_result. TOP or WORST: which of the variant's two tracks (its TOP predictions or
  its WORST).
- `vdr_drw_number` INTEGER. VIEW, from ticket_result. One of the track's own scored draws: the two counts run through
  it and no later draw.
- `vdr_dvn_number` INTEGER. VIEW, from division. A prize division of this game (1 to 9 in Powerball, 1 to 7 in Oz
  Lotto).
- `vdr_scored_so_far` INTEGER. VIEW, from ticket_result. The track's scored draws up to and including this one: its
  chances to win. Unit: draws.
- `vdr_wins_so_far` INTEGER. VIEW, from ticket_result. How often it won that division at those draws. 0 is a real
  nought; a track with no scored draw has no row at all. Unit: draws.

### `v_track_running`

A view; its fields begin `vtr_`. **One row is** a track (TOPs or WORSTs) at a scored draw: hits so far, less luck.
Its own key: (vtr_var_identity, vtr_type, vtr_drw_number). Reads: ticket_result, barrel. Rows: every scored ticket,
added up in draw order within its track.

- `vtr_var_identity` TEXT. VIEW, from ticket_result. The variant.
- `vtr_type` TEXT. VIEW, from ticket_result. TOP or WORST: which of the variant's two tracks (its TOP predictions or
  its WORST).
- `vtr_drw_number` INTEGER. VIEW, from ticket_result. One of the track's own scored draws.
- `vtr_main_matches` INTEGER. VIEW, from ticket_result. The ticket's main hits at this draw. Unit: hits.
- `vtr_scored_so_far` INTEGER. VIEW, from ticket_result. Its scored draws up to and including this one. Unit: draws.
- `vtr_main_hits_so_far` INTEGER. VIEW, from ticket_result. Its main hits over those draws. Unit: hits.
- `vtr_main_above_luck_so_far` REAL. VIEW, from ticket_result, barrel. Its main hits so far less luck's expectation of
  them: the quantity the Draw detail sheet charts, here added up in floating point. Unit: hits.
- `vtr_powerball_above_luck_so_far` REAL, may be empty (the game is Oz Lotto). VIEW, from ticket_result, barrel. The
  same for the Powerball barrel. Unit: hits.

### `v_track_measure`

A view; its fields begin `vtm_`. **One row is** a track (TOPs or WORSTs), a draw and a measure: tall values.
Its own key: (vtm_drw_number, vtm_var_identity, vtm_type, vtm_mea_id). Reads: track_result. Rows: the rows of the wide
table times the tested measures.

- `vtm_drw_number` INTEGER. VIEW, from track_result. The draw the report runs through.
- `vtm_var_identity` TEXT. VIEW, from track_result. The variant.
- `vtm_type` TEXT. VIEW, from track_result. TOP or WORST: which of the variant's two tracks (its TOP predictions or
  its WORST).
- `vtm_mea_id` TEXT. VIEW, from track_result, by field name. The measure, as a value: joins to measure.
- `vtm_observed` REAL, may be empty (no scored draw). VIEW, from track_result. The track's figure over all its scored
  draws, in the measure's own unit: winning draws (MR4), hits (MR7, MR17.SUM), bits of surprise (MR1, MR12), draws
  with at least that many main hits (MR16), the longest run in draws (MR8), the score E (MR17.EQ).
- `vtm_expected` REAL, may be empty (no scored draw). VIEW, from track_result. What fair draws give for the same
  figure over the same draws, in the same unit (for MR8 the mean longest run; for MR17.EQ nought).
- `vtm_kind` TEXT, may be empty (no scored draw). VIEW, from track_result. How the two tails are known, in the
  report's own words: "exact"; "bracket" (MR1, MR12: a lower and an upper end enclose the true tail); or "bound" (only
  an upper end is known).
- `vtm_P_up_low` REAL, may be empty (no scored draw; or its lower end is not known; or the chance is too small to
  write as a number (its logarithm holds it)). VIEW, from track_result. P_up is the chance under fair draws of at
  least the observed figure, the observed included; this is its lower end (the same as the upper for an exact tail).
  Unit: a chance.
- `vtm_P_up_high` REAL, may be empty (no scored draw; or the chance is too small to write as a number (its logarithm
  holds it)). VIEW, from track_result. The upper end of P_up; where only a bound is known it is that bound, and the
  end to go by. Unit: a chance.
- `vtm_log_P_up_low` REAL, may be empty (no scored draw; or its lower end is not known). VIEW, from track_result. The
  natural logarithm of P_up_low: the value the reports hold.
- `vtm_log_P_up_high` REAL, may be empty (no scored draw). VIEW, from track_result. The natural logarithm of
  P_up_high: the value the reports hold.
- `vtm_P_lo_low` REAL, may be empty (no scored draw; or its lower end is not known; or the chance is too small to
  write as a number (its logarithm holds it)). VIEW, from track_result. P_lo is the chance under fair draws of at most
  the observed figure, the observed included; this is its lower end (the same as the upper for an exact tail). Unit: a
  chance.
- `vtm_P_lo_high` REAL, may be empty (no scored draw; or the chance is too small to write as a number (its logarithm
  holds it)). VIEW, from track_result. The upper end of P_lo; where only a bound is known it is that bound, and the
  end to go by. Unit: a chance.
- `vtm_log_P_lo_low` REAL, may be empty (no scored draw; or its lower end is not known). VIEW, from track_result. The
  natural logarithm of P_lo_low.
- `vtm_log_P_lo_high` REAL, may be empty (no scored draw). VIEW, from track_result. The natural logarithm of
  P_lo_high.
- `vtm_excess_sigma_low` REAL, may be empty (no scored draw). VIEW, from track_result. P_up as a one-sided normal
  sigma, nought where P_up is a half or more: its lower end. Unit: sigmas.
- `vtm_excess_sigma_high` REAL, may be empty (no scored draw). VIEW, from track_result. Its upper end; inf where P_up
  has no known lower end. Unit: sigmas.
- `vtm_deficit_sigma_low` REAL, may be empty (no scored draw). VIEW, from track_result. P_lo as a one-sided normal
  sigma, nought where P_lo is a half or more: its lower end. Unit: sigmas.
- `vtm_deficit_sigma_high` REAL, may be empty (no scored draw). VIEW, from track_result. Its upper end; inf where P_lo
  has no known lower end. Unit: sigmas.
- `vtm_Z_low` REAL, may be empty (no scored draw). VIEW, from track_result. The signed Z, the excess sigma less the
  deficit sigma, lower end: positive is more than luck gives; it can be -inf. Unit: sigmas.
- `vtm_Z_high` REAL, may be empty (no scored draw). VIEW, from track_result. The upper end of the signed Z; it can be
  inf. Unit: sigmas.

### `v_track_rank`

A view; its fields begin `vtk_`. **One row is** a track (TOPs, WORSTs), a draw and a SORT: reported rank and tags.
Its own key: (vtk_drw_number, vtk_var_identity, vtk_type, vtk_srt_id). Reads: track_result. Rows: the rows of the wide
table times the SORTS: a measure with three sorts gives three rows, which is why ranks are kept out of
v_track_measure.

- `vtk_drw_number` INTEGER. VIEW, from track_result. The draw the report runs through.
- `vtk_var_identity` TEXT. VIEW, from track_result. The variant.
- `vtk_type` TEXT. VIEW, from track_result. TOP or WORST: which of the variant's two tracks (its TOP predictions or
  its WORST).
- `vtk_srt_id` TEXT. VIEW, from track_result, by field name. The SORT, as a value: joins to sort. A measure can have
  several (MR7.MAIN has three), which is why ranks are apart from the views of values.
- `vtk_rank` INTEGER, may be empty (unranked in that sort). VIEW, from track_result. The competition rank (1, 1, 3) in
  that sort AS REPORTED, among the report's own population at that draw; gaps and ties kept; never renumbered. Unit: a
  rank.
- `vtk_tags` TEXT, may be empty (none ("-")). VIEW, from track_result. That sort's tags for it, as reported.

### `v_method_measure`

A view; its fields begin `vmm_`. **One row is** a whole method (TOP and WORST), a draw and a measure: tall values.
Its own key: (vmm_drw_number, vmm_var_identity, vmm_mea_id). Reads: method_result. Rows: the rows of the wide table
times the measures of a whole method.

- `vmm_drw_number` INTEGER. VIEW, from method_result. The draw the report runs through.
- `vmm_var_identity` TEXT. VIEW, from method_result. The variant.
- `vmm_mea_id` TEXT. VIEW, from method_result, by field name. The measure, as a value: joins to measure.
- `vmm_observed_a_draw` REAL, may be empty (no scored draw). VIEW, from method_result. The method's figure, in the
  measure's own unit: for MR5 the mean rank, and for MR5.FROZEN the mean frozen place, of the numbers drawn (a mean
  over numbers, not draws); for MR10 and MR10.BOTTOM the mean gain a draw; for MR11 the mean of TOP's hits less
  WORST's, in hits a draw.
- `vmm_expected_a_draw` REAL, may be empty (no scored draw). VIEW, from method_result. Luck's figure beside it, in the
  same unit (for MR10 worked from the method's own ties; for MR11 nought).
- `vmm_excess` REAL, may be empty (no scored draw). VIEW, from method_result. The TOTAL above luck over its scored
  draws, positive in the favourable direction; the second key of its Z sort. MR5 and MR5.FROZEN: luck's total of the
  ranks (or places) of the numbers drawn less the method's, so a LOWER rank counts in its favour. MR10 and
  MR10.BOTTOM: its total gain less luck's. MR11: the draws TOP won less those WORST won. It is not the difference of
  the two figures beside it, and for MR11 not in their unit: one win by three hits and one loss by one give a mean of
  +1 hit and an excess of 0 draws.
- `vmm_kind` TEXT, may be empty (no scored draw). VIEW, from method_result. "exact", "bound" (only an upper end of a
  tail is known) or "approximate" (MR5, MR10, MR10.BOTTOM: a normal figure, not calibrated).
- `vmm_P_up_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its lower end is
  not known; or the chance is too small to write as a number (its logarithm holds it)). VIEW, from method_result. P_up
  is the chance under fair draws of a result at least as FAVOURABLE as the observed, the observed included; this is
  its lower end (the same as the upper for an exact tail). Unit: a chance.
- `vmm_P_up_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or the chance is
  too small to write as a number (its logarithm holds it)). VIEW, from method_result. The upper end of P_up; where
  only a bound is known it is that bound, and the end to go by. Unit: a chance.
- `vmm_log_P_up_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its lower end
  is not known). VIEW, from method_result. The natural logarithm of P_up_low: the value the reports hold.
- `vmm_log_P_up_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design)). VIEW, from
  method_result. The natural logarithm of P_up_high: the value the reports hold.
- `vmm_P_lo_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its lower end is
  not known; or the chance is too small to write as a number (its logarithm holds it)). VIEW, from method_result. P_lo
  is the chance under fair draws of a result at least as UNFAVOURABLE as the observed, the observed included; this is
  its lower end (the same as the upper for an exact tail). Unit: a chance.
- `vmm_P_lo_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or the chance is
  too small to write as a number (its logarithm holds it)). VIEW, from method_result. The upper end of P_lo; where
  only a bound is known it is that bound, and the end to go by. Unit: a chance.
- `vmm_log_P_lo_low` REAL, may be empty (no scored draw; or an approximate measure (empty by design); or its lower end
  is not known). VIEW, from method_result. The natural logarithm of P_lo_low.
- `vmm_log_P_lo_high` REAL, may be empty (no scored draw; or an approximate measure (empty by design)). VIEW, from
  method_result. The natural logarithm of P_lo_high.
- `vmm_Z_low` REAL, may be empty (no scored draw; or undefined, and Z_note says why). VIEW, from method_result. The
  signed Z, positive in the FAVOURABLE direction, lower end; it can be -inf. For an approximate measure it is the
  normal figure, the total above luck over its fair spread, the same in both Z fields, and does not follow from the
  tail fields. Unit: sigmas.
- `vmm_Z_high` REAL, may be empty (no scored draw; or undefined, and Z_note says why). VIEW, from method_result. The
  upper end of the signed Z; it can be inf; equal to Z_low for an exact or an approximate figure. Unit: sigmas.
- `vmm_Z_note` TEXT, may be empty (no scored draw; or Z is defined). VIEW, from method_result. Why Z is undefined,
  where it is, in the report's own words (for example "no variance: every number was scored equally"). An empty note
  alone does not say that there is a Z: look at Z itself.

### `v_method_rank`

A view; its fields begin `vmk_`. **One row is** one variant as a whole, a draw, a SORT: its reported rank and tags.
Its own key: (vmk_drw_number, vmk_var_identity, vmk_srt_id). Reads: method_result. Rows: the rows of the wide table
times the sorts of a whole method.

- `vmk_drw_number` INTEGER. VIEW, from method_result. The draw the report runs through.
- `vmk_var_identity` TEXT. VIEW, from method_result. The variant.
- `vmk_srt_id` TEXT. VIEW, from method_result, by field name. The SORT, as a value: joins to sort. A measure can have
  several (MR7.MAIN has three), which is why ranks are apart from the views of values.
- `vmk_rank` INTEGER, may be empty (unranked in that sort). VIEW, from method_result. The competition rank (1, 1, 3)
  in that sort AS REPORTED, among the report's own population at that draw; gaps and ties kept; never renumbered.
  Unit: a rank.
- `vmk_tags` TEXT, may be empty (none ("-")). VIEW, from method_result. That sort's tags for it, as reported.

### `v_at_a_glance_counts`

A view; its fields begin `vag_`. **One row is** a track as at a draw: counts of tests with Z at +2 or -2 or beyond.
Its own key: (vag_drw_number, vag_var_identity, vag_type). Reads: v_track_measure, measure. Rows: the tall view's rows
of TESTED measures, gathered to one row a track and draw.

- `vag_drw_number` INTEGER. VIEW, from v_track_measure. The draw the report runs through.
- `vag_var_identity` TEXT. VIEW, from v_track_measure. The variant.
- `vag_type` TEXT. VIEW, from v_track_measure. TOP or WORST: which of the variant's two tracks (its TOP predictions or
  its WORST).
- `vag_tests_with_z` INTEGER. VIEW, from v_track_measure, measure. How many of the track's TESTED measures have a Z at
  that draw, each measure once. Unit: tests.
- `vag_tests_at_plus_2` INTEGER. VIEW, from v_track_measure, measure. Those at +2 or beyond by the conservative end
  (Z_low at least 2), as the workbook's At a glance sheet counts them; an interval straddling nought counts in
  neither. Unit: tests.
- `vag_tests_at_minus_2` INTEGER. VIEW, from v_track_measure, measure. Those at -2 or beyond by the conservative end
  (Z_high at most -2). Unit: tests.

### `v_ov1_line_numeric`

A view; its fields begin `von_`. **One row is** a draw of a series, with its exact texts read as numbers.
Its own key: (von_ovs_id, von_drw_number). Reads: ov1_line. Rows: every line of both series.

- `von_ovs_id` TEXT. VIEW, from ov1_line. The series.
- `von_drw_number` INTEGER. VIEW, from ov1_line. The draw.
- `von_x` INTEGER. VIEW, from ov1_line. X for the draw in that series.
- `von_variance` REAL. VIEW, from ov1_line. The variance as a number.
- `von_z` REAL, may be empty (undefined, as supplied). VIEW, from ov1_line: ovl_z_text. Z read as a number: a reading;
  the text is the authority.
- `von_score_lower_bound` REAL. VIEW, from ov1_line: ovl_score_lower_bound_text. The lower bound read as a number: a
  reading; the text is the authority.
- `von_crossed` INTEGER. VIEW, from ov1_line. 1 if the bar was crossed.

### `v_fair_one_in`

A view; its fields begin `vfo_`. **One row is** a fair chance of this game, as "one in" odds.
Its own key: (vfo_what, vfo_key). Reads: game, division, main_hit_chance, event. Rows: the four tables' fair chances,
one after another.

- `vfo_what` TEXT. VIEW, from game, division, main_hit_chance, event. Which kind of chance: any prize, division, main
  hits or event.
- `vfo_key` TEXT. VIEW, from the same four tables. Which one of that kind: ANY, a division's number, a count of main
  hits, or an event's identity.
- `vfo_fair_chance` REAL. VIEW, from the same four tables. The fair chance for one ticket at one draw. Unit: a chance.
- `vfo_fair_chance_FRACTION` TEXT. VIEW, from the same four tables. The same, exactly, as text p/q.
- `vfo_one_in` REAL. VIEW, from the same four tables. One over the chance: "one in" this many. Unit: draws.

### `v_results_version_unmatched`

A view; its fields begin `vru_`. **One row is** a forecast or score whose results version has no ledger line.
Its own key: (vru_record, vru_drw_number, vru_var_identity). Reads: forecast, scoring, results_version. Rows: the
forecasts and the scores whose version and digest have no ledger line; normally no row at all.

- `vru_record` TEXT. VIEW, from forecast, scoring. "forecast" or "score".
- `vru_drw_number` INTEGER. VIEW, from forecast, scoring. The draw.
- `vru_var_identity` TEXT. VIEW, from forecast, scoring. The variant.
- `vru_rsv_version` INTEGER. VIEW, from forecast, scoring. The results version the record names.
- `vru_results_sha256` TEXT. VIEW, from forecast, scoring. The digest it names; no ledger line has that pair.

### `v_dictionary_report`

A view; its fields begin `vdc_`. **One row is** the field report as a query: a field, with its table's own words.
Its own key: (vdc_table, vdc_field). Reads: dictionary, supplied_object. Rows: every row of the dictionary, with its
table's own words joined on.

- `vdc_table` TEXT. VIEW, from supplied_object. A supplied table or view.
- `vdc_table_type` TEXT. VIEW, from supplied_object. Table or view.
- `vdc_acronym` TEXT. VIEW, from supplied_object. The three letters its fields begin with.
- `vdc_one_row_is` TEXT. VIEW, from supplied_object. What one of its rows is.
- `vdc_position` INTEGER. VIEW, from dictionary. The field's place among its table's fields.
- `vdc_field` TEXT. VIEW, from dictionary. The field.
- `vdc_type` TEXT. VIEW, from dictionary. INTEGER, REAL or TEXT.
- `vdc_origin` TEXT. VIEW, from dictionary. IN, CALC, VIEW or LOADER.
- `vdc_source` TEXT. VIEW, from dictionary. The file and its exact heading or key.
- `vdc_meaning` TEXT. VIEW, from dictionary. What the field means.
- `vdc_unit` TEXT, may be empty (plain from the meaning). VIEW, from dictionary. Its unit.
- `vdc_null_means` TEXT, may be empty (it is never NULL, or plain from the meaning). VIEW, from dictionary. What NULL
  means in it.
- `vdc_report_words` TEXT, may be empty (not a report column, or no guide). VIEW, from dictionary. The reports' own
  guide words for a report column.
