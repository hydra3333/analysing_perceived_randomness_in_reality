# R-052 stage 3: the compact field report of the model sketch v0.1

Made by `exchange/CLAUDE_WEB_TOOLS/r052/make_field_report.py` from `model_sketch_v0_1.sql`: the structure
is read back from SQLite, the words are the sketch's own comments. Read with the design paper.
**Key:** PK n, the field's place in the primary key; U, part of another unique key; "may be empty": the
field can be NULL. A blank note means the name says it; section 5 of the paper explains the difficult ones.

## A. the build, the game and its fair reference

**`build`** (bld): one row: what this database was built from

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `bld_id` | INTEGER | PK 1 |  |  |  |
| `bld_gam_id` | TEXT |  |  | `game.gam_id` |  |
| `bld_tree_role` | TEXT |  |  |  |  |
| `bld_tree_root` | TEXT |  |  |  |  |
| `bld_pc` | TEXT |  |  |  |  |
| `bld_last_drw_number` | INTEGER |  |  | `draw.drw_number` | N, the last accepted draw |
| `bld_rsv_version` | INTEGER |  |  |  |  |
| `bld_results_sha256` | TEXT |  |  |  |  |
| `bld_science_identity_sha256` | TEXT |  |  |  |  |
| `bld_report_inventory_sha256` | TEXT |  | yes |  |  |
| `bld_engine_fingerprint` | TEXT |  |  |  |  |
| `bld_reporting_fingerprint` | TEXT |  |  |  |  |
| `bld_definition_version` | INTEGER |  |  |  |  |
| `bld_loader_version` | TEXT |  |  |  |  |
| `bld_job_ending` | TEXT |  |  |  | the latest covering job's ending for this game, as written |
| `bld_report_only_failure` | TEXT |  | yes |  | set aside under choice 7; NULL if there was none |

**`game`** (gam): one row: the game's definition, and what fair draws give

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `gam_id` | TEXT | PK 1 |  |  |  |
| `gam_profile_version` | TEXT |  |  |  |  |
| `gam_era_id` | TEXT |  |  |  |  |
| `gam_first_drw_number` | INTEGER |  |  |  |  |
| `gam_supplementary_count` | INTEGER |  |  |  |  |
| `gam_fair_any_prize_exact` | TEXT |  |  |  | an exact fraction as text, 'p/q' |
| `gam_fair_any_prize` | REAL |  |  |  |  |
| `gam_fair_bits_a_draw` | REAL |  |  |  |  |

**`barrel`** (bar): one row for each barrel drawn from

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `bar_id` | TEXT | PK 1 |  |  |  |
| `bar_low` | INTEGER |  |  |  |  |
| `bar_high` | INTEGER |  |  |  |  |
| `bar_drawn_count` | INTEGER |  |  |  |  |
| `bar_fair_hits_a_draw_exact` | TEXT |  |  |  |  |
| `bar_fair_hits_a_draw` | REAL |  |  |  |  |
| `bar_fair_mean_rank` | REAL |  |  |  | (S + 1) / 2 for S numbers: luck for MR5 and MR5.FROZEN |
| `bar_fair_top_wins_exact` | TEXT |  |  |  | MR11: the fair chance a draw that TOP has more hits |
| `bar_fair_top_wins` | REAL |  |  |  |  |
| `bar_fair_worst_wins_exact` | TEXT |  |  |  |  |
| `bar_fair_worst_wins` | REAL |  |  |  |  |
| `bar_fair_tie_exact` | TEXT |  |  |  |  |
| `bar_fair_tie` | REAL |  |  |  |  |

**`main_hit_chance`** (mhc): the fair chance of each count of main hits by one ticket

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `mhc_hits` | INTEGER | PK 1 |  |  |  |
| `mhc_fair_chance_exact` | TEXT |  |  |  |  |
| `mhc_fair_chance` | REAL |  |  |  |  |

**`division`** (dvn): one row for each prize division

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `dvn_number` | INTEGER | PK 1 |  |  |  |
| `dvn_fair_chance_exact` | TEXT |  |  |  |  |
| `dvn_fair_chance` | REAL |  |  |  |  |
| `dvn_fair_bits` | REAL |  |  |  |  |

**`measure`** (mea): one row for each measure of the reports

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `mea_id` | TEXT | PK 1 |  |  | as the reports name it, for example MR7.MAIN |
| `mea_level` | TEXT |  |  |  |  |
| `mea_title` | TEXT |  |  |  |  |
| `mea_is_tested` | INTEGER |  |  |  |  |
| `mea_is_approximate` | INTEGER |  |  |  |  |
| `mea_field_stem` | TEXT | U |  |  | its part of a field name: MR7_MAIN |

**`sort`** (srt): one row for each ranking (sort) of a measure

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `srt_id` | TEXT | PK 1 |  |  | for example MR7.MAIN.Z |
| `srt_mea_id` | TEXT |  |  | `measure.mea_id` |  |
| `srt_title` | TEXT |  |  |  |  |
| `srt_field_stem` | TEXT | U |  |  | for example MR7_MAIN_Z |

**`event`** (evt): one row for each kind of success of the hit rates (MR16)

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `evt_id` | TEXT | PK 1 |  |  | for example MR16.PD3 |
| `evt_title` | TEXT |  |  |  |  |
| `evt_same_test_as_mea_id` | TEXT |  |  | `measure.mea_id` |  |
| `evt_fair_rate_exact` | TEXT |  |  |  |  |
| `evt_fair_rate` | REAL |  |  |  |  |

## B. the accepted results

**`results_version`** (rsv): one row for each line of the results ledger

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `rsv_version` | INTEGER | PK 1 U |  |  |  |
| `rsv_action` | TEXT |  |  |  |  |
| `rsv_master_sha256` | TEXT | U |  |  |  |
| `rsv_first_drw_number` | INTEGER |  |  |  |  |
| `rsv_last_drw_number` | INTEGER |  |  |  |  |
| `rsv_draw_count` | INTEGER |  |  |  |  |
| `rsv_added_count` | INTEGER |  | yes |  |  |
| `rsv_added_first_drw_number` | INTEGER |  | yes |  |  |
| `rsv_added_last_drw_number` | INTEGER |  | yes |  |  |
| `rsv_is_latest` | INTEGER |  |  |  | the line checked against the file |

**`draw`** (drw): one row for each draw from the game's first through N + 1

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `drw_number` | INTEGER | PK 1 |  |  |  |
| `drw_has_drawn_results` | INTEGER |  |  |  | the owner's stored field |

**`drawn_number`** (dnm): one row for each number drawn at a draw, in recorded order

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `dnm_drw_number` | INTEGER | PK 1 U |  | `draw.drw_number` |  |
| `dnm_role` | TEXT | PK 2 |  |  |  |
| `dnm_position` | INTEGER | PK 3 |  |  |  |
| `dnm_bar_id` | TEXT | U |  | `barrel.bar_id` | a supplementary comes from MAIN |
| `dnm_number` | INTEGER | U |  |  |  |

## C. the variants (active ones only)

**`variant`** (var): one row for each active variant that supports this game

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `var_identity` | TEXT | PK 1 |  |  | family/variant, as the reports' "line" |
| `var_family` | TEXT | U |  |  |  |
| `var_name` | TEXT | U |  |  |  |
| `var_title` | TEXT |  |  |  | the one-line description |
| `var_description` | TEXT |  |  |  | the longer description |
| `var_observation_view` | TEXT |  |  |  |  |
| `var_minimum_earlier_draws` | INTEGER |  |  |  |  |
| `var_fingerprint` | TEXT |  |  |  |  |
| `var_first_target_drw_number` | INTEGER |  |  |  | F: the first draw it is due a forecast for |
| `var_established_drw_number` | INTEGER |  | yes |  | E: IN_PLACE_SINCE; NULL if not known |
| `var_last_target_drw_number` | INTEGER |  | yes |  |  |
| `var_last_scored_drw_number` | INTEGER |  | yes |  |  |

## D. forecasts and what became of them

**`forecast`** (fct): one row for each TARGET line: a variant's answer for a draw

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `fct_drw_number` | INTEGER | PK 1 |  | `draw.drw_number` |  |
| `fct_var_identity` | TEXT | PK 2 |  | `variant.var_identity` |  |
| `fct_status` | TEXT |  |  |  |  |
| `fct_reason` | TEXT |  | yes |  |  |
| `fct_failure_detail` | TEXT |  | yes |  |  |
| `fct_view_digest` | TEXT |  |  |  |  |
| `fct_content_digest` | TEXT |  |  |  |  |
| `fct_var_fingerprint` | TEXT |  |  |  |  |
| `fct_rsv_version` | INTEGER |  |  |  | a logical link to results_version |
| `fct_results_sha256` | TEXT |  |  |  |  |
| `fct_computed_role` | TEXT |  |  |  |  |
| `fct_computed_tree_root` | TEXT |  |  |  |  |
| `fct_computed_pc` | TEXT |  | yes |  | NULL: an older line, with no PC recorded |
| `fct_result_was_on_file` | INTEGER |  |  |  |  |
| `fct_rerun_name` | TEXT |  | yes |  |  |

**`forecast_number`** (fnm): one row for each number of a barrel in a FORECAST

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `fnm_drw_number` | INTEGER | PK 1 U |  | `forecast.fct_drw_number` |  |
| `fnm_var_identity` | TEXT | PK 2 U |  | `forecast.fct_var_identity` |  |
| `fnm_bar_id` | TEXT | PK 3 U |  | `barrel.bar_id` |  |
| `fnm_number` | INTEGER | PK 4 |  |  |  |
| `fnm_forecast_score` | REAL |  |  |  | the method's score of the number |
| `fnm_frozen_place` | INTEGER | U |  |  | 1 is the method's best |

**`ticket_number`** (tkn): one row for each number of a TOP or a WORST ticket

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `tkn_drw_number` | INTEGER | PK 1 U |  | `forecast_number.fnm_drw_number` |  |
| `tkn_var_identity` | TEXT | PK 2 U |  | `forecast_number.fnm_var_identity` |  |
| `tkn_bar_id` | TEXT | PK 3 U |  | `forecast_number.fnm_bar_id` |  |
| `tkn_type` | TEXT | PK 4 U |  |  |  |
| `tkn_position` | INTEGER | PK 5 |  |  | its place in the recorded order |
| `tkn_number` | INTEGER | U |  | `forecast_number.fnm_number` |  |

**`scoring`** (scg): one row for each SCORE line: a FORECAST scored against its draw

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `scg_drw_number` | INTEGER | PK 1 |  | `forecast.fct_drw_number` |  |
| `scg_var_identity` | TEXT | PK 2 |  | `forecast.fct_var_identity` |  |
| `scg_fct_content_digest` | TEXT |  |  |  |  |
| `scg_rsv_version` | INTEGER |  |  |  |  |
| `scg_results_sha256` | TEXT |  |  |  |  |
| `scg_computed_role` | TEXT |  |  |  |  |
| `scg_computed_tree_root` | TEXT |  |  |  |  |
| `scg_computed_pc` | TEXT |  | yes |  |  |

**`ticket_result`** (tkr): one row for each scored ticket: the owner's draw/method/type key

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `tkr_drw_number` | INTEGER | PK 1 |  | `scoring.scg_drw_number` |  |
| `tkr_var_identity` | TEXT | PK 2 |  | `scoring.scg_var_identity` |  |
| `tkr_type` | TEXT | PK 3 |  |  |  |
| `tkr_main_matches` | INTEGER |  |  |  |  |
| `tkr_powerball_matches` | INTEGER |  | yes |  | Powerball only |
| `tkr_supplementary_matches` | INTEGER |  | yes |  | Oz Lotto only |
| `tkr_division` | INTEGER |  |  |  | 0: scored, and no prize |

**`method_draw_figure`** (mdf): choice 6: one row for each scored draw of a variant, and barrel

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `mdf_drw_number` | INTEGER | PK 1 |  | `scoring.scg_drw_number` |  |
| `mdf_var_identity` | TEXT | PK 2 |  | `scoring.scg_var_identity` |  |
| `mdf_bar_id` | TEXT | PK 3 |  | `barrel.bar_id` |  |
| `mdf_mid_rank_total` | REAL |  |  |  | exact halves, so a REAL holds it exactly |
| `mdf_mid_rank_fair_variance_exact` | TEXT |  |  |  | of the TOTAL, an exact fraction 'p/q' |
| `mdf_mid_rank_fair_variance` | REAL |  |  |  |  |
| `mdf_mean_mid_rank` | REAL |  |  |  | as the workbook shows it: the total over the numbers drawn |
| `mdf_frozen_place_total` | INTEGER |  |  |  |  |
| `mdf_mean_frozen_place` | REAL |  |  |  |  |
| `mdf_mr10_gain` | REAL |  |  |  |  |
| `mdf_mr10_fair_gain` | REAL |  |  |  | luck's expectation, from the method's own ties |
| `mdf_mr10_fair_variance` | REAL |  |  |  |  |
| `mdf_mr10_bottom_gain` | REAL |  |  |  |  |
| `mdf_mr10_bottom_fair_gain` | REAL |  |  |  |  |
| `mdf_mr10_bottom_fair_variance` | REAL |  |  |  |  |
| `mdf_top_less_worst_hits` | INTEGER |  |  |  | D: the TOP ticket's hits less the WORST ticket's |

## E. the ranking reports, as reported through a draw

**`report_coverage`** (rcv): one row for each draw and kind of ranking CSV that is held or due

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `rcv_drw_number` | INTEGER | PK 1 |  | `draw.drw_number` |  |
| `rcv_kind` | TEXT | PK 2 |  |  |  |
| `rcv_is_held` | INTEGER |  |  |  | the inventory holds the draw |
| `rcv_is_pending` | INTEGER |  |  |  |  |
| `rcv_file_is_present` | INTEGER |  |  |  |  |
| `rcv_is_loaded` | INTEGER |  |  |  |  |
| `rcv_not_loaded_reason` | TEXT |  | yes |  |  |

**`track_ranking`** (trr): one row for each draw whose track CSV is loaded: the file's facts

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `trr_drw_number` | INTEGER | PK 1 |  | `draw.drw_number` |  |
| `trr_tree_role` | TEXT |  |  |  |  |
| `trr_results_not_current_from` | TEXT |  | yes |  |  |
| `trr_tracks` | INTEGER |  |  |  | the report's own population, the retired included |
| `trr_tracks_with_scores` | INTEGER |  |  |  |  |
| `trr_tests_a_track` | INTEGER |  |  |  |  |
| `trr_tests_in_scope` | INTEGER |  |  |  |  |
| `trr_yardstick_illustrative` | REAL |  | yes |  |  |
| `trr_yardstick_list_one_end` | REAL |  | yes |  |  |
| `trr_yardstick_list_both_ends` | REAL |  | yes |  |  |
| `trr_yardstick_game_both_ends` | REAL |  | yes |  |  |

**`track_result`** (trk): one row for each track through a draw: draw/method/type, WIDE

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `trk_drw_number` | INTEGER | PK 1 |  | `track_ranking.trr_drw_number` |  |
| `trk_var_identity` | TEXT | PK 2 |  | `variant.var_identity` |  |
| `trk_type` | TEXT | PK 3 |  |  |  |
| `trk_scored` | INTEGER |  |  |  |  |
| `trk_first_scored_drw_number` | INTEGER |  | yes |  |  |
| `trk_last_scored_drw_number` | INTEGER |  | yes |  |  |
| `trk_expected_targets` | INTEGER |  |  |  |  |
| `trk_missing` | INTEGER |  |  |  |  |
| `trk_missing_reasons` | TEXT |  | yes |  |  |
| `trk_grid_tag` | TEXT |  |  |  |  |
| `trk_low_n` | INTEGER |  |  |  |  |
| `trk_main_hits` | INTEGER |  |  |  |  |
| `trk_main_luck` | REAL |  | yes |  |  |
| `trk_last_ten` | TEXT |  | yes |  | text: its leading noughts matter |
| `trk_tags` | TEXT |  | yes |  |  |
| `trk_MR7_MAIN_observed` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_expected` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_kind` | TEXT |  | yes |  |  |
| `trk_MR7_MAIN_P_up_low` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_P_up_high` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_log_P_up_low` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_log_P_up_high` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_P_lo_low` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_P_lo_high` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_log_P_lo_low` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_log_P_lo_high` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_excess_sigma_low` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_excess_sigma_high` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_deficit_sigma_low` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_deficit_sigma_high` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_Z_low` | REAL |  | yes |  |  |
| `trk_MR7_MAIN_Z_high` | REAL |  | yes |  |  |
| `trk_RANKING_MR7_MAIN_Z` | INTEGER |  | yes |  | as reported; gaps are kept |
| `trk_RANKTAGS_MR7_MAIN_Z` | TEXT |  | yes |  |  |
| `trk_RANKING_MR7_MAIN_RATE` | INTEGER |  | yes |  |  |
| `trk_RANKTAGS_MR7_MAIN_RATE` | TEXT |  | yes |  |  |

**`method_ranking`** (mtr): one row for each draw whose methods CSV is loaded

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `mtr_drw_number` | INTEGER | PK 1 |  | `draw.drw_number` |  |
| `mtr_methods` | INTEGER |  |  |  |  |
| `mtr_methods_with_scores` | INTEGER |  |  |  |  |
| `mtr_tests_a_method` | INTEGER |  |  |  |  |
| `mtr_tests_in_scope` | INTEGER |  |  |  |  |
| `mtr_approximate_tests` | INTEGER |  |  |  |  |
| `mtr_yardstick_illustrative` | REAL |  | yes |  |  |
| `mtr_yardstick_list_one_end` | REAL |  | yes |  |  |
| `mtr_yardstick_list_both_ends` | REAL |  | yes |  |  |
| `mtr_yardstick_game_both_ends` | REAL |  | yes |  |  |

**`method_result`** (mth): one row for each whole method through a draw, WIDE

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `mth_drw_number` | INTEGER | PK 1 |  | `method_ranking.mtr_drw_number` |  |
| `mth_var_identity` | TEXT | PK 2 |  | `variant.var_identity` |  |
| `mth_scored` | INTEGER |  |  |  |  |
| `mth_MR10_MAIN_observed_a_draw` | REAL |  | yes |  |  |
| `mth_MR10_MAIN_expected_a_draw` | REAL |  | yes |  |  |
| `mth_MR10_MAIN_excess` | REAL |  | yes |  |  |
| `mth_MR10_MAIN_kind` | TEXT |  | yes |  |  |
| `mth_MR10_MAIN_Z_low` | REAL |  | yes |  | approximate: its eight tail fields are NULL by design |
| `mth_MR10_MAIN_Z_high` | REAL |  | yes |  |  |
| `mth_MR10_MAIN_Z_note` | TEXT |  | yes |  |  |
| `mth_RANKING_MR10_MAIN_Z` | INTEGER |  | yes |  |  |
| `mth_RANKTAGS_MR10_MAIN_Z` | TEXT |  | yes |  |  |

**`hit_rate`** (hit): one row for each track, event and draw of a hit-rate CSV

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `hit_drw_number` | INTEGER | PK 1 |  | `draw.drw_number` |  |
| `hit_var_identity` | TEXT | PK 2 |  | `variant.var_identity` |  |
| `hit_type` | TEXT | PK 3 |  |  |  |
| `hit_evt_id` | TEXT | PK 4 |  | `event.evt_id` |  |
| `hit_scored` | INTEGER |  |  |  |  |
| `hit_successes` | INTEGER |  | yes |  |  |
| `hit_rate` | REAL |  | yes |  |  |
| `hit_expected` | REAL |  | yes |  |  |
| `hit_interval_low` | REAL |  | yes |  |  |
| `hit_interval_high` | REAL |  | yes |  |  |
| `hit_Z` | REAL |  | yes |  |  |
| `hit_RANKING_Z` | INTEGER |  | yes |  |  |

## F. the two OV-1 series, whole and exact

**`ov1_series`** (ovs): one row for each of the two series

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `ovs_id` | TEXT | PK 1 |  |  |  |
| `ovs_kernel_version` | TEXT |  |  |  |  |
| `ovs_bar` | TEXT |  |  |  |  |

**`ov1_lambda`** (ovd): the six lambdas of a series' header

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `ovd_ovs_id` | TEXT | PK 1 |  | `ov1_series.ovs_id` |  |
| `ovd_index` | INTEGER | PK 2 |  |  |  |
| `ovd_lambda_exact` | TEXT |  |  |  |  |

**`ov1_line`** (ovl): one row for each draw of a series

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `ovl_ovs_id` | TEXT | PK 1 |  | `ov1_series.ovs_id` |  |
| `ovl_drw_number` | INTEGER | PK 2 |  | `draw.drw_number` |  |
| `ovl_x` | INTEGER |  |  |  |  |
| `ovl_variance_exact` | TEXT |  |  |  |  |
| `ovl_factor_is_one` | INTEGER |  |  |  |  |
| `ovl_z_text` | TEXT |  | yes |  | exactly as supplied; NULL where the factor is exactly 1 |
| `ovl_score_lower_bound_text` | TEXT |  |  |  |  |
| `ovl_crossed` | INTEGER |  |  |  |  |
| `ovl_counted_before_result` | INTEGER |  |  |  |  |
| `ovl_counted_after_result` | INTEGER |  |  |  |  |

**`ov1_log`** (ovg): the log-factor and running sum of each lambda at a draw

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `ovg_ovs_id` | TEXT | PK 1 |  | `ov1_line.ovl_ovs_id` |  |
| `ovg_drw_number` | INTEGER | PK 2 |  | `ov1_line.ovl_drw_number` |  |
| `ovg_ovd_index` | INTEGER | PK 3 |  | `ov1_lambda.ovd_index` |  |
| `ovg_log_factor_text` | TEXT |  |  |  | a whole number too large for an INTEGER, as supplied |
| `ovg_running_log_text` | TEXT |  |  |  |  |

**`ov1_weight`** (ovw): the weight of each main number at a draw

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `ovw_ovs_id` | TEXT | PK 1 |  | `ov1_line.ovl_ovs_id` |  |
| `ovw_drw_number` | INTEGER | PK 2 |  | `ov1_line.ovl_drw_number` |  |
| `ovw_number` | INTEGER | PK 3 |  |  |  |
| `ovw_weight` | INTEGER |  |  |  |  |

**`ov1_member`** (ovm): each member of a draw's cohort, as stored

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `ovm_ovs_id` | TEXT | PK 1 |  | `ov1_line.ovl_ovs_id` |  |
| `ovm_drw_number` | INTEGER | PK 2 |  | `ov1_line.ovl_drw_number` |  |
| `ovm_variant_identity` | TEXT | PK 3 |  |  | NOT a foreign key: an old cohort can name a retired variant |
| `ovm_state` | TEXT |  |  |  |  |
| `ovm_reason` | TEXT |  | yes |  |  |

**`ov1_computed_in`** (ovc): the audit: how many counted forecasts were computed in each role

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `ovc_ovs_id` | TEXT | PK 1 |  | `ov1_line.ovl_ovs_id` |  |
| `ovc_drw_number` | INTEGER | PK 2 |  | `ov1_line.ovl_drw_number` |  |
| `ovc_role` | TEXT | PK 3 |  |  |  |
| `ovc_count` | INTEGER |  |  |  |  |

## G. tracing, and the dictionary

**`source_file`** (sfl): one row for each file the build read

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `sfl_path` | TEXT | PK 1 |  |  | from the tree's folder, forward slashes |
| `sfl_kind` | TEXT |  |  |  |  |
| `sfl_size` | INTEGER |  |  |  |  |
| `sfl_sha256` | TEXT |  | yes |  |  |
| `sfl_var_identity` | TEXT |  | yes | `variant.var_identity` |  |
| `sfl_drw_number` | INTEGER |  | yes | `draw.drw_number` |  |

**`dictionary`** (dic): one row for each field of each table and view: the field report

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `dic_table` | TEXT | PK 1 |  |  |  |
| `dic_field` | TEXT | PK 2 |  |  |  |
| `dic_meaning` | TEXT |  |  |  |  |
| `dic_unit` | TEXT |  | yes |  |  |
| `dic_null_means` | TEXT |  | yes |  |  |
| `dic_origin` | TEXT |  |  |  |  |
| `dic_source` | TEXT |  |  |  | the file and its exact heading or key |

## H. supplied views (a few, as the pattern)

**`v_draw_wide`** (view): a draw on one row, its numbers in recorded order

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `drw_number` | INTEGER |  | yes |  |  |
| `drw_has_drawn_results` | INTEGER |  | yes |  | the owner's stored field |
| `vdw_main_1` | - |  | yes |  |  |
| `vdw_main_2` | - |  | yes |  |  |
| `vdw_main_7` | - |  | yes |  |  |
| `vdw_powerball` | - |  | yes |  |  |

**`v_target_coverage`** (view): every draw from a variant's first target on: what is there for it

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `vtc_drw_number` | INTEGER |  | yes |  |  |
| `vtc_var_identity` | TEXT |  | yes |  |  |
| `vtc_state` | - |  | yes |  |  |

**`v_track_measure`** (view): the tall view: one row for each track, draw and measure

| Field | Type | Key | May be empty | Refers to | Note |
|---|---|---|---|---|---|
| `vtm_drw_number` | INTEGER |  | yes |  |  |
| `vtm_var_identity` | TEXT |  | yes |  |  |
| `vtm_type` | TEXT |  | yes |  |  |
| `vtm_mea_id` | - |  | yes |  |  |
| `vtm_observed` | REAL |  | yes |  |  |
| `vtm_expected` | REAL |  | yes |  |  |
| `vtm_Z_low` | REAL |  | yes |  |  |
| `vtm_Z_high` | REAL |  | yes |  |  |
