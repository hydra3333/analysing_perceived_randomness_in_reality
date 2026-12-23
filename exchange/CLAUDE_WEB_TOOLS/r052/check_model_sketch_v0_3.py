"""R-052 stage 3: the model sketch v0.3 run in SQLite, in memory, on invented rows only.

What this file is for
    It shows that the sketch (the common file and each game's own) is valid STRICT SQL, that its names follow the
    proposed rule, that its keys and CHECKs refuse what they should (each for the cause expected, not for any
    error) and ACCEPT the valid rows the reviewer found v0.2 would have refused, that all seventeen supplied views
    say what the design paper says on rows planted for the purpose, that each view's field has the type the
    dictionary states, that the owner's own objects are told from the supplied ones, and that the dictionary seed
    has an entry for every field and no entry without a field. It reads no tree and no result.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, sections 3 to 8 and 11.
Which of the project's own modules it uses
    sketch_reader_v0_3 (beside this file): the sketch as SQLite reports it, and the dictionary seed.
What uses it
    Nothing: it is evidence for the design paper.   Run:  python -I -B <this file>
"""
import re
import sqlite3
import sys
import tempfile
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sketch_reader_v0_3 as reader      # noqa: E402

# A digest-shaped text for the invented rows, and the facility's mark (the letters R052 as a whole number).
DIGEST = 'a' * 64
MARK = int.from_bytes(b'R052', 'big')
# One invented TARGET line's fields after its key and status, and one invented SCORE line's after its key.
LINE = f"'{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0"
SCORE = f"'{DIGEST}', 1, '{DIGEST}', 'DEV', 't'"
# Invented rows. Draws 1144 to 1146 have results and 1147 is pending. Variants A, B and D are due from 1145, C
# from 1146. Supplementary numbers are planted in the same invented game, so that the hit views are exercised.
INVENTED = f"""
INSERT INTO game (gam_id, gam_profile_version, gam_era_id, gam_first_drw_number, gam_supplementary_count,
                  gam_fair_any_prize, gam_fair_any_prize_FRACTION, gam_fair_bits_a_draw)
VALUES ('POWERBALL', 'P1', 'ERA', 1144, 0, 0.0227, '1/44', 0.15);
INSERT INTO barrel (bar_id, bar_low, bar_high, bar_drawn_count, bar_fair_hits_a_draw, bar_fair_hits_a_draw_FRACTION,
                    bar_fair_mean_rank, bar_fair_top_wins, bar_fair_top_wins_FRACTION, bar_fair_worst_wins,
                    bar_fair_worst_wins_FRACTION, bar_fair_tie, bar_fair_tie_FRACTION)
VALUES ('MAIN', 1, 35, 7, 1.4, '7/5', 18.0, 0.33, '1/3', 0.33, '1/3', 0.34, '1/3'),
       ('POWERBALL', 1, 20, 1, 0.05, '1/20', 10.5, 0.05, '1/20', 0.05, '1/20', 0.9, '9/10');
INSERT INTO division (dvn_number, dvn_fair_chance, dvn_fair_chance_FRACTION, dvn_fair_bits)
VALUES (8, 0.02, '1/50', 5.6), (9, 0.015, '3/200', 6.1);
INSERT INTO main_hit_chance (mhc_hits, mhc_fair_chance, mhc_fair_chance_FRACTION) VALUES (3, 0.125, '1/8');
INSERT INTO measure (mea_id, mea_level, mea_title, mea_is_tested, mea_is_approximate, mea_field_stem)
VALUES ('MR7.MAIN', 'TRACK', 'main hits', 1, 0, 'MR7_MAIN'), ('MR10.MAIN', 'METHOD', 'gain', 1, 1, 'MR10_MAIN');
INSERT INTO sort (srt_id, srt_mea_id, srt_title, srt_field_stem)
VALUES ('MR7.MAIN.Z', 'MR7.MAIN', 'by Z', 'MR7_MAIN_Z'), ('MR7.MAIN.RATE', 'MR7.MAIN', 'by rate', 'MR7_MAIN_RATE'),
       ('MR10.MAIN.Z', 'MR10.MAIN', 'by Z', 'MR10_MAIN_Z');
INSERT INTO event (evt_id, evt_title, evt_same_test_as_mea_id, evt_fair_rate, evt_fair_rate_FRACTION)
VALUES ('MR16.M3', 'at least 3 main hits', 'MR7.MAIN', 0.125, '1/8');
INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES (1144, 1), (1145, 1), (1146, 1), (1147, 0);
INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball,
                          dnm_bar_id, dnm_number)
VALUES (1145, 'MAIN', 1, 0, 0, 'MAIN', 21), (1145, 'MAIN', 2, 0, 0, 'MAIN', 9), (1145, 'MAIN', 3, 0, 0, 'MAIN', 4),
       (1145, 'MAIN', 4, 0, 0, 'MAIN', 30), (1145, 'MAIN', 5, 0, 0, 'MAIN', 2), (1145, 'MAIN', 6, 0, 0, 'MAIN', 17),
       (1145, 'MAIN', 7, 0, 0, 'MAIN', 35), (1145, 'POWERBALL', 1, 0, 1, 'POWERBALL', 11),
       (1145, 'SUPPLEMENTARY', 1, 1, 0, 'MAIN', 5), (1145, 'SUPPLEMENTARY', 2, 1, 0, 'MAIN', 12),
       (1145, 'SUPPLEMENTARY', 3, 1, 0, 'MAIN', 33);
INSERT INTO variant (var_identity, var_family, var_name, var_title, var_description, var_observation_view,
                     var_fingerprint, var_list_format, var_first_target_drw_number)
VALUES ('E_901/A_V1', 'E_901', 'A_V1', 'short', 'longer', 'UNORDERED_SET', '{DIGEST}', 'RESEARCH_LIST_V2', 1145),
       ('E_901/B_V1', 'E_901', 'B_V1', 'short', 'longer', 'UNORDERED_SET', '{DIGEST}', 'RESEARCH_LIST_V2', 1145),
       ('E_902/C_V1', 'E_902', 'C_V1', 'short', 'longer', 'UNORDERED_SET', '{DIGEST}', 'RESEARCH_LIST_V2', 1146),
       ('E_903/D_V1', 'E_903', 'D_V1', 'short', 'longer', 'UNORDERED_SET', '{DIGEST}', 'RESEARCH_LIST_V2', 1145);
INSERT INTO variant_game (vgm_var_identity, vgm_game, vgm_minimum_earlier_draws)
VALUES ('E_901/A_V1', 'POWERBALL', 1), ('E_901/A_V1', 'OZLOTTO', 1);
INSERT INTO forecast (fct_drw_number, fct_var_identity, fct_status, fct_reason, fct_view_digest, fct_content_digest,
                      fct_var_fingerprint, fct_rsv_version, fct_results_sha256, fct_computed_role,
                      fct_computed_tree_root, fct_result_was_on_file)
VALUES (1145, 'E_901/A_V1', 'FORECAST', NULL, {LINE}), (1146, 'E_901/A_V1', 'FORECAST', NULL, {LINE}),
       (1147, 'E_901/A_V1', 'FORECAST', NULL, {LINE}), (1145, 'E_901/B_V1', 'NO_FORECAST', 'METHOD_FAILED', {LINE}),
       (1147, 'E_901/B_V1', 'FORECAST', NULL, {LINE}), (1145, 'E_902/C_V1', 'FORECAST', NULL, {LINE}),
       (1146, 'E_902/C_V1', 'NO_FORECAST', 'INSUFFICIENT_HISTORY', {LINE}),
       (1147, 'E_902/C_V1', 'FORECAST', NULL, {LINE}), (1145, 'E_903/D_V1', 'FORECAST', NULL, {LINE}),
       (1146, 'E_903/D_V1', 'FORECAST', NULL, {LINE}), (1147, 'E_903/D_V1', 'FORECAST', NULL, {LINE});
INSERT INTO forecast_number (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number, fnm_forecast_score,
                             fnm_frozen_place)
VALUES (1145, 'E_901/A_V1', 'MAIN', 9, 2.5, 1), (1145, 'E_901/A_V1', 'MAIN', 3, 2.5, 2),
       (1145, 'E_901/A_V1', 'MAIN', 5, 1.0, 3), (1145, 'E_901/A_V1', 'MAIN', 35, 0.5, 4),
       (1147, 'E_901/A_V1', 'MAIN', 9, 2.5, 1);
INSERT INTO ticket_number (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position, tkn_number)
VALUES (1145, 'E_901/A_V1', 'MAIN', 'TOP', 1, 9), (1145, 'E_901/A_V1', 'MAIN', 'TOP', 2, 3),
       (1145, 'E_901/A_V1', 'MAIN', 'WORST', 1, 35), (1145, 'E_901/A_V1', 'MAIN', 'WORST', 2, 5);
INSERT INTO scoring (scg_drw_number, scg_var_identity, scg_fct_content_digest, scg_rsv_version, scg_results_sha256,
                     scg_computed_role, scg_computed_tree_root)
VALUES (1145, 'E_901/A_V1', {SCORE}), (1147, 'E_901/B_V1', {SCORE}), (1146, 'E_902/C_V1', {SCORE}),
       (1145, 'E_903/D_V1', {SCORE}), (1146, 'E_903/D_V1', {SCORE});
INSERT INTO ticket_result (tkr_drw_number, tkr_var_identity, tkr_type, tkr_main_matches, tkr_powerball_matches,
                           tkr_division)
VALUES (1145, 'E_901/A_V1', 'TOP', 1, 0, 9), (1145, 'E_901/A_V1', 'WORST', 1, 0, 0),
       (1145, 'E_903/D_V1', 'TOP', 2, 0, 9), (1146, 'E_903/D_V1', 'TOP', 3, 1, 9),
       (1145, 'E_903/D_V1', 'WORST', 0, 0, 0), (1146, 'E_903/D_V1', 'WORST', 1, 0, 8);
INSERT INTO report_inventory (rin_id, rin_format, rin_reported_to_drw_number, rin_is_complete)
VALUES (1, 'REPORT_INVENTORY_V1', 9999, 0);
INSERT INTO report_endpoint (rep_drw_number, rep_is_eligible, rep_is_held, rep_is_pending, rep_workbook_was_asked)
VALUES (1144, 0, 0, 0, 0), (1145, 1, 1, 0, 0), (1146, 1, NULL, NULL, NULL), (1147, 0, 0, 0, 0);
INSERT INTO report_coverage (rcv_drw_number, rcv_kind, rcv_file_is_present, rcv_is_current, rcv_is_valid,
                             rcv_is_loaded, rcv_reason)
VALUES (1145, 'TRACKS', 1, 1, 1, 1, NULL), (1146, 'TRACKS', 0, NULL, NULL, 0, 'no report was kept for this draw');
INSERT INTO track_ranking (trr_drw_number, trr_tree_root, trr_tracks, trr_tracks_with_scores, trr_tests_a_track,
                           trr_tests_in_scope)
VALUES (1145, 't', 8, 6, 1, 7);
INSERT INTO track_result (trk_drw_number, trk_var_identity, trk_type, trk_scored, trk_expected_targets, trk_missing,
                          trk_grid_tag, trk_low_n, trk_main_hits, trk_MR7_MAIN_observed, trk_MR7_MAIN_kind,
                          trk_MR7_MAIN_Z_low, trk_MR7_MAIN_Z_high, trk_RANKING_MR7_MAIN_Z, trk_RANKING_MR7_MAIN_RATE)
VALUES (1145, 'E_901/A_V1', 'TOP', 1, 1, 0, 'grid as declared', 1, 1, 1.0, 'exact', 2.5, 2.5, 1, 4),
       (1145, 'E_901/A_V1', 'WORST', 1, 1, 0, 'grid as declared', 1, 1, 1.0, 'bracket', -3.0, -2.1, 8, 2),
       (1145, 'E_903/D_V1', 'TOP', 1, 1, 0, 'grid as declared', 1, 2, 2.0, 'bracket', -0.5, 9e999, 3, 1),
       (1145, 'E_902/C_V1', 'TOP', 0, 0, 0, 'grid as declared', 1, 0, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO method_ranking (mtr_drw_number, mtr_methods, mtr_methods_with_scores, mtr_tests_a_method,
                            mtr_tests_in_scope, mtr_approximate_tests)
VALUES (1145, 4, 3, 1, 7, 3);
INSERT INTO method_result (mth_drw_number, mth_var_identity, mth_scored, mth_MR10_MAIN_observed_a_draw,
                           mth_MR10_MAIN_expected_a_draw, mth_MR10_MAIN_excess, mth_MR10_MAIN_kind,
                           mth_MR10_MAIN_Z_low, mth_MR10_MAIN_Z_high, mth_MR10_MAIN_Z_note, mth_RANKING_MR10_MAIN_Z)
VALUES (1145, 'E_901/A_V1', 1, 1.5, 1.2, 0.3, 'approximate', 0.4, 0.4, NULL, 1),
       (1145, 'E_902/C_V1', 0, NULL, NULL, NULL, NULL, NULL, NULL, 'no paired scored draw', NULL);
INSERT INTO hit_rate (hit_drw_number, hit_var_identity, hit_type, hit_evt_id, hit_scored, hit_grid_tag, hit_low_n,
                      hit_successes, hit_rate, hit_fair_rate, hit_expected, hit_Z, hit_RANKING_Z,
                      hit_k_3_is_attainable, hit_k_3, hit_needed_rate, hit_needed_ratio, hit_power_1_5x, hit_power_2x)
VALUES (1145, 'E_901/A_V1', 'TOP', 'MR16.M3', 40, 'grid as declared', 0, 9, 0.225, 0.125, 5.0, 1.6, 1,
        1, 12, 0.3, 2.4, 0.2, 0.6),
       (1145, 'E_901/A_V1', 'WORST', 'MR16.M3', 1, 'grid as declared', 1, 0, 0.0, 0.125, 0.125, -0.1, 2,
        0, NULL, NULL, NULL, NULL, NULL),
       (1145, 'E_902/C_V1', 'TOP', 'MR16.M3', 0, 'grid as declared', 1, NULL, NULL, NULL, NULL, NULL, NULL,
        NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO ov1_series (ovs_id, ovs_kernel_version, ovs_bar) VALUES ('EXPLORATORY', 'K1', '40');
INSERT INTO ov1_lambda (ovd_ovs_id, ovd_index, ovd_lambda, ovd_lambda_FRACTION) VALUES ('EXPLORATORY', 1, 0.25, '1/4');
INSERT INTO ov1_line (ovl_ovs_id, ovl_drw_number, ovl_x, ovl_variance, ovl_variance_FRACTION, ovl_factor_is_one,
                      ovl_z_text, ovl_score_lower_bound_text, ovl_crossed, ovl_counted_before_result,
                      ovl_counted_after_result)
VALUES ('EXPLORATORY', 1145, -3, 5.6, '28/5', 0, '-0.716114874039', '0.998765432109', 0, 4, 0),
       ('EXPLORATORY', 1146, 0, 0.0, '0/1', 1, NULL, '0.998765432109', 0, 4, 0);
"""
# What the coverage view must say of the planted rows, variant by variant, for draws 1144 to 1147.
EXPECTED_STATES = {
    'E_901/A_V1': ['not yet due', 'FORECAST, scored', 'HOLE: a FORECAST with no score',
                   'FORECAST, pending: the draw has no result yet'],
    'E_901/B_V1': ['not yet due', 'NO_FORECAST: METHOD_FAILED', 'HOLE: no line',
                   'CONTRADICTION: a score for a draw with no result'],
    'E_902/C_V1': ['not yet due', 'CONTRADICTION: a line before the first target',
                   'CONTRADICTION: a NO_FORECAST with a score', 'FORECAST, pending: the draw has no result yet'],
    'E_903/D_V1': ['not yet due', 'FORECAST, scored', 'FORECAST, scored',
                   'FORECAST, pending: the draw has no result yet']}
# The fields of a hit-rate row that the refusals below plant, and a valid scored row's values for them.
HIT_FIELDS = ('hit_drw_number, hit_var_identity, hit_type, hit_evt_id, hit_scored, hit_grid_tag, hit_low_n, '
              'hit_successes, hit_fair_rate, hit_k_3_is_attainable, hit_k_3, hit_needed_rate, hit_needed_ratio, '
              'hit_power_1_5x, hit_power_2x')
HIT_KEY = "1145, 'E_903/D_V1', 'TOP', 'MR16.M3', 5, 'grid as declared', 1"
# Statements that must be refused, each with the words SQLite must give as the cause.
REFUSED = [
    ('the stored Boolean takes 0 or 1 only', 'CHECK constraint failed',
     'INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES (1150, 2)'),
    ('a forecast needs its draw', 'FOREIGN KEY constraint failed',
     f"INSERT INTO forecast (fct_drw_number, fct_var_identity, fct_status, fct_view_digest, fct_content_digest, "
     f"fct_var_fingerprint, fct_rsv_version, fct_results_sha256, fct_computed_role, fct_computed_tree_root, "
     f"fct_result_was_on_file) VALUES (9999, 'E_901/A_V1', 'FORECAST', {LINE})"),
    ('one answer only for a draw and variant', 'UNIQUE constraint failed',
     f"INSERT INTO forecast (fct_drw_number, fct_var_identity, fct_status, fct_view_digest, fct_content_digest, "
     f"fct_var_fingerprint, fct_rsv_version, fct_results_sha256, fct_computed_role, fct_computed_tree_root, "
     f"fct_result_was_on_file) VALUES (1145, 'E_901/A_V1', 'FORECAST', {LINE})"),
    ('a FORECAST has no reason', 'CHECK constraint failed',
     "UPDATE forecast SET fct_reason = 'METHOD_FAILED' WHERE fct_drw_number = 1146 AND fct_status = 'FORECAST'"),
    ('a ticket number is one of its forecast\'s numbers', 'FOREIGN KEY constraint failed',
     "INSERT INTO ticket_number (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position, tkn_number) "
     "VALUES (1145, 'E_901/A_V1', 'MAIN', 'TOP', 3, 20)"),
    ('two numbers cannot share a frozen place', 'UNIQUE constraint failed',
     "INSERT INTO forecast_number (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number, fnm_forecast_score, "
     "fnm_frozen_place) VALUES (1145, 'E_901/A_V1', 'MAIN', 6, 1.0, 2)"),
    ('a ticket result needs its scoring', 'FOREIGN KEY constraint failed',
     "INSERT INTO ticket_result (tkr_drw_number, tkr_var_identity, tkr_type, tkr_main_matches, tkr_division) "
     "VALUES (1146, 'E_901/A_V1', 'TOP', 0, 0)"),
    ('a report that is loaded has no reason for not being loaded', 'CHECK constraint failed',
     "UPDATE report_coverage SET rcv_reason = 'x' WHERE rcv_drw_number = 1145"),
    ('a report that is loaded is present, current and valid', 'CHECK constraint failed',
     "UPDATE report_coverage SET rcv_is_current = NULL WHERE rcv_drw_number = 1145"),
    ('what the inventory says of a draw is known together, or not at all', 'CHECK constraint failed',
     "UPDATE report_endpoint SET rep_is_pending = 0 WHERE rep_drw_number = 1146"),
    ('STRICT: text is not taken for a whole number', 'cannot store TEXT value in INTEGER column',
     "INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES ('soon', 0)"),
    ('a draw number is never empty', 'NOT NULL constraint failed',
     'INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES (NULL, 0)'),
    ('a Powerball comes from the Powerball barrel', 'CHECK constraint failed',
     "INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball, "
     "dnm_bar_id, dnm_number) VALUES (1146, 'POWERBALL', 1, 0, 1, 'MAIN', 7)"),
    ('the owner\'s flag follows the role: a main number is not flagged a supplementary', 'CHECK constraint failed',
     "INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball, "
     "dnm_bar_id, dnm_number) VALUES (1146, 'MAIN', 1, 1, 0, 'MAIN', 7)"),
    ('the owner\'s flag follows the role: the Powerball is flagged', 'CHECK constraint failed',
     "INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball, "
     "dnm_bar_id, dnm_number) VALUES (1146, 'POWERBALL', 1, 0, 0, 'POWERBALL', 7)"),
    ('a supplementary\'s drawn order runs 1 to 3', 'CHECK constraint failed',
     "INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball, "
     "dnm_bar_id, dnm_number) VALUES (1146, 'SUPPLEMENTARY', 4, 1, 0, 'MAIN', 7)"),
    ('a number is drawn once in a barrel at a draw: a supplementary is not also a main', 'UNIQUE constraint failed',
     "INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball, "
     "dnm_bar_id, dnm_number) VALUES (1146, 'SUPPLEMENTARY', 1, 1, 0, 'MAIN', 9), (1146, 'MAIN', 1, 0, 0, 'MAIN', 9)"),
    ('a variant\'s identity is its family and name', 'CHECK constraint failed',
     "UPDATE variant SET var_name = 'OTHER' WHERE var_identity = 'E_901/A_V1'"),
    ('family and name are a key of their own', 'UNIQUE constraint failed',
     "UPDATE variant SET var_family = 'E_901', var_name = 'A_V1', var_identity = 'E_901/A_V1' "
     "WHERE var_identity = 'E_901/B_V1'"),
    ('E and the fingerprint it was written for are known together', 'CHECK constraint failed',
     "UPDATE variant SET var_established_drw_number = 1144 WHERE var_identity = 'E_901/A_V1'"),
    ('hit rates: a scored track has the file\'s fair rate', 'CHECK constraint failed',
     f"INSERT INTO hit_rate ({HIT_FIELDS}) VALUES ({HIT_KEY}, 1, NULL, 0, NULL, NULL, NULL, NULL, NULL)"),
    ('hit rates: an unscored track has none of the file\'s figures', 'CHECK constraint failed',
     f"INSERT INTO hit_rate ({HIT_FIELDS}) VALUES ({HIT_KEY}, NULL, 0.125, NULL, NULL, NULL, NULL, NULL, NULL)"),
    ('hit rates: "attainable" needs the five numbers', 'CHECK constraint failed',
     f"INSERT INTO hit_rate ({HIT_FIELDS}) VALUES ({HIT_KEY}, 1, 0.125, 1, NULL, NULL, NULL, NULL, NULL)"),
    ('hit rates: "not attainable" has none of the five numbers', 'CHECK constraint failed',
     f"INSERT INTO hit_rate ({HIT_FIELDS}) VALUES ({HIT_KEY}, 1, 0.125, 0, 4, 0.8, 6.4, 0.1, 0.2)"),
    ('hit rates: the five cells are numbers together, never some of them', 'CHECK constraint failed',
     f"INSERT INTO hit_rate ({HIT_FIELDS}) VALUES ({HIT_KEY}, 1, 0.125, 1, 4, 0.8, NULL, 0.1, 0.2)"),
    ('a second row in the one-row build table', 'CHECK constraint failed',
     f"INSERT INTO build (bld_id, bld_gam_id, bld_tree_role, bld_tree_root, bld_pc, bld_last_drw_number, "
     f"bld_rsv_version, bld_results_sha256, bld_science_identity_sha256, bld_report_inventory_state, "
     f"bld_engine_fingerprint, bld_reporting_fingerprint, bld_definition_version, bld_loader_version, bld_stamp, "
     f"bld_sqlite_version, bld_database_fingerprint, bld_job_ending) VALUES (2, 'POWERBALL', 'DEV', 't', 'pc', 1146, "
     f"1, '{DIGEST}', '{DIGEST}', 'ABSENT', 'e', 'r', 3, '1', '20261223_025612347', '3', '{DIGEST}', 'finished')"),
    ('an inventory that was read has its digest', 'CHECK constraint failed',
     f"INSERT INTO build (bld_id, bld_gam_id, bld_tree_role, bld_tree_root, bld_pc, bld_last_drw_number, "
     f"bld_rsv_version, bld_results_sha256, bld_science_identity_sha256, bld_report_inventory_state, "
     f"bld_engine_fingerprint, bld_reporting_fingerprint, bld_definition_version, bld_loader_version, bld_stamp, "
     f"bld_sqlite_version, bld_database_fingerprint, bld_job_ending) VALUES (1, 'POWERBALL', 'DEV', 't', 'pc', 1146, "
     f"1, '{DIGEST}', '{DIGEST}', 'READ', 'e', 'r', 3, '1', '20261223_025612347', '3', '{DIGEST}', 'finished')"),
    ('a supplied table has its acronym and its description', 'CHECK constraint failed',
     "INSERT INTO supplied_object (sob_name, sob_type) VALUES ('a_table', 'table')")]
# The owner's own objects, made after the build, to show how they are told from the supplied ones.
HIS_WORK = """
CREATE TABLE my_table (drw_number INTEGER PRIMARY KEY REFERENCES draw (drw_number), note TEXT) STRICT;
CREATE INDEX my_index ON my_table (note);
CREATE VIEW my_view AS SELECT drw_number, note FROM my_table;
CREATE TRIGGER my_trigger AFTER INSERT ON my_table BEGIN SELECT 1; END;
INSERT INTO my_table (drw_number, note) VALUES (1145, 'look again');
ANALYZE;
"""
# Oz Lotto's draw on one line: a drawn draw and a pending one, for that game's own form of v_draw_wide.
OZ_ROWS = """
INSERT INTO barrel (bar_id, bar_low, bar_high, bar_drawn_count, bar_fair_hits_a_draw, bar_fair_hits_a_draw_FRACTION,
                    bar_fair_mean_rank, bar_fair_top_wins, bar_fair_top_wins_FRACTION, bar_fair_worst_wins,
                    bar_fair_worst_wins_FRACTION, bar_fair_tie, bar_fair_tie_FRACTION)
VALUES ('MAIN', 1, 47, 7, 1.04, '49/47', 24.0, 0.33, '1/3', 0.33, '1/3', 0.34, '1/3');
INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES (1475, 1), (1476, 0);
INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball,
                          dnm_bar_id, dnm_number)
VALUES (1475, 'MAIN', 1, 0, 0, 'MAIN', 40), (1475, 'MAIN', 2, 0, 0, 'MAIN', 7), (1475, 'MAIN', 3, 0, 0, 'MAIN', 19),
       (1475, 'MAIN', 4, 0, 0, 'MAIN', 3), (1475, 'MAIN', 5, 0, 0, 'MAIN', 28), (1475, 'MAIN', 6, 0, 0, 'MAIN', 45),
       (1475, 'MAIN', 7, 0, 0, 'MAIN', 11), (1475, 'SUPPLEMENTARY', 1, 1, 0, 'MAIN', 33),
       (1475, 'SUPPLEMENTARY', 2, 1, 0, 'MAIN', 2), (1475, 'SUPPLEMENTARY', 3, 1, 0, 'MAIN', 16);
"""


def fields_of(database, name: str) -> list:
    """A table's or a view's field names, in order, as SQLite reports them."""
    return [row[1] for row in database.execute(f'PRAGMA table_info({name})')]


def view_types(database, views, seed: dict) -> tuple:
    """Each view's fields against the type the dictionary states, on the planted rows.
    Returns (wrong, seen): the fields whose values have another type, and how many fields had a value to judge."""
    wrong, seen = [], 0
    for view in views:
        names = [f[0] for f in view.fields]
        rows = database.execute(f'SELECT {", ".join(f"typeof({name})" for name in names)} FROM {view.name}').fetchall()
        for index, name in enumerate(names):
            found = {row[index] for row in rows} - {'null'}
            seen += bool(found)
            if found - {seed[name][5].lower()}:
                wrong.append(f'{name}: {sorted(found)}, stated {seed[name][5]}')
    return wrong, seen


def main() -> int:
    """Run every check and print each as yes or NO. Returns 0 if all are yes, else 1."""
    results = []

    def show(words: str, right: bool) -> None:
        results.append(right)
        first, _, rest = words.partition('\n')
        print(textwrap.fill(f'  {"yes" if right else "NO "}  {first}', 118, subsequent_indent='       ',
                            break_long_words=False, break_on_hyphens=False) + ('\n' + rest if rest else ''))

    database = reader.open_sketch('POWERBALL')
    things, references = reader.read_sketch(database, 'POWERBALL')
    oz = reader.open_sketch('OZLOTTO')
    oz_things, _ = reader.read_sketch(oz, 'OZLOTTO')
    tables = [thing for thing in things if thing.kind == 'table']
    views = [thing for thing in things if thing.kind == 'view']
    names = [f[0] for thing in things for f in thing.fields]
    oz_only = [f[0] for thing in oz_things for f in thing.fields if f[0] not in names]
    print(f'SQLite {sqlite3.sqlite_version}; the sketch v0.3: {len(tables)} tables, {len(views)} views, '
          f'{len(references)} enforced references;')
    print(f'{len(names)} fields in Powerball\'s form, {len(names) + len(oz_only)} with the {len(oz_only)} that are '
          f'Oz Lotto\'s own')

    print('\n1. Structure and names (both games\' forms)')
    show('every table is STRICT', all(thing.sql.rstrip().endswith(('STRICT', 'WITHOUT ROWID')) and 'STRICT' in
                                      thing.sql.rsplit(')', 1)[1] for thing in tables))
    acronyms = [thing.acronym for thing in things]
    show(f'every table and view has its own acronym ({len(set(acronyms))} of {len(things)})',
         len(set(acronyms)) == len(things) and all(len(acronym) == 3 for acronym in acronyms))
    stray = [f[0] for thing in things + oz_things for f in thing.fields if not f[0].startswith(thing.acronym + '_')]
    show(f'every field of every table AND view begins with its acronym{": " + ", ".join(stray) if stray else ""}',
         not stray)
    show('the definition carries its version (3) and the facility\'s mark',
         database.execute('PRAGMA user_version').fetchone()[0] == 3
         and database.execute('PRAGMA application_id').fetchone()[0] == MARK)
    show('the two games\' databases differ in one view only, v_draw_wide, under the same name',
         [t.name for t in things] == [t.name for t in oz_things]
         and [t.name for t, o in zip(things, oz_things) if t.fields != o.fields] == ['v_draw_wide'])
    single = [thing.name for thing in tables if thing.single_row]
    show(f'the tables held to one row are found: {", ".join(single)}', single == ['build', 'report_inventory'])
    fractions = [name for name in names if name.endswith('_FRACTION')]
    show(f'every exact fraction has its number beside it under the same name ({len(fractions)} pairs)',
         all(name[:-len('_FRACTION')] in names for name in fractions))

    print('\n2. The dictionary seed against the sketch, both ways')
    seed = reader.seed()
    every = names + oz_only
    missing, extra = [name for name in every if name not in seed], [name for name in seed if name not in every]
    show(f'every field has an entry ({len(every)} fields){": " + ", ".join(missing) if missing else ""}', not missing)
    show(f'every entry has a field ({len(seed)} entries){": " + ", ".join(extra) if extra else ""}', not extra)
    poor = [name for name, entry in seed.items() if entry[0] not in ('IN', 'CALC', 'LOADER', 'VIEW')
            or not entry[1] or not entry[2]]
    show('every entry has an origin, a source and a meaning', not poor)
    silent = [f[0] for thing in tables for f in thing.fields if not f[2] and not seed[f[0]][4]]
    show(f'every field that may be empty says what empty means{": " + ", ".join(silent) if silent else ""}',
         not silent)
    view_fields = [f[0] for thing in things + oz_things if thing.kind == 'view' for f in thing.fields]
    untyped = [name for name in view_fields if seed[name][0] != 'VIEW' or not seed[name][5]]
    show(f'every field of a view has a stated type ({len(set(view_fields))} fields), and only a view\'s field has',
         not untyped and all(seed[f[0]][0] != 'VIEW' for thing in tables for f in thing.fields))

    print('\n3. Invented rows: the valid rows v0.2 would have refused are accepted')
    database.executescript(INVENTED)
    show('no foreign key is broken, and SQLite finds the database sound',
         not database.execute('PRAGMA foreign_key_check').fetchall()
         and database.execute('PRAGMA integrity_check').fetchone()[0] == 'ok')
    hit = database.execute('SELECT hit_type, hit_var_identity, hit_successes, hit_fair_rate, hit_k_3_is_attainable, '
                           'hit_k_3 FROM hit_rate ORDER BY hit_var_identity, hit_type').fetchall()
    show('hit rates: a scored row; a scored row whose 3 sigma is "not attainable at this n"; an UNSCORED row with '
         'no fair rate of the file\'s (v0.2 required one)',
         hit == [('TOP', 'E_901/A_V1', 9, 0.125, 1, 12), ('WORST', 'E_901/A_V1', 0, 0.125, 0, None),
                 ('TOP', 'E_902/C_V1', None, None, None, None)])
    show('the event\'s fair chance is there for the unscored track all the same (the event table)',
         database.execute("SELECT evt_fair_rate FROM hit_rate JOIN event ON evt_id = hit_evt_id "
                          "WHERE hit_successes IS NULL").fetchall() == [(0.125,)])
    show('an inventory that names a draw outside this database is stored as found (no foreign key)',
         database.execute('SELECT rin_reported_to_drw_number FROM report_inventory').fetchall() == [(9999,)])
    show('a draw whose inventory facts are not known holds NULLs, apart from a draw that is not held',
         database.execute('SELECT rep_drw_number, rep_is_eligible, rep_is_held FROM report_endpoint '
                          'ORDER BY rep_drw_number').fetchall() == [(1144, 0, 0), (1145, 1, 1), (1146, 1, None),
                                                                    (1147, 0, 0)])

    print('\n4. The seventeen supplied views on the planted rows')
    found = {}
    for draw, identity, state in database.execute('SELECT vtc_drw_number, vtc_var_identity, vtc_state FROM '
                                                  'v_target_coverage ORDER BY vtc_var_identity, vtc_drw_number'):
        found.setdefault(identity, []).append(state)
    show('v_target_coverage gives every variant a row at every draw, in the seven states planted',
         found == EXPECTED_STATES)
    wide = {row[0]: row[1:] for row in database.execute(
        'SELECT vdw_drw_number, vdw_has_drawn_results, vdw_as_drawn_ball_1, vdw_as_drawn_ball_2, vdw_as_drawn_ball_3, '
        'vdw_as_drawn_ball_4, vdw_as_drawn_ball_5, vdw_as_drawn_ball_6, vdw_as_drawn_ball_7, vdw_powerball_ball '
        'FROM v_draw_wide')}
    show('v_draw_wide, Powerball\'s form: key, flag, as_drawn_ball_1 to 7 in drawn order, powerball_ball; a pending '
         'draw all empty', fields_of(database, 'v_draw_wide')[-1] == 'vdw_powerball_ball'
         and wide[1145] == (1, 21, 9, 4, 30, 2, 17, 35, 11) and wide[1147] == (0,) + (None,) * 8)
    oz.executescript(OZ_ROWS)
    oz_wide = {row[0]: row[1:] for row in oz.execute(
        'SELECT vdw_drw_number, vdw_has_drawn_results, vdw_as_drawn_ball_1, vdw_as_drawn_ball_2, vdw_as_drawn_ball_3, '
        'vdw_as_drawn_ball_4, vdw_as_drawn_ball_5, vdw_as_drawn_ball_6, vdw_as_drawn_ball_7, '
        'vdw_as_drawn_supp_ball_1, vdw_as_drawn_supp_ball_2, vdw_as_drawn_supp_ball_3 FROM v_draw_wide')}
    show('v_draw_wide, Oz Lotto\'s form: as_drawn_ball_1 to 7, then as_drawn_supp_ball_1 to 3; no Powerball field',
         'vdw_powerball_ball' not in fields_of(oz, 'v_draw_wide')
         and oz_wide[1475] == (1, 40, 7, 19, 3, 28, 45, 11, 33, 2, 16) and oz_wide[1476] == (0,) + (None,) * 10)
    show('v_draw_sorted: the mains in rising order, as a score line holds them',
         [row[0] for row in database.execute('SELECT vds_number FROM v_draw_sorted WHERE vds_drw_number = 1145 '
                                             'ORDER BY vds_sorted_place')] == [2, 4, 9, 17, 21, 30, 35])
    hits = {(row[0], row[1]): row[2:] for row in database.execute(
        'SELECT vfh_drw_number, vfh_number, vfh_was_drawn, vfh_supplementary_drawn_order FROM v_forecast_number_hit')}
    show('v_forecast_number_hit: a main hit; a miss; a supplementary (which one, and not a main hit); pending unknown',
         hits == {(1145, 9): (1, 0), (1145, 3): (0, 0), (1145, 5): (0, 1), (1145, 35): (1, 0), (1147, 9): (None, None)})
    ticket = database.execute("SELECT vth_type, vth_position, vth_number, vth_was_drawn, "
                              "vth_supplementary_drawn_order FROM v_ticket_number_hit ORDER BY 1, 2").fetchall()
    show('v_ticket_number_hit: the tickets in their recorded order, WORST from the last place backwards',
         ticket == [('TOP', 1, 9, 1, 0), ('TOP', 2, 3, 0, 0), ('WORST', 1, 35, 1, 0), ('WORST', 2, 5, 0, 1)])
    show('v_forecast_number_rank: two numbers scored equally share mid-rank 1.5 and keep frozen places 1 and 2',
         database.execute('SELECT vfr_number, vfr_frozen_place, vfr_mid_rank FROM v_forecast_number_rank WHERE '
                          'vfr_drw_number = 1145 ORDER BY vfr_frozen_place').fetchall()
         == [(9, 1, 1.5), (3, 2, 1.5), (5, 3, 3.0), (35, 4, 4.0)])
    running = database.execute("SELECT vdr_type, vdr_drw_number, vdr_dvn_number, vdr_scored_so_far, vdr_wins_so_far "
                               "FROM v_track_division_running WHERE vdr_var_identity = 'E_903/D_V1' "
                               "ORDER BY 1, 2, 3").fetchall()
    show('v_track_division_running: wins THROUGH each draw; the later win at 1146 is not in the row for 1145; a '
         'division never won shows 0 with its scored draws',
         running == [('TOP', 1145, 8, 1, 0), ('TOP', 1145, 9, 1, 1), ('TOP', 1146, 8, 2, 0), ('TOP', 1146, 9, 2, 2),
                     ('WORST', 1145, 8, 1, 0), ('WORST', 1145, 9, 1, 0), ('WORST', 1146, 8, 2, 1),
                     ('WORST', 1146, 9, 2, 0)])
    show('v_track_division_running: a track with no scored draw has no row (no chance to win is not nought wins)',
         not database.execute("SELECT 1 FROM v_track_division_running WHERE vdr_var_identity = 'E_902/C_V1'"
                              ).fetchall())
    so_far = database.execute("SELECT vtr_drw_number, vtr_scored_so_far, vtr_main_hits_so_far, "
                              "round(vtr_main_above_luck_so_far, 9), round(vtr_powerball_above_luck_so_far, 9) FROM "
                              "v_track_running WHERE vtr_var_identity = 'E_903/D_V1' AND vtr_type = 'TOP' ORDER BY 1"
                              ).fetchall()
    show('v_track_running: hits so far less luck (1.4 mains and 0.05 Powerballs a draw), draw by draw',
         so_far == [(1145, 1, 2, 0.6, -0.05), (1146, 2, 5, 2.2, 0.9)])
    tall = database.execute("SELECT vtm_var_identity, vtm_type, vtm_mea_id, vtm_kind, vtm_Z_low, vtm_Z_high FROM "
                            "v_track_measure ORDER BY 1, 2").fetchall()
    show('v_track_measure: one row a track and measure, an unbounded end kept as infinite, an unscored track empty',
         tall == [('E_901/A_V1', 'TOP', 'MR7.MAIN', 'exact', 2.5, 2.5),
                  ('E_901/A_V1', 'WORST', 'MR7.MAIN', 'bracket', -3.0, -2.1),
                  ('E_902/C_V1', 'TOP', 'MR7.MAIN', None, None, None),
                  ('E_903/D_V1', 'TOP', 'MR7.MAIN', 'bracket', -0.5, float('inf'))])
    ranks = database.execute("SELECT vtk_srt_id, vtk_rank FROM v_track_rank WHERE vtk_var_identity = 'E_901/A_V1' "
                             "AND vtk_type = 'TOP' ORDER BY 1").fetchall()
    show('v_track_rank: one row a SORT, so a measure\'s two rankings stay apart; ranks as reported, gaps and all',
         ranks == [('MR7.MAIN.RATE', 4), ('MR7.MAIN.Z', 1)]
         and database.execute('SELECT count(*) FROM v_track_rank').fetchone()[0] == 8)
    glance = database.execute('SELECT vag_var_identity, vag_type, vag_tests_with_z, vag_tests_at_plus_2, '
                              'vag_tests_at_minus_2 FROM v_at_a_glance_counts ORDER BY 1, 2').fetchall()
    show('v_at_a_glance_counts: at +2 by Z_low, at -2 by Z_high; an interval straddling nought in neither; an '
         'unscored track 0, 0',
         glance == [('E_901/A_V1', 'TOP', 1, 1, 0), ('E_901/A_V1', 'WORST', 1, 0, 1), ('E_902/C_V1', 'TOP', 0, 0, 0),
                    ('E_903/D_V1', 'TOP', 1, 0, 0)])
    show('v_method_measure and v_method_rank: an approximate measure\'s tails empty, Z the same at both ends; an '
         'undefined Z with its note',
         database.execute('SELECT vmm_mea_id, vmm_excess, vmm_P_up_low, vmm_Z_low, vmm_Z_high, vmm_Z_note FROM '
                          'v_method_measure ORDER BY vmm_var_identity').fetchall()
         == [('MR10.MAIN', 0.3, None, 0.4, 0.4, None), ('MR10.MAIN', None, None, None, None, 'no paired scored draw')]
         and database.execute('SELECT vmk_srt_id, vmk_rank FROM v_method_rank ORDER BY vmk_var_identity').fetchall()
         == [('MR10.MAIN.Z', 1), ('MR10.MAIN.Z', None)])
    show('v_ov1_line_numeric: the exact text read as a number; an undefined Z stays empty',
         database.execute('SELECT von_drw_number, von_z, von_variance FROM v_ov1_line_numeric ORDER BY 1').fetchall()
         == [(1145, -0.716114874039, 5.6), (1146, None, 0.0)])
    show('v_fair_one_in: each fair chance with its fraction and "one in" odds, of every kind',
         database.execute('SELECT vfo_what, vfo_key, vfo_fair_chance_FRACTION, round(vfo_one_in, 6) FROM '
                          'v_fair_one_in ORDER BY 1, 2').fetchall()
         == [('any prize', 'ANY', '1/44', 44.052863), ('division', '8', '1/50', 50.0),
             ('division', '9', '3/200', 66.666667), ('event', 'MR16.M3', '1/8', 8.0), ('main hits', '3', '1/8', 8.0)])
    show('v_results_version_unmatched: every record whose version has no ledger line is listed (11 and 5)',
         database.execute('SELECT vru_record, count(*) FROM v_results_version_unmatched GROUP BY 1 ORDER BY 1'
                          ).fetchall() == [('forecast', 11), ('score', 5)])
    doubled, misread = [], []
    supplied = {thing.name for thing in things}
    for view in views:
        key, reads, _ = reader.VIEW_CONTRACTS[view.name]
        rows = database.execute(f'SELECT {", ".join(key)} FROM {view.name}').fetchall()
        if len(rows) != len(set(rows)) or not set(key) <= {f[0] for f in view.fields}:
            doubled.append(view.name)
        words = set(re.findall(r'\w+', re.sub(r'--.*', '', view.sql))) - {view.name}     # not its comments' words
        if words & supplied != set(reads):
            misread.append(view.name)
    show(f'each view\'s stated logical key is unique on the planted rows{": " + ", ".join(doubled) if doubled else ""}',
         not doubled and set(reader.VIEW_CONTRACTS) == {view.name for view in views})
    show(f'each view reads exactly the tables and views its contract names'
         f'{": " + ", ".join(misread) if misread else ""}', not misread)
    database.commit()

    print('\n5. What must be refused, each for its own cause')
    for words, cause, statement in REFUSED:
        try:
            database.execute(statement)
            database.rollback()
            show(f'{words}: NOT REFUSED', False)
        except sqlite3.Error as fault:
            database.rollback()
            show(f'{words}\n         {str(fault)[:90]}', cause in str(fault))

    print('\n6. The dictionary inside the database, and his own objects told from the supplied ones')
    database.executemany('INSERT INTO supplied_object (sob_name, sob_type, sob_acronym, sob_description) '
                         'VALUES (?, ?, ?, ?)', [(t.name, t.kind, t.acronym, t.words) for t in things])
    database.executemany(
        'INSERT INTO dictionary (dic_table, dic_field, dic_position, dic_type, dic_meaning, dic_unit, dic_null_means, '
        'dic_origin, dic_source) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
        [(t.name, f[0], place, f[1] or seed[f[0]][5], seed[f[0]][2], seed[f[0]][3] or None, seed[f[0]][4] or None,
          seed[f[0]][0], seed[f[0]][1]) for t in things for place, f in enumerate(t.fields, 1)])
    report = database.execute('SELECT count(*), count(DISTINCT vdc_table), sum(vdc_table_type = \'view\') FROM '
                              'v_dictionary_report').fetchone()
    show(f'v_dictionary_report: every field of every table and view, with its table\'s own words ({report[0]} '
         f'fields of {report[1]} objects)', report[0] == len(names) and report[1] == len(things)
         and not database.execute('PRAGMA foreign_key_check').fetchall())
    size = database.execute('SELECT sum(length(dic_table) + length(dic_field) + length(dic_meaning) + '
                            'length(dic_source) + coalesce(length(dic_unit), 0) + coalesce(length(dic_null_means), 0)) '
                            'FROM dictionary').fetchone()[0]
    print(f'         the sketch\'s dictionary text: {size:,} characters for {len(names)} fields '
          f'(about {size // len(names)} a field)')
    wrong, seen = view_types(database, views, seed)
    show(f'every view field has the type the dictionary states, on the planted rows ({seen} of '
         f'{sum(len(v.fields) for v in views)} fields had a value to judge){": " + "; ".join(wrong) if wrong else ""}',
         not wrong)
    database.commit()
    database.executescript(HIS_WORK)
    his = database.execute("SELECT type, name FROM sqlite_master WHERE name NOT LIKE 'sqlite\\_%' ESCAPE '\\' "
                           "AND name NOT IN (SELECT sob_name FROM supplied_object) ORDER BY name").fetchall()
    show('exactly his four objects are found (a table, an index, a view, a trigger), and none of SQLite\'s own',
         his == [('index', 'my_index'), ('table', 'my_table'), ('trigger', 'my_trigger'), ('view', 'my_view')])
    own = [row[0] for row in database.execute("SELECT name FROM sqlite_master WHERE name LIKE 'sqlite\\_%' "
                                              "ESCAPE '\\'")]
    show(f'SQLite\'s own objects are there ({len(own)}, sqlite_stat1 among them) and are never taken for his',
         'sqlite_stat1' in own)

    print('\n7. The loading settings belong to the loading connection only')
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'built.sqlite'
        loading = sqlite3.connect(path)
        loading.execute('PRAGMA journal_mode = OFF')
        loading.execute('PRAGMA synchronous = OFF')
        loading.executescript(reader.sketch_text('POWERBALL'))
        while_loading = (loading.execute('PRAGMA journal_mode').fetchone()[0],
                         loading.execute('PRAGMA synchronous').fetchone()[0])
        loading.close()
        later = sqlite3.connect(path)
        after = (later.execute('PRAGMA journal_mode').fetchone()[0], later.execute('PRAGMA synchronous').fetchone()[0],
                 later.execute('PRAGMA foreign_keys').fetchone()[0], later.execute('PRAGMA user_version').fetchone()[0])
        later.close()
    show(f'while loading: journal {while_loading[0]}, synchronous {while_loading[1]}; a later connection to the same '
         f'file: journal {after[0]}, synchronous {after[1]}',
         while_loading == ('off', 0) and after[:2] == ('delete', 2))
    show(f'foreign keys are OFF again on that later connection until it sets them ({after[2]}); the definition\'s '
         f'version stays in the file ({after[3]})', after[2:] == (0, 3))

    print('\nMODEL SKETCH v0.3 - END - ' + ('every line yes' if all(results) else 'NOT every line yes'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
