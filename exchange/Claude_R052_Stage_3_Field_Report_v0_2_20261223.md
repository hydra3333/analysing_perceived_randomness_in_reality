# R-052 stage 3: the compact field report of the model sketch v0.2

Made by `exchange/CLAUDE_WEB_TOOLS/r052/make_field_report_v0_2.py` from `model_sketch_v0_2.sql` and
`dictionary_seed_v0_2.py`: the structure is read back from SQLite, the words are the seed's. Read with paper A v0.3,
sections 4.4 (the fields easy to misread) and 5; the keys and references are drawn in
`exchange/Claude_R052_Stage_3_DMD_v0_2_20261223.md`, whose reference numbers (R01 ...) are used here.

**How a field is written:** its name and type; "key n of m" if it is part of the primary key; "may be empty" with what
empty means, or nothing if it never is; the rule it must satisfy; then its origin (IN copied, CALC worked out at the
build by reviewed code, LOADER set by the loader, VIEW derived), its source, and its meaning, with its unit where that
is not plain. The short names of sources are explained at the head of the seed. The two wide tables show one measure
as the pattern: every measure has the same parts, and `list_report_headings_output.txt` lists every real heading with
the field it becomes.

## A. the build, the game and its fair reference

### `build` (bld, a table): one row: what this database was built from

Primary key (bld_id).
References: R01 to `game` by (bld_gam_id); R02 to `draw` by (bld_last_drw_number).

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
- `bld_report_inventory_sha256` TEXT, may be empty (the tree has none). LOADER, from INV. SHA-256 of the inventory as
  read: compared at opening. Must satisfy: length(bld_report_inventory_sha256) = 64.
- `bld_engine_fingerprint` TEXT. LOADER, from research/code_identity. The engine's fingerprint at the build.
- `bld_reporting_fingerprint` TEXT. LOADER, from research/code_identity. The reporting part's fingerprint, whose code
  made the CALC values: compared at opening even when no CSV is loaded.
- `bld_definition_version` INTEGER. LOADER, from the SQL definition. The version of the definition this database was
  made from.
- `bld_loader_version` TEXT. LOADER, from the loader. The loader's own version.
- `bld_stamp` TEXT. LOADER, from the PC's clock. The build's stamp, yyyymmdd_hhmmssmmm, as in the file's name: an
  identifier only; nothing is ordered by it. Must satisfy: length(bld_stamp) = 18.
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

### `game` (gam, a table): one row: the game's definition, and what fair draws give

Primary key (gam_id).

- `gam_id` TEXT, key 1 of 1. IN, from GD. The game. Must satisfy: gam_id IN ('POWERBALL', 'OZLOTTO').
- `gam_profile_version` TEXT. IN, from GD. The profile's version: an identifier only.
- `gam_era_id` TEXT. IN, from GD. The era.
- `gam_first_drw_number` INTEGER. IN, from GD. The game's first draw of the era. Must satisfy: gam_first_drw_number >
  0.
- `gam_supplementary_count` INTEGER. IN, from GD. How many supplementary numbers a draw has (0 or 3). Must satisfy:
  gam_supplementary_count IN (0, 3).
- `gam_fair_any_prize_exact` TEXT. CALC, from laws. The fair chance of any prize for one ticket at one draw, as p/q.
- `gam_fair_any_prize` REAL. CALC, from laws. The same as a number. Unit: a chance.
- `gam_fair_bits_a_draw` REAL. CALC, from laws. The bits of surprise fair draws give a draw (MR1's expectation). Unit:
  bits.

### `barrel` (bar, a table): one row for each barrel drawn from

Primary key (bar_id).

- `bar_id` TEXT, key 1 of 1. IN, from GD. The barrel. Must satisfy: bar_id IN ('MAIN', 'POWERBALL').
- `bar_low` INTEGER. IN, from GD. Its lowest number.
- `bar_high` INTEGER. IN, from GD. Its highest number.
- `bar_drawn_count` INTEGER. IN, from GD. How many numbers are drawn from it.
- `bar_fair_hits_a_draw_exact` TEXT. CALC, from laws. Luck's hits a draw for one ticket in this barrel, as p/q.
- `bar_fair_hits_a_draw` REAL. CALC, from laws. The same as a number. Unit: hits a draw.
- `bar_fair_mean_rank` REAL. CALC, from laws. Luck's mean rank of a drawn number, (S + 1) / 2 (MR5, MR5.FROZEN). Unit:
  a rank.
- `bar_fair_top_wins_exact` TEXT. CALC, from method_reports.pair_chances_of. MR11: the fair chance a draw that TOP has
  more hits than WORST, as p/q.
- `bar_fair_top_wins` REAL. CALC, from the same. The same as a number. Unit: a chance.
- `bar_fair_worst_wins_exact` TEXT. CALC, from the same. MR11: the fair chance a draw that WORST has more hits, as
  p/q.
- `bar_fair_worst_wins` REAL. CALC, from the same. The same as a number. Unit: a chance.
- `bar_fair_tie_exact` TEXT. CALC, from the same. MR11: the fair chance a draw of a tie, as p/q.
- `bar_fair_tie` REAL. CALC, from the same. The same as a number. Unit: a chance.

### `main_hit_chance` (mhc, a table): the fair chance of each count of main hits by one ticket

Primary key (mhc_hits).

- `mhc_hits` INTEGER, key 1 of 1. CALC, from laws. A count of main hits by one ticket at one draw. Must satisfy:
  mhc_hits BETWEEN 0 AND 7.
- `mhc_fair_chance_exact` TEXT. CALC, from laws. Its fair chance, as p/q.
- `mhc_fair_chance` REAL. CALC, from laws. The same as a number. Unit: a chance.

### `division` (dvn, a table): one row for each prize division

Primary key (dvn_number).

- `dvn_number` INTEGER, key 1 of 1. CALC, from evaluation/divisions. A prize division of this game. Must satisfy:
  dvn_number BETWEEN 1 AND 9.
- `dvn_fair_chance_exact` TEXT. CALC, from laws. Its fair chance for one ticket at one draw, as p/q.
- `dvn_fair_chance` REAL. CALC, from laws. The same as a number. Unit: a chance.
- `dvn_fair_bits` REAL. CALC, from laws. Its bits of surprise. Unit: bits.

### `measure` (mea, a table): one row for each measure of the reports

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

### `sort` (srt, a table): one row for each ranking (sort) of a measure

Primary key (srt_id); also unique: (srt_field_stem).
References: R03 to `measure` by (srt_mea_id).

- `srt_id` TEXT, key 1 of 1. CALC, from registry. A ranking (sort) of a measure, as the reports name it.
- `srt_mea_id` TEXT. CALC, from registry. The measure it ranks.
- `srt_title` TEXT. CALC, from registry. Its title.
- `srt_field_stem` TEXT. LOADER, from the naming rule. Its part of a field's name.

### `event` (evt, a table): one row for each kind of success of the hit rates (MR16)

Primary key (evt_id).
References: R04 to `measure` by (evt_same_test_as_mea_id).

- `evt_id` TEXT, key 1 of 1. CALC, from registry. A kind of success of the hit rates (MR16).
- `evt_title` TEXT. CALC, from registry; HIT heading event_title, checked the same. Its title.
- `evt_same_test_as_mea_id` TEXT. CALC, from registry; HIT heading same_test_as, checked the same. The measure whose
  test this event's is.
- `evt_fair_rate_exact` TEXT. CALC, from laws. Its fair chance a draw, as p/q.
- `evt_fair_rate` REAL. CALC, from laws. The same as a number. Unit: a chance.

## B. the accepted results

### `results_version` (rsv, a table): one row for each line of the results ledger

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

### `draw` (drw, a table): one row for each draw from the game's first through N + 1

Primary key (drw_number).

- `drw_number` INTEGER, key 1 of 1. IN, from results; N + 1 by the loader. A draw: the only scientific time axis. Must
  satisfy: drw_number > 0.
- `drw_has_drawn_results` INTEGER. LOADER, from results against N. 1 through N; 0 for N + 1, which is pending (the
  owner's field). Must satisfy: drw_has_drawn_results IN (0, 1).

### `drawn_number` (dnm, a table): one row for each number drawn at a draw, in recorded order

Primary key (dnm_drw_number, dnm_role, dnm_position); also unique: (dnm_drw_number, dnm_bar_id, dnm_number).
References: R05 to `draw` by (dnm_drw_number); R06 to `barrel` by (dnm_bar_id).

- `dnm_drw_number` INTEGER, key 1 of 3. IN, from results. The draw.
- `dnm_role` TEXT, key 2 of 3. IN, from results. MAIN, POWERBALL or SUPPLEMENTARY. Must satisfy: dnm_role IN ('MAIN',
  'POWERBALL', 'SUPPLEMENTARY').
- `dnm_position` INTEGER, key 3 of 3. IN, from results. Its place in the published order, taken as the operator's
  drawn order by the owner's decision; not verified as physical order. Must satisfy: dnm_position BETWEEN 1 AND 7.
- `dnm_bar_id` TEXT. LOADER, from from the role. The barrel it came from: a supplementary comes from MAIN and is not a
  main hit.
- `dnm_number` INTEGER. IN, from results. The number drawn. Must satisfy: dnm_number > 0.

## C. the variants (active ones only)

### `variant` (var, a table): one row for each active variant that supports this game

Primary key (var_identity); also unique: (var_family, var_name).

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
- `var_established_drw_number` INTEGER, may be empty (not known). IN, from IN_PLACE_SINCE. E: the last draw the tree
  held when this version was first used there; differs between trees.
- `var_in_place_fingerprint` TEXT, may be empty (no such file). IN, from IN_PLACE_SINCE. The fingerprint that file was
  written for. Must satisfy: length(var_in_place_fingerprint) = 64.
- `var_counted_from_drw_number` INTEGER, may be empty (not known). IN, from SI: counted_from. E + 1: the draw it
  counts from in the prevailing OV-1 series; a different draw from F.
- `var_last_target_drw_number` INTEGER, may be empty (none). IN, from SI: last_target; checked against the list. Its
  last TARGET line's draw.
- `var_last_scored_drw_number` INTEGER, may be empty (none). IN, from SI: last_scored; checked against the list. Its
  last scored draw.

### `variant_game` (vgm, a table): one row for each game a variant's declaration supports

Primary key (vgm_var_identity, vgm_game).
References: R07 to `variant` by (vgm_var_identity).

- `vgm_var_identity` TEXT, key 1 of 2. IN, from DECL. The variant.
- `vgm_game` TEXT, key 2 of 2. IN, from DECL: games. A game its declaration supports (either game, whichever database
  this is). Must satisfy: vgm_game IN ('POWERBALL', 'OZLOTTO').
- `vgm_minimum_earlier_draws` INTEGER. IN, from DECL: minimum_earlier_draws. The earlier draws it needs in that game.
  Unit: draws. Must satisfy: vgm_minimum_earlier_draws >= 0.

## D. forecasts and what became of them

### `forecast` (fct, a table): one row for each TARGET line: a variant's answer for a draw

Primary key (fct_drw_number, fct_var_identity).
References: R08 to `draw` by (fct_drw_number); R09 to `variant` by (fct_var_identity).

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
- `fct_rerun_name` TEXT, may be empty (not a rerun). IN, from TE: rerun. The rerun it belongs to.

### `forecast_number` (fnm, a table): one row for each number of a barrel in a FORECAST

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

### `ticket_number` (tkn, a table): one row for each number of a TOP or a WORST ticket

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

### `scoring` (scg, a table): one row for each SCORE line: a FORECAST scored against its draw

Primary key (scg_drw_number, scg_var_identity).
References: R13 to `forecast` by (scg_drw_number, scg_var_identity).

- `scg_drw_number` INTEGER, key 1 of 2. IN, from S: target. The draw.
- `scg_var_identity` TEXT, key 2 of 2. IN, from S. The variant.
- `scg_fct_content_digest` TEXT. IN, from S: forecast_content_digest. The digest of the forecast it scored; checked
  equal.
- `scg_rsv_version` INTEGER. IN, from SE: results_version. The results version it was scored against.
- `scg_results_sha256` TEXT. IN, from SE: results_sha256. That version's digest.
- `scg_computed_role` TEXT. IN, from SE: computed_in.role. The role of the tree that scored it.
- `scg_computed_tree_root` TEXT. IN, from SE: computed_in.tree_root. That tree's folder.
- `scg_computed_pc` TEXT, may be empty (an older line that recorded none). IN, from SE: computed_in.pc. The PC.

### `ticket_result` (tkr, a table): one row for each scored ticket: the owner's draw/method/type key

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

### `method_draw_figure` (mdf, a table): choice 6: one row for each scored draw of a variant, and barrel

Primary key (mdf_drw_number, mdf_var_identity, mdf_bar_id).
References: R15 to `barrel` by (mdf_bar_id); R16 to `scoring` by (mdf_drw_number, mdf_var_identity).

- `mdf_drw_number` INTEGER, key 1 of 3. CALC, from method_table.MethodHistory. The scored draw.
- `mdf_var_identity` TEXT, key 2 of 3. CALC, from the same. The variant.
- `mdf_bar_id` TEXT, key 3 of 3. CALC, from the same. The barrel.
- `mdf_mid_rank_total` REAL. CALC, from the same. The total of the drawn numbers' mid-ranks in the method's ranking.
  Unit: ranks.
- `mdf_mid_rank_fair_variance_exact` TEXT. CALC, from the same. Luck's variance of that TOTAL, given the ranking's
  ties, p/q.
- `mdf_mid_rank_fair_variance` REAL. CALC, from the same. The same as a number.
- `mdf_mean_mid_rank` REAL. CALC, from the same. That total over the numbers drawn, as the workbook shows it. Unit: a
  rank.
- `mdf_frozen_place_total` INTEGER. CALC, from the same. The total of the drawn numbers' frozen places. Unit: places.
- `mdf_mean_frozen_place` REAL. CALC, from the same. That total over the numbers drawn. Unit: a place.
- `mdf_mr10_gain` REAL. CALC, from the same. MR10's gain at the draw.
- `mdf_mr10_fair_gain` REAL. CALC, from the same. Luck's expected gain, from the method's own ties.
- `mdf_mr10_fair_variance` REAL. CALC, from the same. Luck's variance of the gain.
- `mdf_mr10_bottom_gain` REAL. CALC, from the same. MR10.BOTTOM's gain at the draw.
- `mdf_mr10_bottom_fair_gain` REAL. CALC, from the same. Luck's expected gain for it.
- `mdf_mr10_bottom_fair_variance` REAL. CALC, from the same. Luck's variance of it.
- `mdf_top_less_worst_hits` INTEGER. CALC, from the same. D: the TOP ticket's hits less the WORST ticket's, in this
  barrel. Unit: hits.

## E. the ranking reports, as reported through a draw

### `report_inventory` (rin, a table): one row if the tree has a report inventory: what it says

Primary key (rin_id).
References: R17 to `draw` by (rin_reported_to_drw_number).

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
  last brought to.
- `rin_is_complete` INTEGER. IN, from INV: complete. 1 once ALL has established complete coverage. Must satisfy:
  rin_is_complete IN (0, 1).

### `report_setting` (rst, a table): the report settings in force NOW: context, never history

Primary key (rst_name).

- `rst_name` TEXT, key 1 of 1. IN, from the effective report settings. A report setting in force NOW: context, never
  evidence of the past.
- `rst_value` TEXT. IN, from the same. Its value now.

### `report_endpoint` (rep, a table): one row for each draw that could have ranking reports

Primary key (rep_drw_number).
References: R18 to `draw` by (rep_drw_number).

- `rep_drw_number` INTEGER, key 1 of 1. LOADER, from the scored draws. A draw that could have ranking reports, whether
  or not any was kept.
- `rep_is_held` INTEGER. IN, from INV: held. 1 if the inventory holds reports for it. Must satisfy: rep_is_held IN (0,
  1).
- `rep_is_pending` INTEGER. IN, from INV: pending. 1 if its reports must still be made. Must satisfy: rep_is_pending
  IN (0, 1).
- `rep_workbook_was_asked` INTEGER. IN, from INV: workbooks_asked. 1 if its workbook was asked for; says nothing about
  a CSV. Must satisfy: rep_workbook_was_asked IN (0, 1).

### `report_coverage` (rcv, a table): one row for each such draw and each kind of ranking CSV

Primary key (rcv_drw_number, rcv_kind).
References: R19 to `report_endpoint` by (rcv_drw_number).

- `rcv_drw_number` INTEGER, key 1 of 2. LOADER, from -. The draw.
- `rcv_kind` TEXT, key 2 of 2. LOADER, from -. TRACKS, METHODS or HIT_RATES. Must satisfy: rcv_kind IN ('TRACKS',
  'METHODS', 'HIT_RATES').
- `rcv_file_is_present` INTEGER. LOADER, from the reports folder. 1 if the CSV file is there. Must satisfy:
  rcv_file_is_present IN (0, 1).
- `rcv_is_current` INTEGER, may be empty (the evidence cannot say). LOADER, from reporting/inventory.staleness. 1
  current, 0 stale. Must satisfy: rcv_is_current IN (0, 1).
- `rcv_is_valid` INTEGER, may be empty (not examined). LOADER, from the loader's checks. 1 passed its checks, 0
  failed. Must satisfy: rcv_is_valid IN (0, 1).
- `rcv_is_loaded` INTEGER. LOADER, from -. 1 if its rows are in this database. Must satisfy: rcv_is_loaded IN (0, 1).
- `rcv_made_times_status` TEXT, may be empty (none). IN, from made_times.csv: status. The status that file gives it:
  it corroborates only.
- `rcv_file_tree_role` TEXT, may be empty (not loaded). IN, from the CSV: tree_role. The role the loaded file says it
  was made in.
- `rcv_reason` TEXT, may be empty (it is loaded). LOADER, from -. Why it is not loaded, in plain words.

### `track_ranking` (trr, a table): one row for each draw whose track CSV is loaded: the file's facts

Primary key (trr_drw_number).
References: R20 to `draw` by (trr_drw_number).

- `trr_drw_number` INTEGER, key 1 of 1. IN, from TRK: draw. The draw the report runs through.
- `trr_tree_root` TEXT. IN, from TRK: tree_root. The tree folder the file says it was made in.
- `trr_results_not_current_from` TEXT, may be empty (none). IN, from TRK: results_not_current_from. The report's
  results-not-current marker.
- `trr_tracks` INTEGER. IN, from TRK: tracks. The report's own population of tracks, variants since retired included.
- `trr_tracks_with_scores` INTEGER. IN, from TRK: tracks_with_scores. Those with a score.
- `trr_tests_a_track` INTEGER. IN, from TRK: tests_a_track. How many distinct tests against luck one track has in this
  game.
- `trr_tests_in_scope` INTEGER. IN, from TRK: tests_in_scope. Tests_a_track times tracks_with_scores: every test the
  file holds.
- `trr_yardstick_illustrative` REAL, may be empty (not defined at that draw). IN, from TRK: yardstick_illustrative. A
  reference line for Z (the report's guide has its definition). Unit: sigmas.
- `trr_yardstick_list_one_end` REAL, may be empty (not defined at that draw). IN, from TRK: yardstick_list_one_end.
  The yardstick for one end of this list. Unit: sigmas.
- `trr_yardstick_list_both_ends` REAL, may be empty (not defined at that draw). IN, from TRK:
  yardstick_list_both_ends. For both ends of this list. Unit: sigmas.
- `trr_yardstick_game_both_ends` REAL, may be empty (not defined at that draw). IN, from TRK:
  yardstick_game_both_ends. For both ends across the game's tests. Unit: sigmas.

### `track_result` (trk, a table): one row for each track through a draw: draw/method/type, WIDE

Primary key (trk_drw_number, trk_var_identity, trk_type).
References: R21 to `track_ranking` by (trk_drw_number); R22 to `variant` by (trk_var_identity).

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

### `method_ranking` (mtr, a table): one row for each draw whose methods CSV is loaded

Primary key (mtr_drw_number).
References: R23 to `draw` by (mtr_drw_number).

- `mtr_drw_number` INTEGER, key 1 of 1. IN, from MTH: draw. The draw the report runs through.
- `mtr_methods` INTEGER. IN, from MTH: methods. The report's own population of methods.
- `mtr_methods_with_scores` INTEGER. IN, from MTH: methods_with_scores. Those with a score.
- `mtr_tests_a_method` INTEGER. IN, from MTH: tests_a_method. Distinct tests a method.
- `mtr_tests_in_scope` INTEGER. IN, from MTH: tests_in_scope. The tests the yardsticks count.
- `mtr_approximate_tests` INTEGER. IN, from MTH: approximate_tests. How many of them are approximate.
- `mtr_yardstick_illustrative` REAL, may be empty (not defined at that draw). IN, from MTH: yardstick_illustrative.
  The illustrative yardstick, in sigmas. Unit: sigmas.
- `mtr_yardstick_list_one_end` REAL, may be empty (not defined at that draw). IN, from MTH: yardstick_list_one_end.
  For one end of this list. Unit: sigmas.
- `mtr_yardstick_list_both_ends` REAL, may be empty (not defined at that draw). IN, from MTH:
  yardstick_list_both_ends. For both ends of this list. Unit: sigmas.
- `mtr_yardstick_game_both_ends` REAL, may be empty (not defined at that draw). IN, from MTH:
  yardstick_game_both_ends. For both ends across the game's tests. Unit: sigmas.

### `method_result` (mth, a table): one row for each whole method through a draw, WIDE

Primary key (mth_drw_number, mth_var_identity).
References: R24 to `method_ranking` by (mth_drw_number); R25 to `variant` by (mth_var_identity).

- `mth_drw_number` INTEGER, key 1 of 2. IN, from MTH: draw. The draw the report runs through.
- `mth_var_identity` TEXT, key 2 of 2. IN, from MTH: line. The variant (the whole method: its ranking, not one
  ticket).
- `mth_scored` INTEGER. IN, from MTH: scored. Its scored draws through that draw. Unit: draws.
- `mth_MR10_MAIN_observed_a_draw` REAL, may be empty (undefined). IN, from MTH: <measure>.observed_a_draw. What the
  method did, a draw.
- `mth_MR10_MAIN_expected_a_draw` REAL, may be empty (undefined). IN, from MTH: <measure>.expected_a_draw. What luck
  gives, a draw.
- `mth_MR10_MAIN_excess` REAL, may be empty (undefined). IN, from MTH: <measure>.excess. The observed less the
  expected.
- `mth_MR10_MAIN_kind` TEXT, may be empty (no test). IN, from MTH: <measure>.kind. How the test was made.
- `mth_MR10_MAIN_Z_low` REAL, may be empty (undefined: see the note). IN, from MTH: <measure>.Z_low. Z, lower end; for
  an approximate measure Z does not follow from the tail fields, which are empty by design. Unit: sigmas.
- `mth_MR10_MAIN_Z_high` REAL, may be empty (undefined). IN, from MTH: <measure>.Z_high. Z, upper end. Unit: sigmas.
- `mth_MR10_MAIN_Z_note` TEXT, may be empty (Z is defined). IN, from MTH: <measure>.Z_note. Why Z is undefined, where
  it is.
- `mth_RANKING_MR10_MAIN_Z` INTEGER, may be empty (unranked in that sort). IN, from MTH: <sort>.rank. Its rank in that
  sort as reported; never renumbered. Unit: a rank.
- `mth_RANKTAGS_MR10_MAIN_Z` TEXT, may be empty (none ("-")). IN, from MTH: <sort>.tags. That sort's tags for it.

### `hit_rate` (hit, a table): one row for each track, event and draw of a hit-rate CSV; whole

Primary key (hit_drw_number, hit_var_identity, hit_type, hit_evt_id).
References: R26 to `draw` by (hit_drw_number); R27 to `variant` by (hit_var_identity); R28 to `event` by (hit_evt_id).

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
- `hit_fair_rate` REAL. IN, from HIT: fair_rate. Luck's chance a draw, as the file has it. Unit: a chance.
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
- `hit_k_3` INTEGER, may be empty (not attainable at this many draws). IN, from HIT: k_3. The least number of
  successes that reaches 3 sigma over the track's scored draws. Unit: successes.
- `hit_needed_rate` REAL, may be empty (not attainable). IN, from HIT: needed_rate. K_3 over the scored draws: the
  rate a result must reach. Unit: a rate.
- `hit_needed_ratio` REAL, may be empty (not attainable). IN, from HIT: needed_ratio. How many times luck's rate that
  is. Unit: a ratio.
- `hit_power_1_5x` REAL, may be empty (not attainable). IN, from HIT: power_1.5x. The chance of reaching k_3 if the
  true rate were constantly 1.5 times the fair rate. Unit: a chance.
- `hit_power_2x` REAL, may be empty (not attainable). IN, from HIT: power_2x. The same if the true rate were
  constantly twice the fair rate. Unit: a chance.
- `hit_RANKING_interval_low` INTEGER, may be empty (unranked). IN, from HIT: interval_low.rank. Its rank by the
  interval's lower end as reported. Unit: a rank. Must satisfy: hit_RANKING_interval_low >= 1.

## F. the two OV-1 series, whole and exact

### `ov1_series` (ovs, a table): one row for each of the two series

Primary key (ovs_id).

- `ovs_id` TEXT, key 1 of 1. IN, from the file. EXPLORATORY or PREVAILING. Must satisfy: ovs_id IN ('EXPLORATORY',
  'PREVAILING').
- `ovs_kernel_version` TEXT. IN, from OVH: kernel_version. The kernel's version.
- `ovs_bar` TEXT. IN, from OVH: bar. The bar, as text exactly as supplied.

### `ov1_lambda` (ovd, a table): the six lambdas of a series' header

Primary key (ovd_ovs_id, ovd_index).
References: R29 to `ov1_series` by (ovd_ovs_id).

- `ovd_ovs_id` TEXT, key 1 of 2. IN, from OVH. The series.
- `ovd_index` INTEGER, key 2 of 2. IN, from OVH: lambdas, its place. Which of the six lambdas. Must satisfy: ovd_index
  BETWEEN 1 AND 6.
- `ovd_lambda_exact` TEXT. IN, from OVH: lambdas. The lambda, as text exactly as supplied.

### `ov1_line` (ovl, a table): one row for each draw of a series

Primary key (ovl_ovs_id, ovl_drw_number).
References: R30 to `ov1_series` by (ovl_ovs_id); R31 to `draw` by (ovl_drw_number).

- `ovl_ovs_id` TEXT, key 1 of 2. IN, from the file. The series.
- `ovl_drw_number` INTEGER, key 2 of 2. IN, from OVL: content.draw. The draw.
- `ovl_x` INTEGER. IN, from OVL: content.x. X for the draw in that series.
- `ovl_variance_exact` TEXT. IN, from OVL: content.variance. The exact variance pair p, q, as text p/q.
- `ovl_factor_is_one` INTEGER. IN, from OVL: content.factor_is_one. 1 if the factor is exactly one. Must satisfy:
  ovl_factor_is_one IN (0, 1).
- `ovl_z_text` TEXT, may be empty (undefined, as supplied). IN, from OVL: content.z. Z exactly as supplied, as text.
- `ovl_score_lower_bound_text` TEXT. IN, from OVL: content.score_lower_bound. The lower bound, as text exactly as
  supplied.
- `ovl_crossed` INTEGER. IN, from OVL: content.crossed. 1 if the bar was crossed. Must satisfy: ovl_crossed IN (0, 1).
- `ovl_counted_before_result` INTEGER. IN, from OVL: audit.counted_before_result. Counted forecasts made before their
  result.
- `ovl_counted_after_result` INTEGER. IN, from OVL: audit.counted_after_result. Counted forecasts made after it.

### `ov1_log` (ovg, a table): the log-factor and running sum of each lambda at a draw

Primary key (ovg_ovs_id, ovg_drw_number, ovg_ovd_index).
References: R32 to `ov1_line` by (ovg_ovs_id, ovg_drw_number); R33 to `ov1_lambda` by (ovg_ovs_id, ovg_ovd_index).

- `ovg_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovg_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovg_ovd_index` INTEGER, key 3 of 3. IN, from OVL: its place in the six. Which lambda.
- `ovg_log_factor_text` TEXT. IN, from OVL: content.log_factors. That lambda's log-factor, a large whole number as
  text.
- `ovg_running_log_text` TEXT. IN, from OVL: content.running_logs. Its running sum, likewise as text.

### `ov1_weight` (ovw, a table): the weight of each main number at a draw

Primary key (ovw_ovs_id, ovw_drw_number, ovw_number).
References: R34 to `ov1_line` by (ovw_ovs_id, ovw_drw_number).

- `ovw_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovw_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovw_number` INTEGER, key 3 of 3. IN, from OVL: content.weights, its place. A number of the main barrel.
- `ovw_weight` INTEGER. IN, from OVL: content.weights. Its weight.

### `ov1_member` (ovm, a table): each member of a draw's cohort, as stored

Primary key (ovm_ovs_id, ovm_drw_number, ovm_variant_identity).
References: R35 to `ov1_line` by (ovm_ovs_id, ovm_drw_number).

- `ovm_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovm_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovm_variant_identity` TEXT, key 3 of 3. IN, from OVL: content.cohort.variant. A member of the cohort AS STORED: it
  can name a variant since retired, which has no other row here (the owner's express exception).
- `ovm_state` TEXT. IN, from OVL: content.cohort.state. Its state in the cohort.
- `ovm_reason` TEXT, may be empty (it has none). IN, from OVL: content.cohort.reason. The reason for that state.

### `ov1_computed_in` (ovc, a table): the audit: how many counted forecasts were computed in each role

Primary key (ovc_ovs_id, ovc_drw_number, ovc_role).
References: R36 to `ov1_line` by (ovc_ovs_id, ovc_drw_number).

- `ovc_ovs_id` TEXT, key 1 of 3. IN, from OVL. The series.
- `ovc_drw_number` INTEGER, key 2 of 3. IN, from OVL. The draw.
- `ovc_role` TEXT, key 3 of 3. IN, from OVL: audit.computed_in. A tree role.
- `ovc_count` INTEGER. IN, from OVL: audit.computed_in. Counted forecasts computed in that role.

## G. tracing, and the dictionary

### `source_file` (sfl, a table): one row for each file the build read

Primary key (sfl_path).
References: R37 to `variant` by (sfl_var_identity); R38 to `draw` by (sfl_drw_number).

- `sfl_path` TEXT, key 1 of 1. LOADER, from the tree. A file the build read, from the tree's folder; never a file of
  an omitted variant.
- `sfl_kind` TEXT. LOADER, from -. What kind of file it is.
- `sfl_size` INTEGER. LOADER, from the file. Its size in bytes as read. Unit: bytes.
- `sfl_sha256` TEXT, may be empty (not hashed). LOADER, from the file. Its SHA-256 as read; checked against SI where
  SI records one. Must satisfy: length(sfl_sha256) = 64.
- `sfl_var_identity` TEXT, may be empty (it belongs to no one variant). LOADER, from -. The variant it belongs to.
- `sfl_drw_number` INTEGER, may be empty (it is of no one draw). LOADER, from -. The draw it is of.

### `dictionary` (dic, a table): one row for each field of each table and view: the field report

Primary key (dic_table, dic_field).

- `dic_table` TEXT, key 1 of 2. LOADER, from the definition. A supplied table or view.
- `dic_field` TEXT, key 2 of 2. LOADER, from the definition. One of its fields.
- `dic_meaning` TEXT. LOADER, from this seed. What the field means.
- `dic_unit` TEXT, may be empty (plain from the meaning). LOADER, from this seed. Its unit.
- `dic_null_means` TEXT, may be empty (it is never NULL, or plain from the meaning). LOADER, from this seed. What NULL
  means in it.
- `dic_origin` TEXT. LOADER, from this seed. IN, CALC, VIEW or LOADER. Must satisfy: dic_origin IN ('IN', 'CALC',
  'VIEW', 'LOADER').
- `dic_source` TEXT. LOADER, from this seed. The file and its exact heading or key.
- `dic_report_words` TEXT, may be empty (the tree has no guide, or the field is not a report column). IN, from the
  reports' column guide. The guide's own words for a report column.

### `supplied_object` (sob, a table): every object the build made: all else in the file is the owner's

Primary key (sob_name).

- `sob_name` TEXT, key 1 of 1. LOADER, from sqlite_master, at the end of the build. An object the build made.
- `sob_type` TEXT. LOADER, from the same. Table, index, view or trigger. Must satisfy: sob_type IN ('table', 'index',
  'view', 'trigger').

## H. supplied views (each derived; none stores)

### `v_draw_wide` (vdw, a view): a draw on one row, its numbers in recorded order

- `vdw_drw_number` by the view. VIEW, from draw. The draw.
- `vdw_has_drawn_results` by the view. VIEW, from draw. The owner's stored field.
- `vdw_main_1` by the view, may be empty (the draw is pending). VIEW, from drawn_number. The main number at recorded
  position 1.
- `vdw_main_2` by the view, may be empty (pending). VIEW, from drawn_number. Position 2.
- `vdw_main_3` by the view, may be empty (pending). VIEW, from drawn_number. Position 3.
- `vdw_main_4` by the view, may be empty (pending). VIEW, from drawn_number. Position 4.
- `vdw_main_5` by the view, may be empty (pending). VIEW, from drawn_number. Position 5.
- `vdw_main_6` by the view, may be empty (pending). VIEW, from drawn_number. Position 6.
- `vdw_main_7` by the view, may be empty (pending). VIEW, from drawn_number. Position 7.
- `vdw_powerball` by the view, may be empty (pending, or the game is Oz Lotto). VIEW, from drawn_number. The
  Powerball.
- `vdw_supplementary_1` by the view, may be empty (pending, or Powerball). VIEW, from drawn_number. The first
  supplementary, in recorded order.
- `vdw_supplementary_2` by the view, may be empty (pending, or Powerball). VIEW, from drawn_number. The second.
- `vdw_supplementary_3` by the view, may be empty (pending, or Powerball). VIEW, from drawn_number. The third.

### `v_draw_sorted` (vds, a view): a draw's main numbers in rising order, as a score line has them

- `vds_drw_number` by the view. VIEW, from drawn_number. The draw.
- `vds_sorted_place` by the view. VIEW, from drawn_number. The number's place among the mains in rising order, as a
  score line has them.
- `vds_number` by the view. VIEW, from drawn_number. The number.

### `v_target_coverage` (vtc, a view): every variant at every draw: what is there, and what should be

- `vtc_drw_number` by the view. VIEW, from draw. The draw.
- `vtc_var_identity` by the view. VIEW, from variant. The variant.
- `vtc_state` by the view. VIEW, from forecast, scoring. What there is for it: not yet due; scored; NO_FORECAST and
  its reason; pending; a hole; a contradiction. Never NULL.

### `v_forecast_number_hit` (vfh, a view): every number of every FORECAST, and what the draw made of it

- `vfh_drw_number` by the view. VIEW, from forecast_number. The draw the forecast is for.
- `vfh_var_identity` by the view. VIEW, from forecast_number. The variant.
- `vfh_bar_id` by the view. VIEW, from forecast_number. The barrel.
- `vfh_number` by the view. VIEW, from forecast_number. A number of the forecast: every label, picked for a ticket or
  not.
- `vfh_frozen_place` by the view. VIEW, from forecast_number. Its frozen place.
- `vfh_was_drawn` by the view, may be empty (the draw is pending: not known). VIEW, from drawn_number. 1 if it was
  drawn in its own barrel, 0 if not; a supplementary is not a main hit.
- `vfh_supplementary_position` by the view, may be empty (the draw is pending: not known). VIEW, from drawn_number.
  Which supplementary it was (1 to 3); 0 if none.

### `v_ticket_number_hit` (vth, a view): the same for the numbers of a TOP or WORST ticket, in its order

- `vth_drw_number` by the view. VIEW, from ticket_number. The draw.
- `vth_var_identity` by the view. VIEW, from ticket_number. The variant.
- `vth_bar_id` by the view. VIEW, from ticket_number. The barrel.
- `vth_type` by the view. VIEW, from ticket_number. TOP or WORST.
- `vth_position` by the view. VIEW, from ticket_number. The number's place in the ticket.
- `vth_number` by the view. VIEW, from ticket_number. The number.
- `vth_was_drawn` by the view, may be empty (pending: not known). VIEW, from v_forecast_number_hit. 1 if drawn in its
  own barrel, 0 if not.
- `vth_supplementary_position` by the view, may be empty (pending). VIEW, from v_forecast_number_hit. Which
  supplementary it was; 0 if none.

### `v_track_division_wins` (vdv, a view): a track's prizes by division, over all its scored draws

- `vdv_var_identity` by the view. VIEW, from ticket_result. The variant.
- `vdv_type` by the view. VIEW, from ticket_result. TOP or WORST.
- `vdv_division` by the view. VIEW, from ticket_result. A prize division.
- `vdv_wins` by the view. VIEW, from ticket_result. How often the track won it, over all its scored draws. Unit:
  draws.

### `v_track_measure` (vtm, a view): the tall view: one row for each track, draw and measure

- `vtm_drw_number` by the view. VIEW, from track_result. The draw the report runs through.
- `vtm_var_identity` by the view. VIEW, from track_result. The variant.
- `vtm_type` by the view. VIEW, from track_result. TOP or WORST.
- `vtm_mea_id` by the view. VIEW, from track_result, by field name. The measure, as a value: joins to measure.
- `vtm_observed` by the view, may be empty (undefined). VIEW, from track_result. That measure's observed value.
- `vtm_expected` by the view, may be empty (undefined). VIEW, from track_result. That measure's expected value.
- `vtm_Z_low` by the view, may be empty (undefined). VIEW, from track_result. That measure's Z, lower end. Unit:
  sigmas.
- `vtm_Z_high` by the view, may be empty (undefined). VIEW, from track_result. That measure's Z, upper end. Unit:
  sigmas.

### `v_results_version_unmatched` (vru, a view): a forecast or score whose results version has no ledger line

- `vru_record` by the view. VIEW, from forecast, scoring. "forecast" or "score".
- `vru_drw_number` by the view. VIEW, from forecast, scoring. The draw.
- `vru_var_identity` by the view. VIEW, from forecast, scoring. The variant.
- `vru_rsv_version` by the view. VIEW, from forecast, scoring. The results version the record names.
- `vru_results_sha256` by the view. VIEW, from forecast, scoring. The digest it names; no ledger line has that pair.

END.
