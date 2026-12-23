# R-052 stage 3: the compact field report of the model sketch v0.3

Made by `exchange/CLAUDE_WEB_TOOLS/r052/make_field_report_v0_3.py` from `model_sketch_v0_3.sql`, the two games' own
files and `dictionary_seed_v0_3.py`: the structure is read back from SQLite, the words are the seed's. Read with paper
A v0.4, sections 4.4 (the fields easy to misread) and 5; the keys and references are drawn in
`exchange/Claude_R052_Stage_3_DMD_v0_3_20261223.md`, whose reference numbers (R01 ...) are used here.

**How a field is written:** its name and type; "key n of m" if it is part of the primary key; "may be empty" with what
empty means, or nothing if it never is; the rule it must satisfy; then its origin (IN copied, CALC worked out at the
build by reviewed code, LOADER set by the loader, VIEW derived), its source, and its meaning, with its unit where that
is not plain. The short names of sources are explained at the head of the seed. The two wide tables and the tall views
show one measure as the pattern (paper A, section 5.3, has the two patterns, a track's and a method's);
`map_report_headings_v0_3_output.txt` gives every real heading of every CSV and what becomes of it. A view's field
gives its stated logical type; its emptiness is said only where it can be empty.

## A. the build, the game and its fair reference

### `build` (bld, a table held to one row): this database's build: what it was built from; one row only

Primary key (bld_id).
References: R01 to `game` by (bld_gam_id); R02 to `draw` by (bld_last_drw_number).
Rules across its fields: `(bld_report_inventory_state = 'READ') = (bld_report_inventory_sha256 IS NOT NULL)`.

- `bld_id` INTEGER, key 1 of 1. LOADER, from -. Always 1: the table has one row. Must satisfy: bld_id = 1.
- `bld_gam_id` TEXT. LOADER, from the command. The game this database is of.
- `bld_tree_role` TEXT. LOADER, from ENVIRONMENT.ini. The role of the tree the build ran in. Must satisfy:
  bld_tree_role IN ('DEV', 'QA', 'PROD').
- `bld_tree_root` TEXT. LOADER, from ENVIRONMENT.ini. That tree's folder.
- `bld_pc` TEXT. LOADER, from the PC's name. The PC the build ran on.
- `bld_last_drw_number` INTEGER. LOADER, from ledger, last line. N: the last accepted draw this database holds.
- `bld_rsv_version` INTEGER. LOADER, from ledger, last line. The accepted results' version at the build: compared at
  opening.
- `bld_results_sha256` TEXT. LOADER, from results. SHA-256 of the results file as read: compared at opening. Must
  satisfy: length(bld_results_sha256) = 64.
- `bld_science_identity_sha256` TEXT. LOADER, from SI. SHA-256 of the science identity as read: compared at opening.
  Must satisfy: length(bld_science_identity_sha256) = 64.
- `bld_report_inventory_state` TEXT. LOADER, from INV. READ, ABSENT or UNREADABLE: whether the tree's report inventory
  could be read at the build. Without one, what is held, pending or asked is not known (the rep_ fields are NULL).
  Must satisfy: bld_report_inventory_state IN ('READ', 'ABSENT', 'UNREADABLE').
- `bld_report_inventory_sha256` TEXT, may be empty (no inventory could be read (it is absent, or unreadable)). LOADER,
  from INV. SHA-256 of the inventory as read: compared at opening. Must satisfy: length(bld_report_inventory_sha256) =
  64.
- `bld_engine_fingerprint` TEXT. LOADER, from research/code_identity. The engine's fingerprint at the build.
- `bld_reporting_fingerprint` TEXT. LOADER, from research/code_identity. The reporting part's fingerprint, whose code
  made the CALC values: compared at opening even when no CSV is loaded.
- `bld_definition_version` INTEGER. LOADER, from the SQL definition. The version of the definition this database was
  made from.
- `bld_loader_version` TEXT. LOADER, from the loader. The loader's own version.
- `bld_stamp` TEXT. LOADER, from the PC's clock. The stamp of the BUILD that made the data, yyyymmdd_hhmmssmmm, as in
  the built file's name: an identifier only; nothing is ordered by it. A copy saved later under a new name keeps this
  stamp. Must satisfy: length(bld_stamp) = 18.
- `bld_sqlite_version` TEXT. LOADER, from SQLite. The version of SQLite that built the file.
- `bld_database_fingerprint` TEXT. LOADER, from DB's supplied files. The fingerprint of the database software that
  ran: compared at opening. Must satisfy: length(bld_database_fingerprint) = 64.
- `bld_database_release` TEXT, may be empty (DEV). LOADER, from records/INSTALLED_DB.json. The release the database
  software came from.
- `bld_tree_release` TEXT, may be empty (DEV). LOADER, from records/INSTALLED.json. The release last applied to the
  tree: context.
- `bld_job_ending` TEXT. IN, from records/JOB_LOG.jsonl, latest entry. How the latest job that covered this game
  ended.
- `bld_report_only_failure` TEXT, may be empty (there was none). LOADER, from that entry. The loader's own note of a
  report-only failure set aside (choice 7).

### `game` (gam, a table): the game's definition, and what fair draws give; one row only

Primary key (gam_id).

- `gam_id` TEXT, key 1 of 1. IN, from GD. The game. Must satisfy: gam_id IN ('POWERBALL', 'OZLOTTO').
- `gam_profile_version` TEXT. IN, from GD. The profile's version: an identifier only.
- `gam_era_id` TEXT. IN, from GD. The era.
- `gam_first_drw_number` INTEGER. IN, from GD. The game's first draw of the era. Must satisfy: gam_first_drw_number >
  0.
- `gam_supplementary_count` INTEGER. IN, from GD. How many supplementary numbers a draw has (0 or 3). Must satisfy:
  gam_supplementary_count IN (0, 3).
- `gam_fair_any_prize` REAL. CALC, from laws. The fair chance of any prize for one ticket at one draw. Unit: a chance.
- `gam_fair_any_prize_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.
- `gam_fair_bits_a_draw` REAL. CALC, from laws. The bits of surprise fair draws give a draw (MR1's expectation). Unit:
  bits.

### `barrel` (bar, a table): a barrel that is drawn from

Primary key (bar_id).
Rules across its fields: `bar_low <= bar_high AND bar_drawn_count BETWEEN 1 AND bar_high - bar_low + 1`.

- `bar_id` TEXT, key 1 of 1. IN, from GD. The barrel. Must satisfy: bar_id IN ('MAIN', 'POWERBALL').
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

### `main_hit_chance` (mhc, a table): a count of main hits by one ticket, with its fair chance

Primary key (mhc_hits).

- `mhc_hits` INTEGER, key 1 of 1. CALC, from laws. A count of main hits by one ticket at one draw. Must satisfy:
  mhc_hits BETWEEN 0 AND 7.
- `mhc_fair_chance` REAL. CALC, from laws. Its fair chance. Unit: a chance.
- `mhc_fair_chance_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.

### `division` (dvn, a table): a prize division of this game

Primary key (dvn_number).

- `dvn_number` INTEGER, key 1 of 1. CALC, from evaluation/divisions. A prize division of this game. Must satisfy:
  dvn_number BETWEEN 1 AND 9.
- `dvn_fair_chance` REAL. CALC, from laws. Its fair chance for one ticket at one draw. Unit: a chance.
- `dvn_fair_chance_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.
- `dvn_fair_bits` REAL. CALC, from laws. Its bits of surprise. Unit: bits.

### `measure` (mea, a table): a measure of the reports

Primary key (mea_id); also unique: (mea_field_stem).

- `mea_id` TEXT, key 1 of 1. CALC, from registry. A measure, as the reports name it.
- `mea_level` TEXT. CALC, from registry. Whether it is of a track or of a whole method. Must satisfy: mea_level IN
  ('TRACK', 'METHOD').
- `mea_title` TEXT. CALC, from registry. Its title in the reports.
- `mea_is_tested` INTEGER. CALC, from registry. 1 if it has a test against luck (tails and Z); 0 if it is descriptive.
  Must satisfy: mea_is_tested IN (0, 1).
- `mea_is_approximate` INTEGER. CALC, from registry. 1 if its test is approximate: its eight tail fields are then
  empty by design. Must satisfy: mea_is_approximate IN (0, 1).
- `mea_field_stem` TEXT. LOADER, from the naming rule. Its part of a field's name.

### `sort` (srt, a table): a ranking (sort) of a measure

Primary key (srt_id); also unique: (srt_field_stem).
References: R03 to `measure` by (srt_mea_id).

- `srt_id` TEXT, key 1 of 1. CALC, from registry. A ranking (sort) of a measure, as the reports name it.
- `srt_mea_id` TEXT. CALC, from registry. The measure it ranks.
- `srt_title` TEXT. CALC, from registry. Its title.
- `srt_field_stem` TEXT. LOADER, from the naming rule. Its part of a field's name.

### `event` (evt, a table): a kind of success of the hit rates (MR16)

Primary key (evt_id).
References: R04 to `measure` by (evt_same_test_as_mea_id).

- `evt_id` TEXT, key 1 of 1. CALC, from registry. A kind of success of the hit rates (MR16).
- `evt_title` TEXT. CALC, from registry; HIT heading event_title, checked the same. Its title.
- `evt_same_test_as_mea_id` TEXT. CALC, from registry; HIT heading same_test_as, checked the same. The measure whose
  test this event's is.
- `evt_fair_rate` REAL. CALC, from laws. Its fair chance a draw. Unit: a chance.
- `evt_fair_rate_FRACTION` TEXT. CALC, from laws. The same, exactly, as text p/q.

## B. the accepted results

### `results_version` (rsv, a table): a line of the results ledger

Primary key (rsv_version); also unique: (rsv_version, rsv_master_sha256).

- `rsv_version` INTEGER, key 1 of 1. IN, from ledger: version. A version of the accepted results. Must satisfy:
  rsv_version >= 1.
- `rsv_action` TEXT. IN, from ledger: action. What made it.
- `rsv_master_sha256` TEXT. IN, from ledger: master_sha256. SHA-256 of the results file at that version. Must satisfy:
  length(rsv_master_sha256) = 64.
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
  earlier lines are evidence as found. Must satisfy: rsv_is_latest IN (0, 1).

### `draw` (drw, a table): a draw, from the game's first through N + 1

Primary key (drw_number).

- `drw_number` INTEGER, key 1 of 1. IN, from results; N + 1 by the loader. A draw: the only scientific time axis. Must
  satisfy: drw_number > 0.
- `drw_has_drawn_results` INTEGER. LOADER, from results against N. 1 through N; 0 for N + 1, which is pending (the
  owner's field). Must satisfy: drw_has_drawn_results IN (0, 1).

### `drawn_number` (dnm, a table): a number drawn at a draw, in its drawn order within its kind

Primary key (dnm_drw_number, dnm_role, dnm_drawn_order); also unique: (dnm_drw_number, dnm_bar_id, dnm_number).
References: R05 to `draw` by (dnm_drw_number); R06 to `barrel` by (dnm_bar_id).
Rules across its fields: `dnm_is_supplementary = (dnm_role = 'SUPPLEMENTARY')`; `dnm_is_powerball = (dnm_role =
'POWERBALL')`; `dnm_is_powerball = (dnm_bar_id = 'POWERBALL')`; `dnm_drawn_order <= CASE dnm_role WHEN 'MAIN' THEN 7
WHEN 'SUPPLEMENTARY' THEN 3 ELSE 1 END`.

- `dnm_drw_number` INTEGER, key 1 of 3. IN, from results. The draw.
- `dnm_role` TEXT, key 2 of 3. IN, from results. MAIN, POWERBALL or SUPPLEMENTARY. Must satisfy: dnm_role IN ('MAIN',
  'POWERBALL', 'SUPPLEMENTARY').
- `dnm_drawn_order` INTEGER, key 3 of 3. IN, from results. Its place in the published order of its own kind (the mains
  1 to 7; Oz Lotto's supplementaries 1 to 3; the Powerball 1), taken as the operator's drawn order by the owner's
  decision; not verified as physical order, and no order ACROSS the kinds is recorded. Must satisfy: dnm_drawn_order
  >= 1.
- `dnm_is_supplementary` INTEGER. LOADER, from the role. 1 for a supplementary number, else 0: the owner's flag; a
  CHECK ties it to the role. Must satisfy: dnm_is_supplementary IN (0, 1).
- `dnm_is_powerball` INTEGER. LOADER, from the role. 1 for the Powerball, else 0: the owner's flag; a CHECK ties it to
  the role. Must satisfy: dnm_is_powerball IN (0, 1).
- `dnm_bar_id` TEXT. LOADER, from the role. The barrel it came from: a supplementary comes from MAIN and is not a main
  hit.
- `dnm_number` INTEGER. IN, from results. The number drawn. Must satisfy: dnm_number > 0.

## C. the variants (active ones only)

### `variant` (var, a table): an active variant that supports this game

Primary key (var_identity); also unique: (var_family, var_name).
Rules across its fields: `var_identity = var_family || '/' || var_name`; `(var_established_drw_number IS NULL) =
(var_in_place_fingerprint IS NULL)`.

- `var_identity` TEXT, key 1 of 1. IN, from DECL. Family/variant: the same in every build and tree.
- `var_family` TEXT. IN, from DECL: family. The family.
- `var_name` TEXT. IN, from DECL: variant. The variant's name within its family.
- `var_title` TEXT. IN, from DECL: title. The one-line description.
- `var_description` TEXT. IN, from DECL: description. The longer description.
- `var_observation_view` TEXT. IN, from DECL: observation_view. Which view of earlier draws it is permitted.
- `var_fingerprint` TEXT. IN, from the software; FH, SH and SI checked the same. The fingerprint of this version's
  software. Must satisfy: length(var_fingerprint) = 64.
- `var_list_format` TEXT. IN, from FH: format; SH checked the same. The format of its two lists.
- `var_first_target_drw_number` INTEGER. IN, from FH: first_target; checked against SI and the declaration. F: the
  first draw it is due a forecast for.
- `var_established_drw_number` INTEGER, may be empty (not known: the file is absent, cannot be read, or names no draw
  for this game). IN, from IN_PLACE_SINCE: in_place_since_<this game>. E: the last draw the tree held for THIS game
  when this version was first used there; it differs between trees. The other game's E is in that game's database.
- `var_in_place_fingerprint` TEXT, may be empty (not known, as for E). IN, from IN_PLACE_SINCE: fingerprint. The
  fingerprint that file was written for; checked equal to var_fingerprint. Must satisfy:
  length(var_in_place_fingerprint) = 64.
- `var_counted_from_drw_number` INTEGER, may be empty (the identity records none). IN, from SI: counted_from. The draw
  it counts from in the prevailing OV-1 series, as the science identity records it; checked equal to E + 1 where E is
  known; a different draw from F.
- `var_last_target_drw_number` INTEGER, may be empty (none). IN, from SI: last_target; checked against the list. Its
  last TARGET line's draw.
- `var_last_scored_drw_number` INTEGER, may be empty (none). IN, from SI: last_scored; checked against the list. Its
  last scored draw.

### `variant_game` (vgm, a table): a game a variant's declaration supports, with its minimum

Primary key (vgm_var_identity, vgm_game).
References: R07 to `variant` by (vgm_var_identity).

- `vgm_var_identity` TEXT, key 1 of 2. IN, from DECL. The variant.
- `vgm_game` TEXT, key 2 of 2. IN, from DECL: games. A game its declaration supports (either game, whichever database
  this is). Must satisfy: vgm_game IN ('POWERBALL', 'OZLOTTO').
- `vgm_minimum_earlier_draws` INTEGER. IN, from DECL: minimum_earlier_draws. The earlier draws it needs in that game.
  Unit: draws. Must satisfy: vgm_minimum_earlier_draws >= 0.

## D. forecasts and what became of them

### `forecast` (fct, a table): a TARGET line: a variant's answer for a draw

Primary key (fct_drw_number, fct_var_identity).
References: R08 to `draw` by (fct_drw_number); R09 to `variant` by (fct_var_identity).
Rules across its fields: `(fct_status = 'FORECAST') = (fct_reason IS NULL)`.

- `fct_drw_number` INTEGER, key 1 of 2. IN, from T: target. The draw the forecast is for.
- `fct_var_identity` TEXT, key 2 of 2. IN, from T: family, variant. The variant.
- `fct_status` TEXT. IN, from T: status. FORECAST or NO_FORECAST. Must satisfy: fct_status IN ('FORECAST',
  'NO_FORECAST').
- `fct_reason` TEXT, may be empty (it is a FORECAST). IN, from T: reason. Why there is no forecast. Must satisfy:
  fct_reason IN ('INSUFFICIENT_HISTORY', 'METHOD_FAILED').
- `fct_failure_detail` TEXT, may be empty (no failure). IN, from TE: detail. The failure's own words, for
  METHOD_FAILED.
- `fct_view_digest` TEXT. IN, from T: permitted_view_digest. The digest of the earlier draws the method was shown.
  Must satisfy: length(fct_view_digest) = 64.
- `fct_content_digest` TEXT. IN, from the line: content_digest. The digest of the line's content; a score names it.
  Must satisfy: length(fct_content_digest) = 64.
- `fct_var_fingerprint` TEXT. IN, from T: configuration.variant_fingerprint. The software version that made it.
- `fct_seed` TEXT, may be empty (none: no method uses one today). IN, from T: seed. The seed.
- `fct_rsv_version` INTEGER. IN, from TE: results_version. The results version it was made from (a logical link to the
  ledger).
- `fct_results_sha256` TEXT. IN, from TE: results_sha256. That version's digest; version and digest link together.
- `fct_computed_role` TEXT. IN, from TE: computed_in.role. The role of the tree that computed it.
- `fct_computed_tree_root` TEXT. IN, from TE: computed_in.tree_root. That tree's folder.
- `fct_computed_pc` TEXT, may be empty (an older line that recorded none). IN, from TE: computed_in.pc. The PC.
- `fct_result_was_on_file` INTEGER. IN, from TE: target_result_on_file. The tree's bookkeeping when the line was
  written; it proves neither foreknowledge nor ignorance. Must satisfy: fct_result_was_on_file IN (0, 1).
- `fct_rerun_name` TEXT, may be empty (not written by a rerun: every line of today's job). IN, from TE: rerun. The
  name of a historical walk-forward rerun that wrote the line. The key is read by research/game_state.py; no program
  in the tree writes it today.

### `forecast_number` (fnm, a table): a number of a barrel in a FORECAST

Primary key (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number); also unique: (fnm_drw_number,
fnm_var_identity, fnm_bar_id, fnm_frozen_place).
References: R10 to `barrel` by (fnm_bar_id); R11 to `forecast` by (fnm_drw_number, fnm_var_identity).

- `fnm_drw_number` INTEGER, key 1 of 4. IN, from T. The draw.
- `fnm_var_identity` TEXT, key 2 of 4. IN, from T. The variant.
- `fnm_bar_id` TEXT, key 3 of 4. IN, from T: barrels. The barrel.
- `fnm_number` INTEGER, key 4 of 4. IN, from T: barrels.<barrel>.ranking. A number of that barrel.
- `fnm_forecast_score` REAL. IN, from T: barrels.<barrel>.scores. The method's own score of the number before the
  draw, in the method's own units: not comparable between variants.
- `fnm_frozen_place` INTEGER. IN, from T: barrels.<barrel>.ranking, its order. The number's place in the stored
  ranking, 1 the best; ties were broken once and are frozen. Unit: a place. Must satisfy: fnm_frozen_place >= 1.

### `ticket_number` (tkn, a table): a number of a TOP or a WORST ticket

Primary key (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position); also unique: (tkn_drw_number,
tkn_var_identity, tkn_bar_id, tkn_type, tkn_number).
References: R12 to `forecast_number` by (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_number).

- `tkn_drw_number` INTEGER, key 1 of 5. IN, from T. The draw.
- `tkn_var_identity` TEXT, key 2 of 5. IN, from T. The variant.
- `tkn_bar_id` TEXT, key 3 of 5. IN, from T. The barrel.
- `tkn_type` TEXT, key 4 of 5. IN, from T: top or worst. TOP or WORST. Must satisfy: tkn_type IN ('TOP', 'WORST').
- `tkn_position` INTEGER, key 5 of 5. IN, from T: its order in top or worst. The number's place in the ticket as
  recorded; WORST runs from the last place backwards. Must satisfy: tkn_position >= 1.
- `tkn_number` INTEGER. IN, from T: top, worst. The number.

### `scoring` (scg, a table): a SCORE line: a FORECAST scored against its draw

Primary key (scg_drw_number, scg_var_identity).
References: R13 to `forecast` by (scg_drw_number, scg_var_identity).

- `scg_drw_number` INTEGER, key 1 of 2. IN, from S: target. The draw.
- `scg_var_identity` TEXT, key 2 of 2. IN, from S. The variant.
- `scg_fct_content_digest` TEXT. IN, from S: forecast_content_digest. The digest of the forecast it scored: checked
  equal to the forecast's own, which is checked against a digest worked out afresh from the line's content.
- `scg_rsv_version` INTEGER. IN, from SE: results_version. The results version it was scored against.
- `scg_results_sha256` TEXT. IN, from SE: results_sha256. That version's digest.
- `scg_computed_role` TEXT. IN, from SE: computed_in.role. The role of the tree that scored it.
- `scg_computed_tree_root` TEXT. IN, from SE: computed_in.tree_root. That tree's folder.
- `scg_computed_pc` TEXT, may be empty (an older line that recorded none). IN, from SE: computed_in.pc. The PC.

### `ticket_result` (tkr, a table): a scored ticket: the owner's draw, method and type key

Primary key (tkr_drw_number, tkr_var_identity, tkr_type).
References: R14 to `scoring` by (tkr_drw_number, tkr_var_identity).

- `tkr_drw_number` INTEGER, key 1 of 3. IN, from S. The draw.
- `tkr_var_identity` TEXT, key 2 of 3. IN, from S. The variant.
- `tkr_type` TEXT, key 3 of 3. IN, from S: top or worst. TOP or WORST. Must satisfy: tkr_type IN ('TOP', 'WORST').
- `tkr_main_matches` INTEGER. IN, from S: matches.MAIN. The ticket's main numbers that were drawn. Unit: hits. Must
  satisfy: tkr_main_matches BETWEEN 0 AND 7.
- `tkr_powerball_matches` INTEGER, may be empty (the game is Oz Lotto). IN, from S: matches.POWERBALL. 1 if its
  Powerball was drawn. Unit: hits. Must satisfy: tkr_powerball_matches IN (0, 1).
- `tkr_supplementary_matches` INTEGER, may be empty (the game is Powerball). IN, from S: supplementary_matches. How
  many of its numbers were supplementaries. Unit: matches. Must satisfy: tkr_supplementary_matches BETWEEN 0 AND 3.
- `tkr_division` INTEGER. IN, from S: divisions. The prize division; 0 means scored, and no prize. Must satisfy:
  tkr_division BETWEEN 0 AND 9.

### `method_draw_figure` (mdf, a table): a variant's figures at a scored draw, for a barrel (choice 6)

Primary key (mdf_drw_number, mdf_var_identity, mdf_bar_id).
References: R15 to `barrel` by (mdf_bar_id); R16 to `scoring` by (mdf_drw_number, mdf_var_identity).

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

### `report_inventory` (rin, a table held to one row): what the tree's report inventory says; one row, or none

Primary key (rin_id).

- `rin_id` INTEGER, key 1 of 1. LOADER, from -. Always 1. Must satisfy: rin_id = 1.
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
  rin_is_complete IN (0, 1).

### `report_setting` (rst, a table): a report setting in force NOW: context, never history

Primary key (rst_name).

- `rst_name` TEXT, key 1 of 1. IN, from the effective report settings. A report setting in force NOW: context, never
  evidence of the past.
- `rst_value` TEXT. IN, from the effective report settings. Its value now.

### `report_endpoint` (rep, a table): a draw of this database, as an endpoint of ranking reports

Primary key (rep_drw_number).
References: R17 to `draw` by (rep_drw_number).
Rules across its fields: `(rep_is_held IS NULL) = (rep_is_pending IS NULL)`; `(rep_is_held IS NULL) =
(rep_workbook_was_asked IS NULL)`.

- `rep_drw_number` INTEGER, key 1 of 1. LOADER, from draw. A draw of this database, as an endpoint a ranking report
  could run to.
- `rep_is_eligible` INTEGER. LOADER, from reporting/report_job.scored_draws. 1 if a ranking report can run to this
  draw: some track of the report's population has a score for it and it lies below any results-not-current marker;
  else 0. Must satisfy: rep_is_eligible IN (0, 1).
- `rep_is_held` INTEGER, may be empty (no inventory could be read: not known). IN, from INV: held. 1 if the inventory
  holds reports for it, 0 if not. Must satisfy: rep_is_held IN (0, 1).
- `rep_is_pending` INTEGER, may be empty (no inventory could be read: not known). IN, from INV: pending. 1 if its
  reports must still be made, 0 if not. Must satisfy: rep_is_pending IN (0, 1).
- `rep_workbook_was_asked` INTEGER, may be empty (no inventory could be read: not known). IN, from INV:
  workbooks_asked. 1 if its workbook was asked for; it says nothing about a CSV. Must satisfy: rep_workbook_was_asked
  IN (0, 1).

### `report_coverage` (rcv, a table): such a draw and a kind of ranking CSV, whatever was kept

Primary key (rcv_drw_number, rcv_kind).
References: R18 to `report_endpoint` by (rcv_drw_number).
Rules across its fields: `(rcv_is_loaded = 1) = (rcv_reason IS NULL)`; `rcv_is_loaded = 0 OR (rcv_file_is_present = 1
AND rcv_is_current IS 1 AND rcv_is_valid IS 1)`.

- `rcv_drw_number` INTEGER, key 1 of 2. LOADER, from -. The draw.
- `rcv_kind` TEXT, key 2 of 2. LOADER, from -. TRACKS, METHODS or HIT_RATES. Must satisfy: rcv_kind IN ('TRACKS',
  'METHODS', 'HIT_RATES').
- `rcv_file_is_present` INTEGER. LOADER, from the reports folder. 1 if the CSV file is there. Must satisfy:
  rcv_file_is_present IN (0, 1).
- `rcv_is_current` INTEGER, may be empty (the evidence cannot say: no inventory, a draw the inventory does not hold,
  or a pending draw). LOADER, from the inventory, reporting/inventory.staleness. 1 current: the draw is held, not
  pending and not stale by the reviewed rule; 0 stale. Must satisfy: rcv_is_current IN (0, 1).
- `rcv_is_valid` INTEGER, may be empty (not examined). LOADER, from the loader's checks. 1 passed its checks, 0
  failed. Must satisfy: rcv_is_valid IN (0, 1).
- `rcv_is_loaded` INTEGER. LOADER, from -. 1 if its rows are in this database. Must satisfy: rcv_is_loaded IN (0, 1).
- `rcv_made_times_status` TEXT, may be empty (none). IN, from made_times.csv: status. The status that file gives it:
  it corroborates only.
- `rcv_file_tree_role` TEXT, may be empty (not loaded). IN, from the CSV: tree_role. The role the loaded file says it
  was made in.
- `rcv_reason` TEXT, may be empty (it is loaded). LOADER, from -. Why it is not loaded, in plain words.

### `track_ranking` (trr, a table): a track CSV's own facts: one row for each draw with it loaded

Primary key (trr_drw_number).
References: R19 to `draw` by (trr_drw_number).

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

### `track_result` (trk, a table): a track as reported through a draw: draw, method and type; WIDE

Primary key (trk_drw_number, trk_var_identity, trk_type).
References: R20 to `track_ranking` by (trk_drw_number); R21 to `variant` by (trk_var_identity).

- `trk_drw_number` INTEGER, key 1 of 3. IN, from TRK: draw. The draw the report runs through (not a draw the track
  forecast).
- `trk_var_identity` TEXT, key 2 of 3. IN, from TRK: line. The variant.
- `trk_type` TEXT, key 3 of 3. IN, from TRK: readout. TOP or WORST. Must satisfy: trk_type IN ('TOP', 'WORST').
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
- `trk_low_n` INTEGER. IN, from TRK: low_n. 1 if it has fewer than 30 scored draws. Must satisfy: trk_low_n IN (0, 1).
- `trk_main_hits` INTEGER. IN, from TRK: main_hits. Its main hits over its scored draws. Unit: hits.
- `trk_main_luck` REAL, may be empty (no scored draw). IN, from TRK: main_luck. What luck gives over the same draws.
  Unit: hits.
- `trk_last_ten` TEXT, may be empty (none ("-")). IN, from TRK: last_ten. Main hits at each of its latest ten scored
  draws, oldest first, one digit each: text, leading noughts kept.
- `trk_tags` TEXT, may be empty (none ("-")). IN, from TRK: tags. Its tags, joined as reported.
- `trk_MR7_MAIN_observed` REAL, may be empty (undefined). IN, from TRK: <measure>.observed. What the track did, in the
  measure's own unit.
- `trk_MR7_MAIN_expected` REAL, may be empty (undefined). IN, from TRK: <measure>.expected. What luck gives over the
  same draws.
- `trk_MR7_MAIN_kind` TEXT, may be empty (no test). IN, from TRK: <measure>.kind. How the two tails are known, in the
  report's own words (for example "exact" or "bracket").
- `trk_MR7_MAIN_P_up_low` REAL, may be empty (approximate measure, or unknown end). IN, from TRK: <measure>.P_up_low.
  P_up is the chance under fair draws of at least the observed total; this is its lower end. Unit: a chance.
- `trk_MR7_MAIN_P_up_high` REAL, may be empty (as above). IN, from TRK: <measure>.P_up_high. The upper end of that
  chance. Unit: a chance.
- `trk_MR7_MAIN_log_P_up_low` REAL, may be empty (as above). IN, from TRK: <measure>.log_P_up_low. Its natural
  logarithm, the value held.
- `trk_MR7_MAIN_log_P_up_high` REAL, may be empty (as above). IN, from TRK: <measure>.log_P_up_high. Likewise.
- `trk_MR7_MAIN_P_lo_low` REAL, may be empty (as above). IN, from TRK: <measure>.P_lo_low. P_lo is the chance under
  fair draws of at most the observed total; this is its lower end. Unit: a chance.
- `trk_MR7_MAIN_P_lo_high` REAL, may be empty (as above). IN, from TRK: <measure>.P_lo_high. The upper end of that
  chance. Unit: a chance.
- `trk_MR7_MAIN_log_P_lo_low` REAL, may be empty (as above). IN, from TRK: <measure>.log_P_lo_low. Its natural
  logarithm.
- `trk_MR7_MAIN_log_P_lo_high` REAL, may be empty (as above). IN, from TRK: <measure>.log_P_lo_high. Likewise.
- `trk_MR7_MAIN_excess_sigma_low` REAL, may be empty (as above; can be infinite). IN, from TRK:
  <measure>.excess_sigma_low. P_up as a one-sided normal sigma, lower end. Unit: sigmas.
- `trk_MR7_MAIN_excess_sigma_high` REAL, may be empty (as above). IN, from TRK: <measure>.excess_sigma_high. Its upper
  end. Unit: sigmas.
- `trk_MR7_MAIN_deficit_sigma_low` REAL, may be empty (as above). IN, from TRK: <measure>.deficit_sigma_low. P_lo as a
  one-sided normal sigma, lower end. Unit: sigmas.
- `trk_MR7_MAIN_deficit_sigma_high` REAL, may be empty (as above). IN, from TRK: <measure>.deficit_sigma_high. Its
  upper end. Unit: sigmas.
- `trk_MR7_MAIN_Z_low` REAL, may be empty (undefined). IN, from TRK: <measure>.Z_low. The signed Z, the excess sigma
  less the deficit sigma, lower end: positive is more than luck gives. Unit: sigmas.
- `trk_MR7_MAIN_Z_high` REAL, may be empty (undefined). IN, from TRK: <measure>.Z_high. Z, upper end. Unit: sigmas.
- `trk_RANKING_MR7_MAIN_Z` INTEGER, may be empty (unranked in that sort). IN, from TRK: <sort>.rank. Its competition
  rank (1, 1, 3) in that sort AS REPORTED, among the report's own population at that draw; gaps and ties are kept;
  never renumbered. Unit: a rank. Must satisfy: trk_RANKING_MR7_MAIN_Z >= 1.
- `trk_RANKTAGS_MR7_MAIN_Z` TEXT, may be empty (none ("-")). IN, from TRK: <sort>.tags. That sort's tags for it (for
  example "order not resolved"), joined as reported.
- `trk_RANKING_MR7_MAIN_RATE` INTEGER, may be empty (unranked in that sort). IN, from TRK: <sort>.rank. Likewise for
  another sort of the same measure. Unit: a rank. Must satisfy: trk_RANKING_MR7_MAIN_RATE >= 1.
- `trk_RANKTAGS_MR7_MAIN_RATE` TEXT, may be empty (none ("-")). IN, from TRK: <sort>.tags. Likewise.

### `method_ranking` (mtr, a table): a methods CSV's own facts: one row for each draw with it loaded

Primary key (mtr_drw_number).
References: R22 to `draw` by (mtr_drw_number).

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

### `method_result` (mth, a table): a whole method as reported through a draw; WIDE

Primary key (mth_drw_number, mth_var_identity).
References: R23 to `method_ranking` by (mth_drw_number); R24 to `variant` by (mth_var_identity).

- `mth_drw_number` INTEGER, key 1 of 2. IN, from MTH: draw. The draw the report runs through.
- `mth_var_identity` TEXT, key 2 of 2. IN, from MTH: line. The variant (the whole method: its ranking, not one
  ticket).
- `mth_scored` INTEGER. IN, from MTH: scored. Its scored draws through that draw. Unit: draws.
- `mth_MR10_MAIN_observed_a_draw` REAL, may be empty (no scored draw). IN, from MTH: <measure>.observed_a_draw. The
  method's figure a draw: for MR10 the mean gain (for MR5 the mean rank of the numbers drawn; for MR11 the mean of
  TOP's hits less WORST's).
- `mth_MR10_MAIN_expected_a_draw` REAL, may be empty (no scored draw). IN, from MTH: <measure>.expected_a_draw. Luck's
  figure a draw beside it (for MR10 worked from the method's own ties).
- `mth_MR10_MAIN_excess` REAL, may be empty (no scored draw). IN, from MTH: <measure>.excess. The TOTAL above luck in
  the favourable direction (a greater gain; for MR5 a LOWER rank or place; for MR11 more TOP wins): the second key of
  its Z sort. It is not the difference of the two per-draw figures.
- `mth_MR10_MAIN_kind` TEXT, may be empty (no figure). IN, from MTH: <measure>.kind. "exact", "bound" (only bounds of
  an exact tail are known) or "approximate" (MR5, MR10, MR10.BOTTOM: a normal figure, not calibrated).
- `mth_MR10_MAIN_P_up_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is
  known). IN, from MTH: <measure>.P_up_low. P_up is the chance under fair draws of a result at least as FAVOURABLE as
  the observed; this is its lower bound. Unit: a chance.
- `mth_MR10_MAIN_P_up_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is
  known). IN, from MTH: <measure>.P_up_high. The upper bound of P_up. Unit: a chance.
- `mth_MR10_MAIN_log_P_up_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is
  known). IN, from MTH: <measure>.log_P_up_low. The natural logarithm of P_up_low: the value the reports hold.
- `mth_MR10_MAIN_log_P_up_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound
  is known). IN, from MTH: <measure>.log_P_up_high. The natural logarithm of P_up_high.
- `mth_MR10_MAIN_P_lo_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is
  known). IN, from MTH: <measure>.P_lo_low. P_lo is the chance under fair draws of a result at least as UNFAVOURABLE
  as the observed; this is its lower bound. Unit: a chance.
- `mth_MR10_MAIN_P_lo_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is
  known). IN, from MTH: <measure>.P_lo_high. The upper bound of P_lo. Unit: a chance.
- `mth_MR10_MAIN_log_P_lo_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is
  known). IN, from MTH: <measure>.log_P_lo_low. The natural logarithm of P_lo_low.
- `mth_MR10_MAIN_log_P_lo_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound
  is known). IN, from MTH: <measure>.log_P_lo_high. The natural logarithm of P_lo_high.
- `mth_MR10_MAIN_Z_low` REAL, may be empty (undefined: Z_note says why). IN, from MTH: <measure>.Z_low. The signed Z,
  positive in the FAVOURABLE direction, or its lower bound (it can be -inf). For an approximate measure it is the
  normal figure, the total above luck over its fair spread, the same in both Z fields, and does not follow from the
  tail fields. Unit: sigmas.
- `mth_MR10_MAIN_Z_high` REAL, may be empty (undefined: Z_note says why). IN, from MTH: <measure>.Z_high. The upper
  bound of the signed Z (it can be inf); equal to Z_low for an exact or an approximate figure. Unit: sigmas.
- `mth_MR10_MAIN_Z_note` TEXT, may be empty (Z is defined). IN, from MTH: <measure>.Z_note. Why Z is undefined, where
  it is, in the report's own words (for example "no variance: every number was scored equally").
- `mth_RANKING_MR10_MAIN_Z` INTEGER, may be empty (unranked in that sort). IN, from MTH: <sort>.rank. Its rank in that
  sort as reported; never renumbered. Unit: a rank. Must satisfy: mth_RANKING_MR10_MAIN_Z >= 1.
- `mth_RANKTAGS_MR10_MAIN_Z` TEXT, may be empty (none ("-")). IN, from MTH: <sort>.tags. That sort's tags for it.

### `hit_rate` (hit, a table): a track's rate of an event through a draw; the hit-rate CSV, whole

Primary key (hit_drw_number, hit_var_identity, hit_type, hit_evt_id).
References: R25 to `draw` by (hit_drw_number); R26 to `variant` by (hit_var_identity); R27 to `event` by (hit_evt_id).
Rules across its fields: `(hit_successes IS NULL) = (hit_fair_rate IS NULL)`; `(hit_successes IS NULL) =
(hit_k_3_is_attainable IS NULL)`; `(hit_k_3_is_attainable IS 1) = (hit_k_3 IS NOT NULL)`; `(hit_k_3 IS NULL) =
(hit_needed_rate IS NULL) AND (hit_k_3 IS NULL) = (hit_needed_ratio IS NULL)`; `(hit_k_3 IS NULL) = (hit_power_1_5x IS
NULL) AND (hit_k_3 IS NULL) = (hit_power_2x IS NULL)`.

- `hit_drw_number` INTEGER, key 1 of 4. IN, from HIT: draw. The draw the report runs through.
- `hit_var_identity` TEXT, key 2 of 4. IN, from HIT: line. The variant.
- `hit_type` TEXT, key 3 of 4. IN, from HIT: readout. TOP or WORST. Must satisfy: hit_type IN ('TOP', 'WORST').
- `hit_evt_id` TEXT, key 4 of 4. IN, from HIT: event. The kind of success.
- `hit_scored` INTEGER. IN, from HIT: scored. The track's scored draws: the denominator; a track with none still has
  rows. Unit: draws.
- `hit_grid_tag` TEXT. IN, from HIT: grid_tag. The track's grid tag.
- `hit_low_n` INTEGER. IN, from HIT: low_n. 1 if the track has fewer than 30 scored draws. Must satisfy: hit_low_n IN
  (0, 1).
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
  Unit: a rank. Must satisfy: hit_RANKING_Z >= 1.
- `hit_RANKTAGS_Z` TEXT, may be empty (none ("-")). IN, from HIT: Z.tags. That sort's tags.
- `hit_k_3_is_attainable` INTEGER, may be empty (the track has no scored draw: all five are "-"). LOADER, from HIT:
  k_3 and the four cells after it. 1 if those five cells are numbers; 0 if all five say "not attainable at this n"
  (even k = n does not reach 3 sigma). Must satisfy: hit_k_3_is_attainable IN (0, 1).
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
  interval's lower end as reported. Unit: a rank. Must satisfy: hit_RANKING_interval_low >= 1.

## F. the two OV-1 series, whole and exact

### `ov1_series` (ovs, a table): an OV-1 series

Primary key (ovs_id).

- `ovs_id` TEXT, key 1 of 1. IN, from the file. EXPLORATORY or PREVAILING. Must satisfy: ovs_id IN ('EXPLORATORY',
  'PREVAILING').
- `ovs_kernel_version` TEXT. IN, from OVH: kernel_version. The kernel's version.
- `ovs_bar` TEXT. IN, from OVH: bar. The bar, as text exactly as supplied.

### `ov1_lambda` (ovd, a table): one of a series' six lambdas

Primary key (ovd_ovs_id, ovd_index).
References: R28 to `ov1_series` by (ovd_ovs_id).

- `ovd_ovs_id` TEXT, key 1 of 2. IN, from OVH. The series.
- `ovd_index` INTEGER, key 2 of 2. IN, from OVH: lambdas, its place. Which of the six lambdas. Must satisfy: ovd_index
  BETWEEN 1 AND 6.
- `ovd_lambda` REAL. LOADER, from ovd_lambda_FRACTION. The lambda as a number.
- `ovd_lambda_FRACTION` TEXT. IN, from OVH: lambdas. The lambda exactly as the header has it, as text p/q.

### `ov1_line` (ovl, a table): a draw of a series

Primary key (ovl_ovs_id, ovl_drw_number).
References: R29 to `ov1_series` by (ovl_ovs_id); R30 to `draw` by (ovl_drw_number).

- `ovl_ovs_id` TEXT, key 1 of 2. IN, from the file. The series.
- `ovl_drw_number` INTEGER, key 2 of 2. IN, from OVL: content.draw. The draw.
- `ovl_x` INTEGER. IN, from OVL: content.x. X for the draw in that series.
- `ovl_variance` REAL. LOADER, from ovl_variance_FRACTION. The variance as a number.
- `ovl_variance_FRACTION` TEXT. IN, from OVL: content.variance. The exact variance pair as stored, written p/q (0/1
  when it is nought).
- `ovl_factor_is_one` INTEGER. IN, from OVL: content.factor_is_one. 1 if the factor is exactly one. Must satisfy:
  ovl_factor_is_one IN (0, 1).
- `ovl_z_text` TEXT, may be empty (undefined, as supplied). IN, from OVL: content.z. Z exactly as supplied, as text.
- `ovl_score_lower_bound_text` TEXT. IN, from OVL: content.score_lower_bound. The lower bound, as text exactly as
  supplied.
- `ovl_crossed` INTEGER. IN, from OVL: content.crossed. 1 if the bar was crossed. Must satisfy: ovl_crossed IN (0, 1).
- `ovl_counted_before_result` INTEGER. IN, from OVL: audit.counted_before_result. Counted forecasts made before their
  result.
- `ovl_counted_after_result` INTEGER. IN, from OVL: audit.counted_after_result. Counted forecasts made after it.

### `ov1_log` (ovg, a table): a lambda's log-factor and running sum at a draw

Primary key (ovg_ovs_id, ovg_drw_number, ovg_ovd_index).
References: R31 to `ov1_line` by (ovg_ovs_id, ovg_drw_number); R32 to `ov1_lambda` by (ovg_ovs_id, ovg_ovd_index).

- `ovg_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovg_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovg_ovd_index` INTEGER, key 3 of 3. IN, from OVL: its place in the six. Which lambda.
- `ovg_log_factor_text` TEXT. IN, from OVL: content.log_factors. That lambda's log-factor, a large whole number as
  text.
- `ovg_running_log_text` TEXT. IN, from OVL: content.running_logs. Its running sum, likewise as text.

### `ov1_weight` (ovw, a table): a main number's weight at a draw

Primary key (ovw_ovs_id, ovw_drw_number, ovw_number).
References: R33 to `ov1_line` by (ovw_ovs_id, ovw_drw_number).

- `ovw_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovw_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovw_number` INTEGER, key 3 of 3. IN, from OVL: content.weights, its place. A number of the main barrel.
- `ovw_weight` INTEGER. IN, from OVL: content.weights. Its weight.

### `ov1_member` (ovm, a table): a member of a draw's cohort, as stored

Primary key (ovm_ovs_id, ovm_drw_number, ovm_variant_identity).
References: R34 to `ov1_line` by (ovm_ovs_id, ovm_drw_number).

- `ovm_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovm_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovm_variant_identity` TEXT, key 3 of 3. IN, from OVL: content.cohort.variant. A member of the cohort AS STORED: it
  can name a variant since retired, which has no other row here (the owner's express exception).
- `ovm_state` TEXT. IN, from OVL: content.cohort.state. Its state in the cohort.
- `ovm_reason` TEXT, may be empty (it has none). IN, from OVL: content.cohort.reason. The reason for that state.

### `ov1_computed_in` (ovc, a table): an audit count of counted forecasts by tree role

Primary key (ovc_ovs_id, ovc_drw_number, ovc_role).
References: R35 to `ov1_line` by (ovc_ovs_id, ovc_drw_number).

- `ovc_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovc_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovc_role` TEXT, key 3 of 3. IN, from OVL: audit.computed_in. A tree role.
- `ovc_count` INTEGER. IN, from OVL: audit.computed_in. Counted forecasts computed in that role.

## G. tracing, and the dictionary

### `source_file` (sfl, a table): a file the build read

Primary key (sfl_path).
References: R36 to `variant` by (sfl_var_identity); R37 to `draw` by (sfl_drw_number).

- `sfl_path` TEXT, key 1 of 1. LOADER, from the tree. A file the build read, from the tree's folder; never a file of
  an omitted variant.
- `sfl_kind` TEXT. LOADER, from -. What kind of file it is.
- `sfl_size` INTEGER. LOADER, from the file. Its size in bytes as read. Unit: bytes.
- `sfl_sha256` TEXT, may be empty (not hashed). LOADER, from the file. Its SHA-256 as read; checked against SI where
  SI records one. Must satisfy: length(sfl_sha256) = 64.
- `sfl_var_identity` TEXT, may be empty (it belongs to no one variant). LOADER, from -. The variant it belongs to.
- `sfl_drw_number` INTEGER, may be empty (it is of no one draw). LOADER, from -. The draw it is of.

### `supplied_object` (sob, a table): an object the build made; all else in the file is the owner's

Primary key (sob_name).
Rules across its fields: `(sob_type IN ('table', 'view')) = (sob_acronym IS NOT NULL)`; `(sob_acronym IS NULL) =
(sob_description IS NULL)`.

- `sob_name` TEXT, key 1 of 1. LOADER, from sqlite_master, before the build's final checks. An object the build made.
- `sob_type` TEXT. LOADER, from the same. Table, index, view or trigger. Must satisfy: sob_type IN ('table', 'index',
  'view', 'trigger').
- `sob_acronym` TEXT, may be empty (an index or a trigger). LOADER, from the dictionary's source. The three letters
  every field of that table or view begins with.
- `sob_description` TEXT, may be empty (an index or a trigger). LOADER, from the dictionary's source. What one row of
  that table or view is.

### `dictionary` (dic, a table): a field of a supplied table or view: the field report, as rows

Primary key (dic_table, dic_field); also unique: (dic_table, dic_position).
References: R38 to `supplied_object` by (dic_table).

- `dic_table` TEXT, key 1 of 2. LOADER, from the definition. A supplied table or view.
- `dic_field` TEXT, key 2 of 2. LOADER, from the definition. One of its fields.
- `dic_position` INTEGER. LOADER, from the definition. The field's place among its table's fields. Must satisfy:
  dic_position >= 1.
- `dic_type` TEXT. LOADER, from the definition; for a view's field the dictionary's source. INTEGER, REAL or TEXT.
  Must satisfy: dic_type IN ('INTEGER', 'REAL', 'TEXT').
- `dic_meaning` TEXT. LOADER, from the dictionary's source. What the field means.
- `dic_unit` TEXT, may be empty (plain from the meaning). LOADER, from the dictionary's source. Its unit.
- `dic_null_means` TEXT, may be empty (it is never NULL, or plain from the meaning). LOADER, from the dictionary's
  source. What NULL means in it.
- `dic_origin` TEXT. LOADER, from the dictionary's source. IN, CALC, VIEW or LOADER. Must satisfy: dic_origin IN
  ('IN', 'CALC', 'VIEW', 'LOADER').
- `dic_source` TEXT. LOADER, from the dictionary's source. The file and its exact heading or key.
- `dic_report_words` TEXT, may be empty (the tree has no guide, or the field is not a report column). IN, from the
  reports' column guide. The guide's own words for a report column, as they are.

## H. supplied views (each derived; none stores)

### `v_draw_sorted` (vds, a view): a main number of a draw, in rising order, as a score line has them

Logical key (vds_drw_number, vds_sorted_place). Reads: drawn_number. Rows: the main numbers only, numbered in rising
order within a draw.

- `vds_drw_number` INTEGER. VIEW, from drawn_number. The draw.
- `vds_sorted_place` INTEGER. VIEW, from drawn_number. The number's place among the mains in rising order, as a score
  line has them.
- `vds_number` INTEGER. VIEW, from drawn_number. The number.

### `v_target_coverage` (vtc, a view): every variant at every draw: what is there, and what should be

Logical key (vtc_drw_number, vtc_var_identity). Reads: variant, draw, forecast, scoring. Rows: EVERY pair of an
included variant and a draw (a cross join), with its forecast and its scoring joined on where they exist; nothing is
left out, so the row count is variants times draws.

- `vtc_drw_number` INTEGER. VIEW, from draw. The draw.
- `vtc_var_identity` TEXT. VIEW, from variant. The variant.
- `vtc_state` TEXT. VIEW, from forecast, scoring. What there is for it: not yet due; scored; NO_FORECAST and its
  reason; pending; a hole; a contradiction. Never NULL.

### `v_forecast_number_hit` (vfh, a view): every number of every FORECAST, and what the draw made of it

Logical key (vfh_drw_number, vfh_var_identity, vfh_bar_id, vfh_number). Reads: forecast_number, draw, drawn_number.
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

### `v_ticket_number_hit` (vth, a view): a number of a TOP or WORST ticket, in its order, and its hit

Logical key (vth_drw_number, vth_var_identity, vth_bar_id, vth_type, vth_position). Reads: ticket_number,
v_forecast_number_hit. Rows: every number of every ticket, in its order.

- `vth_drw_number` INTEGER. VIEW, from ticket_number. The draw.
- `vth_var_identity` TEXT. VIEW, from ticket_number. The variant.
- `vth_bar_id` TEXT. VIEW, from ticket_number. The barrel.
- `vth_type` TEXT. VIEW, from ticket_number. TOP or WORST.
- `vth_position` INTEGER. VIEW, from ticket_number. The number's place in the ticket.
- `vth_number` INTEGER. VIEW, from ticket_number. The number.
- `vth_was_drawn` INTEGER, may be empty (pending: not known). VIEW, from v_forecast_number_hit. 1 if drawn in its own
  barrel, 0 if not.
- `vth_supplementary_drawn_order` INTEGER, may be empty (pending: not known). VIEW, from v_forecast_number_hit. Which
  supplementary it was; 0 if none.

### `v_forecast_number_rank` (vfr, a view): a number of a FORECAST with its mid-rank among tied scores

Logical key (vfr_drw_number, vfr_var_identity, vfr_bar_id, vfr_number). Reads: forecast_number. Rows: every number of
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

### `v_track_division_running` (vdr, a view): a track at one of its scored draws, and a division: wins SO FAR

Logical key (vdr_var_identity, vdr_type, vdr_drw_number, vdr_dvn_number). Reads: ticket_result, division. Rows: every
scored ticket crossed with every division of the game, counted in draw order within the track: each row counts that
draw and earlier ones, never later.

- `vdr_var_identity` TEXT. VIEW, from ticket_result. The variant.
- `vdr_type` TEXT. VIEW, from ticket_result. TOP or WORST.
- `vdr_drw_number` INTEGER. VIEW, from ticket_result. One of the track's own scored draws: the two counts run through
  it and no later draw.
- `vdr_dvn_number` INTEGER. VIEW, from division. A prize division of this game (1 to 9 in Powerball, 1 to 7 in Oz
  Lotto).
- `vdr_scored_so_far` INTEGER. VIEW, from ticket_result. The track's scored draws up to and including this one: its
  chances to win. Unit: draws.
- `vdr_wins_so_far` INTEGER. VIEW, from ticket_result. How often it won that division at those draws. 0 is a real
  nought; a track with no scored draw has no row at all. Unit: draws.

### `v_track_running` (vtr, a view): a track at one of its scored draws: its hits so far, less luck

Logical key (vtr_var_identity, vtr_type, vtr_drw_number). Reads: ticket_result, barrel. Rows: every scored ticket,
added up in draw order within its track.

- `vtr_var_identity` TEXT. VIEW, from ticket_result. The variant.
- `vtr_type` TEXT. VIEW, from ticket_result. TOP or WORST.
- `vtr_drw_number` INTEGER. VIEW, from ticket_result. One of the track's own scored draws.
- `vtr_main_matches` INTEGER. VIEW, from ticket_result. The ticket's main hits at this draw. Unit: hits.
- `vtr_scored_so_far` INTEGER. VIEW, from ticket_result. Its scored draws up to and including this one. Unit: draws.
- `vtr_main_hits_so_far` INTEGER. VIEW, from ticket_result. Its main hits over those draws. Unit: hits.
- `vtr_main_above_luck_so_far` REAL. VIEW, from ticket_result, barrel. Its main hits so far less luck's expectation of
  them: the quantity the Draw detail sheet charts, here added up in floating point. Unit: hits.
- `vtr_powerball_above_luck_so_far` REAL, may be empty (the game is Oz Lotto). VIEW, from ticket_result, barrel. The
  same for the Powerball barrel. Unit: hits.

### `v_track_measure` (vtm, a view): a track, a draw and a measure: the tall form of the values

Logical key (vtm_drw_number, vtm_var_identity, vtm_type, vtm_mea_id). Reads: track_result. Rows: one row of the wide
table for each tested measure (a UNION ALL, made by the tool that makes the wide table): rows are the wide rows times
the tested measures.

- `vtm_drw_number` INTEGER. VIEW, from track_result. The draw the report runs through.
- `vtm_var_identity` TEXT. VIEW, from track_result. The variant.
- `vtm_type` TEXT. VIEW, from track_result. TOP or WORST.
- `vtm_mea_id` TEXT. VIEW, from track_result, by field name. The measure, as a value: joins to measure.
- `vtm_observed` REAL, may be empty (no scored draw). VIEW, from track_result. That measure's observed total over the
  track's scored draws.
- `vtm_expected` REAL, may be empty (no scored draw). VIEW, from track_result. Fair draws' expectation of that total.
- `vtm_kind` TEXT, may be empty (no scored draw). VIEW, from track_result. How the two tails are known: "exact",
  "bracket" or "bound".
- `vtm_P_up_low` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. P_up is the chance under fair draws of at least the observed total;
  this is its lower bound. Unit: a chance.
- `vtm_P_up_high` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. The upper bound of P_up. Unit: a chance.
- `vtm_log_P_up_low` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. The natural logarithm of P_up_low: the value the reports hold.
- `vtm_log_P_up_high` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. The natural logarithm of P_up_high.
- `vtm_P_lo_low` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. P_lo is the chance under fair draws of at most the observed total;
  this is its lower bound. Unit: a chance.
- `vtm_P_lo_high` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. The upper bound of P_lo. Unit: a chance.
- `vtm_log_P_lo_low` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. The natural logarithm of P_lo_low.
- `vtm_log_P_lo_high` REAL, may be empty (only an upper bound is known, or the chance is too small for a number (its
  logarithm holds it)). VIEW, from track_result. The natural logarithm of P_lo_high.
- `vtm_excess_sigma_low` REAL, may be empty (no scored draw). VIEW, from track_result. The excess sigma, P_up as a
  one-sided normal sigma: its lower bound. Unit: sigmas.
- `vtm_excess_sigma_high` REAL, may be empty (no scored draw). VIEW, from track_result. The upper bound of the excess
  sigma; it can be inf. Unit: sigmas.
- `vtm_deficit_sigma_low` REAL, may be empty (no scored draw). VIEW, from track_result. The deficit sigma, P_lo as a
  one-sided normal sigma: its lower bound. Unit: sigmas.
- `vtm_deficit_sigma_high` REAL, may be empty (no scored draw). VIEW, from track_result. The upper bound of the
  deficit sigma; it can be inf. Unit: sigmas.
- `vtm_Z_low` REAL, may be empty (undefined). VIEW, from track_result. The signed Z, lower bound: positive is better
  than luck usually allows; it can be -inf. Unit: sigmas.
- `vtm_Z_high` REAL, may be empty (undefined). VIEW, from track_result. The signed Z, upper bound; it can be inf.
  Unit: sigmas.

### `v_track_rank` (vtk, a view): a track, a draw and a SORT: its reported rank and tags

Logical key (vtk_drw_number, vtk_var_identity, vtk_type, vtk_srt_id). Reads: track_result. Rows: one row of the wide
table for each SORT: a measure with three sorts gives three rows, which is why ranks are kept out of v_track_measure.

- `vtk_drw_number` INTEGER. VIEW, from track_result. The draw the report runs through.
- `vtk_var_identity` TEXT. VIEW, from track_result. The variant.
- `vtk_type` TEXT. VIEW, from track_result. TOP or WORST.
- `vtk_srt_id` TEXT. VIEW, from track_result, by field name. The SORT, as a value: joins to sort. A measure can have
  several (MR7.MAIN has three), which is why ranks are apart from the views of values.
- `vtk_rank` INTEGER, may be empty (unranked in that sort). VIEW, from track_result. The competition rank (1, 1, 3) in
  that sort AS REPORTED, among the report's own population at that draw; gaps and ties kept; never renumbered. Unit: a
  rank.
- `vtk_tags` TEXT, may be empty (none ("-")). VIEW, from track_result. That sort's tags for it, as reported.

### `v_method_measure` (vmm, a view): a whole method, a draw and a measure: the tall form of the values

Logical key (vmm_drw_number, vmm_var_identity, vmm_mea_id). Reads: method_result. Rows: one row of the wide table for
each method measure.

- `vmm_drw_number` INTEGER. VIEW, from method_result. The draw the report runs through.
- `vmm_var_identity` TEXT. VIEW, from method_result. The variant.
- `vmm_mea_id` TEXT. VIEW, from method_result, by field name. The measure, as a value: joins to measure.
- `vmm_observed_a_draw` REAL, may be empty (no scored draw). VIEW, from method_result. As the wide field: the method's
  figure a draw: for MR10 the mean gain (for MR5 the mean rank of the numbers drawn; for MR11 the mean of TOP's hits
  less WORST's).
- `vmm_expected_a_draw` REAL, may be empty (no scored draw). VIEW, from method_result. As the wide field: luck's
  figure a draw beside it (for MR10 worked from the method's own ties).
- `vmm_excess` REAL, may be empty (no scored draw). VIEW, from method_result. As the wide field: the TOTAL above luck
  in the favourable direction (a greater gain; for MR5 a LOWER rank or place; for MR11 more TOP wins): the second key
  of its Z sort. It is not the difference of the two per-draw figures.
- `vmm_kind` TEXT, may be empty (no figure). VIEW, from method_result. As the wide field: "exact", "bound" (only
  bounds of an exact tail are known) or "approximate" (MR5, MR10, MR10.BOTTOM: a normal figure, not calibrated).
- `vmm_P_up_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known). VIEW,
  from method_result. P_up is the chance under fair draws of a result at least as FAVOURABLE as the observed; this is
  its lower bound. Unit: a chance.
- `vmm_P_up_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known).
  VIEW, from method_result. The upper bound of P_up. Unit: a chance.
- `vmm_log_P_up_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known).
  VIEW, from method_result. The natural logarithm of P_up_low: the value the reports hold.
- `vmm_log_P_up_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known).
  VIEW, from method_result. The natural logarithm of P_up_high.
- `vmm_P_lo_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known). VIEW,
  from method_result. P_lo is the chance under fair draws of a result at least as UNFAVOURABLE as the observed; this
  is its lower bound. Unit: a chance.
- `vmm_P_lo_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known).
  VIEW, from method_result. The upper bound of P_lo. Unit: a chance.
- `vmm_log_P_lo_low` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known).
  VIEW, from method_result. The natural logarithm of P_lo_low.
- `vmm_log_P_lo_high` REAL, may be empty (an approximate measure (empty by design), or only an upper bound is known).
  VIEW, from method_result. The natural logarithm of P_lo_high.
- `vmm_Z_low` REAL, may be empty (undefined). VIEW, from method_result. The signed Z, lower bound: positive is in the
  favourable direction; it can be -inf. Unit: sigmas.
- `vmm_Z_high` REAL, may be empty (undefined). VIEW, from method_result. The signed Z, upper bound; it can be inf.
  Unit: sigmas.
- `vmm_Z_note` TEXT, may be empty (Z is defined). VIEW, from method_result. Why Z is undefined, where it is.

### `v_method_rank` (vmk, a view): a whole method, a draw and a SORT: its reported rank and tags

Logical key (vmk_drw_number, vmk_var_identity, vmk_srt_id). Reads: method_result. Rows: one row of the wide table for
each method sort.

- `vmk_drw_number` INTEGER. VIEW, from method_result. The draw the report runs through.
- `vmk_var_identity` TEXT. VIEW, from method_result. The variant.
- `vmk_srt_id` TEXT. VIEW, from method_result, by field name. The SORT, as a value: joins to sort. A measure can have
  several (MR7.MAIN has three), which is why ranks are apart from the views of values.
- `vmk_rank` INTEGER, may be empty (unranked in that sort). VIEW, from method_result. The competition rank (1, 1, 3)
  in that sort AS REPORTED, among the report's own population at that draw; gaps and ties kept; never renumbered.
  Unit: a rank.
- `vmk_tags` TEXT, may be empty (none ("-")). VIEW, from method_result. That sort's tags for it, as reported.

### `v_at_a_glance_counts` (vag, a view): a track through a draw: how many of its tests stand at 2 or beyond

Logical key (vag_drw_number, vag_var_identity, vag_type). Reads: v_track_measure, measure. Rows: the tall view's rows
of TESTED measures, grouped to one row a track and draw.

- `vag_drw_number` INTEGER. VIEW, from v_track_measure. The draw the report runs through.
- `vag_var_identity` TEXT. VIEW, from v_track_measure. The variant.
- `vag_type` TEXT. VIEW, from v_track_measure. TOP or WORST.
- `vag_tests_with_z` INTEGER. VIEW, from v_track_measure, measure. How many of the track's TESTED measures have a Z at
  that draw, each measure once. Unit: tests.
- `vag_tests_at_plus_2` INTEGER. VIEW, from v_track_measure, measure. Those at +2 or beyond by the conservative end
  (Z_low at least 2), as the workbook's At a glance sheet counts them; an interval straddling nought counts in
  neither. Unit: tests.
- `vag_tests_at_minus_2` INTEGER. VIEW, from v_track_measure, measure. Those at -2 or beyond by the conservative end
  (Z_high at most -2). Unit: tests.

### `v_ov1_line_numeric` (von, a view): a draw of a series, with its exact texts read as numbers

Logical key (von_ovs_id, von_drw_number). Reads: ov1_line. Rows: every line of both series.

- `von_ovs_id` TEXT. VIEW, from ov1_line. The series.
- `von_drw_number` INTEGER. VIEW, from ov1_line. The draw.
- `von_x` INTEGER. VIEW, from ov1_line. X for the draw in that series.
- `von_variance` REAL. VIEW, from ov1_line. The variance as a number.
- `von_z` REAL, may be empty (undefined, as supplied). VIEW, from ov1_line: ovl_z_text. Z read as a number: a reading;
  the text is the authority.
- `von_score_lower_bound` REAL. VIEW, from ov1_line: ovl_score_lower_bound_text. The lower bound read as a number: a
  reading; the text is the authority.
- `von_crossed` INTEGER. VIEW, from ov1_line. 1 if the bar was crossed.

### `v_fair_one_in` (vfo, a view): a fair chance of this game, as "one in" odds

Logical key (vfo_what, vfo_key). Reads: game, division, main_hit_chance, event. Rows: the four tables' fair chances,
one after another.

- `vfo_what` TEXT. VIEW, from game, division, main_hit_chance, event. Which kind of chance: any prize, division, main
  hits or event.
- `vfo_key` TEXT. VIEW, from the same four tables. Which one of that kind: ANY, a division's number, a count of main
  hits, or an event's identity.
- `vfo_fair_chance` REAL. VIEW, from the same four tables. The fair chance for one ticket at one draw. Unit: a chance.
- `vfo_fair_chance_FRACTION` TEXT. VIEW, from the same four tables. The same, exactly, as text p/q.
- `vfo_one_in` REAL. VIEW, from the same four tables. One over the chance: "one in" this many. Unit: draws.

### `v_results_version_unmatched` (vru, a view): a forecast or score whose results version has no ledger line

Logical key (vru_record, vru_drw_number, vru_var_identity). Reads: forecast, scoring, results_version. Rows: the
forecasts and the scores whose version and digest have no ledger line; normally no row at all.

- `vru_record` TEXT. VIEW, from forecast, scoring. "forecast" or "score".
- `vru_drw_number` INTEGER. VIEW, from forecast, scoring. The draw.
- `vru_var_identity` TEXT. VIEW, from forecast, scoring. The variant.
- `vru_rsv_version` INTEGER. VIEW, from forecast, scoring. The results version the record names.
- `vru_results_sha256` TEXT. VIEW, from forecast, scoring. The digest it names; no ledger line has that pair.

### `v_dictionary_report` (vdc, a view): the field report as a query: a field, with its table's own words

Logical key (vdc_table, vdc_field). Reads: dictionary, supplied_object. Rows: every dictionary row with its table's
own words joined on.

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

### `v_draw_wide` (vdw, a view): a draw on one row, its numbers as drawn

Logical key (vdw_drw_number). Reads: draw, drawn_number. Rows: every draw, pending ones too, with its numbers gathered
onto the one row.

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
- `vdw_powerball_ball` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The Powerball (in
  Powerball's database only).
- `vdw_as_drawn_supp_ball_1` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The supplementary
  number drawn first (in Oz Lotto's database only).
- `vdw_as_drawn_supp_ball_2` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The second
  supplementary (Oz Lotto only).
- `vdw_as_drawn_supp_ball_3` INTEGER, may be empty (the draw is pending). VIEW, from drawn_number. The third
  supplementary (Oz Lotto only).

END.
