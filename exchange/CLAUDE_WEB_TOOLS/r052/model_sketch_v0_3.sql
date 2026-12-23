-- ======================================================================================================
-- WHAT THIS FILE IS FOR
--   R-052 stage 3: the data model as SQL. A SKETCH for review, version 0.3; it is not the built definition.
--   Every name is a proposal for the owner. One database for each game, with his own research beside the data.
-- WHICH GAME, AND WHICH VERSION OF THE DEFINITION
--   Either game: everything here is common to both. The one view whose fields differ by game, v_draw_wide, is in
--   model_sketch_v0_3_POWERBALL.sql and model_sketch_v0_3_OZLOTTO.sql, one of which is run after this file.
--   Definition version 3: PRAGMA user_version, at the end.
-- WHICH PART OF THE DESIGN IT CARRIES OUT
--   exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, sections 3 to 6.
-- WHAT RUNS IT, AND AFTER WHAT
--   check_model_sketch_v0_3.py, make_dmd_v0_3.py and make_field_report_v0_3.py: each on an empty database, in
--   memory, this file first and then one game's file.
-- WRITTEN BY HAND, OR MADE BY A TOOL
--   By hand. At stage 4 the two wide tables and the tall views are made by a tool from the reports' own columns.
-- HOW TO READ IT
--   STRICT on every table (the owner's setting). A table keyed by one whole number is WITHOUT ROWID, so that
--   SQLite refuses an empty key instead of giving it a number. Each field begins with its table's acronym; a
--   field that refers to another table carries that table's field name after it (fct_drw_number refers to
--   drw_number). An exact fraction is kept twice: an ordinary number, and beside it the same name with _FRACTION,
--   the exact text 'p/q'. The two wide tables of report values (trk, mth) show their fixed fields and ONE measure
--   as the pattern, and the tall views show the same one. Each field's meaning, origin and source is in
--   dictionary_seed_v0_3.py, which the check holds complete.
-- ======================================================================================================

PRAGMA foreign_keys = ON;
PRAGMA recursive_triggers = ON;

-- ---------------------------------------------------------------- A. the build, the game and its fair reference

CREATE TABLE build (                          -- bld: this database's build: what it was built from; one row only
    bld_id                        INTEGER NOT NULL PRIMARY KEY CHECK (bld_id = 1),
    bld_gam_id                    TEXT    NOT NULL REFERENCES game (gam_id),
    bld_tree_role                 TEXT    NOT NULL CHECK (bld_tree_role IN ('DEV', 'QA', 'PROD')),
    bld_tree_root                 TEXT    NOT NULL,
    bld_pc                        TEXT    NOT NULL,
    bld_last_drw_number           INTEGER NOT NULL REFERENCES draw (drw_number),     -- N, the last accepted draw
    bld_rsv_version               INTEGER NOT NULL,
    bld_results_sha256            TEXT    NOT NULL CHECK (length(bld_results_sha256) = 64),
    bld_science_identity_sha256   TEXT    NOT NULL CHECK (length(bld_science_identity_sha256) = 64),
    bld_report_inventory_state    TEXT NOT NULL CHECK (bld_report_inventory_state IN ('READ', 'ABSENT', 'UNREADABLE')),
    bld_report_inventory_sha256   TEXT             CHECK (length(bld_report_inventory_sha256) = 64),
    bld_engine_fingerprint        TEXT    NOT NULL,
    bld_reporting_fingerprint     TEXT    NOT NULL,
    bld_definition_version        INTEGER NOT NULL,
    bld_loader_version            TEXT    NOT NULL,
    bld_stamp                     TEXT    NOT NULL CHECK (length(bld_stamp) = 18),     -- of the BUILD, as in its name
    bld_sqlite_version            TEXT    NOT NULL,
    bld_database_fingerprint      TEXT    NOT NULL CHECK (length(bld_database_fingerprint) = 64),
    bld_database_release          TEXT,                   -- the release the database software came from; NULL in DEV
    bld_tree_release              TEXT,                   -- the release last applied to the tree; NULL in DEV
    bld_job_ending                TEXT    NOT NULL,       -- the latest covering job's ending for this game, as written
    bld_report_only_failure       TEXT,                   -- set aside under choice 7; NULL if there was none
    CHECK ((bld_report_inventory_state = 'READ') = (bld_report_inventory_sha256 IS NOT NULL))
) STRICT, WITHOUT ROWID;

CREATE TABLE game (                           -- gam: the game's definition, and what fair draws give; one row only
    gam_id                        TEXT    NOT NULL PRIMARY KEY CHECK (gam_id IN ('POWERBALL', 'OZLOTTO')),
    gam_profile_version           TEXT    NOT NULL,
    gam_era_id                    TEXT    NOT NULL,
    gam_first_drw_number          INTEGER NOT NULL CHECK (gam_first_drw_number > 0),
    gam_supplementary_count       INTEGER NOT NULL CHECK (gam_supplementary_count IN (0, 3)),
    gam_fair_any_prize            REAL    NOT NULL,
    gam_fair_any_prize_FRACTION   TEXT    NOT NULL,       -- the same, exactly, as text 'p/q'
    gam_fair_bits_a_draw          REAL    NOT NULL
) STRICT;

CREATE TABLE barrel (                         -- bar: a barrel that is drawn from
    bar_id                        TEXT    NOT NULL PRIMARY KEY CHECK (bar_id IN ('MAIN', 'POWERBALL')),
    bar_low                       INTEGER NOT NULL,
    bar_high                      INTEGER NOT NULL,
    bar_drawn_count               INTEGER NOT NULL,
    bar_fair_hits_a_draw          REAL    NOT NULL,
    bar_fair_hits_a_draw_FRACTION TEXT    NOT NULL,
    bar_fair_mean_rank            REAL    NOT NULL,       -- (S + 1) / 2 for S numbers: luck for MR5 and MR5.FROZEN
    bar_fair_top_wins             REAL    NOT NULL,       -- MR11: the fair chance a draw that TOP has more hits
    bar_fair_top_wins_FRACTION    TEXT    NOT NULL,
    bar_fair_worst_wins           REAL    NOT NULL,
    bar_fair_worst_wins_FRACTION  TEXT    NOT NULL,
    bar_fair_tie                  REAL    NOT NULL,
    bar_fair_tie_FRACTION         TEXT    NOT NULL,
    CHECK (bar_low <= bar_high AND bar_drawn_count BETWEEN 1 AND bar_high - bar_low + 1)
) STRICT;

CREATE TABLE main_hit_chance (                -- mhc: a count of main hits by one ticket, with its fair chance
    mhc_hits                      INTEGER NOT NULL PRIMARY KEY CHECK (mhc_hits BETWEEN 0 AND 7),
    mhc_fair_chance               REAL    NOT NULL,
    mhc_fair_chance_FRACTION      TEXT    NOT NULL
) STRICT, WITHOUT ROWID;

CREATE TABLE division (                       -- dvn: a prize division of this game
    dvn_number                    INTEGER NOT NULL PRIMARY KEY CHECK (dvn_number BETWEEN 1 AND 9),
    dvn_fair_chance               REAL    NOT NULL,
    dvn_fair_chance_FRACTION      TEXT    NOT NULL,
    dvn_fair_bits                 REAL    NOT NULL
) STRICT, WITHOUT ROWID;

CREATE TABLE measure (                        -- mea: a measure of the reports
    mea_id                        TEXT    NOT NULL PRIMARY KEY,          -- as the reports name it, for example MR7.MAIN
    mea_level                     TEXT    NOT NULL CHECK (mea_level IN ('TRACK', 'METHOD')),
    mea_title                     TEXT    NOT NULL,
    mea_is_tested                 INTEGER NOT NULL CHECK (mea_is_tested IN (0, 1)),
    mea_is_approximate            INTEGER NOT NULL CHECK (mea_is_approximate IN (0, 1)),
    mea_field_stem                TEXT    NOT NULL UNIQUE                -- its part of a field name: MR7_MAIN
) STRICT;

CREATE TABLE sort (                           -- srt: a ranking (sort) of a measure
    srt_id                        TEXT    NOT NULL PRIMARY KEY,          -- for example MR7.MAIN.Z
    srt_mea_id                    TEXT    NOT NULL REFERENCES measure (mea_id),
    srt_title                     TEXT    NOT NULL,
    srt_field_stem                TEXT    NOT NULL UNIQUE                -- for example MR7_MAIN_Z
) STRICT;

CREATE TABLE event (                          -- evt: a kind of success of the hit rates (MR16)
    evt_id                        TEXT    NOT NULL PRIMARY KEY,          -- for example MR16.PD3
    evt_title                     TEXT    NOT NULL,
    evt_same_test_as_mea_id       TEXT    NOT NULL REFERENCES measure (mea_id),
    evt_fair_rate                 REAL    NOT NULL,       -- luck's chance a draw: here whether or not a track is scored
    evt_fair_rate_FRACTION        TEXT    NOT NULL
) STRICT;

-- ---------------------------------------------------------------- B. the accepted results

CREATE TABLE results_version (                -- rsv: a line of the results ledger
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
) STRICT, WITHOUT ROWID;

CREATE TABLE draw (                           -- drw: a draw, from the game's first through N + 1
    drw_number                    INTEGER NOT NULL PRIMARY KEY CHECK (drw_number > 0),
    drw_has_drawn_results         INTEGER NOT NULL CHECK (drw_has_drawn_results IN (0, 1))   -- the owner's stored field
) STRICT, WITHOUT ROWID;

CREATE TABLE drawn_number (                   -- dnm: a number drawn at a draw, in its drawn order within its kind
    dnm_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    dnm_role                      TEXT    NOT NULL CHECK (dnm_role IN ('MAIN', 'POWERBALL', 'SUPPLEMENTARY')),
    dnm_drawn_order               INTEGER NOT NULL CHECK (dnm_drawn_order >= 1),   -- within its kind: the last CHECK
    dnm_is_supplementary          INTEGER NOT NULL CHECK (dnm_is_supplementary IN (0, 1)),   -- the owner's two flags:
    dnm_is_powerball              INTEGER NOT NULL CHECK (dnm_is_powerball IN (0, 1)),       -- each follows the role
    dnm_bar_id                    TEXT    NOT NULL REFERENCES barrel (bar_id),   -- a supplementary comes from MAIN
    dnm_number                    INTEGER NOT NULL CHECK (dnm_number > 0),
    PRIMARY KEY (dnm_drw_number, dnm_role, dnm_drawn_order),
    UNIQUE (dnm_drw_number, dnm_bar_id, dnm_number),
    CHECK (dnm_is_supplementary = (dnm_role = 'SUPPLEMENTARY')),
    CHECK (dnm_is_powerball = (dnm_role = 'POWERBALL')),
    CHECK (dnm_is_powerball = (dnm_bar_id = 'POWERBALL')),
    CHECK (dnm_drawn_order <= CASE dnm_role WHEN 'MAIN' THEN 7 WHEN 'SUPPLEMENTARY' THEN 3 ELSE 1 END)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- C. the variants (active ones only)

CREATE TABLE variant (                        -- var: an active variant that supports this game
    var_identity                  TEXT    NOT NULL PRIMARY KEY,          -- family/variant, as the reports' "line"
    var_family                    TEXT    NOT NULL,
    var_name                      TEXT    NOT NULL,
    var_title                     TEXT    NOT NULL,                      -- the one-line description
    var_description               TEXT    NOT NULL,                      -- the longer description
    var_observation_view          TEXT    NOT NULL,
    var_fingerprint               TEXT    NOT NULL CHECK (length(var_fingerprint) = 64),
    var_list_format               TEXT    NOT NULL,                      -- of both list headers, checked the same
    var_first_target_drw_number   INTEGER NOT NULL,                      -- F: the first draw it is due a forecast for
    var_established_drw_number    INTEGER,                               -- E in THIS game; NULL if not known
    var_in_place_fingerprint      TEXT             CHECK (length(var_in_place_fingerprint) = 64),
    var_counted_from_drw_number   INTEGER,                               -- where it counts in prevailing OV-1
    var_last_target_drw_number    INTEGER,
    var_last_scored_drw_number    INTEGER,
    UNIQUE (var_family, var_name),
    CHECK (var_identity = var_family || '/' || var_name),
    CHECK ((var_established_drw_number IS NULL) = (var_in_place_fingerprint IS NULL))
) STRICT;

CREATE TABLE variant_game (                   -- vgm: a game a variant's declaration supports, with its minimum
    vgm_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    vgm_game                      TEXT    NOT NULL CHECK (vgm_game IN ('POWERBALL', 'OZLOTTO')),
    vgm_minimum_earlier_draws     INTEGER NOT NULL CHECK (vgm_minimum_earlier_draws >= 0),
    PRIMARY KEY (vgm_var_identity, vgm_game)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- D. forecasts and what became of them

CREATE TABLE forecast (                       -- fct: a TARGET line: a variant's answer for a draw
    fct_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    fct_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    fct_status                    TEXT    NOT NULL CHECK (fct_status IN ('FORECAST', 'NO_FORECAST')),
    fct_reason                    TEXT             CHECK (fct_reason IN ('INSUFFICIENT_HISTORY', 'METHOD_FAILED')),
    fct_failure_detail            TEXT,
    fct_view_digest               TEXT    NOT NULL CHECK (length(fct_view_digest) = 64),
    fct_content_digest            TEXT    NOT NULL CHECK (length(fct_content_digest) = 64),
    fct_var_fingerprint           TEXT    NOT NULL,
    fct_seed                      TEXT,                                  -- NULL today: no method uses one
    fct_rsv_version               INTEGER NOT NULL,                      -- a logical link to results_version
    fct_results_sha256            TEXT    NOT NULL,
    fct_computed_role             TEXT    NOT NULL,
    fct_computed_tree_root        TEXT    NOT NULL,
    fct_computed_pc               TEXT,                                  -- NULL: an older line, with no PC recorded
    fct_result_was_on_file        INTEGER NOT NULL CHECK (fct_result_was_on_file IN (0, 1)),
    fct_rerun_name                TEXT,                                  -- NULL in every line today's job writes
    PRIMARY KEY (fct_drw_number, fct_var_identity),
    CHECK ((fct_status = 'FORECAST') = (fct_reason IS NULL))
) STRICT, WITHOUT ROWID;

CREATE TABLE forecast_number (                -- fnm: a number of a barrel in a FORECAST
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

CREATE TABLE ticket_number (                  -- tkn: a number of a TOP or a WORST ticket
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

CREATE TABLE scoring (                        -- scg: a SCORE line: a FORECAST scored against its draw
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

CREATE TABLE ticket_result (                  -- tkr: a scored ticket: the owner's draw, method and type key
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

CREATE TABLE method_draw_figure (             -- mdf: a variant's figures at a scored draw, for a barrel (choice 6)
    mdf_drw_number                INTEGER NOT NULL,
    mdf_var_identity              TEXT    NOT NULL,
    mdf_bar_id                    TEXT    NOT NULL REFERENCES barrel (bar_id),
    mdf_mid_rank_total            REAL    NOT NULL,       -- exact halves, so a REAL holds it exactly
    mdf_mid_rank_fair_variance    REAL    NOT NULL,       -- of the TOTAL, not of the mean
    mdf_mid_rank_fair_variance_FRACTION TEXT NOT NULL,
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

CREATE TABLE report_inventory (               -- rin: what the tree's report inventory says; one row, or none
    rin_id                        INTEGER NOT NULL PRIMARY KEY CHECK (rin_id = 1),
    rin_format                    TEXT    NOT NULL,
    rin_made_in_role              TEXT,
    rin_made_in_tree_root         TEXT,
    rin_reporting_fingerprint     TEXT,
    rin_engine_fingerprint        TEXT,
    rin_reported_to_drw_number    INTEGER,                -- as found: NOT a foreign key; NULL: nothing reported yet
    rin_is_complete               INTEGER NOT NULL CHECK (rin_is_complete IN (0, 1)) -- ALL has established it
) STRICT, WITHOUT ROWID;

CREATE TABLE report_setting (                 -- rst: a report setting in force NOW: context, never history
    rst_name                      TEXT    NOT NULL PRIMARY KEY,
    rst_value                     TEXT    NOT NULL
) STRICT;

CREATE TABLE report_endpoint (                -- rep: a draw of this database, as an endpoint of ranking reports
    rep_drw_number                INTEGER NOT NULL PRIMARY KEY REFERENCES draw (drw_number),
    rep_is_eligible               INTEGER NOT NULL CHECK (rep_is_eligible IN (0, 1)),      -- a report can run to it
    rep_is_held                   INTEGER          CHECK (rep_is_held IN (0, 1)),          -- NULL: no inventory read
    rep_is_pending                INTEGER          CHECK (rep_is_pending IN (0, 1)),
    rep_workbook_was_asked        INTEGER          CHECK (rep_workbook_was_asked IN (0, 1)),
    CHECK ((rep_is_held IS NULL) = (rep_is_pending IS NULL)),
    CHECK ((rep_is_held IS NULL) = (rep_workbook_was_asked IS NULL))
) STRICT, WITHOUT ROWID;

CREATE TABLE report_coverage (                -- rcv: such a draw and a kind of ranking CSV, whatever was kept
    rcv_drw_number                INTEGER NOT NULL REFERENCES report_endpoint (rep_drw_number),
    rcv_kind                      TEXT    NOT NULL CHECK (rcv_kind IN ('TRACKS', 'METHODS', 'HIT_RATES')),
    rcv_file_is_present           INTEGER NOT NULL CHECK (rcv_file_is_present IN (0, 1)),
    rcv_is_current                INTEGER          CHECK (rcv_is_current IN (0, 1)),       -- NULL: cannot be told
    rcv_is_valid                  INTEGER          CHECK (rcv_is_valid IN (0, 1)),         -- NULL: not examined
    rcv_is_loaded                 INTEGER NOT NULL CHECK (rcv_is_loaded IN (0, 1)),
    rcv_made_times_status         TEXT,                   -- the status made_times.csv gives it; NULL if it has none
    rcv_file_tree_role            TEXT,                   -- the role the loaded file says it was made in
    rcv_reason                    TEXT,                   -- why it is not loaded; NULL when it is
    PRIMARY KEY (rcv_drw_number, rcv_kind),
    CHECK ((rcv_is_loaded = 1) = (rcv_reason IS NULL)),
    CHECK (rcv_is_loaded = 0 OR (rcv_file_is_present = 1 AND rcv_is_current IS 1 AND rcv_is_valid IS 1))
) STRICT, WITHOUT ROWID;

CREATE TABLE track_ranking (                  -- trr: a track CSV's own facts: one row for each draw with it loaded
    trr_drw_number                INTEGER NOT NULL PRIMARY KEY REFERENCES draw (drw_number),
    trr_tree_root                 TEXT    NOT NULL,
    trr_results_not_current_from  TEXT,
    trr_tracks                    INTEGER NOT NULL,       -- the report's own population, the retired included
    trr_tracks_with_scores        INTEGER NOT NULL,
    trr_tests_a_track             INTEGER NOT NULL,
    trr_tests_in_scope            INTEGER NOT NULL,       -- the GAME's tests: the tracks' and the methods' together
    trr_yardstick_illustrative    REAL,
    trr_yardstick_list_one_end    REAL,
    trr_yardstick_list_both_ends  REAL,
    trr_yardstick_game_both_ends  REAL
) STRICT, WITHOUT ROWID;

CREATE TABLE track_result (                   -- trk: a track as reported through a draw: draw, method and type; WIDE
    trk_drw_number                INTEGER NOT NULL REFERENCES track_ranking (trr_drw_number),
    trk_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    trk_type                      TEXT    NOT NULL CHECK (trk_type IN ('TOP', 'WORST')),
    trk_scored                    INTEGER NOT NULL,
    trk_first_scored              INTEGER,                -- a draw number
    trk_last_scored               INTEGER,                -- a draw number
    trk_expected_targets          INTEGER NOT NULL,
    trk_missing                   INTEGER NOT NULL,
    trk_missing_reasons           TEXT,
    trk_grid_tag                  TEXT    NOT NULL,
    trk_low_n                     INTEGER NOT NULL CHECK (trk_low_n IN (0, 1)),
    trk_main_hits                 INTEGER NOT NULL,
    trk_main_luck                 REAL,
    trk_last_ten                  TEXT,                   -- text: its leading noughts matter
    trk_tags                      TEXT,
    -- ... the other fixed fields of the track CSV, then for EVERY tested measure its parts, this one as the pattern:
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

CREATE TABLE method_ranking (                 -- mtr: a methods CSV's own facts: one row for each draw with it loaded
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
) STRICT, WITHOUT ROWID;

CREATE TABLE method_result (                  -- mth: a whole method as reported through a draw; WIDE
    mth_drw_number                INTEGER NOT NULL REFERENCES method_ranking (mtr_drw_number),
    mth_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    mth_scored                    INTEGER NOT NULL,
    -- ... the other fixed fields of the methods CSV, then for EVERY method measure its parts, this one as the pattern
    -- (an approximate measure: its eight tail fields are NULL by design, and its two Z fields are equal):
    mth_MR10_MAIN_observed_a_draw REAL,
    mth_MR10_MAIN_expected_a_draw REAL,
    mth_MR10_MAIN_excess          REAL,
    mth_MR10_MAIN_kind            TEXT,
    mth_MR10_MAIN_P_up_low        REAL,
    mth_MR10_MAIN_P_up_high       REAL,
    mth_MR10_MAIN_log_P_up_low    REAL,
    mth_MR10_MAIN_log_P_up_high   REAL,
    mth_MR10_MAIN_P_lo_low        REAL,
    mth_MR10_MAIN_P_lo_high       REAL,
    mth_MR10_MAIN_log_P_lo_low    REAL,
    mth_MR10_MAIN_log_P_lo_high   REAL,
    mth_MR10_MAIN_Z_low           REAL,
    mth_MR10_MAIN_Z_high          REAL,
    mth_MR10_MAIN_Z_note          TEXT,
    mth_RANKING_MR10_MAIN_Z       INTEGER          CHECK (mth_RANKING_MR10_MAIN_Z >= 1),
    mth_RANKTAGS_MR10_MAIN_Z      TEXT,
    PRIMARY KEY (mth_drw_number, mth_var_identity)
) STRICT, WITHOUT ROWID;

CREATE TABLE hit_rate (                       -- hit: a track's rate of an event through a draw; the hit-rate CSV, whole
    hit_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    hit_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    hit_type                      TEXT    NOT NULL CHECK (hit_type IN ('TOP', 'WORST')),
    hit_evt_id                    TEXT    NOT NULL REFERENCES event (evt_id),
    hit_scored                    INTEGER NOT NULL,       -- the track's scored draws: the same on each of its events
    hit_grid_tag                  TEXT    NOT NULL,
    hit_low_n                     INTEGER NOT NULL CHECK (hit_low_n IN (0, 1)),
    hit_successes                 INTEGER,                -- NULL: the track has no scored draw; so the figures below
    hit_rate                      REAL,
    hit_fair_rate                 REAL,                   -- as the FILE has it; NULL for an unscored track
    hit_expected                  REAL,
    hit_interval_low              REAL,
    hit_interval_high             REAL,
    hit_P_up                      REAL,
    hit_log_P_up                  REAL,
    hit_P_lo                      REAL,
    hit_log_P_lo                  REAL,
    hit_excess_sigma              REAL,
    hit_deficit_sigma             REAL,
    hit_Z                         REAL,
    hit_RANKING_Z                 INTEGER          CHECK (hit_RANKING_Z >= 1),
    hit_RANKTAGS_Z                TEXT,
    hit_k_3_is_attainable         INTEGER          CHECK (hit_k_3_is_attainable IN (0, 1)),  -- LOADER: see the CHECKs
    hit_k_3                       INTEGER,
    hit_needed_rate               REAL,
    hit_needed_ratio              REAL,
    hit_power_1_5x                REAL,
    hit_power_2x                  REAL,
    hit_RANKING_interval_low      INTEGER          CHECK (hit_RANKING_interval_low >= 1),  -- this sort has no tags
    PRIMARY KEY (hit_drw_number, hit_var_identity, hit_type, hit_evt_id),
    -- A scored track has the file's fair rate and says whether 3 sigma can be reached; an unscored one has neither.
    CHECK ((hit_successes IS NULL) = (hit_fair_rate IS NULL)),
    CHECK ((hit_successes IS NULL) = (hit_k_3_is_attainable IS NULL)),
    -- The five cells are numbers together (attainable), or all "not attainable at this n" (0), or all "-" (NULL).
    CHECK ((hit_k_3_is_attainable IS 1) = (hit_k_3 IS NOT NULL)),
    CHECK ((hit_k_3 IS NULL) = (hit_needed_rate IS NULL) AND (hit_k_3 IS NULL) = (hit_needed_ratio IS NULL)),
    CHECK ((hit_k_3 IS NULL) = (hit_power_1_5x IS NULL) AND (hit_k_3 IS NULL) = (hit_power_2x IS NULL))
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- F. the two OV-1 series, whole and exact

CREATE TABLE ov1_series (                     -- ovs: an OV-1 series
    ovs_id                        TEXT    NOT NULL PRIMARY KEY CHECK (ovs_id IN ('EXPLORATORY', 'PREVAILING')),
    ovs_kernel_version            TEXT    NOT NULL,
    ovs_bar                       TEXT    NOT NULL
) STRICT;

CREATE TABLE ov1_lambda (                     -- ovd: one of a series' six lambdas
    ovd_ovs_id                    TEXT    NOT NULL REFERENCES ov1_series (ovs_id),
    ovd_index                     INTEGER NOT NULL CHECK (ovd_index BETWEEN 1 AND 6),
    ovd_lambda                    REAL    NOT NULL,
    ovd_lambda_FRACTION           TEXT    NOT NULL,       -- exactly as the header has it, 'p/q'
    PRIMARY KEY (ovd_ovs_id, ovd_index)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_line (                       -- ovl: a draw of a series
    ovl_ovs_id                    TEXT    NOT NULL REFERENCES ov1_series (ovs_id),
    ovl_drw_number                INTEGER NOT NULL REFERENCES draw (drw_number),
    ovl_x                         INTEGER NOT NULL,
    ovl_variance                  REAL    NOT NULL,
    ovl_variance_FRACTION         TEXT    NOT NULL,       -- the exact pair as stored, written 'p/q'
    ovl_factor_is_one             INTEGER NOT NULL CHECK (ovl_factor_is_one IN (0, 1)),
    ovl_z_text                    TEXT,                   -- exactly as supplied; NULL where the factor is exactly 1
    ovl_score_lower_bound_text    TEXT    NOT NULL,
    ovl_crossed                   INTEGER NOT NULL CHECK (ovl_crossed IN (0, 1)),
    ovl_counted_before_result     INTEGER NOT NULL,
    ovl_counted_after_result      INTEGER NOT NULL,
    PRIMARY KEY (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_log (                        -- ovg: a lambda's log-factor and running sum at a draw
    ovg_ovs_id                    TEXT    NOT NULL,
    ovg_drw_number                INTEGER NOT NULL,
    ovg_ovd_index                 INTEGER NOT NULL,
    ovg_log_factor_text           TEXT    NOT NULL,       -- a whole number too large for an INTEGER, as supplied
    ovg_running_log_text          TEXT    NOT NULL,
    PRIMARY KEY (ovg_ovs_id, ovg_drw_number, ovg_ovd_index),
    FOREIGN KEY (ovg_ovs_id, ovg_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number),
    FOREIGN KEY (ovg_ovs_id, ovg_ovd_index) REFERENCES ov1_lambda (ovd_ovs_id, ovd_index)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_weight (                     -- ovw: a main number's weight at a draw
    ovw_ovs_id                    TEXT    NOT NULL,
    ovw_drw_number                INTEGER NOT NULL,
    ovw_number                    INTEGER NOT NULL,
    ovw_weight                    INTEGER NOT NULL,
    PRIMARY KEY (ovw_ovs_id, ovw_drw_number, ovw_number),
    FOREIGN KEY (ovw_ovs_id, ovw_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_member (                     -- ovm: a member of a draw's cohort, as stored
    ovm_ovs_id                    TEXT    NOT NULL,
    ovm_drw_number                INTEGER NOT NULL,
    ovm_variant_identity          TEXT    NOT NULL,       -- NOT a foreign key: an old cohort can name a retired variant
    ovm_state                     TEXT    NOT NULL,
    ovm_reason                    TEXT,
    PRIMARY KEY (ovm_ovs_id, ovm_drw_number, ovm_variant_identity),
    FOREIGN KEY (ovm_ovs_id, ovm_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

CREATE TABLE ov1_computed_in (                -- ovc: an audit count of counted forecasts by tree role
    ovc_ovs_id                    TEXT    NOT NULL,
    ovc_drw_number                INTEGER NOT NULL,
    ovc_role                      TEXT    NOT NULL,
    ovc_count                     INTEGER NOT NULL,
    PRIMARY KEY (ovc_ovs_id, ovc_drw_number, ovc_role),
    FOREIGN KEY (ovc_ovs_id, ovc_drw_number) REFERENCES ov1_line (ovl_ovs_id, ovl_drw_number)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- G. tracing, and the dictionary

CREATE TABLE source_file (                    -- sfl: a file the build read
    sfl_path                      TEXT    NOT NULL PRIMARY KEY,          -- from the tree's folder, forward slashes
    sfl_kind                      TEXT    NOT NULL,
    sfl_size                      INTEGER NOT NULL,
    sfl_sha256                    TEXT             CHECK (length(sfl_sha256) = 64),
    sfl_var_identity              TEXT             REFERENCES variant (var_identity),
    sfl_drw_number                INTEGER          REFERENCES draw (drw_number)
) STRICT;

CREATE TABLE supplied_object (                -- sob: an object the build made; all else in the file is the owner's
    sob_name                      TEXT    NOT NULL PRIMARY KEY,
    sob_type                      TEXT    NOT NULL CHECK (sob_type IN ('table', 'index', 'view', 'trigger')),
    sob_acronym                   TEXT,                   -- of a table or view: the letters its fields begin with
    sob_description               TEXT,                   -- of a table or a view: what one row is
    CHECK ((sob_type IN ('table', 'view')) = (sob_acronym IS NOT NULL)),
    CHECK ((sob_acronym IS NULL) = (sob_description IS NULL))
) STRICT;

CREATE TABLE dictionary (                     -- dic: a field of a supplied table or view: the field report, as rows
    dic_table                     TEXT    NOT NULL REFERENCES supplied_object (sob_name),
    dic_field                     TEXT    NOT NULL,
    dic_position                  INTEGER NOT NULL CHECK (dic_position >= 1),      -- its place among the table's fields
    dic_type                      TEXT    NOT NULL CHECK (dic_type IN ('INTEGER', 'REAL', 'TEXT')),
    dic_meaning                   TEXT    NOT NULL,
    dic_unit                      TEXT,
    dic_null_means                TEXT,
    dic_origin                    TEXT    NOT NULL CHECK (dic_origin IN ('IN', 'CALC', 'VIEW', 'LOADER')),
    dic_source                    TEXT    NOT NULL,                      -- the file and its exact heading or key
    dic_report_words              TEXT,                   -- a report column's own guide words, where the tree has them
    PRIMARY KEY (dic_table, dic_field),
    UNIQUE (dic_table, dic_position)
) STRICT, WITHOUT ROWID;

-- ---------------------------------------------------------------- H. supplied views (each derived; none stores)
-- v_draw_wide (vdw: a draw on one row, as drawn) is in each game's own file: its fields differ by game.

CREATE VIEW v_draw_sorted AS                  -- vds: a main number of a draw, in rising order, as a score line has them
SELECT dnm_drw_number AS vds_drw_number,
       row_number() OVER (PARTITION BY dnm_drw_number ORDER BY dnm_number) AS vds_sorted_place,
       dnm_number AS vds_number
FROM drawn_number WHERE dnm_role = 'MAIN';

CREATE VIEW v_target_coverage AS              -- vtc: every variant at every draw: what is there, and what should be
SELECT drw_number AS vtc_drw_number, var_identity AS vtc_var_identity,
       CASE WHEN drw_number < var_first_target_drw_number THEN
                 CASE WHEN fct_drw_number IS NULL THEN 'not yet due'
                      ELSE 'CONTRADICTION: a line before the first target' END
            WHEN fct_drw_number IS NULL THEN 'HOLE: no line'
            WHEN fct_status = 'NO_FORECAST' THEN
                 CASE WHEN scg_drw_number IS NULL THEN 'NO_FORECAST: ' || fct_reason
                      ELSE 'CONTRADICTION: a NO_FORECAST with a score' END
            WHEN drw_has_drawn_results = 0 THEN
                 CASE WHEN scg_drw_number IS NULL THEN 'FORECAST, pending: the draw has no result yet'
                      ELSE 'CONTRADICTION: a score for a draw with no result' END
            WHEN scg_drw_number IS NOT NULL THEN 'FORECAST, scored'
            ELSE 'HOLE: a FORECAST with no score' END AS vtc_state
FROM variant
CROSS JOIN draw
LEFT JOIN forecast ON fct_drw_number = drw_number AND fct_var_identity = var_identity
LEFT JOIN scoring ON scg_drw_number = drw_number AND scg_var_identity = var_identity;

CREATE VIEW v_forecast_number_hit AS          -- vfh: every number of every FORECAST, and what the draw made of it
SELECT fnm_drw_number AS vfh_drw_number, fnm_var_identity AS vfh_var_identity, fnm_bar_id AS vfh_bar_id,
       fnm_number AS vfh_number, fnm_frozen_place AS vfh_frozen_place,
       CASE WHEN drw_has_drawn_results = 0 THEN NULL
            WHEN own.dnm_number IS NULL THEN 0 ELSE 1 END AS vfh_was_drawn,             -- in its OWN barrel
       CASE WHEN drw_has_drawn_results = 0 THEN NULL
            WHEN sup.dnm_drawn_order IS NULL THEN 0 ELSE sup.dnm_drawn_order END AS vfh_supplementary_drawn_order
FROM forecast_number
JOIN draw ON drw_number = fnm_drw_number
LEFT JOIN drawn_number AS own ON own.dnm_drw_number = fnm_drw_number AND own.dnm_bar_id = fnm_bar_id
                             AND own.dnm_number = fnm_number AND own.dnm_is_supplementary = 0
LEFT JOIN drawn_number AS sup ON sup.dnm_drw_number = fnm_drw_number AND sup.dnm_bar_id = fnm_bar_id
                             AND sup.dnm_number = fnm_number AND sup.dnm_is_supplementary = 1;

CREATE VIEW v_ticket_number_hit AS            -- vth: a number of a TOP or WORST ticket, in its order, and its hit
SELECT tkn_drw_number AS vth_drw_number, tkn_var_identity AS vth_var_identity, tkn_bar_id AS vth_bar_id,
       tkn_type AS vth_type, tkn_position AS vth_position, tkn_number AS vth_number,
       vfh_was_drawn AS vth_was_drawn, vfh_supplementary_drawn_order AS vth_supplementary_drawn_order
FROM ticket_number
JOIN v_forecast_number_hit ON vfh_drw_number = tkn_drw_number AND vfh_var_identity = tkn_var_identity
                          AND vfh_bar_id = tkn_bar_id AND vfh_number = tkn_number;

CREATE VIEW v_forecast_number_rank AS         -- vfr: a number of a FORECAST with its mid-rank among tied scores
SELECT fnm_drw_number AS vfr_drw_number, fnm_var_identity AS vfr_var_identity, fnm_bar_id AS vfr_bar_id,
       fnm_number AS vfr_number, fnm_forecast_score AS vfr_forecast_score, fnm_frozen_place AS vfr_frozen_place,
       rank() OVER by_score + (count(*) OVER tied - 1) / 2.0 AS vfr_mid_rank
FROM forecast_number
WINDOW by_score AS (PARTITION BY fnm_drw_number, fnm_var_identity, fnm_bar_id ORDER BY fnm_forecast_score DESC),
       tied AS (PARTITION BY fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_forecast_score);

CREATE VIEW v_track_division_running AS       -- vdr: a track at one of its scored draws, and a division: wins SO FAR
SELECT tkr_var_identity AS vdr_var_identity, tkr_type AS vdr_type, tkr_drw_number AS vdr_drw_number,
       dvn_number AS vdr_dvn_number,
       count(*) OVER so_far AS vdr_scored_so_far,
       sum(tkr_division = dvn_number) OVER so_far AS vdr_wins_so_far
FROM ticket_result
CROSS JOIN division
WINDOW so_far AS (PARTITION BY tkr_var_identity, tkr_type, dvn_number ORDER BY tkr_drw_number);

CREATE VIEW v_track_running AS                -- vtr: a track at one of its scored draws: its hits so far, less luck
SELECT tkr_var_identity AS vtr_var_identity, tkr_type AS vtr_type, tkr_drw_number AS vtr_drw_number,
       tkr_main_matches AS vtr_main_matches,
       count(*) OVER so_far AS vtr_scored_so_far,
       sum(tkr_main_matches) OVER so_far AS vtr_main_hits_so_far,
       sum(tkr_main_matches) OVER so_far
           - count(*) OVER so_far * (SELECT bar_fair_hits_a_draw FROM barrel WHERE bar_id = 'MAIN')
           AS vtr_main_above_luck_so_far,
       sum(tkr_powerball_matches) OVER so_far
           - count(*) OVER so_far * (SELECT bar_fair_hits_a_draw FROM barrel WHERE bar_id = 'POWERBALL')
           AS vtr_powerball_above_luck_so_far
FROM ticket_result
WINDOW so_far AS (PARTITION BY tkr_var_identity, tkr_type ORDER BY tkr_drw_number);

CREATE VIEW v_track_measure AS                -- vtm: a track, a draw and a measure: the tall form of the values
SELECT trk_drw_number AS vtm_drw_number, trk_var_identity AS vtm_var_identity, trk_type AS vtm_type,
       'MR7.MAIN' AS vtm_mea_id,
       trk_MR7_MAIN_observed AS vtm_observed, trk_MR7_MAIN_expected AS vtm_expected, trk_MR7_MAIN_kind AS vtm_kind,
       trk_MR7_MAIN_P_up_low AS vtm_P_up_low, trk_MR7_MAIN_P_up_high AS vtm_P_up_high,
       trk_MR7_MAIN_log_P_up_low AS vtm_log_P_up_low, trk_MR7_MAIN_log_P_up_high AS vtm_log_P_up_high,
       trk_MR7_MAIN_P_lo_low AS vtm_P_lo_low, trk_MR7_MAIN_P_lo_high AS vtm_P_lo_high,
       trk_MR7_MAIN_log_P_lo_low AS vtm_log_P_lo_low, trk_MR7_MAIN_log_P_lo_high AS vtm_log_P_lo_high,
       trk_MR7_MAIN_excess_sigma_low AS vtm_excess_sigma_low,
       trk_MR7_MAIN_excess_sigma_high AS vtm_excess_sigma_high,
       trk_MR7_MAIN_deficit_sigma_low AS vtm_deficit_sigma_low,
       trk_MR7_MAIN_deficit_sigma_high AS vtm_deficit_sigma_high,
       trk_MR7_MAIN_Z_low AS vtm_Z_low, trk_MR7_MAIN_Z_high AS vtm_Z_high
FROM track_result;                            -- ... UNION ALL one such SELECT for every other tested measure

CREATE VIEW v_track_rank AS                   -- vtk: a track, a draw and a SORT: its reported rank and tags
SELECT trk_drw_number AS vtk_drw_number, trk_var_identity AS vtk_var_identity, trk_type AS vtk_type,
       'MR7.MAIN.Z' AS vtk_srt_id, trk_RANKING_MR7_MAIN_Z AS vtk_rank, trk_RANKTAGS_MR7_MAIN_Z AS vtk_tags
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type,
       'MR7.MAIN.RATE', trk_RANKING_MR7_MAIN_RATE, trk_RANKTAGS_MR7_MAIN_RATE
FROM track_result;                            -- ... UNION ALL one such SELECT for every other sort

CREATE VIEW v_method_measure AS               -- vmm: a whole method, a draw and a measure: the tall form of the values
SELECT mth_drw_number AS vmm_drw_number, mth_var_identity AS vmm_var_identity, 'MR10.MAIN' AS vmm_mea_id,
       mth_MR10_MAIN_observed_a_draw AS vmm_observed_a_draw, mth_MR10_MAIN_expected_a_draw AS vmm_expected_a_draw,
       mth_MR10_MAIN_excess AS vmm_excess, mth_MR10_MAIN_kind AS vmm_kind,
       mth_MR10_MAIN_P_up_low AS vmm_P_up_low, mth_MR10_MAIN_P_up_high AS vmm_P_up_high,
       mth_MR10_MAIN_log_P_up_low AS vmm_log_P_up_low, mth_MR10_MAIN_log_P_up_high AS vmm_log_P_up_high,
       mth_MR10_MAIN_P_lo_low AS vmm_P_lo_low, mth_MR10_MAIN_P_lo_high AS vmm_P_lo_high,
       mth_MR10_MAIN_log_P_lo_low AS vmm_log_P_lo_low, mth_MR10_MAIN_log_P_lo_high AS vmm_log_P_lo_high,
       mth_MR10_MAIN_Z_low AS vmm_Z_low, mth_MR10_MAIN_Z_high AS vmm_Z_high, mth_MR10_MAIN_Z_note AS vmm_Z_note
FROM method_result;                           -- ... UNION ALL one such SELECT for every other method measure

CREATE VIEW v_method_rank AS                  -- vmk: a whole method, a draw and a SORT: its reported rank and tags
SELECT mth_drw_number AS vmk_drw_number, mth_var_identity AS vmk_var_identity, 'MR10.MAIN.Z' AS vmk_srt_id,
       mth_RANKING_MR10_MAIN_Z AS vmk_rank, mth_RANKTAGS_MR10_MAIN_Z AS vmk_tags
FROM method_result;                           -- ... UNION ALL one such SELECT for every other method sort

CREATE VIEW v_at_a_glance_counts AS           -- vag: a track through a draw: how many of its tests stand at 2 or beyond
SELECT vtm_drw_number AS vag_drw_number, vtm_var_identity AS vag_var_identity, vtm_type AS vag_type,
       count(vtm_Z_low) AS vag_tests_with_z,
       coalesce(sum(vtm_Z_low >= 2), 0) AS vag_tests_at_plus_2,
       coalesce(sum(vtm_Z_high <= -2), 0) AS vag_tests_at_minus_2
FROM v_track_measure
JOIN measure ON mea_id = vtm_mea_id AND mea_is_tested = 1
GROUP BY vtm_drw_number, vtm_var_identity, vtm_type;

CREATE VIEW v_ov1_line_numeric AS             -- von: a draw of a series, with its exact texts read as numbers
SELECT ovl_ovs_id AS von_ovs_id, ovl_drw_number AS von_drw_number, ovl_x AS von_x, ovl_variance AS von_variance,
       CAST(ovl_z_text AS REAL) AS von_z, CAST(ovl_score_lower_bound_text AS REAL) AS von_score_lower_bound,
       ovl_crossed AS von_crossed
FROM ov1_line;

CREATE VIEW v_fair_one_in AS                  -- vfo: a fair chance of this game, as "one in" odds
SELECT 'any prize' AS vfo_what, 'ANY' AS vfo_key, gam_fair_any_prize AS vfo_fair_chance,
       gam_fair_any_prize_FRACTION AS vfo_fair_chance_FRACTION, 1.0 / gam_fair_any_prize AS vfo_one_in
FROM game
UNION ALL
SELECT 'division', CAST(dvn_number AS TEXT), dvn_fair_chance, dvn_fair_chance_FRACTION, 1.0 / dvn_fair_chance
FROM division
UNION ALL
SELECT 'main hits', CAST(mhc_hits AS TEXT), mhc_fair_chance, mhc_fair_chance_FRACTION, 1.0 / mhc_fair_chance
FROM main_hit_chance
UNION ALL
SELECT 'event', evt_id, evt_fair_rate, evt_fair_rate_FRACTION, 1.0 / evt_fair_rate
FROM event;

CREATE VIEW v_results_version_unmatched AS    -- vru: a forecast or score whose results version has no ledger line
SELECT 'forecast' AS vru_record, fct_drw_number AS vru_drw_number, fct_var_identity AS vru_var_identity,
       fct_rsv_version AS vru_rsv_version, fct_results_sha256 AS vru_results_sha256
FROM forecast
WHERE NOT EXISTS (SELECT 1 FROM results_version
                  WHERE rsv_version = fct_rsv_version AND rsv_master_sha256 = fct_results_sha256)
UNION ALL
SELECT 'score', scg_drw_number, scg_var_identity, scg_rsv_version, scg_results_sha256
FROM scoring
WHERE NOT EXISTS (SELECT 1 FROM results_version
                  WHERE rsv_version = scg_rsv_version AND rsv_master_sha256 = scg_results_sha256);

CREATE VIEW v_dictionary_report AS            -- vdc: the field report as a query: a field, with its table's own words
SELECT sob_name AS vdc_table, sob_type AS vdc_table_type, sob_acronym AS vdc_acronym,
       sob_description AS vdc_one_row_is, dic_position AS vdc_position, dic_field AS vdc_field,
       dic_type AS vdc_type, dic_origin AS vdc_origin, dic_source AS vdc_source, dic_meaning AS vdc_meaning,
       dic_unit AS vdc_unit, dic_null_means AS vdc_null_means, dic_report_words AS vdc_report_words
FROM dictionary
JOIN supplied_object ON sob_name = dic_table;

PRAGMA application_id = 1378891058;           -- the facility's mark on a database it built (the letters R052)
PRAGMA user_version = 3;                      -- the definition's version, beside bld_definition_version
