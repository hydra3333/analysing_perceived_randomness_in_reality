-- ======================================================================================================
-- WHAT THIS FILE IS FOR
--   The definition of POWERBALL's results database (R-052): every table, rule and view that a build makes. One
--   database for each game; the owner's own research goes beside the data, in the same file.
-- WHICH GAME, AND WHICH VERSION OF THE DEFINITION
--   POWERBALL. Definition version 4: PRAGMA user_version, at the end, which every database built from this file
--   carries. Versions 1 to 3 were the design's sketches; no database was built from them. When a newer version
--   replaces this file, it moves to DB\system\archive as definition_POWERBALL_v0004.sql.
-- WHICH PART OF THE DESIGN IT CARRIES OUT
--   doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), sections 3 to 6.
-- WHAT RUNS IT, AND AFTER WHAT
--   The loader of DB_BUILD, on a new and empty database, before anything is loaded. Nothing runs before it.
-- WRITTEN BY HAND, OR MADE BY A TOOL
--   By hand, but for the six parts that lie between a line "GENERATED: BEGIN" and a line "GENERATED: END": the two
--   wide tables (track_result, method_result) and the four tall views over them. DEV's tool
--   deploy/db_definitions.py makes those from the reporting part's own columns; they are never edited by hand.
--   But for those parts, the view v_draw_wide and this header, it is the same file as definition_OZLOTTO.sql.
-- HOW TO READ IT
--   STRICT on every table (the owner's setting). A table keyed by one whole number is WITHOUT ROWID, so that
--   SQLite refuses an empty key instead of giving it a number. Each field begins with its table's acronym; a
--   field that refers to another table carries that table's field name after it (fct_drw_number refers to
--   drw_number). An exact fraction is kept twice: an ordinary number, and beside it the same name with _FRACTION,
--   the exact text 'p/q'. The two wide tables of report values (trk, mth) have one field for each column of
--   their CSV, named from the column's heading: '.' and '-' become '_', and a sort's rank and tags are
--   <acronym>_RANKING_<sort> and <acronym>_RANKTAGS_<sort>. Each field's meaning, origin and source is in
--   dictionary_POWERBALL.txt beside this file, and in every built database's own dictionary table.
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

CREATE TABLE draw (                           -- drw: a draw record, from the game's first through N + 1
    drw_number                    INTEGER NOT NULL PRIMARY KEY CHECK (drw_number > 0),
    drw_has_drawn_results         INTEGER NOT NULL CHECK (drw_has_drawn_results IN (0, 1))   -- the owner's stored field
) STRICT, WITHOUT ROWID;

CREATE TABLE drawn_number (                   -- dnm: an official drawn number, in its drawn order within its kind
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

CREATE TABLE variant (                        -- var: an active per-method variant that supports this game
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

CREATE TABLE forecast (                       -- fct: a TARGET line: a variant's prediction for a draw, or why none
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

CREATE TABLE forecast_number (                -- fnm: any number of a barrel, with its score and place in a FORECAST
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

CREATE TABLE ticket_number (                  -- tkn: a predicted number: of a TOP or a WORST ticket (a prediction)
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

CREATE TABLE scoring (                        -- scg: a SCORE line: a FORECAST (prediction) scored against its draw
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

CREATE TABLE ticket_result (                  -- tkr: how a TOP or a WORST ticket (a prediction) did at its draw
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

-- GENERATED: BEGIN track_result (made by deploy/db_definitions.py; never edited by hand)
CREATE TABLE track_result (                   -- trk: a track (its TOP or WORST tickets) reported as at a draw; WIDE
    trk_drw_number                INTEGER NOT NULL REFERENCES track_ranking (trr_drw_number),
    trk_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    trk_type                      TEXT    NOT NULL CHECK (trk_type IN ('TOP', 'WORST')),
    trk_scored                    INTEGER NOT NULL,                           -- TRK: scored
    trk_first_scored              INTEGER,                                    -- TRK: first_scored
    trk_last_scored               INTEGER,                                    -- TRK: last_scored
    trk_expected_targets          INTEGER NOT NULL,                           -- TRK: expected_targets
    trk_missing                   INTEGER NOT NULL,                           -- TRK: missing
    trk_missing_reasons           TEXT,                                       -- TRK: missing_reasons
    trk_grid_tag                  TEXT    NOT NULL,                           -- TRK: grid_tag
    trk_low_n                     INTEGER NOT NULL CHECK (trk_low_n IN (0, 1)), -- TRK: low_n
    trk_main_hits                 INTEGER NOT NULL,                           -- TRK: main_hits
    trk_main_luck                 REAL,                                       -- TRK: main_luck
    trk_main_a_draw               REAL,                                       -- TRK: main_a_draw
    trk_main_excess_a_draw        REAL,                                       -- TRK: main_excess_a_draw
    trk_pb_hits                   INTEGER NOT NULL,                           -- TRK: pb_hits
    trk_pb_luck                   REAL,                                       -- TRK: pb_luck
    trk_pb_a_draw                 REAL,                                       -- TRK: pb_a_draw
    trk_pb_excess_a_draw          REAL,                                       -- TRK: pb_excess_a_draw
    trk_prizes                    INTEGER NOT NULL,                           -- TRK: prizes
    trk_prize_luck                REAL,                                       -- TRK: prize_luck
    trk_divisions                 TEXT,                                       -- TRK: divisions
    trk_last_ten                  TEXT,                                       -- TRK: last_ten
    trk_made_before               INTEGER NOT NULL,                           -- TRK: made_before
    trk_made_after                INTEGER NOT NULL,                           -- TRK: made_after
    trk_ov1_from                  INTEGER,                                    -- TRK: ov1_from
    trk_tags                      TEXT,                                       -- TRK: tags
    trk_MR0_W1                    INTEGER NOT NULL,                           -- TRK: MR0.W1
    trk_MR0_W2                    INTEGER NOT NULL,                           -- TRK: MR0.W2
    trk_MR0_W3                    INTEGER NOT NULL,                           -- TRK: MR0.W3
    trk_MR0_W4                    INTEGER NOT NULL,                           -- TRK: MR0.W4
    trk_MR0_W5                    INTEGER NOT NULL,                           -- TRK: MR0.W5
    trk_MR0_W6                    INTEGER NOT NULL,                           -- TRK: MR0.W6
    trk_MR0_W7                    INTEGER NOT NULL,                           -- TRK: MR0.W7
    trk_MR0_W8                    INTEGER NOT NULL,                           -- TRK: MR0.W8
    trk_MR0_W9                    INTEGER NOT NULL,                           -- TRK: MR0.W9
    trk_MR0_best_division         INTEGER,                                    -- TRK: MR0.best_division
    trk_MR0_side_reference_P_up_low REAL,                                     -- TRK: MR0.side_reference.P_up_low
    trk_MR0_side_reference_P_up_high REAL,                                    -- TRK: MR0.side_reference.P_up_high
    trk_RANKING_MR0               INTEGER CHECK (trk_RANKING_MR0 >= 1),       -- TRK: MR0.rank
    trk_RANKTAGS_MR0              TEXT,                                       -- TRK: MR0.tags
    trk_MR1_bits                  REAL,                                       -- TRK: MR1.bits
    trk_MR1_bits_a_draw           REAL,                                       -- TRK: MR1.bits_a_draw
    trk_MR1_expected_bits_a_draw  REAL,                                       -- TRK: MR1.expected_bits_a_draw
    trk_MR1_observed              REAL,                                       -- TRK: MR1.observed
    trk_MR1_expected              REAL,                                       -- TRK: MR1.expected
    trk_MR1_kind                  TEXT,                                       -- TRK: MR1.kind
    trk_MR1_P_up_low              REAL,                                       -- TRK: MR1.P_up_low
    trk_MR1_P_up_high             REAL,                                       -- TRK: MR1.P_up_high
    trk_MR1_log_P_up_low          REAL,                                       -- TRK: MR1.log_P_up_low
    trk_MR1_log_P_up_high         REAL,                                       -- TRK: MR1.log_P_up_high
    trk_MR1_P_lo_low              REAL,                                       -- TRK: MR1.P_lo_low
    trk_MR1_P_lo_high             REAL,                                       -- TRK: MR1.P_lo_high
    trk_MR1_log_P_lo_low          REAL,                                       -- TRK: MR1.log_P_lo_low
    trk_MR1_log_P_lo_high         REAL,                                       -- TRK: MR1.log_P_lo_high
    trk_MR1_excess_sigma_low      REAL,                                       -- TRK: MR1.excess_sigma_low
    trk_MR1_excess_sigma_high     REAL,                                       -- TRK: MR1.excess_sigma_high
    trk_MR1_deficit_sigma_low     REAL,                                       -- TRK: MR1.deficit_sigma_low
    trk_MR1_deficit_sigma_high    REAL,                                       -- TRK: MR1.deficit_sigma_high
    trk_MR1_Z_low                 REAL,                                       -- TRK: MR1.Z_low
    trk_MR1_Z_high                REAL,                                       -- TRK: MR1.Z_high
    trk_RANKING_MR1_RAW           INTEGER CHECK (trk_RANKING_MR1_RAW >= 1),   -- TRK: MR1.RAW.rank
    trk_RANKTAGS_MR1_RAW          TEXT,                                       -- TRK: MR1.RAW.tags
    trk_RANKING_MR1_Z             INTEGER CHECK (trk_RANKING_MR1_Z >= 1),     -- TRK: MR1.Z.rank
    trk_RANKTAGS_MR1_Z            TEXT,                                       -- TRK: MR1.Z.tags
    trk_MR1_T                     REAL,                                       -- TRK: MR1-T
    trk_RANKING_MR1_T             INTEGER CHECK (trk_RANKING_MR1_T >= 1),     -- TRK: MR1-T.rank
    trk_RANKTAGS_MR1_T            TEXT,                                       -- TRK: MR1-T.tags
    trk_MR4_C_1_observed          REAL,                                       -- TRK: MR4.C.1.observed
    trk_MR4_C_1_expected          REAL,                                       -- TRK: MR4.C.1.expected
    trk_MR4_C_1_kind              TEXT,                                       -- TRK: MR4.C.1.kind
    trk_MR4_C_1_P_up_low          REAL,                                       -- TRK: MR4.C.1.P_up_low
    trk_MR4_C_1_P_up_high         REAL,                                       -- TRK: MR4.C.1.P_up_high
    trk_MR4_C_1_log_P_up_low      REAL,                                       -- TRK: MR4.C.1.log_P_up_low
    trk_MR4_C_1_log_P_up_high     REAL,                                       -- TRK: MR4.C.1.log_P_up_high
    trk_MR4_C_1_P_lo_low          REAL,                                       -- TRK: MR4.C.1.P_lo_low
    trk_MR4_C_1_P_lo_high         REAL,                                       -- TRK: MR4.C.1.P_lo_high
    trk_MR4_C_1_log_P_lo_low      REAL,                                       -- TRK: MR4.C.1.log_P_lo_low
    trk_MR4_C_1_log_P_lo_high     REAL,                                       -- TRK: MR4.C.1.log_P_lo_high
    trk_MR4_C_1_excess_sigma_low  REAL,                                       -- TRK: MR4.C.1.excess_sigma_low
    trk_MR4_C_1_excess_sigma_high REAL,                                       -- TRK: MR4.C.1.excess_sigma_high
    trk_MR4_C_1_deficit_sigma_low REAL,                                       -- TRK: MR4.C.1.deficit_sigma_low
    trk_MR4_C_1_deficit_sigma_high REAL,                                      -- TRK: MR4.C.1.deficit_sigma_high
    trk_MR4_C_1_Z_low             REAL,                                       -- TRK: MR4.C.1.Z_low
    trk_MR4_C_1_Z_high            REAL,                                       -- TRK: MR4.C.1.Z_high
    trk_RANKING_MR4_C_1_Z         INTEGER CHECK (trk_RANKING_MR4_C_1_Z >= 1), -- TRK: MR4.C.1.Z.rank
    trk_RANKTAGS_MR4_C_1_Z        TEXT,                                       -- TRK: MR4.C.1.Z.tags
    trk_MR4_C_2_observed          REAL,                                       -- TRK: MR4.C.2.observed
    trk_MR4_C_2_expected          REAL,                                       -- TRK: MR4.C.2.expected
    trk_MR4_C_2_kind              TEXT,                                       -- TRK: MR4.C.2.kind
    trk_MR4_C_2_P_up_low          REAL,                                       -- TRK: MR4.C.2.P_up_low
    trk_MR4_C_2_P_up_high         REAL,                                       -- TRK: MR4.C.2.P_up_high
    trk_MR4_C_2_log_P_up_low      REAL,                                       -- TRK: MR4.C.2.log_P_up_low
    trk_MR4_C_2_log_P_up_high     REAL,                                       -- TRK: MR4.C.2.log_P_up_high
    trk_MR4_C_2_P_lo_low          REAL,                                       -- TRK: MR4.C.2.P_lo_low
    trk_MR4_C_2_P_lo_high         REAL,                                       -- TRK: MR4.C.2.P_lo_high
    trk_MR4_C_2_log_P_lo_low      REAL,                                       -- TRK: MR4.C.2.log_P_lo_low
    trk_MR4_C_2_log_P_lo_high     REAL,                                       -- TRK: MR4.C.2.log_P_lo_high
    trk_MR4_C_2_excess_sigma_low  REAL,                                       -- TRK: MR4.C.2.excess_sigma_low
    trk_MR4_C_2_excess_sigma_high REAL,                                       -- TRK: MR4.C.2.excess_sigma_high
    trk_MR4_C_2_deficit_sigma_low REAL,                                       -- TRK: MR4.C.2.deficit_sigma_low
    trk_MR4_C_2_deficit_sigma_high REAL,                                      -- TRK: MR4.C.2.deficit_sigma_high
    trk_MR4_C_2_Z_low             REAL,                                       -- TRK: MR4.C.2.Z_low
    trk_MR4_C_2_Z_high            REAL,                                       -- TRK: MR4.C.2.Z_high
    trk_RANKING_MR4_C_2_Z         INTEGER CHECK (trk_RANKING_MR4_C_2_Z >= 1), -- TRK: MR4.C.2.Z.rank
    trk_RANKTAGS_MR4_C_2_Z        TEXT,                                       -- TRK: MR4.C.2.Z.tags
    trk_MR4_C_3_observed          REAL,                                       -- TRK: MR4.C.3.observed
    trk_MR4_C_3_expected          REAL,                                       -- TRK: MR4.C.3.expected
    trk_MR4_C_3_kind              TEXT,                                       -- TRK: MR4.C.3.kind
    trk_MR4_C_3_P_up_low          REAL,                                       -- TRK: MR4.C.3.P_up_low
    trk_MR4_C_3_P_up_high         REAL,                                       -- TRK: MR4.C.3.P_up_high
    trk_MR4_C_3_log_P_up_low      REAL,                                       -- TRK: MR4.C.3.log_P_up_low
    trk_MR4_C_3_log_P_up_high     REAL,                                       -- TRK: MR4.C.3.log_P_up_high
    trk_MR4_C_3_P_lo_low          REAL,                                       -- TRK: MR4.C.3.P_lo_low
    trk_MR4_C_3_P_lo_high         REAL,                                       -- TRK: MR4.C.3.P_lo_high
    trk_MR4_C_3_log_P_lo_low      REAL,                                       -- TRK: MR4.C.3.log_P_lo_low
    trk_MR4_C_3_log_P_lo_high     REAL,                                       -- TRK: MR4.C.3.log_P_lo_high
    trk_MR4_C_3_excess_sigma_low  REAL,                                       -- TRK: MR4.C.3.excess_sigma_low
    trk_MR4_C_3_excess_sigma_high REAL,                                       -- TRK: MR4.C.3.excess_sigma_high
    trk_MR4_C_3_deficit_sigma_low REAL,                                       -- TRK: MR4.C.3.deficit_sigma_low
    trk_MR4_C_3_deficit_sigma_high REAL,                                      -- TRK: MR4.C.3.deficit_sigma_high
    trk_MR4_C_3_Z_low             REAL,                                       -- TRK: MR4.C.3.Z_low
    trk_MR4_C_3_Z_high            REAL,                                       -- TRK: MR4.C.3.Z_high
    trk_RANKING_MR4_C_3_Z         INTEGER CHECK (trk_RANKING_MR4_C_3_Z >= 1), -- TRK: MR4.C.3.Z.rank
    trk_RANKTAGS_MR4_C_3_Z        TEXT,                                       -- TRK: MR4.C.3.Z.tags
    trk_MR4_C_4_observed          REAL,                                       -- TRK: MR4.C.4.observed
    trk_MR4_C_4_expected          REAL,                                       -- TRK: MR4.C.4.expected
    trk_MR4_C_4_kind              TEXT,                                       -- TRK: MR4.C.4.kind
    trk_MR4_C_4_P_up_low          REAL,                                       -- TRK: MR4.C.4.P_up_low
    trk_MR4_C_4_P_up_high         REAL,                                       -- TRK: MR4.C.4.P_up_high
    trk_MR4_C_4_log_P_up_low      REAL,                                       -- TRK: MR4.C.4.log_P_up_low
    trk_MR4_C_4_log_P_up_high     REAL,                                       -- TRK: MR4.C.4.log_P_up_high
    trk_MR4_C_4_P_lo_low          REAL,                                       -- TRK: MR4.C.4.P_lo_low
    trk_MR4_C_4_P_lo_high         REAL,                                       -- TRK: MR4.C.4.P_lo_high
    trk_MR4_C_4_log_P_lo_low      REAL,                                       -- TRK: MR4.C.4.log_P_lo_low
    trk_MR4_C_4_log_P_lo_high     REAL,                                       -- TRK: MR4.C.4.log_P_lo_high
    trk_MR4_C_4_excess_sigma_low  REAL,                                       -- TRK: MR4.C.4.excess_sigma_low
    trk_MR4_C_4_excess_sigma_high REAL,                                       -- TRK: MR4.C.4.excess_sigma_high
    trk_MR4_C_4_deficit_sigma_low REAL,                                       -- TRK: MR4.C.4.deficit_sigma_low
    trk_MR4_C_4_deficit_sigma_high REAL,                                      -- TRK: MR4.C.4.deficit_sigma_high
    trk_MR4_C_4_Z_low             REAL,                                       -- TRK: MR4.C.4.Z_low
    trk_MR4_C_4_Z_high            REAL,                                       -- TRK: MR4.C.4.Z_high
    trk_RANKING_MR4_C_4_Z         INTEGER CHECK (trk_RANKING_MR4_C_4_Z >= 1), -- TRK: MR4.C.4.Z.rank
    trk_RANKTAGS_MR4_C_4_Z        TEXT,                                       -- TRK: MR4.C.4.Z.tags
    trk_MR4_C_5_observed          REAL,                                       -- TRK: MR4.C.5.observed
    trk_MR4_C_5_expected          REAL,                                       -- TRK: MR4.C.5.expected
    trk_MR4_C_5_kind              TEXT,                                       -- TRK: MR4.C.5.kind
    trk_MR4_C_5_P_up_low          REAL,                                       -- TRK: MR4.C.5.P_up_low
    trk_MR4_C_5_P_up_high         REAL,                                       -- TRK: MR4.C.5.P_up_high
    trk_MR4_C_5_log_P_up_low      REAL,                                       -- TRK: MR4.C.5.log_P_up_low
    trk_MR4_C_5_log_P_up_high     REAL,                                       -- TRK: MR4.C.5.log_P_up_high
    trk_MR4_C_5_P_lo_low          REAL,                                       -- TRK: MR4.C.5.P_lo_low
    trk_MR4_C_5_P_lo_high         REAL,                                       -- TRK: MR4.C.5.P_lo_high
    trk_MR4_C_5_log_P_lo_low      REAL,                                       -- TRK: MR4.C.5.log_P_lo_low
    trk_MR4_C_5_log_P_lo_high     REAL,                                       -- TRK: MR4.C.5.log_P_lo_high
    trk_MR4_C_5_excess_sigma_low  REAL,                                       -- TRK: MR4.C.5.excess_sigma_low
    trk_MR4_C_5_excess_sigma_high REAL,                                       -- TRK: MR4.C.5.excess_sigma_high
    trk_MR4_C_5_deficit_sigma_low REAL,                                       -- TRK: MR4.C.5.deficit_sigma_low
    trk_MR4_C_5_deficit_sigma_high REAL,                                      -- TRK: MR4.C.5.deficit_sigma_high
    trk_MR4_C_5_Z_low             REAL,                                       -- TRK: MR4.C.5.Z_low
    trk_MR4_C_5_Z_high            REAL,                                       -- TRK: MR4.C.5.Z_high
    trk_RANKING_MR4_C_5_Z         INTEGER CHECK (trk_RANKING_MR4_C_5_Z >= 1), -- TRK: MR4.C.5.Z.rank
    trk_RANKTAGS_MR4_C_5_Z        TEXT,                                       -- TRK: MR4.C.5.Z.tags
    trk_MR4_C_6_observed          REAL,                                       -- TRK: MR4.C.6.observed
    trk_MR4_C_6_expected          REAL,                                       -- TRK: MR4.C.6.expected
    trk_MR4_C_6_kind              TEXT,                                       -- TRK: MR4.C.6.kind
    trk_MR4_C_6_P_up_low          REAL,                                       -- TRK: MR4.C.6.P_up_low
    trk_MR4_C_6_P_up_high         REAL,                                       -- TRK: MR4.C.6.P_up_high
    trk_MR4_C_6_log_P_up_low      REAL,                                       -- TRK: MR4.C.6.log_P_up_low
    trk_MR4_C_6_log_P_up_high     REAL,                                       -- TRK: MR4.C.6.log_P_up_high
    trk_MR4_C_6_P_lo_low          REAL,                                       -- TRK: MR4.C.6.P_lo_low
    trk_MR4_C_6_P_lo_high         REAL,                                       -- TRK: MR4.C.6.P_lo_high
    trk_MR4_C_6_log_P_lo_low      REAL,                                       -- TRK: MR4.C.6.log_P_lo_low
    trk_MR4_C_6_log_P_lo_high     REAL,                                       -- TRK: MR4.C.6.log_P_lo_high
    trk_MR4_C_6_excess_sigma_low  REAL,                                       -- TRK: MR4.C.6.excess_sigma_low
    trk_MR4_C_6_excess_sigma_high REAL,                                       -- TRK: MR4.C.6.excess_sigma_high
    trk_MR4_C_6_deficit_sigma_low REAL,                                       -- TRK: MR4.C.6.deficit_sigma_low
    trk_MR4_C_6_deficit_sigma_high REAL,                                      -- TRK: MR4.C.6.deficit_sigma_high
    trk_MR4_C_6_Z_low             REAL,                                       -- TRK: MR4.C.6.Z_low
    trk_MR4_C_6_Z_high            REAL,                                       -- TRK: MR4.C.6.Z_high
    trk_RANKING_MR4_C_6_Z         INTEGER CHECK (trk_RANKING_MR4_C_6_Z >= 1), -- TRK: MR4.C.6.Z.rank
    trk_RANKTAGS_MR4_C_6_Z        TEXT,                                       -- TRK: MR4.C.6.Z.tags
    trk_MR4_C_7_observed          REAL,                                       -- TRK: MR4.C.7.observed
    trk_MR4_C_7_expected          REAL,                                       -- TRK: MR4.C.7.expected
    trk_MR4_C_7_kind              TEXT,                                       -- TRK: MR4.C.7.kind
    trk_MR4_C_7_P_up_low          REAL,                                       -- TRK: MR4.C.7.P_up_low
    trk_MR4_C_7_P_up_high         REAL,                                       -- TRK: MR4.C.7.P_up_high
    trk_MR4_C_7_log_P_up_low      REAL,                                       -- TRK: MR4.C.7.log_P_up_low
    trk_MR4_C_7_log_P_up_high     REAL,                                       -- TRK: MR4.C.7.log_P_up_high
    trk_MR4_C_7_P_lo_low          REAL,                                       -- TRK: MR4.C.7.P_lo_low
    trk_MR4_C_7_P_lo_high         REAL,                                       -- TRK: MR4.C.7.P_lo_high
    trk_MR4_C_7_log_P_lo_low      REAL,                                       -- TRK: MR4.C.7.log_P_lo_low
    trk_MR4_C_7_log_P_lo_high     REAL,                                       -- TRK: MR4.C.7.log_P_lo_high
    trk_MR4_C_7_excess_sigma_low  REAL,                                       -- TRK: MR4.C.7.excess_sigma_low
    trk_MR4_C_7_excess_sigma_high REAL,                                       -- TRK: MR4.C.7.excess_sigma_high
    trk_MR4_C_7_deficit_sigma_low REAL,                                       -- TRK: MR4.C.7.deficit_sigma_low
    trk_MR4_C_7_deficit_sigma_high REAL,                                      -- TRK: MR4.C.7.deficit_sigma_high
    trk_MR4_C_7_Z_low             REAL,                                       -- TRK: MR4.C.7.Z_low
    trk_MR4_C_7_Z_high            REAL,                                       -- TRK: MR4.C.7.Z_high
    trk_RANKING_MR4_C_7_Z         INTEGER CHECK (trk_RANKING_MR4_C_7_Z >= 1), -- TRK: MR4.C.7.Z.rank
    trk_RANKTAGS_MR4_C_7_Z        TEXT,                                       -- TRK: MR4.C.7.Z.tags
    trk_MR4_C_8_observed          REAL,                                       -- TRK: MR4.C.8.observed
    trk_MR4_C_8_expected          REAL,                                       -- TRK: MR4.C.8.expected
    trk_MR4_C_8_kind              TEXT,                                       -- TRK: MR4.C.8.kind
    trk_MR4_C_8_P_up_low          REAL,                                       -- TRK: MR4.C.8.P_up_low
    trk_MR4_C_8_P_up_high         REAL,                                       -- TRK: MR4.C.8.P_up_high
    trk_MR4_C_8_log_P_up_low      REAL,                                       -- TRK: MR4.C.8.log_P_up_low
    trk_MR4_C_8_log_P_up_high     REAL,                                       -- TRK: MR4.C.8.log_P_up_high
    trk_MR4_C_8_P_lo_low          REAL,                                       -- TRK: MR4.C.8.P_lo_low
    trk_MR4_C_8_P_lo_high         REAL,                                       -- TRK: MR4.C.8.P_lo_high
    trk_MR4_C_8_log_P_lo_low      REAL,                                       -- TRK: MR4.C.8.log_P_lo_low
    trk_MR4_C_8_log_P_lo_high     REAL,                                       -- TRK: MR4.C.8.log_P_lo_high
    trk_MR4_C_8_excess_sigma_low  REAL,                                       -- TRK: MR4.C.8.excess_sigma_low
    trk_MR4_C_8_excess_sigma_high REAL,                                       -- TRK: MR4.C.8.excess_sigma_high
    trk_MR4_C_8_deficit_sigma_low REAL,                                       -- TRK: MR4.C.8.deficit_sigma_low
    trk_MR4_C_8_deficit_sigma_high REAL,                                      -- TRK: MR4.C.8.deficit_sigma_high
    trk_MR4_C_8_Z_low             REAL,                                       -- TRK: MR4.C.8.Z_low
    trk_MR4_C_8_Z_high            REAL,                                       -- TRK: MR4.C.8.Z_high
    trk_RANKING_MR4_C_8_Z         INTEGER CHECK (trk_RANKING_MR4_C_8_Z >= 1), -- TRK: MR4.C.8.Z.rank
    trk_RANKTAGS_MR4_C_8_Z        TEXT,                                       -- TRK: MR4.C.8.Z.tags
    trk_MR4_ANY_observed          REAL,                                       -- TRK: MR4.ANY.observed
    trk_MR4_ANY_expected          REAL,                                       -- TRK: MR4.ANY.expected
    trk_MR4_ANY_kind              TEXT,                                       -- TRK: MR4.ANY.kind
    trk_MR4_ANY_P_up_low          REAL,                                       -- TRK: MR4.ANY.P_up_low
    trk_MR4_ANY_P_up_high         REAL,                                       -- TRK: MR4.ANY.P_up_high
    trk_MR4_ANY_log_P_up_low      REAL,                                       -- TRK: MR4.ANY.log_P_up_low
    trk_MR4_ANY_log_P_up_high     REAL,                                       -- TRK: MR4.ANY.log_P_up_high
    trk_MR4_ANY_P_lo_low          REAL,                                       -- TRK: MR4.ANY.P_lo_low
    trk_MR4_ANY_P_lo_high         REAL,                                       -- TRK: MR4.ANY.P_lo_high
    trk_MR4_ANY_log_P_lo_low      REAL,                                       -- TRK: MR4.ANY.log_P_lo_low
    trk_MR4_ANY_log_P_lo_high     REAL,                                       -- TRK: MR4.ANY.log_P_lo_high
    trk_MR4_ANY_excess_sigma_low  REAL,                                       -- TRK: MR4.ANY.excess_sigma_low
    trk_MR4_ANY_excess_sigma_high REAL,                                       -- TRK: MR4.ANY.excess_sigma_high
    trk_MR4_ANY_deficit_sigma_low REAL,                                       -- TRK: MR4.ANY.deficit_sigma_low
    trk_MR4_ANY_deficit_sigma_high REAL,                                      -- TRK: MR4.ANY.deficit_sigma_high
    trk_MR4_ANY_Z_low             REAL,                                       -- TRK: MR4.ANY.Z_low
    trk_MR4_ANY_Z_high            REAL,                                       -- TRK: MR4.ANY.Z_high
    trk_RANKING_MR4_ANY_RATE      INTEGER CHECK (trk_RANKING_MR4_ANY_RATE >= 1), -- TRK: MR4.ANY.RATE.rank
    trk_RANKTAGS_MR4_ANY_RATE     TEXT,                                       -- TRK: MR4.ANY.RATE.tags
    trk_RANKING_MR4_ANY_Z         INTEGER CHECK (trk_RANKING_MR4_ANY_Z >= 1), -- TRK: MR4.ANY.Z.rank
    trk_RANKTAGS_MR4_ANY_Z        TEXT,                                       -- TRK: MR4.ANY.Z.tags
    trk_MR4_X_2_observed          REAL,                                       -- TRK: MR4.X.2.observed
    trk_MR4_X_2_expected          REAL,                                       -- TRK: MR4.X.2.expected
    trk_MR4_X_2_kind              TEXT,                                       -- TRK: MR4.X.2.kind
    trk_MR4_X_2_P_up_low          REAL,                                       -- TRK: MR4.X.2.P_up_low
    trk_MR4_X_2_P_up_high         REAL,                                       -- TRK: MR4.X.2.P_up_high
    trk_MR4_X_2_log_P_up_low      REAL,                                       -- TRK: MR4.X.2.log_P_up_low
    trk_MR4_X_2_log_P_up_high     REAL,                                       -- TRK: MR4.X.2.log_P_up_high
    trk_MR4_X_2_P_lo_low          REAL,                                       -- TRK: MR4.X.2.P_lo_low
    trk_MR4_X_2_P_lo_high         REAL,                                       -- TRK: MR4.X.2.P_lo_high
    trk_MR4_X_2_log_P_lo_low      REAL,                                       -- TRK: MR4.X.2.log_P_lo_low
    trk_MR4_X_2_log_P_lo_high     REAL,                                       -- TRK: MR4.X.2.log_P_lo_high
    trk_MR4_X_2_excess_sigma_low  REAL,                                       -- TRK: MR4.X.2.excess_sigma_low
    trk_MR4_X_2_excess_sigma_high REAL,                                       -- TRK: MR4.X.2.excess_sigma_high
    trk_MR4_X_2_deficit_sigma_low REAL,                                       -- TRK: MR4.X.2.deficit_sigma_low
    trk_MR4_X_2_deficit_sigma_high REAL,                                      -- TRK: MR4.X.2.deficit_sigma_high
    trk_MR4_X_2_Z_low             REAL,                                       -- TRK: MR4.X.2.Z_low
    trk_MR4_X_2_Z_high            REAL,                                       -- TRK: MR4.X.2.Z_high
    trk_RANKING_MR4_X_2_Z         INTEGER CHECK (trk_RANKING_MR4_X_2_Z >= 1), -- TRK: MR4.X.2.Z.rank
    trk_RANKTAGS_MR4_X_2_Z        TEXT,                                       -- TRK: MR4.X.2.Z.tags
    trk_MR4_X_3_observed          REAL,                                       -- TRK: MR4.X.3.observed
    trk_MR4_X_3_expected          REAL,                                       -- TRK: MR4.X.3.expected
    trk_MR4_X_3_kind              TEXT,                                       -- TRK: MR4.X.3.kind
    trk_MR4_X_3_P_up_low          REAL,                                       -- TRK: MR4.X.3.P_up_low
    trk_MR4_X_3_P_up_high         REAL,                                       -- TRK: MR4.X.3.P_up_high
    trk_MR4_X_3_log_P_up_low      REAL,                                       -- TRK: MR4.X.3.log_P_up_low
    trk_MR4_X_3_log_P_up_high     REAL,                                       -- TRK: MR4.X.3.log_P_up_high
    trk_MR4_X_3_P_lo_low          REAL,                                       -- TRK: MR4.X.3.P_lo_low
    trk_MR4_X_3_P_lo_high         REAL,                                       -- TRK: MR4.X.3.P_lo_high
    trk_MR4_X_3_log_P_lo_low      REAL,                                       -- TRK: MR4.X.3.log_P_lo_low
    trk_MR4_X_3_log_P_lo_high     REAL,                                       -- TRK: MR4.X.3.log_P_lo_high
    trk_MR4_X_3_excess_sigma_low  REAL,                                       -- TRK: MR4.X.3.excess_sigma_low
    trk_MR4_X_3_excess_sigma_high REAL,                                       -- TRK: MR4.X.3.excess_sigma_high
    trk_MR4_X_3_deficit_sigma_low REAL,                                       -- TRK: MR4.X.3.deficit_sigma_low
    trk_MR4_X_3_deficit_sigma_high REAL,                                      -- TRK: MR4.X.3.deficit_sigma_high
    trk_MR4_X_3_Z_low             REAL,                                       -- TRK: MR4.X.3.Z_low
    trk_MR4_X_3_Z_high            REAL,                                       -- TRK: MR4.X.3.Z_high
    trk_RANKING_MR4_X_3_Z         INTEGER CHECK (trk_RANKING_MR4_X_3_Z >= 1), -- TRK: MR4.X.3.Z.rank
    trk_RANKTAGS_MR4_X_3_Z        TEXT,                                       -- TRK: MR4.X.3.Z.tags
    trk_MR4_X_4_observed          REAL,                                       -- TRK: MR4.X.4.observed
    trk_MR4_X_4_expected          REAL,                                       -- TRK: MR4.X.4.expected
    trk_MR4_X_4_kind              TEXT,                                       -- TRK: MR4.X.4.kind
    trk_MR4_X_4_P_up_low          REAL,                                       -- TRK: MR4.X.4.P_up_low
    trk_MR4_X_4_P_up_high         REAL,                                       -- TRK: MR4.X.4.P_up_high
    trk_MR4_X_4_log_P_up_low      REAL,                                       -- TRK: MR4.X.4.log_P_up_low
    trk_MR4_X_4_log_P_up_high     REAL,                                       -- TRK: MR4.X.4.log_P_up_high
    trk_MR4_X_4_P_lo_low          REAL,                                       -- TRK: MR4.X.4.P_lo_low
    trk_MR4_X_4_P_lo_high         REAL,                                       -- TRK: MR4.X.4.P_lo_high
    trk_MR4_X_4_log_P_lo_low      REAL,                                       -- TRK: MR4.X.4.log_P_lo_low
    trk_MR4_X_4_log_P_lo_high     REAL,                                       -- TRK: MR4.X.4.log_P_lo_high
    trk_MR4_X_4_excess_sigma_low  REAL,                                       -- TRK: MR4.X.4.excess_sigma_low
    trk_MR4_X_4_excess_sigma_high REAL,                                       -- TRK: MR4.X.4.excess_sigma_high
    trk_MR4_X_4_deficit_sigma_low REAL,                                       -- TRK: MR4.X.4.deficit_sigma_low
    trk_MR4_X_4_deficit_sigma_high REAL,                                      -- TRK: MR4.X.4.deficit_sigma_high
    trk_MR4_X_4_Z_low             REAL,                                       -- TRK: MR4.X.4.Z_low
    trk_MR4_X_4_Z_high            REAL,                                       -- TRK: MR4.X.4.Z_high
    trk_RANKING_MR4_X_4_Z         INTEGER CHECK (trk_RANKING_MR4_X_4_Z >= 1), -- TRK: MR4.X.4.Z.rank
    trk_RANKTAGS_MR4_X_4_Z        TEXT,                                       -- TRK: MR4.X.4.Z.tags
    trk_MR4_X_5_observed          REAL,                                       -- TRK: MR4.X.5.observed
    trk_MR4_X_5_expected          REAL,                                       -- TRK: MR4.X.5.expected
    trk_MR4_X_5_kind              TEXT,                                       -- TRK: MR4.X.5.kind
    trk_MR4_X_5_P_up_low          REAL,                                       -- TRK: MR4.X.5.P_up_low
    trk_MR4_X_5_P_up_high         REAL,                                       -- TRK: MR4.X.5.P_up_high
    trk_MR4_X_5_log_P_up_low      REAL,                                       -- TRK: MR4.X.5.log_P_up_low
    trk_MR4_X_5_log_P_up_high     REAL,                                       -- TRK: MR4.X.5.log_P_up_high
    trk_MR4_X_5_P_lo_low          REAL,                                       -- TRK: MR4.X.5.P_lo_low
    trk_MR4_X_5_P_lo_high         REAL,                                       -- TRK: MR4.X.5.P_lo_high
    trk_MR4_X_5_log_P_lo_low      REAL,                                       -- TRK: MR4.X.5.log_P_lo_low
    trk_MR4_X_5_log_P_lo_high     REAL,                                       -- TRK: MR4.X.5.log_P_lo_high
    trk_MR4_X_5_excess_sigma_low  REAL,                                       -- TRK: MR4.X.5.excess_sigma_low
    trk_MR4_X_5_excess_sigma_high REAL,                                       -- TRK: MR4.X.5.excess_sigma_high
    trk_MR4_X_5_deficit_sigma_low REAL,                                       -- TRK: MR4.X.5.deficit_sigma_low
    trk_MR4_X_5_deficit_sigma_high REAL,                                      -- TRK: MR4.X.5.deficit_sigma_high
    trk_MR4_X_5_Z_low             REAL,                                       -- TRK: MR4.X.5.Z_low
    trk_MR4_X_5_Z_high            REAL,                                       -- TRK: MR4.X.5.Z_high
    trk_RANKING_MR4_X_5_Z         INTEGER CHECK (trk_RANKING_MR4_X_5_Z >= 1), -- TRK: MR4.X.5.Z.rank
    trk_RANKTAGS_MR4_X_5_Z        TEXT,                                       -- TRK: MR4.X.5.Z.tags
    trk_MR4_X_6_observed          REAL,                                       -- TRK: MR4.X.6.observed
    trk_MR4_X_6_expected          REAL,                                       -- TRK: MR4.X.6.expected
    trk_MR4_X_6_kind              TEXT,                                       -- TRK: MR4.X.6.kind
    trk_MR4_X_6_P_up_low          REAL,                                       -- TRK: MR4.X.6.P_up_low
    trk_MR4_X_6_P_up_high         REAL,                                       -- TRK: MR4.X.6.P_up_high
    trk_MR4_X_6_log_P_up_low      REAL,                                       -- TRK: MR4.X.6.log_P_up_low
    trk_MR4_X_6_log_P_up_high     REAL,                                       -- TRK: MR4.X.6.log_P_up_high
    trk_MR4_X_6_P_lo_low          REAL,                                       -- TRK: MR4.X.6.P_lo_low
    trk_MR4_X_6_P_lo_high         REAL,                                       -- TRK: MR4.X.6.P_lo_high
    trk_MR4_X_6_log_P_lo_low      REAL,                                       -- TRK: MR4.X.6.log_P_lo_low
    trk_MR4_X_6_log_P_lo_high     REAL,                                       -- TRK: MR4.X.6.log_P_lo_high
    trk_MR4_X_6_excess_sigma_low  REAL,                                       -- TRK: MR4.X.6.excess_sigma_low
    trk_MR4_X_6_excess_sigma_high REAL,                                       -- TRK: MR4.X.6.excess_sigma_high
    trk_MR4_X_6_deficit_sigma_low REAL,                                       -- TRK: MR4.X.6.deficit_sigma_low
    trk_MR4_X_6_deficit_sigma_high REAL,                                      -- TRK: MR4.X.6.deficit_sigma_high
    trk_MR4_X_6_Z_low             REAL,                                       -- TRK: MR4.X.6.Z_low
    trk_MR4_X_6_Z_high            REAL,                                       -- TRK: MR4.X.6.Z_high
    trk_RANKING_MR4_X_6_Z         INTEGER CHECK (trk_RANKING_MR4_X_6_Z >= 1), -- TRK: MR4.X.6.Z.rank
    trk_RANKTAGS_MR4_X_6_Z        TEXT,                                       -- TRK: MR4.X.6.Z.tags
    trk_MR4_X_7_observed          REAL,                                       -- TRK: MR4.X.7.observed
    trk_MR4_X_7_expected          REAL,                                       -- TRK: MR4.X.7.expected
    trk_MR4_X_7_kind              TEXT,                                       -- TRK: MR4.X.7.kind
    trk_MR4_X_7_P_up_low          REAL,                                       -- TRK: MR4.X.7.P_up_low
    trk_MR4_X_7_P_up_high         REAL,                                       -- TRK: MR4.X.7.P_up_high
    trk_MR4_X_7_log_P_up_low      REAL,                                       -- TRK: MR4.X.7.log_P_up_low
    trk_MR4_X_7_log_P_up_high     REAL,                                       -- TRK: MR4.X.7.log_P_up_high
    trk_MR4_X_7_P_lo_low          REAL,                                       -- TRK: MR4.X.7.P_lo_low
    trk_MR4_X_7_P_lo_high         REAL,                                       -- TRK: MR4.X.7.P_lo_high
    trk_MR4_X_7_log_P_lo_low      REAL,                                       -- TRK: MR4.X.7.log_P_lo_low
    trk_MR4_X_7_log_P_lo_high     REAL,                                       -- TRK: MR4.X.7.log_P_lo_high
    trk_MR4_X_7_excess_sigma_low  REAL,                                       -- TRK: MR4.X.7.excess_sigma_low
    trk_MR4_X_7_excess_sigma_high REAL,                                       -- TRK: MR4.X.7.excess_sigma_high
    trk_MR4_X_7_deficit_sigma_low REAL,                                       -- TRK: MR4.X.7.deficit_sigma_low
    trk_MR4_X_7_deficit_sigma_high REAL,                                      -- TRK: MR4.X.7.deficit_sigma_high
    trk_MR4_X_7_Z_low             REAL,                                       -- TRK: MR4.X.7.Z_low
    trk_MR4_X_7_Z_high            REAL,                                       -- TRK: MR4.X.7.Z_high
    trk_RANKING_MR4_X_7_Z         INTEGER CHECK (trk_RANKING_MR4_X_7_Z >= 1), -- TRK: MR4.X.7.Z.rank
    trk_RANKTAGS_MR4_X_7_Z        TEXT,                                       -- TRK: MR4.X.7.Z.tags
    trk_MR4_X_8_observed          REAL,                                       -- TRK: MR4.X.8.observed
    trk_MR4_X_8_expected          REAL,                                       -- TRK: MR4.X.8.expected
    trk_MR4_X_8_kind              TEXT,                                       -- TRK: MR4.X.8.kind
    trk_MR4_X_8_P_up_low          REAL,                                       -- TRK: MR4.X.8.P_up_low
    trk_MR4_X_8_P_up_high         REAL,                                       -- TRK: MR4.X.8.P_up_high
    trk_MR4_X_8_log_P_up_low      REAL,                                       -- TRK: MR4.X.8.log_P_up_low
    trk_MR4_X_8_log_P_up_high     REAL,                                       -- TRK: MR4.X.8.log_P_up_high
    trk_MR4_X_8_P_lo_low          REAL,                                       -- TRK: MR4.X.8.P_lo_low
    trk_MR4_X_8_P_lo_high         REAL,                                       -- TRK: MR4.X.8.P_lo_high
    trk_MR4_X_8_log_P_lo_low      REAL,                                       -- TRK: MR4.X.8.log_P_lo_low
    trk_MR4_X_8_log_P_lo_high     REAL,                                       -- TRK: MR4.X.8.log_P_lo_high
    trk_MR4_X_8_excess_sigma_low  REAL,                                       -- TRK: MR4.X.8.excess_sigma_low
    trk_MR4_X_8_excess_sigma_high REAL,                                       -- TRK: MR4.X.8.excess_sigma_high
    trk_MR4_X_8_deficit_sigma_low REAL,                                       -- TRK: MR4.X.8.deficit_sigma_low
    trk_MR4_X_8_deficit_sigma_high REAL,                                      -- TRK: MR4.X.8.deficit_sigma_high
    trk_MR4_X_8_Z_low             REAL,                                       -- TRK: MR4.X.8.Z_low
    trk_MR4_X_8_Z_high            REAL,                                       -- TRK: MR4.X.8.Z_high
    trk_RANKING_MR4_X_8_Z         INTEGER CHECK (trk_RANKING_MR4_X_8_Z >= 1), -- TRK: MR4.X.8.Z.rank
    trk_RANKTAGS_MR4_X_8_Z        TEXT,                                       -- TRK: MR4.X.8.Z.tags
    trk_MR4_X_9_observed          REAL,                                       -- TRK: MR4.X.9.observed
    trk_MR4_X_9_expected          REAL,                                       -- TRK: MR4.X.9.expected
    trk_MR4_X_9_kind              TEXT,                                       -- TRK: MR4.X.9.kind
    trk_MR4_X_9_P_up_low          REAL,                                       -- TRK: MR4.X.9.P_up_low
    trk_MR4_X_9_P_up_high         REAL,                                       -- TRK: MR4.X.9.P_up_high
    trk_MR4_X_9_log_P_up_low      REAL,                                       -- TRK: MR4.X.9.log_P_up_low
    trk_MR4_X_9_log_P_up_high     REAL,                                       -- TRK: MR4.X.9.log_P_up_high
    trk_MR4_X_9_P_lo_low          REAL,                                       -- TRK: MR4.X.9.P_lo_low
    trk_MR4_X_9_P_lo_high         REAL,                                       -- TRK: MR4.X.9.P_lo_high
    trk_MR4_X_9_log_P_lo_low      REAL,                                       -- TRK: MR4.X.9.log_P_lo_low
    trk_MR4_X_9_log_P_lo_high     REAL,                                       -- TRK: MR4.X.9.log_P_lo_high
    trk_MR4_X_9_excess_sigma_low  REAL,                                       -- TRK: MR4.X.9.excess_sigma_low
    trk_MR4_X_9_excess_sigma_high REAL,                                       -- TRK: MR4.X.9.excess_sigma_high
    trk_MR4_X_9_deficit_sigma_low REAL,                                       -- TRK: MR4.X.9.deficit_sigma_low
    trk_MR4_X_9_deficit_sigma_high REAL,                                      -- TRK: MR4.X.9.deficit_sigma_high
    trk_MR4_X_9_Z_low             REAL,                                       -- TRK: MR4.X.9.Z_low
    trk_MR4_X_9_Z_high            REAL,                                       -- TRK: MR4.X.9.Z_high
    trk_RANKING_MR4_X_9_Z         INTEGER CHECK (trk_RANKING_MR4_X_9_Z >= 1), -- TRK: MR4.X.9.Z.rank
    trk_RANKTAGS_MR4_X_9_Z        TEXT,                                       -- TRK: MR4.X.9.Z.tags
    trk_MR4_B_2_3_observed        REAL,                                       -- TRK: MR4.B.2-3.observed
    trk_MR4_B_2_3_expected        REAL,                                       -- TRK: MR4.B.2-3.expected
    trk_MR4_B_2_3_kind            TEXT,                                       -- TRK: MR4.B.2-3.kind
    trk_MR4_B_2_3_P_up_low        REAL,                                       -- TRK: MR4.B.2-3.P_up_low
    trk_MR4_B_2_3_P_up_high       REAL,                                       -- TRK: MR4.B.2-3.P_up_high
    trk_MR4_B_2_3_log_P_up_low    REAL,                                       -- TRK: MR4.B.2-3.log_P_up_low
    trk_MR4_B_2_3_log_P_up_high   REAL,                                       -- TRK: MR4.B.2-3.log_P_up_high
    trk_MR4_B_2_3_P_lo_low        REAL,                                       -- TRK: MR4.B.2-3.P_lo_low
    trk_MR4_B_2_3_P_lo_high       REAL,                                       -- TRK: MR4.B.2-3.P_lo_high
    trk_MR4_B_2_3_log_P_lo_low    REAL,                                       -- TRK: MR4.B.2-3.log_P_lo_low
    trk_MR4_B_2_3_log_P_lo_high   REAL,                                       -- TRK: MR4.B.2-3.log_P_lo_high
    trk_MR4_B_2_3_excess_sigma_low REAL,                                      -- TRK: MR4.B.2-3.excess_sigma_low
    trk_MR4_B_2_3_excess_sigma_high REAL,                                     -- TRK: MR4.B.2-3.excess_sigma_high
    trk_MR4_B_2_3_deficit_sigma_low REAL,                                     -- TRK: MR4.B.2-3.deficit_sigma_low
    trk_MR4_B_2_3_deficit_sigma_high REAL,                                    -- TRK: MR4.B.2-3.deficit_sigma_high
    trk_MR4_B_2_3_Z_low           REAL,                                       -- TRK: MR4.B.2-3.Z_low
    trk_MR4_B_2_3_Z_high          REAL,                                       -- TRK: MR4.B.2-3.Z_high
    trk_RANKING_MR4_B_2_3_Z       INTEGER CHECK (trk_RANKING_MR4_B_2_3_Z >= 1), -- TRK: MR4.B.2-3.Z.rank
    trk_RANKTAGS_MR4_B_2_3_Z      TEXT,                                       -- TRK: MR4.B.2-3.Z.tags
    trk_MR7_MAIN_observed         REAL,                                       -- TRK: MR7.MAIN.observed
    trk_MR7_MAIN_expected         REAL,                                       -- TRK: MR7.MAIN.expected
    trk_MR7_MAIN_kind             TEXT,                                       -- TRK: MR7.MAIN.kind
    trk_MR7_MAIN_P_up_low         REAL,                                       -- TRK: MR7.MAIN.P_up_low
    trk_MR7_MAIN_P_up_high        REAL,                                       -- TRK: MR7.MAIN.P_up_high
    trk_MR7_MAIN_log_P_up_low     REAL,                                       -- TRK: MR7.MAIN.log_P_up_low
    trk_MR7_MAIN_log_P_up_high    REAL,                                       -- TRK: MR7.MAIN.log_P_up_high
    trk_MR7_MAIN_P_lo_low         REAL,                                       -- TRK: MR7.MAIN.P_lo_low
    trk_MR7_MAIN_P_lo_high        REAL,                                       -- TRK: MR7.MAIN.P_lo_high
    trk_MR7_MAIN_log_P_lo_low     REAL,                                       -- TRK: MR7.MAIN.log_P_lo_low
    trk_MR7_MAIN_log_P_lo_high    REAL,                                       -- TRK: MR7.MAIN.log_P_lo_high
    trk_MR7_MAIN_excess_sigma_low REAL,                                       -- TRK: MR7.MAIN.excess_sigma_low
    trk_MR7_MAIN_excess_sigma_high REAL,                                      -- TRK: MR7.MAIN.excess_sigma_high
    trk_MR7_MAIN_deficit_sigma_low REAL,                                      -- TRK: MR7.MAIN.deficit_sigma_low
    trk_MR7_MAIN_deficit_sigma_high REAL,                                     -- TRK: MR7.MAIN.deficit_sigma_high
    trk_MR7_MAIN_Z_low            REAL,                                       -- TRK: MR7.MAIN.Z_low
    trk_MR7_MAIN_Z_high           REAL,                                       -- TRK: MR7.MAIN.Z_high
    trk_RANKING_MR7_MAIN_RATE     INTEGER CHECK (trk_RANKING_MR7_MAIN_RATE >= 1), -- TRK: MR7.MAIN.RATE.rank
    trk_RANKTAGS_MR7_MAIN_RATE    TEXT,                                       -- TRK: MR7.MAIN.RATE.tags
    trk_RANKING_MR7_MAIN_RAW      INTEGER CHECK (trk_RANKING_MR7_MAIN_RAW >= 1), -- TRK: MR7.MAIN.RAW.rank
    trk_RANKTAGS_MR7_MAIN_RAW     TEXT,                                       -- TRK: MR7.MAIN.RAW.tags
    trk_RANKING_MR7_MAIN_Z        INTEGER CHECK (trk_RANKING_MR7_MAIN_Z >= 1), -- TRK: MR7.MAIN.Z.rank
    trk_RANKTAGS_MR7_MAIN_Z       TEXT,                                       -- TRK: MR7.MAIN.Z.tags
    trk_MR16_M2_observed          REAL,                                       -- TRK: MR16.M2.observed
    trk_MR16_M2_expected          REAL,                                       -- TRK: MR16.M2.expected
    trk_MR16_M2_kind              TEXT,                                       -- TRK: MR16.M2.kind
    trk_MR16_M2_P_up_low          REAL,                                       -- TRK: MR16.M2.P_up_low
    trk_MR16_M2_P_up_high         REAL,                                       -- TRK: MR16.M2.P_up_high
    trk_MR16_M2_log_P_up_low      REAL,                                       -- TRK: MR16.M2.log_P_up_low
    trk_MR16_M2_log_P_up_high     REAL,                                       -- TRK: MR16.M2.log_P_up_high
    trk_MR16_M2_P_lo_low          REAL,                                       -- TRK: MR16.M2.P_lo_low
    trk_MR16_M2_P_lo_high         REAL,                                       -- TRK: MR16.M2.P_lo_high
    trk_MR16_M2_log_P_lo_low      REAL,                                       -- TRK: MR16.M2.log_P_lo_low
    trk_MR16_M2_log_P_lo_high     REAL,                                       -- TRK: MR16.M2.log_P_lo_high
    trk_MR16_M2_excess_sigma_low  REAL,                                       -- TRK: MR16.M2.excess_sigma_low
    trk_MR16_M2_excess_sigma_high REAL,                                       -- TRK: MR16.M2.excess_sigma_high
    trk_MR16_M2_deficit_sigma_low REAL,                                       -- TRK: MR16.M2.deficit_sigma_low
    trk_MR16_M2_deficit_sigma_high REAL,                                      -- TRK: MR16.M2.deficit_sigma_high
    trk_MR16_M2_Z_low             REAL,                                       -- TRK: MR16.M2.Z_low
    trk_MR16_M2_Z_high            REAL,                                       -- TRK: MR16.M2.Z_high
    trk_RANKING_MR16_M2_Z         INTEGER CHECK (trk_RANKING_MR16_M2_Z >= 1), -- TRK: MR16.M2.Z.rank
    trk_RANKTAGS_MR16_M2_Z        TEXT,                                       -- TRK: MR16.M2.Z.tags
    trk_MR16_M3_observed          REAL,                                       -- TRK: MR16.M3.observed
    trk_MR16_M3_expected          REAL,                                       -- TRK: MR16.M3.expected
    trk_MR16_M3_kind              TEXT,                                       -- TRK: MR16.M3.kind
    trk_MR16_M3_P_up_low          REAL,                                       -- TRK: MR16.M3.P_up_low
    trk_MR16_M3_P_up_high         REAL,                                       -- TRK: MR16.M3.P_up_high
    trk_MR16_M3_log_P_up_low      REAL,                                       -- TRK: MR16.M3.log_P_up_low
    trk_MR16_M3_log_P_up_high     REAL,                                       -- TRK: MR16.M3.log_P_up_high
    trk_MR16_M3_P_lo_low          REAL,                                       -- TRK: MR16.M3.P_lo_low
    trk_MR16_M3_P_lo_high         REAL,                                       -- TRK: MR16.M3.P_lo_high
    trk_MR16_M3_log_P_lo_low      REAL,                                       -- TRK: MR16.M3.log_P_lo_low
    trk_MR16_M3_log_P_lo_high     REAL,                                       -- TRK: MR16.M3.log_P_lo_high
    trk_MR16_M3_excess_sigma_low  REAL,                                       -- TRK: MR16.M3.excess_sigma_low
    trk_MR16_M3_excess_sigma_high REAL,                                       -- TRK: MR16.M3.excess_sigma_high
    trk_MR16_M3_deficit_sigma_low REAL,                                       -- TRK: MR16.M3.deficit_sigma_low
    trk_MR16_M3_deficit_sigma_high REAL,                                      -- TRK: MR16.M3.deficit_sigma_high
    trk_MR16_M3_Z_low             REAL,                                       -- TRK: MR16.M3.Z_low
    trk_MR16_M3_Z_high            REAL,                                       -- TRK: MR16.M3.Z_high
    trk_RANKING_MR16_M3_Z         INTEGER CHECK (trk_RANKING_MR16_M3_Z >= 1), -- TRK: MR16.M3.Z.rank
    trk_RANKTAGS_MR16_M3_Z        TEXT,                                       -- TRK: MR16.M3.Z.tags
    trk_MR16_M4_observed          REAL,                                       -- TRK: MR16.M4.observed
    trk_MR16_M4_expected          REAL,                                       -- TRK: MR16.M4.expected
    trk_MR16_M4_kind              TEXT,                                       -- TRK: MR16.M4.kind
    trk_MR16_M4_P_up_low          REAL,                                       -- TRK: MR16.M4.P_up_low
    trk_MR16_M4_P_up_high         REAL,                                       -- TRK: MR16.M4.P_up_high
    trk_MR16_M4_log_P_up_low      REAL,                                       -- TRK: MR16.M4.log_P_up_low
    trk_MR16_M4_log_P_up_high     REAL,                                       -- TRK: MR16.M4.log_P_up_high
    trk_MR16_M4_P_lo_low          REAL,                                       -- TRK: MR16.M4.P_lo_low
    trk_MR16_M4_P_lo_high         REAL,                                       -- TRK: MR16.M4.P_lo_high
    trk_MR16_M4_log_P_lo_low      REAL,                                       -- TRK: MR16.M4.log_P_lo_low
    trk_MR16_M4_log_P_lo_high     REAL,                                       -- TRK: MR16.M4.log_P_lo_high
    trk_MR16_M4_excess_sigma_low  REAL,                                       -- TRK: MR16.M4.excess_sigma_low
    trk_MR16_M4_excess_sigma_high REAL,                                       -- TRK: MR16.M4.excess_sigma_high
    trk_MR16_M4_deficit_sigma_low REAL,                                       -- TRK: MR16.M4.deficit_sigma_low
    trk_MR16_M4_deficit_sigma_high REAL,                                      -- TRK: MR16.M4.deficit_sigma_high
    trk_MR16_M4_Z_low             REAL,                                       -- TRK: MR16.M4.Z_low
    trk_MR16_M4_Z_high            REAL,                                       -- TRK: MR16.M4.Z_high
    trk_RANKING_MR16_M4_Z         INTEGER CHECK (trk_RANKING_MR16_M4_Z >= 1), -- TRK: MR16.M4.Z.rank
    trk_RANKTAGS_MR16_M4_Z        TEXT,                                       -- TRK: MR16.M4.Z.tags
    trk_MR12_observed             REAL,                                       -- TRK: MR12.observed
    trk_MR12_expected             REAL,                                       -- TRK: MR12.expected
    trk_MR12_kind                 TEXT,                                       -- TRK: MR12.kind
    trk_MR12_P_up_low             REAL,                                       -- TRK: MR12.P_up_low
    trk_MR12_P_up_high            REAL,                                       -- TRK: MR12.P_up_high
    trk_MR12_log_P_up_low         REAL,                                       -- TRK: MR12.log_P_up_low
    trk_MR12_log_P_up_high        REAL,                                       -- TRK: MR12.log_P_up_high
    trk_MR12_P_lo_low             REAL,                                       -- TRK: MR12.P_lo_low
    trk_MR12_P_lo_high            REAL,                                       -- TRK: MR12.P_lo_high
    trk_MR12_log_P_lo_low         REAL,                                       -- TRK: MR12.log_P_lo_low
    trk_MR12_log_P_lo_high        REAL,                                       -- TRK: MR12.log_P_lo_high
    trk_MR12_excess_sigma_low     REAL,                                       -- TRK: MR12.excess_sigma_low
    trk_MR12_excess_sigma_high    REAL,                                       -- TRK: MR12.excess_sigma_high
    trk_MR12_deficit_sigma_low    REAL,                                       -- TRK: MR12.deficit_sigma_low
    trk_MR12_deficit_sigma_high   REAL,                                       -- TRK: MR12.deficit_sigma_high
    trk_MR12_Z_low                REAL,                                       -- TRK: MR12.Z_low
    trk_MR12_Z_high               REAL,                                       -- TRK: MR12.Z_high
    trk_RANKING_MR12_Z            INTEGER CHECK (trk_RANKING_MR12_Z >= 1),    -- TRK: MR12.Z.rank
    trk_RANKTAGS_MR12_Z           TEXT,                                       -- TRK: MR12.Z.tags
    trk_MR8_run_first_draw        INTEGER,                                    -- TRK: MR8.run_first_draw
    trk_MR8_run_last_draw         INTEGER,                                    -- TRK: MR8.run_last_draw
    trk_MR8_stretches             INTEGER,                                    -- TRK: MR8.stretches
    trk_MR8_observed              REAL,                                       -- TRK: MR8.observed
    trk_MR8_expected              REAL,                                       -- TRK: MR8.expected
    trk_MR8_kind                  TEXT,                                       -- TRK: MR8.kind
    trk_MR8_P_up_low              REAL,                                       -- TRK: MR8.P_up_low
    trk_MR8_P_up_high             REAL,                                       -- TRK: MR8.P_up_high
    trk_MR8_log_P_up_low          REAL,                                       -- TRK: MR8.log_P_up_low
    trk_MR8_log_P_up_high         REAL,                                       -- TRK: MR8.log_P_up_high
    trk_MR8_P_lo_low              REAL,                                       -- TRK: MR8.P_lo_low
    trk_MR8_P_lo_high             REAL,                                       -- TRK: MR8.P_lo_high
    trk_MR8_log_P_lo_low          REAL,                                       -- TRK: MR8.log_P_lo_low
    trk_MR8_log_P_lo_high         REAL,                                       -- TRK: MR8.log_P_lo_high
    trk_MR8_excess_sigma_low      REAL,                                       -- TRK: MR8.excess_sigma_low
    trk_MR8_excess_sigma_high     REAL,                                       -- TRK: MR8.excess_sigma_high
    trk_MR8_deficit_sigma_low     REAL,                                       -- TRK: MR8.deficit_sigma_low
    trk_MR8_deficit_sigma_high    REAL,                                       -- TRK: MR8.deficit_sigma_high
    trk_MR8_Z_low                 REAL,                                       -- TRK: MR8.Z_low
    trk_MR8_Z_high                REAL,                                       -- TRK: MR8.Z_high
    trk_RANKING_MR8_Z             INTEGER CHECK (trk_RANKING_MR8_Z >= 1),     -- TRK: MR8.Z.rank
    trk_RANKTAGS_MR8_Z            TEXT,                                       -- TRK: MR8.Z.tags
    trk_MR7_PB_observed           REAL,                                       -- TRK: MR7.PB.observed
    trk_MR7_PB_expected           REAL,                                       -- TRK: MR7.PB.expected
    trk_MR7_PB_kind               TEXT,                                       -- TRK: MR7.PB.kind
    trk_MR7_PB_P_up_low           REAL,                                       -- TRK: MR7.PB.P_up_low
    trk_MR7_PB_P_up_high          REAL,                                       -- TRK: MR7.PB.P_up_high
    trk_MR7_PB_log_P_up_low       REAL,                                       -- TRK: MR7.PB.log_P_up_low
    trk_MR7_PB_log_P_up_high      REAL,                                       -- TRK: MR7.PB.log_P_up_high
    trk_MR7_PB_P_lo_low           REAL,                                       -- TRK: MR7.PB.P_lo_low
    trk_MR7_PB_P_lo_high          REAL,                                       -- TRK: MR7.PB.P_lo_high
    trk_MR7_PB_log_P_lo_low       REAL,                                       -- TRK: MR7.PB.log_P_lo_low
    trk_MR7_PB_log_P_lo_high      REAL,                                       -- TRK: MR7.PB.log_P_lo_high
    trk_MR7_PB_excess_sigma_low   REAL,                                       -- TRK: MR7.PB.excess_sigma_low
    trk_MR7_PB_excess_sigma_high  REAL,                                       -- TRK: MR7.PB.excess_sigma_high
    trk_MR7_PB_deficit_sigma_low  REAL,                                       -- TRK: MR7.PB.deficit_sigma_low
    trk_MR7_PB_deficit_sigma_high REAL,                                       -- TRK: MR7.PB.deficit_sigma_high
    trk_MR7_PB_Z_low              REAL,                                       -- TRK: MR7.PB.Z_low
    trk_MR7_PB_Z_high             REAL,                                       -- TRK: MR7.PB.Z_high
    trk_RANKING_MR7_PB_RATE       INTEGER CHECK (trk_RANKING_MR7_PB_RATE >= 1), -- TRK: MR7.PB.RATE.rank
    trk_RANKTAGS_MR7_PB_RATE      TEXT,                                       -- TRK: MR7.PB.RATE.tags
    trk_RANKING_MR7_PB_RAW        INTEGER CHECK (trk_RANKING_MR7_PB_RAW >= 1), -- TRK: MR7.PB.RAW.rank
    trk_RANKTAGS_MR7_PB_RAW       TEXT,                                       -- TRK: MR7.PB.RAW.tags
    trk_RANKING_MR7_PB_Z          INTEGER CHECK (trk_RANKING_MR7_PB_Z >= 1),  -- TRK: MR7.PB.Z.rank
    trk_RANKTAGS_MR7_PB_Z         TEXT,                                       -- TRK: MR7.PB.Z.tags
    trk_MR17_SUM_observed         REAL,                                       -- TRK: MR17.SUM.observed
    trk_MR17_SUM_expected         REAL,                                       -- TRK: MR17.SUM.expected
    trk_MR17_SUM_kind             TEXT,                                       -- TRK: MR17.SUM.kind
    trk_MR17_SUM_P_up_low         REAL,                                       -- TRK: MR17.SUM.P_up_low
    trk_MR17_SUM_P_up_high        REAL,                                       -- TRK: MR17.SUM.P_up_high
    trk_MR17_SUM_log_P_up_low     REAL,                                       -- TRK: MR17.SUM.log_P_up_low
    trk_MR17_SUM_log_P_up_high    REAL,                                       -- TRK: MR17.SUM.log_P_up_high
    trk_MR17_SUM_P_lo_low         REAL,                                       -- TRK: MR17.SUM.P_lo_low
    trk_MR17_SUM_P_lo_high        REAL,                                       -- TRK: MR17.SUM.P_lo_high
    trk_MR17_SUM_log_P_lo_low     REAL,                                       -- TRK: MR17.SUM.log_P_lo_low
    trk_MR17_SUM_log_P_lo_high    REAL,                                       -- TRK: MR17.SUM.log_P_lo_high
    trk_MR17_SUM_excess_sigma_low REAL,                                       -- TRK: MR17.SUM.excess_sigma_low
    trk_MR17_SUM_excess_sigma_high REAL,                                      -- TRK: MR17.SUM.excess_sigma_high
    trk_MR17_SUM_deficit_sigma_low REAL,                                      -- TRK: MR17.SUM.deficit_sigma_low
    trk_MR17_SUM_deficit_sigma_high REAL,                                     -- TRK: MR17.SUM.deficit_sigma_high
    trk_MR17_SUM_Z_low            REAL,                                       -- TRK: MR17.SUM.Z_low
    trk_MR17_SUM_Z_high           REAL,                                       -- TRK: MR17.SUM.Z_high
    trk_RANKING_MR17_SUM_RATE     INTEGER CHECK (trk_RANKING_MR17_SUM_RATE >= 1), -- TRK: MR17.SUM.RATE.rank
    trk_RANKTAGS_MR17_SUM_RATE    TEXT,                                       -- TRK: MR17.SUM.RATE.tags
    trk_RANKING_MR17_SUM_Z        INTEGER CHECK (trk_RANKING_MR17_SUM_Z >= 1), -- TRK: MR17.SUM.Z.rank
    trk_RANKTAGS_MR17_SUM_Z       TEXT,                                       -- TRK: MR17.SUM.Z.tags
    trk_MR17_EQ_main_part         REAL,                                       -- TRK: MR17.EQ.main_part
    trk_MR17_EQ_powerball_part    REAL,                                       -- TRK: MR17.EQ.powerball_part
    trk_MR17_EQ_observed          REAL,                                       -- TRK: MR17.EQ.observed
    trk_MR17_EQ_expected          REAL,                                       -- TRK: MR17.EQ.expected
    trk_MR17_EQ_kind              TEXT,                                       -- TRK: MR17.EQ.kind
    trk_MR17_EQ_P_up_low          REAL,                                       -- TRK: MR17.EQ.P_up_low
    trk_MR17_EQ_P_up_high         REAL,                                       -- TRK: MR17.EQ.P_up_high
    trk_MR17_EQ_log_P_up_low      REAL,                                       -- TRK: MR17.EQ.log_P_up_low
    trk_MR17_EQ_log_P_up_high     REAL,                                       -- TRK: MR17.EQ.log_P_up_high
    trk_MR17_EQ_P_lo_low          REAL,                                       -- TRK: MR17.EQ.P_lo_low
    trk_MR17_EQ_P_lo_high         REAL,                                       -- TRK: MR17.EQ.P_lo_high
    trk_MR17_EQ_log_P_lo_low      REAL,                                       -- TRK: MR17.EQ.log_P_lo_low
    trk_MR17_EQ_log_P_lo_high     REAL,                                       -- TRK: MR17.EQ.log_P_lo_high
    trk_MR17_EQ_excess_sigma_low  REAL,                                       -- TRK: MR17.EQ.excess_sigma_low
    trk_MR17_EQ_excess_sigma_high REAL,                                       -- TRK: MR17.EQ.excess_sigma_high
    trk_MR17_EQ_deficit_sigma_low REAL,                                       -- TRK: MR17.EQ.deficit_sigma_low
    trk_MR17_EQ_deficit_sigma_high REAL,                                      -- TRK: MR17.EQ.deficit_sigma_high
    trk_MR17_EQ_Z_low             REAL,                                       -- TRK: MR17.EQ.Z_low
    trk_MR17_EQ_Z_high            REAL,                                       -- TRK: MR17.EQ.Z_high
    trk_RANKING_MR17_EQ_RAW       INTEGER CHECK (trk_RANKING_MR17_EQ_RAW >= 1), -- TRK: MR17.EQ.RAW.rank
    trk_RANKTAGS_MR17_EQ_RAW      TEXT,                                       -- TRK: MR17.EQ.RAW.tags
    trk_RANKING_MR17_EQ_Z         INTEGER CHECK (trk_RANKING_MR17_EQ_Z >= 1), -- TRK: MR17.EQ.Z.rank
    trk_RANKTAGS_MR17_EQ_Z        TEXT,                                       -- TRK: MR17.EQ.Z.tags
    PRIMARY KEY (trk_drw_number, trk_var_identity, trk_type)
) STRICT, WITHOUT ROWID;
-- GENERATED: END track_result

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

-- GENERATED: BEGIN method_result (made by deploy/db_definitions.py; never edited by hand)
CREATE TABLE method_result (                  -- mth: a whole variant (ranking, TOP, WORST) reported as at a draw; WIDE
    mth_drw_number                INTEGER NOT NULL REFERENCES method_ranking (mtr_drw_number),
    mth_var_identity              TEXT    NOT NULL REFERENCES variant (var_identity),
    mth_scored                    INTEGER NOT NULL,                           -- MTH: scored
    mth_first_scored              INTEGER,                                    -- MTH: first_scored
    mth_last_scored               INTEGER,                                    -- MTH: last_scored
    mth_expected_targets          INTEGER NOT NULL,                           -- MTH: expected_targets
    mth_missing                   INTEGER NOT NULL,                           -- MTH: missing
    mth_missing_reasons           TEXT,                                       -- MTH: missing_reasons
    mth_grid_tag                  TEXT    NOT NULL,                           -- MTH: grid_tag
    mth_low_n                     INTEGER NOT NULL CHECK (mth_low_n IN (0, 1)), -- MTH: low_n
    mth_top_main_hits             INTEGER,                                    -- MTH: top_main_hits
    mth_worst_main_hits           INTEGER,                                    -- MTH: worst_main_hits
    mth_tags                      TEXT,                                       -- MTH: tags
    mth_MR5_MAIN_observed_a_draw  REAL,                                       -- MTH: MR5.MAIN.observed_a_draw
    mth_MR5_MAIN_expected_a_draw  REAL,                                       -- MTH: MR5.MAIN.expected_a_draw
    mth_MR5_MAIN_excess           REAL,                                       -- MTH: MR5.MAIN.excess
    mth_MR5_MAIN_kind             TEXT,                                       -- MTH: MR5.MAIN.kind
    mth_MR5_MAIN_P_up_low         REAL,                                       -- MTH: MR5.MAIN.P_up_low
    mth_MR5_MAIN_P_up_high        REAL,                                       -- MTH: MR5.MAIN.P_up_high
    mth_MR5_MAIN_log_P_up_low     REAL,                                       -- MTH: MR5.MAIN.log_P_up_low
    mth_MR5_MAIN_log_P_up_high    REAL,                                       -- MTH: MR5.MAIN.log_P_up_high
    mth_MR5_MAIN_P_lo_low         REAL,                                       -- MTH: MR5.MAIN.P_lo_low
    mth_MR5_MAIN_P_lo_high        REAL,                                       -- MTH: MR5.MAIN.P_lo_high
    mth_MR5_MAIN_log_P_lo_low     REAL,                                       -- MTH: MR5.MAIN.log_P_lo_low
    mth_MR5_MAIN_log_P_lo_high    REAL,                                       -- MTH: MR5.MAIN.log_P_lo_high
    mth_MR5_MAIN_Z_low            REAL,                                       -- MTH: MR5.MAIN.Z_low
    mth_MR5_MAIN_Z_high           REAL,                                       -- MTH: MR5.MAIN.Z_high
    mth_MR5_MAIN_Z_note           TEXT,                                       -- MTH: MR5.MAIN.Z_note
    mth_RANKING_MR5_MAIN_RAW      INTEGER CHECK (mth_RANKING_MR5_MAIN_RAW >= 1), -- MTH: MR5.MAIN.RAW.rank
    mth_RANKTAGS_MR5_MAIN_RAW     TEXT,                                       -- MTH: MR5.MAIN.RAW.tags
    mth_RANKING_MR5_MAIN_Z        INTEGER CHECK (mth_RANKING_MR5_MAIN_Z >= 1), -- MTH: MR5.MAIN.Z.rank
    mth_RANKTAGS_MR5_MAIN_Z       TEXT,                                       -- MTH: MR5.MAIN.Z.tags
    mth_MR5_PB_observed_a_draw    REAL,                                       -- MTH: MR5.PB.observed_a_draw
    mth_MR5_PB_expected_a_draw    REAL,                                       -- MTH: MR5.PB.expected_a_draw
    mth_MR5_PB_excess             REAL,                                       -- MTH: MR5.PB.excess
    mth_MR5_PB_kind               TEXT,                                       -- MTH: MR5.PB.kind
    mth_MR5_PB_P_up_low           REAL,                                       -- MTH: MR5.PB.P_up_low
    mth_MR5_PB_P_up_high          REAL,                                       -- MTH: MR5.PB.P_up_high
    mth_MR5_PB_log_P_up_low       REAL,                                       -- MTH: MR5.PB.log_P_up_low
    mth_MR5_PB_log_P_up_high      REAL,                                       -- MTH: MR5.PB.log_P_up_high
    mth_MR5_PB_P_lo_low           REAL,                                       -- MTH: MR5.PB.P_lo_low
    mth_MR5_PB_P_lo_high          REAL,                                       -- MTH: MR5.PB.P_lo_high
    mth_MR5_PB_log_P_lo_low       REAL,                                       -- MTH: MR5.PB.log_P_lo_low
    mth_MR5_PB_log_P_lo_high      REAL,                                       -- MTH: MR5.PB.log_P_lo_high
    mth_MR5_PB_Z_low              REAL,                                       -- MTH: MR5.PB.Z_low
    mth_MR5_PB_Z_high             REAL,                                       -- MTH: MR5.PB.Z_high
    mth_MR5_PB_Z_note             TEXT,                                       -- MTH: MR5.PB.Z_note
    mth_RANKING_MR5_PB_RAW        INTEGER CHECK (mth_RANKING_MR5_PB_RAW >= 1), -- MTH: MR5.PB.RAW.rank
    mth_RANKTAGS_MR5_PB_RAW       TEXT,                                       -- MTH: MR5.PB.RAW.tags
    mth_RANKING_MR5_PB_Z          INTEGER CHECK (mth_RANKING_MR5_PB_Z >= 1),  -- MTH: MR5.PB.Z.rank
    mth_RANKTAGS_MR5_PB_Z         TEXT,                                       -- MTH: MR5.PB.Z.tags
    mth_MR5_FROZEN_MAIN_observed_a_draw REAL,                                 -- MTH: MR5.FROZEN.MAIN.observed_a_draw
    mth_MR5_FROZEN_MAIN_expected_a_draw REAL,                                 -- MTH: MR5.FROZEN.MAIN.expected_a_draw
    mth_MR5_FROZEN_MAIN_excess    REAL,                                       -- MTH: MR5.FROZEN.MAIN.excess
    mth_MR5_FROZEN_MAIN_kind      TEXT,                                       -- MTH: MR5.FROZEN.MAIN.kind
    mth_MR5_FROZEN_MAIN_P_up_low  REAL,                                       -- MTH: MR5.FROZEN.MAIN.P_up_low
    mth_MR5_FROZEN_MAIN_P_up_high REAL,                                       -- MTH: MR5.FROZEN.MAIN.P_up_high
    mth_MR5_FROZEN_MAIN_log_P_up_low REAL,                                    -- MTH: MR5.FROZEN.MAIN.log_P_up_low
    mth_MR5_FROZEN_MAIN_log_P_up_high REAL,                                   -- MTH: MR5.FROZEN.MAIN.log_P_up_high
    mth_MR5_FROZEN_MAIN_P_lo_low  REAL,                                       -- MTH: MR5.FROZEN.MAIN.P_lo_low
    mth_MR5_FROZEN_MAIN_P_lo_high REAL,                                       -- MTH: MR5.FROZEN.MAIN.P_lo_high
    mth_MR5_FROZEN_MAIN_log_P_lo_low REAL,                                    -- MTH: MR5.FROZEN.MAIN.log_P_lo_low
    mth_MR5_FROZEN_MAIN_log_P_lo_high REAL,                                   -- MTH: MR5.FROZEN.MAIN.log_P_lo_high
    mth_MR5_FROZEN_MAIN_Z_low     REAL,                                       -- MTH: MR5.FROZEN.MAIN.Z_low
    mth_MR5_FROZEN_MAIN_Z_high    REAL,                                       -- MTH: MR5.FROZEN.MAIN.Z_high
    mth_MR5_FROZEN_MAIN_Z_note    TEXT,                                       -- MTH: MR5.FROZEN.MAIN.Z_note
    mth_RANKING_MR5_FROZEN_MAIN_Z INTEGER CHECK (mth_RANKING_MR5_FROZEN_MAIN_Z >= 1), -- MTH: MR5.FROZEN.MAIN.Z.rank
    mth_RANKTAGS_MR5_FROZEN_MAIN_Z TEXT,                                      -- MTH: MR5.FROZEN.MAIN.Z.tags
    mth_MR5_FROZEN_PB_observed_a_draw REAL,                                   -- MTH: MR5.FROZEN.PB.observed_a_draw
    mth_MR5_FROZEN_PB_expected_a_draw REAL,                                   -- MTH: MR5.FROZEN.PB.expected_a_draw
    mth_MR5_FROZEN_PB_excess      REAL,                                       -- MTH: MR5.FROZEN.PB.excess
    mth_MR5_FROZEN_PB_kind        TEXT,                                       -- MTH: MR5.FROZEN.PB.kind
    mth_MR5_FROZEN_PB_P_up_low    REAL,                                       -- MTH: MR5.FROZEN.PB.P_up_low
    mth_MR5_FROZEN_PB_P_up_high   REAL,                                       -- MTH: MR5.FROZEN.PB.P_up_high
    mth_MR5_FROZEN_PB_log_P_up_low REAL,                                      -- MTH: MR5.FROZEN.PB.log_P_up_low
    mth_MR5_FROZEN_PB_log_P_up_high REAL,                                     -- MTH: MR5.FROZEN.PB.log_P_up_high
    mth_MR5_FROZEN_PB_P_lo_low    REAL,                                       -- MTH: MR5.FROZEN.PB.P_lo_low
    mth_MR5_FROZEN_PB_P_lo_high   REAL,                                       -- MTH: MR5.FROZEN.PB.P_lo_high
    mth_MR5_FROZEN_PB_log_P_lo_low REAL,                                      -- MTH: MR5.FROZEN.PB.log_P_lo_low
    mth_MR5_FROZEN_PB_log_P_lo_high REAL,                                     -- MTH: MR5.FROZEN.PB.log_P_lo_high
    mth_MR5_FROZEN_PB_Z_low       REAL,                                       -- MTH: MR5.FROZEN.PB.Z_low
    mth_MR5_FROZEN_PB_Z_high      REAL,                                       -- MTH: MR5.FROZEN.PB.Z_high
    mth_MR5_FROZEN_PB_Z_note      TEXT,                                       -- MTH: MR5.FROZEN.PB.Z_note
    mth_RANKING_MR5_FROZEN_PB_Z   INTEGER CHECK (mth_RANKING_MR5_FROZEN_PB_Z >= 1), -- MTH: MR5.FROZEN.PB.Z.rank
    mth_RANKTAGS_MR5_FROZEN_PB_Z  TEXT,                                       -- MTH: MR5.FROZEN.PB.Z.tags
    mth_MR10_MAIN_observed_a_draw REAL,                                       -- MTH: MR10.MAIN.observed_a_draw
    mth_MR10_MAIN_expected_a_draw REAL,                                       -- MTH: MR10.MAIN.expected_a_draw
    mth_MR10_MAIN_excess          REAL,                                       -- MTH: MR10.MAIN.excess
    mth_MR10_MAIN_kind            TEXT,                                       -- MTH: MR10.MAIN.kind
    mth_MR10_MAIN_P_up_low        REAL,                                       -- MTH: MR10.MAIN.P_up_low
    mth_MR10_MAIN_P_up_high       REAL,                                       -- MTH: MR10.MAIN.P_up_high
    mth_MR10_MAIN_log_P_up_low    REAL,                                       -- MTH: MR10.MAIN.log_P_up_low
    mth_MR10_MAIN_log_P_up_high   REAL,                                       -- MTH: MR10.MAIN.log_P_up_high
    mth_MR10_MAIN_P_lo_low        REAL,                                       -- MTH: MR10.MAIN.P_lo_low
    mth_MR10_MAIN_P_lo_high       REAL,                                       -- MTH: MR10.MAIN.P_lo_high
    mth_MR10_MAIN_log_P_lo_low    REAL,                                       -- MTH: MR10.MAIN.log_P_lo_low
    mth_MR10_MAIN_log_P_lo_high   REAL,                                       -- MTH: MR10.MAIN.log_P_lo_high
    mth_MR10_MAIN_Z_low           REAL,                                       -- MTH: MR10.MAIN.Z_low
    mth_MR10_MAIN_Z_high          REAL,                                       -- MTH: MR10.MAIN.Z_high
    mth_MR10_MAIN_Z_note          TEXT,                                       -- MTH: MR10.MAIN.Z_note
    mth_RANKING_MR10_MAIN_RATE    INTEGER CHECK (mth_RANKING_MR10_MAIN_RATE >= 1), -- MTH: MR10.MAIN.RATE.rank
    mth_RANKTAGS_MR10_MAIN_RATE   TEXT,                                       -- MTH: MR10.MAIN.RATE.tags
    mth_RANKING_MR10_MAIN_Z       INTEGER CHECK (mth_RANKING_MR10_MAIN_Z >= 1), -- MTH: MR10.MAIN.Z.rank
    mth_RANKTAGS_MR10_MAIN_Z      TEXT,                                       -- MTH: MR10.MAIN.Z.tags
    mth_MR10_PB_observed_a_draw   REAL,                                       -- MTH: MR10.PB.observed_a_draw
    mth_MR10_PB_expected_a_draw   REAL,                                       -- MTH: MR10.PB.expected_a_draw
    mth_MR10_PB_excess            REAL,                                       -- MTH: MR10.PB.excess
    mth_MR10_PB_kind              TEXT,                                       -- MTH: MR10.PB.kind
    mth_MR10_PB_P_up_low          REAL,                                       -- MTH: MR10.PB.P_up_low
    mth_MR10_PB_P_up_high         REAL,                                       -- MTH: MR10.PB.P_up_high
    mth_MR10_PB_log_P_up_low      REAL,                                       -- MTH: MR10.PB.log_P_up_low
    mth_MR10_PB_log_P_up_high     REAL,                                       -- MTH: MR10.PB.log_P_up_high
    mth_MR10_PB_P_lo_low          REAL,                                       -- MTH: MR10.PB.P_lo_low
    mth_MR10_PB_P_lo_high         REAL,                                       -- MTH: MR10.PB.P_lo_high
    mth_MR10_PB_log_P_lo_low      REAL,                                       -- MTH: MR10.PB.log_P_lo_low
    mth_MR10_PB_log_P_lo_high     REAL,                                       -- MTH: MR10.PB.log_P_lo_high
    mth_MR10_PB_Z_low             REAL,                                       -- MTH: MR10.PB.Z_low
    mth_MR10_PB_Z_high            REAL,                                       -- MTH: MR10.PB.Z_high
    mth_MR10_PB_Z_note            TEXT,                                       -- MTH: MR10.PB.Z_note
    mth_RANKING_MR10_PB_RATE      INTEGER CHECK (mth_RANKING_MR10_PB_RATE >= 1), -- MTH: MR10.PB.RATE.rank
    mth_RANKTAGS_MR10_PB_RATE     TEXT,                                       -- MTH: MR10.PB.RATE.tags
    mth_RANKING_MR10_PB_Z         INTEGER CHECK (mth_RANKING_MR10_PB_Z >= 1), -- MTH: MR10.PB.Z.rank
    mth_RANKTAGS_MR10_PB_Z        TEXT,                                       -- MTH: MR10.PB.Z.tags
    mth_MR10_BOTTOM_MAIN_observed_a_draw REAL,                                -- MTH: MR10.BOTTOM.MAIN.observed_a_draw
    mth_MR10_BOTTOM_MAIN_expected_a_draw REAL,                                -- MTH: MR10.BOTTOM.MAIN.expected_a_draw
    mth_MR10_BOTTOM_MAIN_excess   REAL,                                       -- MTH: MR10.BOTTOM.MAIN.excess
    mth_MR10_BOTTOM_MAIN_kind     TEXT,                                       -- MTH: MR10.BOTTOM.MAIN.kind
    mth_MR10_BOTTOM_MAIN_P_up_low REAL,                                       -- MTH: MR10.BOTTOM.MAIN.P_up_low
    mth_MR10_BOTTOM_MAIN_P_up_high REAL,                                      -- MTH: MR10.BOTTOM.MAIN.P_up_high
    mth_MR10_BOTTOM_MAIN_log_P_up_low REAL,                                   -- MTH: MR10.BOTTOM.MAIN.log_P_up_low
    mth_MR10_BOTTOM_MAIN_log_P_up_high REAL,                                  -- MTH: MR10.BOTTOM.MAIN.log_P_up_high
    mth_MR10_BOTTOM_MAIN_P_lo_low REAL,                                       -- MTH: MR10.BOTTOM.MAIN.P_lo_low
    mth_MR10_BOTTOM_MAIN_P_lo_high REAL,                                      -- MTH: MR10.BOTTOM.MAIN.P_lo_high
    mth_MR10_BOTTOM_MAIN_log_P_lo_low REAL,                                   -- MTH: MR10.BOTTOM.MAIN.log_P_lo_low
    mth_MR10_BOTTOM_MAIN_log_P_lo_high REAL,                                  -- MTH: MR10.BOTTOM.MAIN.log_P_lo_high
    mth_MR10_BOTTOM_MAIN_Z_low    REAL,                                       -- MTH: MR10.BOTTOM.MAIN.Z_low
    mth_MR10_BOTTOM_MAIN_Z_high   REAL,                                       -- MTH: MR10.BOTTOM.MAIN.Z_high
    mth_MR10_BOTTOM_MAIN_Z_note   TEXT,                                       -- MTH: MR10.BOTTOM.MAIN.Z_note
    -- MTH: MR10.BOTTOM.MAIN.RATE.rank
    mth_RANKING_MR10_BOTTOM_MAIN_RATE INTEGER CHECK (mth_RANKING_MR10_BOTTOM_MAIN_RATE >= 1),
    mth_RANKTAGS_MR10_BOTTOM_MAIN_RATE TEXT,                                  -- MTH: MR10.BOTTOM.MAIN.RATE.tags
    mth_RANKING_MR10_BOTTOM_MAIN_Z INTEGER CHECK (mth_RANKING_MR10_BOTTOM_MAIN_Z >= 1), -- MTH: MR10.BOTTOM.MAIN.Z.rank
    mth_RANKTAGS_MR10_BOTTOM_MAIN_Z TEXT,                                     -- MTH: MR10.BOTTOM.MAIN.Z.tags
    mth_MR10_BOTTOM_PB_observed_a_draw REAL,                                  -- MTH: MR10.BOTTOM.PB.observed_a_draw
    mth_MR10_BOTTOM_PB_expected_a_draw REAL,                                  -- MTH: MR10.BOTTOM.PB.expected_a_draw
    mth_MR10_BOTTOM_PB_excess     REAL,                                       -- MTH: MR10.BOTTOM.PB.excess
    mth_MR10_BOTTOM_PB_kind       TEXT,                                       -- MTH: MR10.BOTTOM.PB.kind
    mth_MR10_BOTTOM_PB_P_up_low   REAL,                                       -- MTH: MR10.BOTTOM.PB.P_up_low
    mth_MR10_BOTTOM_PB_P_up_high  REAL,                                       -- MTH: MR10.BOTTOM.PB.P_up_high
    mth_MR10_BOTTOM_PB_log_P_up_low REAL,                                     -- MTH: MR10.BOTTOM.PB.log_P_up_low
    mth_MR10_BOTTOM_PB_log_P_up_high REAL,                                    -- MTH: MR10.BOTTOM.PB.log_P_up_high
    mth_MR10_BOTTOM_PB_P_lo_low   REAL,                                       -- MTH: MR10.BOTTOM.PB.P_lo_low
    mth_MR10_BOTTOM_PB_P_lo_high  REAL,                                       -- MTH: MR10.BOTTOM.PB.P_lo_high
    mth_MR10_BOTTOM_PB_log_P_lo_low REAL,                                     -- MTH: MR10.BOTTOM.PB.log_P_lo_low
    mth_MR10_BOTTOM_PB_log_P_lo_high REAL,                                    -- MTH: MR10.BOTTOM.PB.log_P_lo_high
    mth_MR10_BOTTOM_PB_Z_low      REAL,                                       -- MTH: MR10.BOTTOM.PB.Z_low
    mth_MR10_BOTTOM_PB_Z_high     REAL,                                       -- MTH: MR10.BOTTOM.PB.Z_high
    mth_MR10_BOTTOM_PB_Z_note     TEXT,                                       -- MTH: MR10.BOTTOM.PB.Z_note
    -- MTH: MR10.BOTTOM.PB.RATE.rank
    mth_RANKING_MR10_BOTTOM_PB_RATE INTEGER CHECK (mth_RANKING_MR10_BOTTOM_PB_RATE >= 1),
    mth_RANKTAGS_MR10_BOTTOM_PB_RATE TEXT,                                    -- MTH: MR10.BOTTOM.PB.RATE.tags
    mth_RANKING_MR10_BOTTOM_PB_Z  INTEGER CHECK (mth_RANKING_MR10_BOTTOM_PB_Z >= 1), -- MTH: MR10.BOTTOM.PB.Z.rank
    mth_RANKTAGS_MR10_BOTTOM_PB_Z TEXT,                                       -- MTH: MR10.BOTTOM.PB.Z.tags
    mth_MR11_MAIN_observed_a_draw REAL,                                       -- MTH: MR11.MAIN.observed_a_draw
    mth_MR11_MAIN_expected_a_draw REAL,                                       -- MTH: MR11.MAIN.expected_a_draw
    mth_MR11_MAIN_excess          REAL,                                       -- MTH: MR11.MAIN.excess
    mth_MR11_MAIN_kind            TEXT,                                       -- MTH: MR11.MAIN.kind
    mth_MR11_MAIN_P_up_low        REAL,                                       -- MTH: MR11.MAIN.P_up_low
    mth_MR11_MAIN_P_up_high       REAL,                                       -- MTH: MR11.MAIN.P_up_high
    mth_MR11_MAIN_log_P_up_low    REAL,                                       -- MTH: MR11.MAIN.log_P_up_low
    mth_MR11_MAIN_log_P_up_high   REAL,                                       -- MTH: MR11.MAIN.log_P_up_high
    mth_MR11_MAIN_P_lo_low        REAL,                                       -- MTH: MR11.MAIN.P_lo_low
    mth_MR11_MAIN_P_lo_high       REAL,                                       -- MTH: MR11.MAIN.P_lo_high
    mth_MR11_MAIN_log_P_lo_low    REAL,                                       -- MTH: MR11.MAIN.log_P_lo_low
    mth_MR11_MAIN_log_P_lo_high   REAL,                                       -- MTH: MR11.MAIN.log_P_lo_high
    mth_MR11_MAIN_Z_low           REAL,                                       -- MTH: MR11.MAIN.Z_low
    mth_MR11_MAIN_Z_high          REAL,                                       -- MTH: MR11.MAIN.Z_high
    mth_MR11_MAIN_Z_note          TEXT,                                       -- MTH: MR11.MAIN.Z_note
    mth_MR11_MAIN_top_wins        INTEGER,                                    -- MTH: MR11.MAIN.top_wins
    mth_MR11_MAIN_worst_wins      INTEGER,                                    -- MTH: MR11.MAIN.worst_wins
    mth_MR11_MAIN_ties            INTEGER,                                    -- MTH: MR11.MAIN.ties
    mth_RANKING_MR11_MAIN_RAW     INTEGER CHECK (mth_RANKING_MR11_MAIN_RAW >= 1), -- MTH: MR11.MAIN.RAW.rank
    mth_RANKTAGS_MR11_MAIN_RAW    TEXT,                                       -- MTH: MR11.MAIN.RAW.tags
    mth_RANKING_MR11_MAIN_Z       INTEGER CHECK (mth_RANKING_MR11_MAIN_Z >= 1), -- MTH: MR11.MAIN.Z.rank
    mth_RANKTAGS_MR11_MAIN_Z      TEXT,                                       -- MTH: MR11.MAIN.Z.tags
    mth_MR11_PB_observed_a_draw   REAL,                                       -- MTH: MR11.PB.observed_a_draw
    mth_MR11_PB_expected_a_draw   REAL,                                       -- MTH: MR11.PB.expected_a_draw
    mth_MR11_PB_excess            REAL,                                       -- MTH: MR11.PB.excess
    mth_MR11_PB_kind              TEXT,                                       -- MTH: MR11.PB.kind
    mth_MR11_PB_P_up_low          REAL,                                       -- MTH: MR11.PB.P_up_low
    mth_MR11_PB_P_up_high         REAL,                                       -- MTH: MR11.PB.P_up_high
    mth_MR11_PB_log_P_up_low      REAL,                                       -- MTH: MR11.PB.log_P_up_low
    mth_MR11_PB_log_P_up_high     REAL,                                       -- MTH: MR11.PB.log_P_up_high
    mth_MR11_PB_P_lo_low          REAL,                                       -- MTH: MR11.PB.P_lo_low
    mth_MR11_PB_P_lo_high         REAL,                                       -- MTH: MR11.PB.P_lo_high
    mth_MR11_PB_log_P_lo_low      REAL,                                       -- MTH: MR11.PB.log_P_lo_low
    mth_MR11_PB_log_P_lo_high     REAL,                                       -- MTH: MR11.PB.log_P_lo_high
    mth_MR11_PB_Z_low             REAL,                                       -- MTH: MR11.PB.Z_low
    mth_MR11_PB_Z_high            REAL,                                       -- MTH: MR11.PB.Z_high
    mth_MR11_PB_Z_note            TEXT,                                       -- MTH: MR11.PB.Z_note
    mth_MR11_PB_top_wins          INTEGER,                                    -- MTH: MR11.PB.top_wins
    mth_MR11_PB_worst_wins        INTEGER,                                    -- MTH: MR11.PB.worst_wins
    mth_MR11_PB_ties              INTEGER,                                    -- MTH: MR11.PB.ties
    mth_RANKING_MR11_PB_Z         INTEGER CHECK (mth_RANKING_MR11_PB_Z >= 1), -- MTH: MR11.PB.Z.rank
    mth_RANKTAGS_MR11_PB_Z        TEXT,                                       -- MTH: MR11.PB.Z.tags
    PRIMARY KEY (mth_drw_number, mth_var_identity)
) STRICT, WITHOUT ROWID;
-- GENERATED: END method_result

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
-- v_draw_wide is the one supplied view whose fields differ by game; this is POWERBALL's form. A number's
-- place is its drawn order WITHIN ITS KIND (the mains 1 to 7; the supplementaries 1 to 3): no order across
-- the kinds is recorded or implied. Every number is NULL at the pending draw.

CREATE VIEW v_draw_wide AS                    -- vdw: a draw record on one row, with its official as-drawn numbers
SELECT drw_number AS vdw_drw_number, drw_has_drawn_results AS vdw_has_drawn_results,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 1 THEN dnm_number END) AS vdw_as_drawn_ball_1,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 2 THEN dnm_number END) AS vdw_as_drawn_ball_2,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 3 THEN dnm_number END) AS vdw_as_drawn_ball_3,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 4 THEN dnm_number END) AS vdw_as_drawn_ball_4,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 5 THEN dnm_number END) AS vdw_as_drawn_ball_5,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 6 THEN dnm_number END) AS vdw_as_drawn_ball_6,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 7 THEN dnm_number END) AS vdw_as_drawn_ball_7,
       max(CASE WHEN dnm_is_powerball = 1 THEN dnm_number END) AS vdw_powerball_ball
FROM draw
LEFT JOIN drawn_number ON dnm_drw_number = drw_number
GROUP BY drw_number;

CREATE VIEW v_draw_sorted AS                  -- vds: a drawn main number, in rising order, as a score line has them
SELECT dnm_drw_number AS vds_drw_number,
       row_number() OVER (PARTITION BY dnm_drw_number ORDER BY dnm_number) AS vds_sorted_place,
       dnm_number AS vds_number
FROM drawn_number WHERE dnm_role = 'MAIN';

CREATE VIEW v_target_coverage AS              -- vtc: every variant at every draw: forecast, score and state, holes too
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

CREATE VIEW v_forecast_number_hit AS          -- vfh: every number of every FORECAST, and whether it was drawn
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

CREATE VIEW v_ticket_number_hit AS            -- vth: a predicted number of a TOP or WORST ticket, in order, and its hit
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

CREATE VIEW v_track_division_running AS       -- vdr: a track (TOPs, WORSTs) at a scored draw, by division: wins SO FAR
SELECT tkr_var_identity AS vdr_var_identity, tkr_type AS vdr_type, tkr_drw_number AS vdr_drw_number,
       dvn_number AS vdr_dvn_number,
       count(*) OVER so_far AS vdr_scored_so_far,
       sum(tkr_division = dvn_number) OVER so_far AS vdr_wins_so_far
FROM ticket_result
CROSS JOIN division
WINDOW so_far AS (PARTITION BY tkr_var_identity, tkr_type, dvn_number ORDER BY tkr_drw_number);

CREATE VIEW v_track_running AS                -- vtr: a track (TOPs or WORSTs) at a scored draw: hits so far, less luck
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

-- GENERATED: BEGIN v_track_measure (made by deploy/db_definitions.py; never edited by hand)
CREATE VIEW v_track_measure AS                -- vtm: a track (TOPs or WORSTs), a draw and a measure: tall values
SELECT trk_drw_number AS vtm_drw_number, trk_var_identity AS vtm_var_identity, trk_type AS vtm_type,
       'MR1' AS vtm_mea_id, trk_MR1_observed AS vtm_observed, trk_MR1_expected AS vtm_expected,
       trk_MR1_kind AS vtm_kind, trk_MR1_P_up_low AS vtm_P_up_low, trk_MR1_P_up_high AS vtm_P_up_high,
       trk_MR1_log_P_up_low AS vtm_log_P_up_low, trk_MR1_log_P_up_high AS vtm_log_P_up_high,
       trk_MR1_P_lo_low AS vtm_P_lo_low, trk_MR1_P_lo_high AS vtm_P_lo_high, trk_MR1_log_P_lo_low AS vtm_log_P_lo_low,
       trk_MR1_log_P_lo_high AS vtm_log_P_lo_high, trk_MR1_excess_sigma_low AS vtm_excess_sigma_low,
       trk_MR1_excess_sigma_high AS vtm_excess_sigma_high, trk_MR1_deficit_sigma_low AS vtm_deficit_sigma_low,
       trk_MR1_deficit_sigma_high AS vtm_deficit_sigma_high, trk_MR1_Z_low AS vtm_Z_low, trk_MR1_Z_high AS vtm_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.1', trk_MR4_C_1_observed, trk_MR4_C_1_expected,
       trk_MR4_C_1_kind, trk_MR4_C_1_P_up_low, trk_MR4_C_1_P_up_high, trk_MR4_C_1_log_P_up_low,
       trk_MR4_C_1_log_P_up_high, trk_MR4_C_1_P_lo_low, trk_MR4_C_1_P_lo_high, trk_MR4_C_1_log_P_lo_low,
       trk_MR4_C_1_log_P_lo_high, trk_MR4_C_1_excess_sigma_low, trk_MR4_C_1_excess_sigma_high,
       trk_MR4_C_1_deficit_sigma_low, trk_MR4_C_1_deficit_sigma_high, trk_MR4_C_1_Z_low, trk_MR4_C_1_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.2', trk_MR4_C_2_observed, trk_MR4_C_2_expected,
       trk_MR4_C_2_kind, trk_MR4_C_2_P_up_low, trk_MR4_C_2_P_up_high, trk_MR4_C_2_log_P_up_low,
       trk_MR4_C_2_log_P_up_high, trk_MR4_C_2_P_lo_low, trk_MR4_C_2_P_lo_high, trk_MR4_C_2_log_P_lo_low,
       trk_MR4_C_2_log_P_lo_high, trk_MR4_C_2_excess_sigma_low, trk_MR4_C_2_excess_sigma_high,
       trk_MR4_C_2_deficit_sigma_low, trk_MR4_C_2_deficit_sigma_high, trk_MR4_C_2_Z_low, trk_MR4_C_2_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.3', trk_MR4_C_3_observed, trk_MR4_C_3_expected,
       trk_MR4_C_3_kind, trk_MR4_C_3_P_up_low, trk_MR4_C_3_P_up_high, trk_MR4_C_3_log_P_up_low,
       trk_MR4_C_3_log_P_up_high, trk_MR4_C_3_P_lo_low, trk_MR4_C_3_P_lo_high, trk_MR4_C_3_log_P_lo_low,
       trk_MR4_C_3_log_P_lo_high, trk_MR4_C_3_excess_sigma_low, trk_MR4_C_3_excess_sigma_high,
       trk_MR4_C_3_deficit_sigma_low, trk_MR4_C_3_deficit_sigma_high, trk_MR4_C_3_Z_low, trk_MR4_C_3_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.4', trk_MR4_C_4_observed, trk_MR4_C_4_expected,
       trk_MR4_C_4_kind, trk_MR4_C_4_P_up_low, trk_MR4_C_4_P_up_high, trk_MR4_C_4_log_P_up_low,
       trk_MR4_C_4_log_P_up_high, trk_MR4_C_4_P_lo_low, trk_MR4_C_4_P_lo_high, trk_MR4_C_4_log_P_lo_low,
       trk_MR4_C_4_log_P_lo_high, trk_MR4_C_4_excess_sigma_low, trk_MR4_C_4_excess_sigma_high,
       trk_MR4_C_4_deficit_sigma_low, trk_MR4_C_4_deficit_sigma_high, trk_MR4_C_4_Z_low, trk_MR4_C_4_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.5', trk_MR4_C_5_observed, trk_MR4_C_5_expected,
       trk_MR4_C_5_kind, trk_MR4_C_5_P_up_low, trk_MR4_C_5_P_up_high, trk_MR4_C_5_log_P_up_low,
       trk_MR4_C_5_log_P_up_high, trk_MR4_C_5_P_lo_low, trk_MR4_C_5_P_lo_high, trk_MR4_C_5_log_P_lo_low,
       trk_MR4_C_5_log_P_lo_high, trk_MR4_C_5_excess_sigma_low, trk_MR4_C_5_excess_sigma_high,
       trk_MR4_C_5_deficit_sigma_low, trk_MR4_C_5_deficit_sigma_high, trk_MR4_C_5_Z_low, trk_MR4_C_5_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.6', trk_MR4_C_6_observed, trk_MR4_C_6_expected,
       trk_MR4_C_6_kind, trk_MR4_C_6_P_up_low, trk_MR4_C_6_P_up_high, trk_MR4_C_6_log_P_up_low,
       trk_MR4_C_6_log_P_up_high, trk_MR4_C_6_P_lo_low, trk_MR4_C_6_P_lo_high, trk_MR4_C_6_log_P_lo_low,
       trk_MR4_C_6_log_P_lo_high, trk_MR4_C_6_excess_sigma_low, trk_MR4_C_6_excess_sigma_high,
       trk_MR4_C_6_deficit_sigma_low, trk_MR4_C_6_deficit_sigma_high, trk_MR4_C_6_Z_low, trk_MR4_C_6_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.7', trk_MR4_C_7_observed, trk_MR4_C_7_expected,
       trk_MR4_C_7_kind, trk_MR4_C_7_P_up_low, trk_MR4_C_7_P_up_high, trk_MR4_C_7_log_P_up_low,
       trk_MR4_C_7_log_P_up_high, trk_MR4_C_7_P_lo_low, trk_MR4_C_7_P_lo_high, trk_MR4_C_7_log_P_lo_low,
       trk_MR4_C_7_log_P_lo_high, trk_MR4_C_7_excess_sigma_low, trk_MR4_C_7_excess_sigma_high,
       trk_MR4_C_7_deficit_sigma_low, trk_MR4_C_7_deficit_sigma_high, trk_MR4_C_7_Z_low, trk_MR4_C_7_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.8', trk_MR4_C_8_observed, trk_MR4_C_8_expected,
       trk_MR4_C_8_kind, trk_MR4_C_8_P_up_low, trk_MR4_C_8_P_up_high, trk_MR4_C_8_log_P_up_low,
       trk_MR4_C_8_log_P_up_high, trk_MR4_C_8_P_lo_low, trk_MR4_C_8_P_lo_high, trk_MR4_C_8_log_P_lo_low,
       trk_MR4_C_8_log_P_lo_high, trk_MR4_C_8_excess_sigma_low, trk_MR4_C_8_excess_sigma_high,
       trk_MR4_C_8_deficit_sigma_low, trk_MR4_C_8_deficit_sigma_high, trk_MR4_C_8_Z_low, trk_MR4_C_8_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.ANY', trk_MR4_ANY_observed, trk_MR4_ANY_expected,
       trk_MR4_ANY_kind, trk_MR4_ANY_P_up_low, trk_MR4_ANY_P_up_high, trk_MR4_ANY_log_P_up_low,
       trk_MR4_ANY_log_P_up_high, trk_MR4_ANY_P_lo_low, trk_MR4_ANY_P_lo_high, trk_MR4_ANY_log_P_lo_low,
       trk_MR4_ANY_log_P_lo_high, trk_MR4_ANY_excess_sigma_low, trk_MR4_ANY_excess_sigma_high,
       trk_MR4_ANY_deficit_sigma_low, trk_MR4_ANY_deficit_sigma_high, trk_MR4_ANY_Z_low, trk_MR4_ANY_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.2', trk_MR4_X_2_observed, trk_MR4_X_2_expected,
       trk_MR4_X_2_kind, trk_MR4_X_2_P_up_low, trk_MR4_X_2_P_up_high, trk_MR4_X_2_log_P_up_low,
       trk_MR4_X_2_log_P_up_high, trk_MR4_X_2_P_lo_low, trk_MR4_X_2_P_lo_high, trk_MR4_X_2_log_P_lo_low,
       trk_MR4_X_2_log_P_lo_high, trk_MR4_X_2_excess_sigma_low, trk_MR4_X_2_excess_sigma_high,
       trk_MR4_X_2_deficit_sigma_low, trk_MR4_X_2_deficit_sigma_high, trk_MR4_X_2_Z_low, trk_MR4_X_2_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.3', trk_MR4_X_3_observed, trk_MR4_X_3_expected,
       trk_MR4_X_3_kind, trk_MR4_X_3_P_up_low, trk_MR4_X_3_P_up_high, trk_MR4_X_3_log_P_up_low,
       trk_MR4_X_3_log_P_up_high, trk_MR4_X_3_P_lo_low, trk_MR4_X_3_P_lo_high, trk_MR4_X_3_log_P_lo_low,
       trk_MR4_X_3_log_P_lo_high, trk_MR4_X_3_excess_sigma_low, trk_MR4_X_3_excess_sigma_high,
       trk_MR4_X_3_deficit_sigma_low, trk_MR4_X_3_deficit_sigma_high, trk_MR4_X_3_Z_low, trk_MR4_X_3_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.4', trk_MR4_X_4_observed, trk_MR4_X_4_expected,
       trk_MR4_X_4_kind, trk_MR4_X_4_P_up_low, trk_MR4_X_4_P_up_high, trk_MR4_X_4_log_P_up_low,
       trk_MR4_X_4_log_P_up_high, trk_MR4_X_4_P_lo_low, trk_MR4_X_4_P_lo_high, trk_MR4_X_4_log_P_lo_low,
       trk_MR4_X_4_log_P_lo_high, trk_MR4_X_4_excess_sigma_low, trk_MR4_X_4_excess_sigma_high,
       trk_MR4_X_4_deficit_sigma_low, trk_MR4_X_4_deficit_sigma_high, trk_MR4_X_4_Z_low, trk_MR4_X_4_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.5', trk_MR4_X_5_observed, trk_MR4_X_5_expected,
       trk_MR4_X_5_kind, trk_MR4_X_5_P_up_low, trk_MR4_X_5_P_up_high, trk_MR4_X_5_log_P_up_low,
       trk_MR4_X_5_log_P_up_high, trk_MR4_X_5_P_lo_low, trk_MR4_X_5_P_lo_high, trk_MR4_X_5_log_P_lo_low,
       trk_MR4_X_5_log_P_lo_high, trk_MR4_X_5_excess_sigma_low, trk_MR4_X_5_excess_sigma_high,
       trk_MR4_X_5_deficit_sigma_low, trk_MR4_X_5_deficit_sigma_high, trk_MR4_X_5_Z_low, trk_MR4_X_5_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.6', trk_MR4_X_6_observed, trk_MR4_X_6_expected,
       trk_MR4_X_6_kind, trk_MR4_X_6_P_up_low, trk_MR4_X_6_P_up_high, trk_MR4_X_6_log_P_up_low,
       trk_MR4_X_6_log_P_up_high, trk_MR4_X_6_P_lo_low, trk_MR4_X_6_P_lo_high, trk_MR4_X_6_log_P_lo_low,
       trk_MR4_X_6_log_P_lo_high, trk_MR4_X_6_excess_sigma_low, trk_MR4_X_6_excess_sigma_high,
       trk_MR4_X_6_deficit_sigma_low, trk_MR4_X_6_deficit_sigma_high, trk_MR4_X_6_Z_low, trk_MR4_X_6_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.7', trk_MR4_X_7_observed, trk_MR4_X_7_expected,
       trk_MR4_X_7_kind, trk_MR4_X_7_P_up_low, trk_MR4_X_7_P_up_high, trk_MR4_X_7_log_P_up_low,
       trk_MR4_X_7_log_P_up_high, trk_MR4_X_7_P_lo_low, trk_MR4_X_7_P_lo_high, trk_MR4_X_7_log_P_lo_low,
       trk_MR4_X_7_log_P_lo_high, trk_MR4_X_7_excess_sigma_low, trk_MR4_X_7_excess_sigma_high,
       trk_MR4_X_7_deficit_sigma_low, trk_MR4_X_7_deficit_sigma_high, trk_MR4_X_7_Z_low, trk_MR4_X_7_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.8', trk_MR4_X_8_observed, trk_MR4_X_8_expected,
       trk_MR4_X_8_kind, trk_MR4_X_8_P_up_low, trk_MR4_X_8_P_up_high, trk_MR4_X_8_log_P_up_low,
       trk_MR4_X_8_log_P_up_high, trk_MR4_X_8_P_lo_low, trk_MR4_X_8_P_lo_high, trk_MR4_X_8_log_P_lo_low,
       trk_MR4_X_8_log_P_lo_high, trk_MR4_X_8_excess_sigma_low, trk_MR4_X_8_excess_sigma_high,
       trk_MR4_X_8_deficit_sigma_low, trk_MR4_X_8_deficit_sigma_high, trk_MR4_X_8_Z_low, trk_MR4_X_8_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.9', trk_MR4_X_9_observed, trk_MR4_X_9_expected,
       trk_MR4_X_9_kind, trk_MR4_X_9_P_up_low, trk_MR4_X_9_P_up_high, trk_MR4_X_9_log_P_up_low,
       trk_MR4_X_9_log_P_up_high, trk_MR4_X_9_P_lo_low, trk_MR4_X_9_P_lo_high, trk_MR4_X_9_log_P_lo_low,
       trk_MR4_X_9_log_P_lo_high, trk_MR4_X_9_excess_sigma_low, trk_MR4_X_9_excess_sigma_high,
       trk_MR4_X_9_deficit_sigma_low, trk_MR4_X_9_deficit_sigma_high, trk_MR4_X_9_Z_low, trk_MR4_X_9_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.B.2-3', trk_MR4_B_2_3_observed, trk_MR4_B_2_3_expected,
       trk_MR4_B_2_3_kind, trk_MR4_B_2_3_P_up_low, trk_MR4_B_2_3_P_up_high, trk_MR4_B_2_3_log_P_up_low,
       trk_MR4_B_2_3_log_P_up_high, trk_MR4_B_2_3_P_lo_low, trk_MR4_B_2_3_P_lo_high, trk_MR4_B_2_3_log_P_lo_low,
       trk_MR4_B_2_3_log_P_lo_high, trk_MR4_B_2_3_excess_sigma_low, trk_MR4_B_2_3_excess_sigma_high,
       trk_MR4_B_2_3_deficit_sigma_low, trk_MR4_B_2_3_deficit_sigma_high, trk_MR4_B_2_3_Z_low, trk_MR4_B_2_3_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.MAIN', trk_MR7_MAIN_observed, trk_MR7_MAIN_expected,
       trk_MR7_MAIN_kind, trk_MR7_MAIN_P_up_low, trk_MR7_MAIN_P_up_high, trk_MR7_MAIN_log_P_up_low,
       trk_MR7_MAIN_log_P_up_high, trk_MR7_MAIN_P_lo_low, trk_MR7_MAIN_P_lo_high, trk_MR7_MAIN_log_P_lo_low,
       trk_MR7_MAIN_log_P_lo_high, trk_MR7_MAIN_excess_sigma_low, trk_MR7_MAIN_excess_sigma_high,
       trk_MR7_MAIN_deficit_sigma_low, trk_MR7_MAIN_deficit_sigma_high, trk_MR7_MAIN_Z_low, trk_MR7_MAIN_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR16.M2', trk_MR16_M2_observed, trk_MR16_M2_expected,
       trk_MR16_M2_kind, trk_MR16_M2_P_up_low, trk_MR16_M2_P_up_high, trk_MR16_M2_log_P_up_low,
       trk_MR16_M2_log_P_up_high, trk_MR16_M2_P_lo_low, trk_MR16_M2_P_lo_high, trk_MR16_M2_log_P_lo_low,
       trk_MR16_M2_log_P_lo_high, trk_MR16_M2_excess_sigma_low, trk_MR16_M2_excess_sigma_high,
       trk_MR16_M2_deficit_sigma_low, trk_MR16_M2_deficit_sigma_high, trk_MR16_M2_Z_low, trk_MR16_M2_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR16.M3', trk_MR16_M3_observed, trk_MR16_M3_expected,
       trk_MR16_M3_kind, trk_MR16_M3_P_up_low, trk_MR16_M3_P_up_high, trk_MR16_M3_log_P_up_low,
       trk_MR16_M3_log_P_up_high, trk_MR16_M3_P_lo_low, trk_MR16_M3_P_lo_high, trk_MR16_M3_log_P_lo_low,
       trk_MR16_M3_log_P_lo_high, trk_MR16_M3_excess_sigma_low, trk_MR16_M3_excess_sigma_high,
       trk_MR16_M3_deficit_sigma_low, trk_MR16_M3_deficit_sigma_high, trk_MR16_M3_Z_low, trk_MR16_M3_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR16.M4', trk_MR16_M4_observed, trk_MR16_M4_expected,
       trk_MR16_M4_kind, trk_MR16_M4_P_up_low, trk_MR16_M4_P_up_high, trk_MR16_M4_log_P_up_low,
       trk_MR16_M4_log_P_up_high, trk_MR16_M4_P_lo_low, trk_MR16_M4_P_lo_high, trk_MR16_M4_log_P_lo_low,
       trk_MR16_M4_log_P_lo_high, trk_MR16_M4_excess_sigma_low, trk_MR16_M4_excess_sigma_high,
       trk_MR16_M4_deficit_sigma_low, trk_MR16_M4_deficit_sigma_high, trk_MR16_M4_Z_low, trk_MR16_M4_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR12', trk_MR12_observed, trk_MR12_expected, trk_MR12_kind,
       trk_MR12_P_up_low, trk_MR12_P_up_high, trk_MR12_log_P_up_low, trk_MR12_log_P_up_high, trk_MR12_P_lo_low,
       trk_MR12_P_lo_high, trk_MR12_log_P_lo_low, trk_MR12_log_P_lo_high, trk_MR12_excess_sigma_low,
       trk_MR12_excess_sigma_high, trk_MR12_deficit_sigma_low, trk_MR12_deficit_sigma_high, trk_MR12_Z_low,
       trk_MR12_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR8', trk_MR8_observed, trk_MR8_expected, trk_MR8_kind,
       trk_MR8_P_up_low, trk_MR8_P_up_high, trk_MR8_log_P_up_low, trk_MR8_log_P_up_high, trk_MR8_P_lo_low,
       trk_MR8_P_lo_high, trk_MR8_log_P_lo_low, trk_MR8_log_P_lo_high, trk_MR8_excess_sigma_low,
       trk_MR8_excess_sigma_high, trk_MR8_deficit_sigma_low, trk_MR8_deficit_sigma_high, trk_MR8_Z_low, trk_MR8_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.PB', trk_MR7_PB_observed, trk_MR7_PB_expected, trk_MR7_PB_kind,
       trk_MR7_PB_P_up_low, trk_MR7_PB_P_up_high, trk_MR7_PB_log_P_up_low, trk_MR7_PB_log_P_up_high,
       trk_MR7_PB_P_lo_low, trk_MR7_PB_P_lo_high, trk_MR7_PB_log_P_lo_low, trk_MR7_PB_log_P_lo_high,
       trk_MR7_PB_excess_sigma_low, trk_MR7_PB_excess_sigma_high, trk_MR7_PB_deficit_sigma_low,
       trk_MR7_PB_deficit_sigma_high, trk_MR7_PB_Z_low, trk_MR7_PB_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR17.SUM', trk_MR17_SUM_observed, trk_MR17_SUM_expected,
       trk_MR17_SUM_kind, trk_MR17_SUM_P_up_low, trk_MR17_SUM_P_up_high, trk_MR17_SUM_log_P_up_low,
       trk_MR17_SUM_log_P_up_high, trk_MR17_SUM_P_lo_low, trk_MR17_SUM_P_lo_high, trk_MR17_SUM_log_P_lo_low,
       trk_MR17_SUM_log_P_lo_high, trk_MR17_SUM_excess_sigma_low, trk_MR17_SUM_excess_sigma_high,
       trk_MR17_SUM_deficit_sigma_low, trk_MR17_SUM_deficit_sigma_high, trk_MR17_SUM_Z_low, trk_MR17_SUM_Z_high
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR17.EQ', trk_MR17_EQ_observed, trk_MR17_EQ_expected,
       trk_MR17_EQ_kind, trk_MR17_EQ_P_up_low, trk_MR17_EQ_P_up_high, trk_MR17_EQ_log_P_up_low,
       trk_MR17_EQ_log_P_up_high, trk_MR17_EQ_P_lo_low, trk_MR17_EQ_P_lo_high, trk_MR17_EQ_log_P_lo_low,
       trk_MR17_EQ_log_P_lo_high, trk_MR17_EQ_excess_sigma_low, trk_MR17_EQ_excess_sigma_high,
       trk_MR17_EQ_deficit_sigma_low, trk_MR17_EQ_deficit_sigma_high, trk_MR17_EQ_Z_low, trk_MR17_EQ_Z_high
FROM track_result;
-- GENERATED: END v_track_measure

-- GENERATED: BEGIN v_track_rank (made by deploy/db_definitions.py; never edited by hand)
CREATE VIEW v_track_rank AS                   -- vtk: a track (TOPs, WORSTs), a draw and a SORT: reported rank and tags
SELECT trk_drw_number AS vtk_drw_number, trk_var_identity AS vtk_var_identity, trk_type AS vtk_type,
       'MR0' AS vtk_srt_id, trk_RANKING_MR0 AS vtk_rank, trk_RANKTAGS_MR0 AS vtk_tags
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR1.RAW', trk_RANKING_MR1_RAW, trk_RANKTAGS_MR1_RAW
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR1.Z', trk_RANKING_MR1_Z, trk_RANKTAGS_MR1_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR1-T', trk_RANKING_MR1_T, trk_RANKTAGS_MR1_T
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.ANY.RATE', trk_RANKING_MR4_ANY_RATE, trk_RANKTAGS_MR4_ANY_RATE
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.ANY.Z', trk_RANKING_MR4_ANY_Z, trk_RANKTAGS_MR4_ANY_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.1.Z', trk_RANKING_MR4_C_1_Z, trk_RANKTAGS_MR4_C_1_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.2.Z', trk_RANKING_MR4_C_2_Z, trk_RANKTAGS_MR4_C_2_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.3.Z', trk_RANKING_MR4_C_3_Z, trk_RANKTAGS_MR4_C_3_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.4.Z', trk_RANKING_MR4_C_4_Z, trk_RANKTAGS_MR4_C_4_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.5.Z', trk_RANKING_MR4_C_5_Z, trk_RANKTAGS_MR4_C_5_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.6.Z', trk_RANKING_MR4_C_6_Z, trk_RANKTAGS_MR4_C_6_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.7.Z', trk_RANKING_MR4_C_7_Z, trk_RANKTAGS_MR4_C_7_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.C.8.Z', trk_RANKING_MR4_C_8_Z, trk_RANKTAGS_MR4_C_8_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.2.Z', trk_RANKING_MR4_X_2_Z, trk_RANKTAGS_MR4_X_2_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.3.Z', trk_RANKING_MR4_X_3_Z, trk_RANKTAGS_MR4_X_3_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.4.Z', trk_RANKING_MR4_X_4_Z, trk_RANKTAGS_MR4_X_4_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.5.Z', trk_RANKING_MR4_X_5_Z, trk_RANKTAGS_MR4_X_5_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.6.Z', trk_RANKING_MR4_X_6_Z, trk_RANKTAGS_MR4_X_6_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.7.Z', trk_RANKING_MR4_X_7_Z, trk_RANKTAGS_MR4_X_7_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.8.Z', trk_RANKING_MR4_X_8_Z, trk_RANKTAGS_MR4_X_8_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.X.9.Z', trk_RANKING_MR4_X_9_Z, trk_RANKTAGS_MR4_X_9_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR4.B.2-3.Z', trk_RANKING_MR4_B_2_3_Z, trk_RANKTAGS_MR4_B_2_3_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.MAIN.RATE', trk_RANKING_MR7_MAIN_RATE,
       trk_RANKTAGS_MR7_MAIN_RATE
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.MAIN.RAW', trk_RANKING_MR7_MAIN_RAW, trk_RANKTAGS_MR7_MAIN_RAW
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.MAIN.Z', trk_RANKING_MR7_MAIN_Z, trk_RANKTAGS_MR7_MAIN_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR16.M2.Z', trk_RANKING_MR16_M2_Z, trk_RANKTAGS_MR16_M2_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR16.M3.Z', trk_RANKING_MR16_M3_Z, trk_RANKTAGS_MR16_M3_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR16.M4.Z', trk_RANKING_MR16_M4_Z, trk_RANKTAGS_MR16_M4_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR12.Z', trk_RANKING_MR12_Z, trk_RANKTAGS_MR12_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR8.Z', trk_RANKING_MR8_Z, trk_RANKTAGS_MR8_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.PB.RATE', trk_RANKING_MR7_PB_RATE, trk_RANKTAGS_MR7_PB_RATE
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.PB.RAW', trk_RANKING_MR7_PB_RAW, trk_RANKTAGS_MR7_PB_RAW
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR7.PB.Z', trk_RANKING_MR7_PB_Z, trk_RANKTAGS_MR7_PB_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR17.SUM.RATE', trk_RANKING_MR17_SUM_RATE,
       trk_RANKTAGS_MR17_SUM_RATE
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR17.SUM.Z', trk_RANKING_MR17_SUM_Z, trk_RANKTAGS_MR17_SUM_Z
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR17.EQ.RAW', trk_RANKING_MR17_EQ_RAW, trk_RANKTAGS_MR17_EQ_RAW
FROM track_result
UNION ALL
SELECT trk_drw_number, trk_var_identity, trk_type, 'MR17.EQ.Z', trk_RANKING_MR17_EQ_Z, trk_RANKTAGS_MR17_EQ_Z
FROM track_result;
-- GENERATED: END v_track_rank

-- GENERATED: BEGIN v_method_measure (made by deploy/db_definitions.py; never edited by hand)
CREATE VIEW v_method_measure AS               -- vmm: a whole method (TOP and WORST), a draw and a measure: tall values
SELECT mth_drw_number AS vmm_drw_number, mth_var_identity AS vmm_var_identity, 'MR5.MAIN' AS vmm_mea_id,
       mth_MR5_MAIN_observed_a_draw AS vmm_observed_a_draw, mth_MR5_MAIN_expected_a_draw AS vmm_expected_a_draw,
       mth_MR5_MAIN_excess AS vmm_excess, mth_MR5_MAIN_kind AS vmm_kind, mth_MR5_MAIN_P_up_low AS vmm_P_up_low,
       mth_MR5_MAIN_P_up_high AS vmm_P_up_high, mth_MR5_MAIN_log_P_up_low AS vmm_log_P_up_low,
       mth_MR5_MAIN_log_P_up_high AS vmm_log_P_up_high, mth_MR5_MAIN_P_lo_low AS vmm_P_lo_low,
       mth_MR5_MAIN_P_lo_high AS vmm_P_lo_high, mth_MR5_MAIN_log_P_lo_low AS vmm_log_P_lo_low,
       mth_MR5_MAIN_log_P_lo_high AS vmm_log_P_lo_high, mth_MR5_MAIN_Z_low AS vmm_Z_low,
       mth_MR5_MAIN_Z_high AS vmm_Z_high, mth_MR5_MAIN_Z_note AS vmm_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.PB', mth_MR5_PB_observed_a_draw, mth_MR5_PB_expected_a_draw,
       mth_MR5_PB_excess, mth_MR5_PB_kind, mth_MR5_PB_P_up_low, mth_MR5_PB_P_up_high, mth_MR5_PB_log_P_up_low,
       mth_MR5_PB_log_P_up_high, mth_MR5_PB_P_lo_low, mth_MR5_PB_P_lo_high, mth_MR5_PB_log_P_lo_low,
       mth_MR5_PB_log_P_lo_high, mth_MR5_PB_Z_low, mth_MR5_PB_Z_high, mth_MR5_PB_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.FROZEN.MAIN', mth_MR5_FROZEN_MAIN_observed_a_draw,
       mth_MR5_FROZEN_MAIN_expected_a_draw, mth_MR5_FROZEN_MAIN_excess, mth_MR5_FROZEN_MAIN_kind,
       mth_MR5_FROZEN_MAIN_P_up_low, mth_MR5_FROZEN_MAIN_P_up_high, mth_MR5_FROZEN_MAIN_log_P_up_low,
       mth_MR5_FROZEN_MAIN_log_P_up_high, mth_MR5_FROZEN_MAIN_P_lo_low, mth_MR5_FROZEN_MAIN_P_lo_high,
       mth_MR5_FROZEN_MAIN_log_P_lo_low, mth_MR5_FROZEN_MAIN_log_P_lo_high, mth_MR5_FROZEN_MAIN_Z_low,
       mth_MR5_FROZEN_MAIN_Z_high, mth_MR5_FROZEN_MAIN_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.FROZEN.PB', mth_MR5_FROZEN_PB_observed_a_draw,
       mth_MR5_FROZEN_PB_expected_a_draw, mth_MR5_FROZEN_PB_excess, mth_MR5_FROZEN_PB_kind, mth_MR5_FROZEN_PB_P_up_low,
       mth_MR5_FROZEN_PB_P_up_high, mth_MR5_FROZEN_PB_log_P_up_low, mth_MR5_FROZEN_PB_log_P_up_high,
       mth_MR5_FROZEN_PB_P_lo_low, mth_MR5_FROZEN_PB_P_lo_high, mth_MR5_FROZEN_PB_log_P_lo_low,
       mth_MR5_FROZEN_PB_log_P_lo_high, mth_MR5_FROZEN_PB_Z_low, mth_MR5_FROZEN_PB_Z_high, mth_MR5_FROZEN_PB_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.MAIN', mth_MR10_MAIN_observed_a_draw, mth_MR10_MAIN_expected_a_draw,
       mth_MR10_MAIN_excess, mth_MR10_MAIN_kind, mth_MR10_MAIN_P_up_low, mth_MR10_MAIN_P_up_high,
       mth_MR10_MAIN_log_P_up_low, mth_MR10_MAIN_log_P_up_high, mth_MR10_MAIN_P_lo_low, mth_MR10_MAIN_P_lo_high,
       mth_MR10_MAIN_log_P_lo_low, mth_MR10_MAIN_log_P_lo_high, mth_MR10_MAIN_Z_low, mth_MR10_MAIN_Z_high,
       mth_MR10_MAIN_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.PB', mth_MR10_PB_observed_a_draw, mth_MR10_PB_expected_a_draw,
       mth_MR10_PB_excess, mth_MR10_PB_kind, mth_MR10_PB_P_up_low, mth_MR10_PB_P_up_high, mth_MR10_PB_log_P_up_low,
       mth_MR10_PB_log_P_up_high, mth_MR10_PB_P_lo_low, mth_MR10_PB_P_lo_high, mth_MR10_PB_log_P_lo_low,
       mth_MR10_PB_log_P_lo_high, mth_MR10_PB_Z_low, mth_MR10_PB_Z_high, mth_MR10_PB_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.BOTTOM.MAIN', mth_MR10_BOTTOM_MAIN_observed_a_draw,
       mth_MR10_BOTTOM_MAIN_expected_a_draw, mth_MR10_BOTTOM_MAIN_excess, mth_MR10_BOTTOM_MAIN_kind,
       mth_MR10_BOTTOM_MAIN_P_up_low, mth_MR10_BOTTOM_MAIN_P_up_high, mth_MR10_BOTTOM_MAIN_log_P_up_low,
       mth_MR10_BOTTOM_MAIN_log_P_up_high, mth_MR10_BOTTOM_MAIN_P_lo_low, mth_MR10_BOTTOM_MAIN_P_lo_high,
       mth_MR10_BOTTOM_MAIN_log_P_lo_low, mth_MR10_BOTTOM_MAIN_log_P_lo_high, mth_MR10_BOTTOM_MAIN_Z_low,
       mth_MR10_BOTTOM_MAIN_Z_high, mth_MR10_BOTTOM_MAIN_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.BOTTOM.PB', mth_MR10_BOTTOM_PB_observed_a_draw,
       mth_MR10_BOTTOM_PB_expected_a_draw, mth_MR10_BOTTOM_PB_excess, mth_MR10_BOTTOM_PB_kind,
       mth_MR10_BOTTOM_PB_P_up_low, mth_MR10_BOTTOM_PB_P_up_high, mth_MR10_BOTTOM_PB_log_P_up_low,
       mth_MR10_BOTTOM_PB_log_P_up_high, mth_MR10_BOTTOM_PB_P_lo_low, mth_MR10_BOTTOM_PB_P_lo_high,
       mth_MR10_BOTTOM_PB_log_P_lo_low, mth_MR10_BOTTOM_PB_log_P_lo_high, mth_MR10_BOTTOM_PB_Z_low,
       mth_MR10_BOTTOM_PB_Z_high, mth_MR10_BOTTOM_PB_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR11.MAIN', mth_MR11_MAIN_observed_a_draw, mth_MR11_MAIN_expected_a_draw,
       mth_MR11_MAIN_excess, mth_MR11_MAIN_kind, mth_MR11_MAIN_P_up_low, mth_MR11_MAIN_P_up_high,
       mth_MR11_MAIN_log_P_up_low, mth_MR11_MAIN_log_P_up_high, mth_MR11_MAIN_P_lo_low, mth_MR11_MAIN_P_lo_high,
       mth_MR11_MAIN_log_P_lo_low, mth_MR11_MAIN_log_P_lo_high, mth_MR11_MAIN_Z_low, mth_MR11_MAIN_Z_high,
       mth_MR11_MAIN_Z_note
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR11.PB', mth_MR11_PB_observed_a_draw, mth_MR11_PB_expected_a_draw,
       mth_MR11_PB_excess, mth_MR11_PB_kind, mth_MR11_PB_P_up_low, mth_MR11_PB_P_up_high, mth_MR11_PB_log_P_up_low,
       mth_MR11_PB_log_P_up_high, mth_MR11_PB_P_lo_low, mth_MR11_PB_P_lo_high, mth_MR11_PB_log_P_lo_low,
       mth_MR11_PB_log_P_lo_high, mth_MR11_PB_Z_low, mth_MR11_PB_Z_high, mth_MR11_PB_Z_note
FROM method_result;
-- GENERATED: END v_method_measure

-- GENERATED: BEGIN v_method_rank (made by deploy/db_definitions.py; never edited by hand)
CREATE VIEW v_method_rank AS                  -- vmk: one variant as a whole, a draw, a SORT: its reported rank and tags
SELECT mth_drw_number AS vmk_drw_number, mth_var_identity AS vmk_var_identity, 'MR5.MAIN.RAW' AS vmk_srt_id,
       mth_RANKING_MR5_MAIN_RAW AS vmk_rank, mth_RANKTAGS_MR5_MAIN_RAW AS vmk_tags
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.MAIN.Z', mth_RANKING_MR5_MAIN_Z, mth_RANKTAGS_MR5_MAIN_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.PB.RAW', mth_RANKING_MR5_PB_RAW, mth_RANKTAGS_MR5_PB_RAW
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.PB.Z', mth_RANKING_MR5_PB_Z, mth_RANKTAGS_MR5_PB_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.FROZEN.MAIN.Z', mth_RANKING_MR5_FROZEN_MAIN_Z,
       mth_RANKTAGS_MR5_FROZEN_MAIN_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR5.FROZEN.PB.Z', mth_RANKING_MR5_FROZEN_PB_Z, mth_RANKTAGS_MR5_FROZEN_PB_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.MAIN.RATE', mth_RANKING_MR10_MAIN_RATE, mth_RANKTAGS_MR10_MAIN_RATE
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.MAIN.Z', mth_RANKING_MR10_MAIN_Z, mth_RANKTAGS_MR10_MAIN_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.PB.RATE', mth_RANKING_MR10_PB_RATE, mth_RANKTAGS_MR10_PB_RATE
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.PB.Z', mth_RANKING_MR10_PB_Z, mth_RANKTAGS_MR10_PB_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.BOTTOM.MAIN.RATE', mth_RANKING_MR10_BOTTOM_MAIN_RATE,
       mth_RANKTAGS_MR10_BOTTOM_MAIN_RATE
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.BOTTOM.MAIN.Z', mth_RANKING_MR10_BOTTOM_MAIN_Z,
       mth_RANKTAGS_MR10_BOTTOM_MAIN_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.BOTTOM.PB.RATE', mth_RANKING_MR10_BOTTOM_PB_RATE,
       mth_RANKTAGS_MR10_BOTTOM_PB_RATE
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR10.BOTTOM.PB.Z', mth_RANKING_MR10_BOTTOM_PB_Z, mth_RANKTAGS_MR10_BOTTOM_PB_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR11.MAIN.RAW', mth_RANKING_MR11_MAIN_RAW, mth_RANKTAGS_MR11_MAIN_RAW
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR11.MAIN.Z', mth_RANKING_MR11_MAIN_Z, mth_RANKTAGS_MR11_MAIN_Z
FROM method_result
UNION ALL
SELECT mth_drw_number, mth_var_identity, 'MR11.PB.Z', mth_RANKING_MR11_PB_Z, mth_RANKTAGS_MR11_PB_Z
FROM method_result;
-- GENERATED: END v_method_rank

CREATE VIEW v_at_a_glance_counts AS           -- vag: a track as at a draw: counts of tests with Z at +2 or -2 or beyond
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
PRAGMA user_version = 4;                      -- the definition's version, beside bld_definition_version
