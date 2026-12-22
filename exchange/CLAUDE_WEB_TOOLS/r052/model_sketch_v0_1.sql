-- R-052 stage 3, the model as SQL: a SKETCH for review, version 0.1 (23 December 2026). Not the built definition.
-- One database for each game. Every name here is a proposal for the owner. STRICT on every table (his setting).
-- Each field begins with its table's acronym; a field that refers to another table carries that table's field name
-- after it (fct_drw_number refers to drw_number). The two wide tables of report values (trk, mth) are shown here
-- with their fixed fields and ONE measure as the pattern; section 4.6 of the design paper says how the rest follow.
-- Run by check_model_sketch.py, on invented rows only.

PRAGMA foreign_keys = ON;
PRAGMA recursive_triggers = ON;

-- ---------------------------------------------------------------- A. the build, the game and its fair reference

CREATE TABLE build (                          -- bld: one row: what this database was built from
    bld_id                        INTEGER NOT NULL PRIMARY KEY CHECK (bld_id = 1),
    bld_gam_id                    TEXT    NOT NULL REFERENCES game (gam_id),
    bld_tree_role                 TEXT    NOT NULL CHECK (bld_tree_role IN ('DEV', 'QA', 'PROD')),
    bld_tree_root                 TEXT    NOT NULL,
    bld_pc                        TEXT    NOT NULL,
    bld_last_drw_number           INTEGER NOT NULL REFERENCES draw (drw_number),     -- N, the last accepted draw
    bld_rsv_version               INTEGER NOT NULL,
    bld_results_sha256            TEXT    NOT NULL CHECK (length(bld_results_sha256) = 64),
    bld_science_identity_sha256   TEXT    NOT NULL CHECK (length(bld_science_identity_sha256) = 64),
    bld_report_inventory_sha256   TEXT             CHECK (length(bld_report_inventory_sha256) = 64),
    bld_engine_fingerprint        TEXT    NOT NULL,
    bld_reporting_fingerprint     TEXT    NOT NULL,
    bld_definition_version        INTEGER NOT NULL,
    bld_loader_version            TEXT    NOT NULL,
    bld_job_ending                TEXT    NOT NULL,       -- the latest covering job's ending for this game, as written
    bld_report_only_failure       TEXT                    -- set aside under choice 7; NULL if there was none
) STRICT;

CREATE TABLE game (                           -- gam: one row: the game's definition, and what fair draws give
    gam_id                        TEXT    NOT NULL PRIMARY KEY CHECK (gam_id IN ('POWERBALL', 'OZLOTTO')),
    gam_profile_version           TEXT    NOT NULL,
    gam_era_id                    TEXT    NOT NULL,
    gam_first_drw_number          INTEGER NOT NULL CHECK (gam_first_drw_number > 0),
    gam_supplementary_count       INTEGER NOT NULL CHECK (gam_supplementary_count IN (0, 3)),
    gam_fair_any_prize_exact      TEXT    NOT NULL,       -- an exact fraction as text, 'p/q'
    gam_fair_any_prize            REAL    NOT NULL,
    gam_fair_bits_a_draw          REAL    NOT NULL
) STRICT;

CREATE TABLE barrel (                         -- bar: one row for each barrel drawn from
    bar_id                        TEXT    NOT NULL PRIMARY KEY CHECK (bar_id IN ('MAIN', 'POWERBALL')),
    bar_low                       INTEGER NOT NULL,
    bar_high                      INTEGER NOT NULL,
    bar_drawn_count               INTEGER NOT NULL,
    bar_fair_hits_a_draw_exact    TEXT    NOT NULL,
    bar_fair_hits_a_draw          REAL    NOT NULL,
    bar_fair_mean_rank            REAL    NOT NULL,       -- (S + 1) / 2 for S numbers: luck for MR5 and MR5.FROZEN
    bar_fair_top_wins_exact       TEXT    NOT NULL,       -- MR11: the fair chance a draw that TOP has more hits
    bar_fair_top_wins             REAL    NOT NULL,
    bar_fair_worst_wins_exact     TEXT    NOT NULL,
    bar_fair_worst_wins           REAL    NOT NULL,
    bar_fair_tie_exact            TEXT    NOT NULL,
    bar_fair_tie                  REAL    NOT NULL,
    CHECK (bar_low <= bar_high AND bar_drawn_count BETWEEN 1 AND bar_high - bar_low + 1)
) STRICT;

CREATE TABLE main_hit_chance (                -- mhc: the fair chance of each count of main hits by one ticket
    mhc_hits                      INTEGER NOT NULL PRIMARY KEY CHECK (mhc_hits BETWEEN 0 AND 7),
    mhc_fair_chance_exact         TEXT    NOT NULL,
    mhc_fair_chance               REAL    NOT NULL
) STRICT;

CREATE TABLE division (                       -- dvn: one row for each prize division
    dvn_number                    INTEGER NOT NULL PRIMARY KEY CHECK (dvn_number BETWEEN 1 AND 9),
    dvn_fair_chance_exact         TEXT    NOT NULL,
    dvn_fair_chance               REAL    NOT NULL,
    dvn_fair_bits                 REAL    NOT NULL
) STRICT;

CREATE TABLE measure (                        -- mea: one row for each measure of the reports
    mea_id                        TEXT    NOT NULL PRIMARY KEY,          -- as the reports name it, for example MR7.MAIN
    mea_level                     TEXT    NOT NULL CHECK (mea_level IN ('TRACK', 'METHOD')),
    mea_title                     TEXT    NOT NULL,
    mea_is_tested                 INTEGER NOT NULL CHECK (mea_is_tested IN (0, 1)),
    mea_is_approximate            INTEGER NOT NULL CHECK (mea_is_approximate IN (0, 1)),
    mea_field_stem                TEXT    NOT NULL UNIQUE                -- its part of a field name: MR7_MAIN
) STRICT;

CREATE TABLE sort (                           -- srt: one row for each ranking (sort) of a measure
    srt_id                        TEXT    NOT NULL PRIMARY KEY,          -- for example MR7.MAIN.Z
    srt_mea_id                    TEXT    NOT NULL REFERENCES measure (mea_id),
    srt_title                     TEXT    NOT NULL,
    srt_field_stem                TEXT    NOT NULL UNIQUE                -- for example MR7_MAIN_Z
) STRICT;

CREATE TABLE event (                          -- evt: one row for each kind of success of the hit rates (MR16)
    evt_id                        TEXT    NOT NULL PRIMARY KEY,          -- for example MR16.PD3
    evt_title                     TEXT    NOT NULL,
    evt_same_test_as_mea_id       TEXT    NOT NULL REFERENCES measure (mea_id),
    evt_fair_rate_exact           TEXT    NOT NULL,
    evt_fair_rate                 REAL    NOT NULL
) STRICT;

-- ---------------------------------------------------------------- B. the accepted results

CREATE TABLE results_version (                -- rsv: one row for each line of the results ledger
    rsv_version                   INTEGER NOT NULL PRIMARY KEY CHECK (rsv_version >= 1),
    rsv_action                    TEXT    NOT NULL,
    rsv_master_sha256             TEXT    NOT NULL CHECK (length(rsv_master_sha256) = 64),
    rsv_first_drw_number          INTEGER NOT NULL,
    rsv_last_drw_number           INTEGER NOT NULL,
    rsv_draw_count                INTEGER NOT NULL,
    rsv_added_count               INTEGER,
    rsv_added_first_drw_number    INTEGER,
    rsv_added_last_drw_number     INTEGER,
    rsv_is_latest                 INTEGER NOT NULL CHECK (rsv_is_latest IN (0, 1)), -- the line checked against the file
    UNIQUE (rsv_version, rsv_master_sha256)
) STRICT;

CREATE TABLE draw (                           -- drw: one row for each draw from the game's first through N + 1
    drw_number                    INTEGER NOT NULL PRIMARY KEY CHECK (drw_number > 0),
    drw_has_drawn_results         INTEGER NOT NULL CHECK (drw_has_drawn_results IN (0, 1))   -- the owner's stored field
) STRICT;

CREATE TABLE drawn_number (                   -- dnm: one row for each number drawn at a draw, in recorded order
    dnm_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    dnm_role                      TEXT    NOT NULL CHECK (dnm_role IN ('MAIN', 'POWERBALL', 'SUPPLEMENTARY')),
    dnm_position                  INTEGER NOT NULL CHECK (dnm_position BETWEEN 1 AND 7),
    dnm_bar_id                    TEXT    NOT NULL REFERENCES barrel (bar_id),   -- a supplementary comes from MAIN
    dnm_number                    INTEGER NOT NULL CHECK (dnm_number > 0),
    PRIMARY KEY (dnm_drw_number, dnm_role, dnm_position),
    UNIQUE (dnm_drw_number, dnm_bar_id, dnm_number),
    CHECK ((dnm_role = 'POWERBALL') = (dnm_bar_id = 'POWERBALL'))
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- C. the variants (active ones only)

CREATE TABLE variant (                        -- var: one row for each active variant that supports this game
    var_identity                  TEXT    NOT NULL PRIMARY KEY,          -- family/variant, as the reports' "line"
    var_family                    TEXT    NOT NULL,
    var_name                      TEXT    NOT NULL,
    var_title                     TEXT    NOT NULL,                      -- the one-line description
    var_description               TEXT    NOT NULL,                      -- the longer description
    var_observation_view          TEXT    NOT NULL,
    var_minimum_earlier_draws     INTEGER NOT NULL CHECK (var_minimum_earlier_draws >= 0),
    var_fingerprint               TEXT    NOT NULL CHECK (length(var_fingerprint) = 64),
    var_first_target_drw_number   INTEGER NOT NULL,                      -- F: the first draw it is due a forecast for
    var_established_drw_number    INTEGER,                               -- E: IN_PLACE_SINCE; NULL if not known
    var_last_target_drw_number    INTEGER,
    var_last_scored_drw_number    INTEGER,
    UNIQUE (var_family, var_name),
    CHECK (var_identity = var_family || '/' || var_name)
) STRICT;

-- ---------------------------------------------------------------- D. forecasts and what became of them

CREATE TABLE forecast (                       -- fct: one row for each TARGET line: a variant's answer for a draw
    fct_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    fct_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    fct_status                    TEXT    NOT NULL CHECK (fct_status IN ('FORECAST', 'NO_FORECAST')),
    fct_reason                    TEXT             CHECK (fct_reason IN ('INSUFFICIENT_HISTORY', 'METHOD_FAILED')),
    fct_failure_detail            TEXT,
    fct_view_digest               TEXT    NOT NULL CHECK (length(fct_view_digest) = 64),
    fct_content_digest            TEXT    NOT NULL CHECK (length(fct_content_digest) = 64),
    fct_var_fingerprint           TEXT    NOT NULL,
    fct_rsv_version               INTEGER NOT NULL,                      -- a logical link to results_version
    fct_results_sha256            TEXT    NOT NULL,
    fct_computed_role             TEXT    NOT NULL,
    fct_computed_tree_root        TEXT    NOT NULL,
    fct_computed_pc               TEXT,                                  -- NULL: an older line, with no PC recorded
    fct_result_was_on_file        INTEGER NOT NULL CHECK (fct_result_was_on_file IN (0, 1)),
    fct_rerun_name                TEXT,
    PRIMARY KEY (fct_drw_number, fct_var_identity),
    CHECK ((fct_status = 'FORECAST') = (fct_reason IS NULL))
) STRICT, WITHOUT ROWID;

CREATE TABLE forecast_number (                -- fnm: one row for each number of a barrel in a FORECAST
    fnm_drw_number                INTEGER NOT NULL,
    fnm_var_identity              TEXT    NOT NULL,
    fnm_bar_id                    TEXT    NOT NULL REFERENCES barrel (bar_id),
    fnm_number                    INTEGER NOT NULL,
    fnm_forecast_score            REAL    NOT NULL,                      -- the method's score of the number
    fnm_frozen_place              INTEGER NOT NULL CHECK (fnm_frozen_place >= 1),   -- 1 is the method's best
    PRIMARY KEY (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number),
    UNIQUE (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_frozen_place),
    FOREIGN KEY (fnm_drw_number, fnm_var_identity) REFERENCES forecast (fct_drw_number, fct_var_identity)
) STRICT, WITHOUT ROWID;

CREATE TABLE ticket_number (                  -- tkn: one row for each number of a TOP or a WORST ticket
    tkn_drw_number                INTEGER NOT NULL,
    tkn_var_identity              TEXT    NOT NULL,
    tkn_bar_id                    TEXT    NOT NULL,
    tkn_type                      TEXT    NOT NULL CHECK (tkn_type IN ('TOP', 'WORST')),
    tkn_position                  INTEGER NOT NULL CHECK (tkn_position >= 1),        -- its place in the recorded order
    tkn_number                    INTEGER NOT NULL,
    PRIMARY KEY (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position),
    UNIQUE (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_number),
    FOREIGN KEY (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_number)
        REFERENCES forecast_number (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number)
) STRICT, WITHOUT ROWID;

CREATE TABLE scoring (                        -- scg: one row for each SCORE line: a FORECAST scored against its draw
    scg_drw_number                INTEGER NOT NULL,
    scg_var_identity              TEXT    NOT NULL,
    scg_fct_content_digest        TEXT    NOT NULL,
    scg_rsv_version               INTEGER NOT NULL,
    scg_results_sha256            TEXT    NOT NULL,
    scg_computed_role             TEXT    NOT NULL,
    scg_computed_tree_root        TEXT    NOT NULL,
    scg_computed_pc               TEXT,
    PRIMARY KEY (scg_drw_number, scg_var_identity),
    FOREIGN KEY (scg_drw_number, scg_var_identity) REFERENCES forecast (fct_drw_number, fct_var_identity)
) STRICT, WITHOUT ROWID;

CREATE TABLE ticket_result (                  -- tkr: one row for each scored ticket: the owner's draw/method/type key
    tkr_drw_number                INTEGER NOT NULL,
    tkr_var_identity              TEXT    NOT NULL,
    tkr_type                      TEXT    NOT NULL CHECK (tkr_type IN ('TOP', 'WORST')),
    tkr_main_matches              INTEGER NOT NULL CHECK (tkr_main_matches BETWEEN 0 AND 7),
    tkr_powerball_matches         INTEGER          CHECK (tkr_powerball_matches IN (0, 1)),        -- Powerball only
    tkr_supplementary_matches     INTEGER          CHECK (tkr_supplementary_matches BETWEEN 0 AND 3),  -- Oz Lotto only
    tkr_division                  INTEGER NOT NULL CHECK (tkr_division BETWEEN 0 AND 9),   -- 0: scored, and no prize
    PRIMARY KEY (tkr_drw_number, tkr_var_identity, tkr_type),
    FOREIGN KEY (tkr_drw_number, tkr_var_identity) REFERENCES scoring (scg_drw_number, scg_var_identity)
) STRICT, WITHOUT ROWID;

CREATE TABLE method_draw_figure (             -- mdf: choice 6: one row for each scored draw of a variant, and barrel
    mdf_drw_number                INTEGER NOT NULL,
    mdf_var_identity              TEXT    NOT NULL,
    mdf_bar_id                    TEXT    NOT NULL REFERENCES barrel (bar_id),
    mdf_mid_rank_total            REAL    NOT NULL,       -- exact halves, so a REAL holds it exactly
    mdf_mid_rank_fair_variance_exact TEXT NOT NULL,       -- of the TOTAL, an exact fraction 'p/q'
    mdf_mid_rank_fair_variance    REAL    NOT NULL,
    mdf_mean_mid_rank             REAL    NOT NULL,       -- as the workbook shows it: the total over the numbers drawn
    mdf_frozen_place_total        INTEGER NOT NULL,
    mdf_mean_frozen_place         REAL    NOT NULL,
    mdf_mr10_gain                 REAL    NOT NULL,
    mdf_mr10_fair_gain            REAL    NOT NULL,       -- luck's expectation, from the method's own ties
    mdf_mr10_fair_variance        REAL    NOT NULL,
    mdf_mr10_bottom_gain          REAL    NOT NULL,
    mdf_mr10_bottom_fair_gain     REAL    NOT NULL,
    mdf_mr10_bottom_fair_variance REAL    NOT NULL,
    mdf_top_less_worst_hits       INTEGER NOT NULL,       -- D: the TOP ticket's hits less the WORST ticket's
    PRIMARY KEY (mdf_drw_number, mdf_var_identity, mdf_bar_id),
    FOREIGN KEY (mdf_drw_number, mdf_var_identity) REFERENCES scoring (scg_drw_number, scg_var_identity)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- E. the ranking reports, as reported through a draw

CREATE TABLE report_coverage (                -- rcv: one row for each draw and kind of ranking CSV that is held or due
    rcv_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    rcv_kind                      TEXT    NOT NULL CHECK (rcv_kind IN ('TRACKS', 'METHODS', 'HIT_RATES')),
    rcv_is_held                   INTEGER NOT NULL CHECK (rcv_is_held IN (0, 1)),       -- the inventory holds the draw
    rcv_is_pending                INTEGER NOT NULL CHECK (rcv_is_pending IN (0, 1)),
    rcv_file_is_present           INTEGER NOT NULL CHECK (rcv_file_is_present IN (0, 1)),
    rcv_is_loaded                 INTEGER NOT NULL CHECK (rcv_is_loaded IN (0, 1)),
    rcv_not_loaded_reason         TEXT,
    PRIMARY KEY (rcv_drw_number, rcv_kind),
    CHECK (rcv_is_loaded = 1 OR rcv_not_loaded_reason IS NOT NULL)
) STRICT, WITHOUT ROWID;

CREATE TABLE track_ranking (                  -- trr: one row for each draw whose track CSV is loaded: the file's facts
    trr_drw_number                INTEGER NOT NULL PRIMARY KEY REFERENCES draw (drw_number),
    trr_tree_role                 TEXT    NOT NULL,
    trr_results_not_current_from  TEXT,
    trr_tracks                    INTEGER NOT NULL,       -- the report's own population, the retired included
    trr_tracks_with_scores        INTEGER NOT NULL,
    trr_tests_a_track             INTEGER NOT NULL,
    trr_tests_in_scope            INTEGER NOT NULL,
    trr_yardstick_illustrative    REAL,
    trr_yardstick_list_one_end    REAL,
    trr_yardstick_list_both_ends  REAL,
    trr_yardstick_game_both_ends  REAL
) STRICT;

CREATE TABLE track_result (                   -- trk: one row for each track through a draw: draw/method/type, WIDE
    trk_drw_number                INTEGER NOT NULL REFERENCES track_ranking (trr_drw_number),
    trk_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    trk_type                      TEXT    NOT NULL CHECK (trk_type IN ('TOP', 'WORST')),
    trk_scored                    INTEGER NOT NULL,
    trk_first_scored_drw_number   INTEGER,
    trk_last_scored_drw_number    INTEGER,
    trk_expected_targets          INTEGER NOT NULL,
    trk_missing                   INTEGER NOT NULL,
    trk_missing_reasons           TEXT,
    trk_grid_tag                  TEXT    NOT NULL,
    trk_low_n                     INTEGER NOT NULL CHECK (trk_low_n IN (0, 1)),
    trk_main_hits                 INTEGER NOT NULL,
    trk_main_luck                 REAL,
    trk_last_ten                  TEXT,                   -- text: its leading noughts matter
    trk_tags                      TEXT,
    -- ... the other fixed fields of the track CSV, then for EVERY measure its parts, this one as the pattern:
    trk_MR7_MAIN_observed         REAL,
    trk_MR7_MAIN_expected         REAL,
    trk_MR7_MAIN_kind             TEXT,
    trk_MR7_MAIN_P_up_low         REAL,
    trk_MR7_MAIN_P_up_high        REAL,
    trk_MR7_MAIN_log_P_up_low     REAL,
    trk_MR7_MAIN_log_P_up_high    REAL,
    trk_MR7_MAIN_P_lo_low         REAL,
    trk_MR7_MAIN_P_lo_high        REAL,
    trk_MR7_MAIN_log_P_lo_low     REAL,
    trk_MR7_MAIN_log_P_lo_high    REAL,
    trk_MR7_MAIN_excess_sigma_low REAL,
    trk_MR7_MAIN_excess_sigma_high REAL,
    trk_MR7_MAIN_deficit_sigma_low REAL,
    trk_MR7_MAIN_deficit_sigma_high REAL,
    trk_MR7_MAIN_Z_low            REAL,
    trk_MR7_MAIN_Z_high           REAL,
    -- ... and for EVERY sort its rank and its tags, named by the owner's pattern (not settled):
    trk_RANKING_MR7_MAIN_Z        INTEGER          CHECK (trk_RANKING_MR7_MAIN_Z >= 1),   -- as reported; gaps are kept
    trk_RANKTAGS_MR7_MAIN_Z       TEXT,
    trk_RANKING_MR7_MAIN_RATE     INTEGER          CHECK (trk_RANKING_MR7_MAIN_RATE >= 1),
    trk_RANKTAGS_MR7_MAIN_RATE    TEXT,
    PRIMARY KEY (trk_drw_number, trk_var_identity, trk_type)
) STRICT, WITHOUT ROWID;

CREATE TABLE method_ranking (                 -- mtr: one row for each draw whose methods CSV is loaded
    mtr_drw_number                INTEGER NOT NULL PRIMARY KEY REFERENCES draw (drw_number),
    mtr_methods                   INTEGER NOT NULL,
    mtr_methods_with_scores       INTEGER NOT NULL,
    mtr_tests_a_method            INTEGER NOT NULL,
    mtr_tests_in_scope            INTEGER NOT NULL,
    mtr_approximate_tests         INTEGER NOT NULL,
    mtr_yardstick_illustrative    REAL,
    mtr_yardstick_list_one_end    REAL,
    mtr_yardstick_list_both_ends  REAL,
    mtr_yardstick_game_both_ends  REAL
) STRICT;

CREATE TABLE method_result (                  -- mth: one row for each whole method through a draw, WIDE
    mth_drw_number                INTEGER NOT NULL REFERENCES method_ranking (mtr_drw_number),
    mth_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    mth_scored                    INTEGER NOT NULL,
    -- ... the other fixed fields of the methods CSV, then for EVERY method measure its parts, this one as the pattern:
    mth_MR10_MAIN_observed_a_draw REAL,
    mth_MR10_MAIN_expected_a_draw REAL,
    mth_MR10_MAIN_excess          REAL,
    mth_MR10_MAIN_kind            TEXT,
    mth_MR10_MAIN_Z_low           REAL,                   -- approximate: its eight tail fields are NULL by design
    mth_MR10_MAIN_Z_high          REAL,
    mth_MR10_MAIN_Z_note          TEXT,
    mth_RANKING_MR10_MAIN_Z       INTEGER,
    mth_RANKTAGS_MR10_MAIN_Z      TEXT,
    PRIMARY KEY (mth_drw_number, mth_var_identity)
) STRICT, WITHOUT ROWID;

CREATE TABLE hit_rate (                       -- hit: one row for each track, event and draw of a hit-rate CSV
    hit_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    hit_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    hit_type                      TEXT    NOT NULL CHECK (hit_type IN ('TOP', 'WORST')),
    hit_evt_id                    TEXT    NOT NULL REFERENCES event (evt_id),
    hit_scored                    INTEGER NOT NULL,
    hit_successes                 INTEGER,
    hit_rate                      REAL,
    hit_expected                  REAL,
    hit_interval_low              REAL,
    hit_interval_high             REAL,
    hit_Z                         REAL,
    hit_RANKING_Z                 INTEGER,
    -- ... the other fields of the hit-rate CSV
    PRIMARY KEY (hit_drw_number, hit_var_identity, hit_type, hit_evt_id)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- F. the two OV-1 series, whole and exact

CREATE TABLE ov1_series (                     -- ovs: one row for each of the two series
    ovs_id                        TEXT    NOT NULL PRIMARY KEY CHECK (ovs_id IN ('EXPLORATORY', 'PREVAILING')),
    ovs_kernel_version            TEXT    NOT NULL,
    ovs_bar                       TEXT    NOT NULL
) STRICT;

CREATE TABLE ov1_lambda (                     -- ovd: the six lambdas of a series' header
    ovd_ovs_id                    TEXT    NOT NULL REFERENCES ov1_series (ovs_id),
    ovd_index                     INTEGER NOT NULL CHECK (ovd_index BETWEEN 1 AND 6),
    ovd_lambda_exact              TEXT    NOT NULL,
    PRIMARY KEY (ovd_ovs_id, ovd_index)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_line (                       -- ovl: one row for each draw of a series
    ovl_ovs_id                    TEXT    NOT NULL REFERENCES ov1_series (ovs_id),
    ovl_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    ovl_x                         INTEGER NOT NULL,
    ovl_variance_exact            TEXT    NOT NULL,
    ovl_factor_is_one             INTEGER NOT NULL CHECK (ovl_factor_is_one IN (0, 1)),
    ovl_z_text                    TEXT,                   -- exactly as supplied; NULL where the factor is exactly 1
    ovl_score_lower_bound_text    TEXT    NOT NULL,
    ovl_crossed                   INTEGER NOT NULL CHECK (ovl_crossed IN (0, 1)),
    ovl_counted_before_result     INTEGER NOT NULL,
    ovl_counted_after_result      INTEGER NOT NULL,
    PRIMARY KEY (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_log (                        -- ovg: the log-factor and running sum of each lambda at a draw
    ovg_ovs_id                    TEXT    NOT NULL,
    ovg_drw_number                INTEGER NOT NULL,
    ovg_ovd_index                 INTEGER NOT NULL,
    ovg_log_factor_text           TEXT    NOT NULL,       -- a whole number too large for an INTEGER, as supplied
    ovg_running_log_text          TEXT    NOT NULL,
    PRIMARY KEY (ovg_ovs_id, ovg_drw_number, ovg_ovd_index),
    FOREIGN KEY (ovg_ovs_id, ovg_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number),
    FOREIGN KEY (ovg_ovs_id, ovg_ovd_index) REFERENCES ov1_lambda (ovd_ovs_id, ovd_index)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_weight (                     -- ovw: the weight of each main number at a draw
    ovw_ovs_id                    TEXT    NOT NULL,
    ovw_drw_number                INTEGER NOT NULL,
    ovw_number                    INTEGER NOT NULL,
    ovw_weight                    INTEGER NOT NULL,
    PRIMARY KEY (ovw_ovs_id, ovw_drw_number, ovw_number),
    FOREIGN KEY (ovw_ovs_id, ovw_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_member (                     -- ovm: each member of a draw's cohort, as stored
    ovm_ovs_id                    TEXT    NOT NULL,
    ovm_drw_number                INTEGER NOT NULL,
    ovm_variant_identity          TEXT    NOT NULL,       -- NOT a foreign key: an old cohort can name a retired variant
    ovm_state                     TEXT    NOT NULL,
    ovm_reason                    TEXT,
    PRIMARY KEY (ovm_ovs_id, ovm_drw_number, ovm_variant_identity),
    FOREIGN KEY (ovm_ovs_id, ovm_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_computed_in (                -- ovc: the audit: how many counted forecasts were computed in each role
    ovc_ovs_id                    TEXT    NOT NULL,
    ovc_drw_number                INTEGER NOT NULL,
    ovc_role                      TEXT    NOT NULL,
    ovc_count                     INTEGER NOT NULL,
    PRIMARY KEY (ovc_ovs_id, ovc_drw_number, ovc_role),
    FOREIGN KEY (ovc_ovs_id, ovc_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- G. tracing, and the dictionary

CREATE TABLE source_file (                    -- sfl: one row for each file the build read
    sfl_path                      TEXT    NOT NULL PRIMARY KEY,          -- from the tree's folder, forward slashes
    sfl_kind                      TEXT    NOT NULL,
    sfl_size                      INTEGER NOT NULL,
    sfl_sha256                    TEXT             CHECK (length(sfl_sha256) = 64),
    sfl_var_identity              TEXT             REFERENCES variant (var_identity),
    sfl_drw_number                INTEGER          REFERENCES draw (drw_number)
) STRICT;

CREATE TABLE dictionary (                     -- dic: one row for each field of each table and view: the field report
    dic_table                     TEXT    NOT NULL,
    dic_field                     TEXT    NOT NULL,
    dic_meaning                   TEXT    NOT NULL,
    dic_unit                      TEXT,
    dic_null_means                TEXT,
    dic_origin                    TEXT    NOT NULL CHECK (dic_origin IN ('IN', 'CALC', 'VIEW', 'LOADER')),
    dic_source                    TEXT    NOT NULL,                      -- the file and its exact heading or key
    PRIMARY KEY (dic_table, dic_field)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- H. supplied views (a few, as the pattern)

CREATE VIEW v_draw_wide AS                    -- a draw on one row, its numbers in recorded order
SELECT drw_number, drw_has_drawn_results,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_position = 1 THEN dnm_number END) AS vdw_main_1,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_position = 2 THEN dnm_number END) AS vdw_main_2,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_position = 7 THEN dnm_number END) AS vdw_main_7,
       max(CASE WHEN dnm_role = 'POWERBALL' THEN dnm_number END) AS vdw_powerball
FROM draw LEFT JOIN drawn_number ON dnm_drw_number = drw_number
GROUP BY drw_number;

CREATE VIEW v_target_coverage AS              -- every draw from a variant's first target on: what is there for it
SELECT drw_number AS vtc_drw_number, var_identity AS vtc_var_identity,
       CASE WHEN fct_status IS NULL THEN 'HOLE: no line'
            WHEN fct_status = 'NO_FORECAST' THEN 'NO_FORECAST: ' || fct_reason
            WHEN scg_drw_number IS NOT NULL THEN 'FORECAST, scored'
            WHEN drw_has_drawn_results = 0 THEN 'FORECAST, pending: the draw has no result yet'
            ELSE 'HOLE: a FORECAST with no score' END AS vtc_state
FROM variant
JOIN draw ON drw_number >= var_first_target_drw_number
LEFT JOIN forecast ON fct_drw_number = drw_number AND fct_var_identity = var_identity
LEFT JOIN scoring ON scg_drw_number = drw_number AND scg_var_identity = var_identity;

CREATE VIEW v_track_measure AS                -- the tall view: one row for each track, draw and measure
SELECT trk_drw_number AS vtm_drw_number, trk_var_identity AS vtm_var_identity, trk_type AS vtm_type,
       'MR7.MAIN' AS vtm_mea_id, trk_MR7_MAIN_observed AS vtm_observed, trk_MR7_MAIN_expected AS vtm_expected,
       trk_MR7_MAIN_Z_low AS vtm_Z_low, trk_MR7_MAIN_Z_high AS vtm_Z_high
FROM track_result;                            -- ... UNION ALL one such SELECT for every other measure

PRAGMA user_version = 1;                      -- the definition's version, beside bld_definition_version
