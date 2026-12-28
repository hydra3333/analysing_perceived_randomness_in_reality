-- av_definition.sql: the study AV's database, one for each game (average vectors; decision log, entry 1519).
-- av_database.py makes a new file from this and fills it. Everything from the draw to the score is in it, once each.
-- The words before each table and view are the dictionary: av_database.py reads them from here into the table
-- dictionary, so they are written once: first "-- name: what ONE ROW is", then "--   column: what it means".
-- Boxes and numbers are counted from 1, columns and rows of a matrix from 0. A setting is one of the 500 or 600
-- combinations of matrix, way, arrows and edge rule.
PRAGMA application_id = 0x41563031;
PRAGMA user_version = 1;

-- run: the one row: what this database was made from, by which rules, and how
--   run_game: the game
--   run_kind: REAL, the drawn history; or INVENTED, a fair history made by its number, which is pure chance
--   run_source: the results database the draws were read from, with the version of the accepted results it was built
--     from; or the invented history's number
--   run_first_draw: the first draw used
--   run_last_draw: the last draw used: of REAL draws, the last there was in the results database on the day
--   run_first_target: the first draw forecast, the same for every setting
--   run_first_followed: the first draw for which the two followers chose
--   run_draws_sha256: the fingerprint of the draws used, in order, as av_run.py writes them out
--   run_rules: the version of the rules of forecasting
--   run_chance_sha256: the fingerprint of the file chance_<GAME>.csv: where luck puts forecasts
--   run_by_length_sha256: that of chance_<GAME>_by_length.csv: the totals luck gives over this many draws
--   run_worst: the rule of WORST shown first, COST or DENSITY; or OFF if WORST was not made
--   run_powerball_assumed: 1 if divisions and points are counted as though the Powerball had been matched every time
--   run_stamp: when this was made, by this PC's clock
--   run_python: the versions it was made with
CREATE TABLE run (
    run_game TEXT NOT NULL,
    run_kind TEXT NOT NULL CHECK (run_kind IN ('REAL', 'INVENTED')),
    run_source TEXT NOT NULL,
    run_first_draw INTEGER NOT NULL,
    run_last_draw INTEGER NOT NULL,
    run_first_target INTEGER NOT NULL,
    run_first_followed INTEGER NOT NULL,
    run_draws_sha256 TEXT NOT NULL,
    run_rules TEXT NOT NULL,
    run_chance_sha256 TEXT NOT NULL,
    run_by_length_sha256 TEXT NOT NULL,
    run_worst TEXT NOT NULL CHECK (run_worst IN ('COST', 'DENSITY', 'OFF')),
    run_powerball_assumed INTEGER NOT NULL CHECK (run_powerball_assumed IN (0, 1)),
    run_stamp TEXT NOT NULL,
    run_python TEXT NOT NULL
) STRICT;

-- run_part: a part of the work, and how long it took on this PC
--   prt_name: the part; work that two parts share is counted once (the density is worked out for both rules of WORST)
--   prt_seconds: how many seconds it took
CREATE TABLE run_part (
    prt_name TEXT NOT NULL PRIMARY KEY,
    prt_seconds REAL NOT NULL
) STRICT, WITHOUT ROWID;

-- layout: a matrix
--   lay_id: its name, rows then columns, for example 7x5
--   lay_place: its place in the published order, from 0, the fewest rows first
--   lay_rows: how many rows
--   lay_cols: how many columns
--   lay_empty: how many boxes at its end hold no number
--   lay_also: the same line stood on end, for a matrix of one row: 1x35 stands for 35x1 too
CREATE TABLE layout (
    lay_id TEXT NOT NULL PRIMARY KEY,
    lay_place INTEGER NOT NULL UNIQUE,
    lay_rows INTEGER NOT NULL,
    lay_cols INTEGER NOT NULL,
    lay_empty INTEGER NOT NULL,
    lay_also TEXT
) STRICT, WITHOUT ROWID;

-- box: a number's place in a matrix
--   box_lay_id: the matrix
--   box_number: the number in the box
--   box_col: its column, from 0
--   box_row: its row, from 0
--   box_kind: INSIDE, EDGE (at one side), CORNER (at two), or in a line END. A side one box long does not count
--   box_from_side: how many boxes from the nearest side, 0 at a side
--   box_beside_empty: 1 if an empty box is next to it, across, down or cornerwise
CREATE TABLE box (
    box_lay_id TEXT NOT NULL REFERENCES layout,
    box_number INTEGER NOT NULL,
    box_col INTEGER NOT NULL,
    box_row INTEGER NOT NULL,
    box_kind TEXT NOT NULL CHECK (box_kind IN ('INSIDE', 'EDGE', 'CORNER', 'END')),
    box_from_side INTEGER NOT NULL,
    box_beside_empty INTEGER NOT NULL CHECK (box_beside_empty IN (0, 1)),
    PRIMARY KEY (box_lay_id, box_number)
) STRICT, WITHOUT ROWID;

-- combination: a setting: one way of forecasting
--   cmb_id: its place in the published order, from 0, which settles a follower's last ties
--   cmb_key: its name, for example 7x5_DIST_X2_COMES_BACK
--   cmb_motion: APART, each number on its own path; or TOGETHER, all seven by the average of their arrows
--   cmb_lay_id: the matrix
--   cmb_pairing: how a number's companion in the draw before is found: DIST least total distance, SQUARES least total
--     of squares, DRAWN the order drawn, FAR greatest total distance; TOGETHER needs none
--   cmb_arrows: how many of the last arrows are averaged, 1 to 5
--   cmb_edge: what becomes of a goal off the matrix: COMES_BACK on the other side, or STOPS at the edge
--   cmb_divisor: what the arrows' sum is divided by: the arrows, and 7 times that when TOGETHER
CREATE TABLE combination (
    cmb_id INTEGER NOT NULL PRIMARY KEY,
    cmb_key TEXT NOT NULL UNIQUE,
    cmb_motion TEXT NOT NULL CHECK (cmb_motion IN ('APART', 'TOGETHER')),
    cmb_lay_id TEXT NOT NULL REFERENCES layout,
    cmb_pairing TEXT NOT NULL,
    cmb_arrows INTEGER NOT NULL,
    cmb_edge TEXT NOT NULL CHECK (cmb_edge IN ('COMES_BACK', 'STOPS')),
    cmb_divisor INTEGER NOT NULL
) STRICT;

-- draw: a draw used
--   drw_number: its number
--   drw_is_target: 1 if it was forecast; the first six were not
CREATE TABLE draw (
    drw_number INTEGER NOT NULL PRIMARY KEY,
    drw_is_target INTEGER NOT NULL CHECK (drw_is_target IN (0, 1))
) STRICT;

-- drawn: a main number of a draw
--   dwn_drw_number: the draw
--   dwn_number: the number
--   dwn_order: its place in the order published, 1 to 7
CREATE TABLE drawn (
    dwn_drw_number INTEGER NOT NULL REFERENCES draw,
    dwn_number INTEGER NOT NULL,
    dwn_order INTEGER NOT NULL,
    PRIMARY KEY (dwn_drw_number, dwn_number)
) STRICT, WITHOUT ROWID;

-- scoring_only: a supplementary number of a draw (Oz Lotto). It scores and NEVER forecasts or pairs, so is kept apart
--   sco_drw_number: the draw
--   sco_number: the number
CREATE TABLE scoring_only (
    sco_drw_number INTEGER NOT NULL REFERENCES draw,
    sco_number INTEGER NOT NULL,
    PRIMARY KEY (sco_drw_number, sco_number)
) STRICT, WITHOUT ROWID;

-- link: a number of a draw and its companion in the draw before, for a matrix and a pairing: one arrow
--   lnk_lay_id: the matrix
--   lnk_pairing: the pairing: DIST, SQUARES, DRAWN or FAR
--   lnk_drw_number: the draw the arrow ends at
--   lnk_number: the number it ends at
--   lnk_companion: the number it comes from, in the draw before. The same number means it stood still
--   lnk_had_equal: 1 if another pairing of these two draws was as good, so that the rule of lowest first settled it
CREATE TABLE link (
    lnk_lay_id TEXT NOT NULL REFERENCES layout,
    lnk_pairing TEXT NOT NULL,
    lnk_drw_number INTEGER NOT NULL REFERENCES draw,
    lnk_number INTEGER NOT NULL,
    lnk_companion INTEGER NOT NULL,
    lnk_had_equal INTEGER NOT NULL CHECK (lnk_had_equal IN (0, 1)),
    PRIMARY KEY (lnk_lay_id, lnk_pairing, lnk_drw_number, lnk_number)
) STRICT, WITHOUT ROWID;

-- centre: the middle of a draw's seven boxes in a matrix; its movement is what TOGETHER averages
--   cen_lay_id: the matrix
--   cen_drw_number: the draw
--   cen_col_sum: the seven columns added up; the centre's column is this over 7
--   cen_row_sum: the seven rows added up; the centre's row is this over 7
CREATE TABLE centre (
    cen_lay_id TEXT NOT NULL REFERENCES layout,
    cen_drw_number INTEGER NOT NULL REFERENCES draw,
    cen_col_sum INTEGER NOT NULL,
    cen_row_sum INTEGER NOT NULL,
    PRIMARY KEY (cen_lay_id, cen_drw_number)
) STRICT, WITHOUT ROWID;

-- landing: one of the seven positions of one forecast: from the number it starts at to the box it is given
--   lnd_cmb_id: the setting
--   lnd_target: the draw forecast
--   lnd_number: the number it starts from, in the draw before
--   lnd_trail_start: the number its path began at, as many arrows ago as the setting averages; none when TOGETHER
--   lnd_across_sum: its arrows added up, in boxes across; the average is this over the setting's divisor
--   lnd_down_sum: the same, in boxes down
--   lnd_goal_across: its goal after the edge rule, across, in units of 1 over twice the divisor, so that it is exact
--   lnd_goal_down: the same, down
--   lnd_wanted: the box the goal rounds to; none if that box is empty
--   lnd_given: the box given once the seven were settled together. These seven are the forecast, TOP
CREATE TABLE landing (
    lnd_cmb_id INTEGER NOT NULL REFERENCES combination,
    lnd_target INTEGER NOT NULL REFERENCES draw,
    lnd_number INTEGER NOT NULL,
    lnd_trail_start INTEGER,
    lnd_across_sum INTEGER NOT NULL,
    lnd_down_sum INTEGER NOT NULL,
    lnd_goal_across INTEGER NOT NULL,
    lnd_goal_down INTEGER NOT NULL,
    lnd_wanted INTEGER,
    lnd_given INTEGER NOT NULL,
    PRIMARY KEY (lnd_cmb_id, lnd_target, lnd_number)
) STRICT, WITHOUT ROWID;

-- forecast: a setting's seven for a draw (TOP), and how they did. EVERY SCORE IS TOTALLED FROM HERE, never from landing
--   fct_cmb_id: the setting
--   fct_target: the draw forecast
--   fct_seven: the seven numbers, lowest first, for example 03 04 05 09 25 32 35
--   fct_was_settled: 1 if two positions wanted one box, or one wanted an empty box
--   fct_hits: how many main numbers were right
--   fct_supplementaries: how many supplementaries it had (Oz Lotto)
--   fct_division: the highest division reached, 0 for no prize
--   fct_points: that division's points: the lowest 1, the next 2 and so on, Division 1 double. Points are not money
--   fct_hits_so_far: the setting's hits up to and with this draw
--   fct_points_so_far: the setting's points up to and with this draw
CREATE TABLE forecast (
    fct_cmb_id INTEGER NOT NULL REFERENCES combination,
    fct_target INTEGER NOT NULL REFERENCES draw,
    fct_seven TEXT NOT NULL,
    fct_was_settled INTEGER NOT NULL CHECK (fct_was_settled IN (0, 1)),
    fct_hits INTEGER NOT NULL,
    fct_supplementaries INTEGER NOT NULL,
    fct_division INTEGER NOT NULL,
    fct_points INTEGER NOT NULL,
    fct_hits_so_far INTEGER NOT NULL,
    fct_points_so_far INTEGER NOT NULL,
    PRIMARY KEY (fct_cmb_id, fct_target)
) STRICT, WITHOUT ROWID;
CREATE INDEX forecast_target ON forecast (fct_target, fct_seven);

-- worst: the seven numbers a setting would choose LAST for a draw, by one rule, and how they did. They feed nothing
--   wst_cmb_id: the setting
--   wst_target: the draw forecast
--   wst_rule: COST: what the least total distance would grow by if one of the seven had to have the box, equal costs
--     settled by density. DENSITY: how little the box is crowded by the seven goals
--   wst_seven: the seven numbers, lowest first
--   wst_hits: how many main numbers were among them
--   wst_supplementaries: how many supplementaries were (Oz Lotto)
--   wst_division: the highest division they reach, 0 for none
--   wst_points: that division's points
--   wst_was_equal: 1 if the next number was as good a choice by the rule's own measure
--   wst_by_number: 1 if it still was after density had been asked too, so that the higher number decided
CREATE TABLE worst (
    wst_cmb_id INTEGER NOT NULL REFERENCES combination,
    wst_target INTEGER NOT NULL REFERENCES draw,
    wst_rule TEXT NOT NULL CHECK (wst_rule IN ('COST', 'DENSITY')),
    wst_seven TEXT NOT NULL,
    wst_hits INTEGER NOT NULL,
    wst_supplementaries INTEGER NOT NULL,
    wst_division INTEGER NOT NULL,
    wst_points INTEGER NOT NULL,
    wst_was_equal INTEGER NOT NULL CHECK (wst_was_equal IN (0, 1)),
    wst_by_number INTEGER NOT NULL CHECK (wst_by_number IN (0, 1)),
    PRIMARY KEY (wst_cmb_id, wst_target, wst_rule)
) STRICT, WITHOUT ROWID;

-- next_forecast: the seven a setting gives for the draw after the last one used, which is not drawn yet, so it has no
--     score. It is worked out from the draws used and nothing later
--   nxt_cmb_id: the setting
--   nxt_selection: TOP, its forecast; or COST or DENSITY, its WORST by that rule, if WORST was made
--   nxt_seven: the seven numbers, the lowest first
CREATE TABLE next_forecast (
    nxt_cmb_id INTEGER NOT NULL REFERENCES combination,
    nxt_selection TEXT NOT NULL CHECK (nxt_selection IN ('TOP', 'COST', 'DENSITY')),
    nxt_seven TEXT NOT NULL,
    PRIMARY KEY (nxt_cmb_id, nxt_selection)
) STRICT, WITHOUT ROWID;

-- follower_choice: which setting a make-believe follower took for a draw, by the scores BEFORE that draw alone
--   fol_rule: FOLLOW_HITS, the most hits so far; or FOLLOW_POINTS, the most points so far
--   fol_target: the draw it was taken for
--   fol_cmb_id: the setting taken
--   fol_level_first: how many settings were level on the follower's own score
--   fol_level_second: how many of those were level on the other score too; if more than one, the published order chose
CREATE TABLE follower_choice (
    fol_rule TEXT NOT NULL CHECK (fol_rule IN ('FOLLOW_HITS', 'FOLLOW_POINTS')),
    fol_target INTEGER NOT NULL REFERENCES draw,
    fol_cmb_id INTEGER NOT NULL REFERENCES combination,
    fol_level_first INTEGER NOT NULL,
    fol_level_second INTEGER NOT NULL,
    PRIMARY KEY (fol_rule, fol_target)
) STRICT, WITHOUT ROWID;

-- place: how often this history's positions fell in a box, or in a kind of box, at one stage
--   plc_lay_id: the matrix
--   plc_cmb_id: the setting; -1 for the stages FROM and NEXT, which are the same for every setting of a matrix
--   plc_stage: FROM the numbers forecast from; NEXT the numbers drawn next; WANTED the box the goal rounded to; GIVEN
--     the box given; HIT given and drawn; RAW goals that passed a side, before the edge rule
--   plc_place: a number; EMPTY, a box that holds none; a kind of box, INSIDE, EDGE, CORNER, END or BESIDE_EMPTY, given
--     only where the matrix has such boxes; or a side passed, LEFT, RIGHT, TOP, BOTTOM, ANY (counted once, though a
--     corner passes two) or SEAM (exactly on the outer edge)
--   plc_boxes: how many boxes of the matrix that place has; none for EMPTY and for the sides
--   plc_times: how often
--   plc_usual: the average over the invented fair histories. They were counted to draw 1597 (Powerball) or 1714 (Oz
--     Lotto); in a run past that it is carried on by the number of draws forecast
--   plc_spread: their standard deviation, a measure of how far they lie from the usual; not a chance. In a run past
--     those draws it is carried on by the square root of the number of draws forecast, which is close and not exact
CREATE TABLE place (
    plc_lay_id TEXT NOT NULL REFERENCES layout,
    plc_cmb_id INTEGER NOT NULL,
    plc_stage TEXT NOT NULL,
    plc_place TEXT NOT NULL,
    plc_boxes INTEGER,
    plc_times INTEGER NOT NULL,
    plc_usual REAL NOT NULL,
    plc_spread REAL NOT NULL,
    PRIMARY KEY (plc_lay_id, plc_cmb_id, plc_stage, plc_place)
) STRICT, WITHOUT ROWID;

-- luck: what the invented fair histories gave, over as many draws as this run has: for each total, in how many of them
--     it had each value. All 9999 histories, or the first 999 for WORST. (What each history gave by itself, over the
--     draws there were when the study was approved, is in the file chance_<GAME>.csv beside the programs.)
--   luk_total: the total. best_ and lowest_: the most and the fewest any setting ended with, hits or points (BEST and
--     LOWEST). follow_hits_ and follow_points_: what the follower of the most hits, or of the most points, earned.
--     last_: the draw before, simply repeated, over every draw forecast; last_followed_: over the followers' draws
--     alone. followers_same_combination and followers_same_seven: on how many draws the two followers took the same
--     setting, or held the same seven. worst_<rule>_<score>_low and _high: the fewest and the most of any setting's
--     WORST by a rule
--   luk_value: a value of it
--   luk_times: how many of the invented histories had that value
CREATE TABLE luck (
    luk_total TEXT NOT NULL,
    luk_value INTEGER NOT NULL,
    luk_times INTEGER NOT NULL CHECK (luk_times > 0),
    PRIMARY KEY (luk_total, luk_value)
) STRICT, WITHOUT ROWID;

-- beside_luck: one of this history's totals laid beside the invented ones
--   bes_total: the total, named as in the table luck
--   bes_value: what this history gave
--   bes_side: HIGH if a high value is the remarkable one, LOW if a low one is
--   bes_is_main: 1 for the one main question, the most hits of any setting. All else is second and raises no claim
--   bes_usual: the middle value of the invented histories
--   bes_cutoff: the nearest value that luck reaches no more than 1 time in 20; none if there is no such value
--   bes_as_extreme: how many invented histories did as well (HIGH) or as badly (LOW)
--   bes_histories: how many invented histories there are of it: 9999, or 999 for WORST
--   bes_chance: (1 + bes_as_extreme) / (1 + bes_histories)
--   bes_uncertainty: the standard error of that chance, the histories being a sample
CREATE TABLE beside_luck (
    bes_total TEXT NOT NULL PRIMARY KEY,
    bes_value INTEGER NOT NULL,
    bes_side TEXT NOT NULL CHECK (bes_side IN ('HIGH', 'LOW')),
    bes_is_main INTEGER NOT NULL CHECK (bes_is_main IN (0, 1)),
    bes_usual REAL NOT NULL,
    bes_cutoff INTEGER,
    bes_as_extreme INTEGER NOT NULL,
    bes_histories INTEGER NOT NULL,
    bes_chance REAL NOT NULL,
    bes_uncertainty REAL NOT NULL
) STRICT, WITHOUT ROWID;

-- centre_look: does one movement of a matrix's centre agree with the next? A description, not a test
--   clk_lay_id: the matrix
--   clk_direction: ACROSS or DOWN; a direction in which the matrix is one box long is left out
--   clk_figure: the sum of (each movement x the next) over the sum of (each movement squared). Under chance it is near
--     -1/2, because a centre that went far one way comes back; nearer 0 or above it, movements would carry on
--   clk_shuffled_usual: the middle value of the same draws in shuffled orders
--   clk_shuffled_low: the value that 1 shuffled order in 40 lies at or below
--   clk_shuffled_high: the value that 1 shuffled order in 40 lies at or above
--   clk_orders: how many shuffled orders
CREATE TABLE centre_look (
    clk_lay_id TEXT NOT NULL REFERENCES layout,
    clk_direction TEXT NOT NULL CHECK (clk_direction IN ('ACROSS', 'DOWN')),
    clk_figure REAL,
    clk_shuffled_usual REAL,
    clk_shuffled_low REAL,
    clk_shuffled_high REAL,
    clk_orders INTEGER NOT NULL,
    PRIMARY KEY (clk_lay_id, clk_direction)
) STRICT, WITHOUT ROWID;

-- dictionary: what a table, a view or one of its columns means
--   dic_object: the table or view
--   dic_column: the column, or an empty text for the table or view itself: what one row is
--   dic_place: the column's place, from 1; 0 for the table or view itself
--   dic_means: what it means
CREATE TABLE dictionary (
    dic_object TEXT NOT NULL,
    dic_column TEXT NOT NULL,
    dic_place INTEGER NOT NULL,
    dic_means TEXT NOT NULL,
    PRIMARY KEY (dic_object, dic_column)
) STRICT, WITHOUT ROWID;

-- v_landing: one of the seven positions of a forecast, stage by stage, in boxes. Seven rows a forecast, so do not
--   total scores from it
--   cmb_key: the setting
--   cmb_motion: APART or TOGETHER
--   lnd_target: the draw forecast
--   lnd_number: the number it starts from
--   lnd_trail_start: the number its path began at
--   at_col: the column it starts from
--   at_row: the row it starts from
--   average_across: its average arrow, across
--   average_down: its average arrow, down
--   average_forward: its average arrow, forward in draws: always 1
--   raw_col: its goal's column, before the edge rule
--   raw_row: its goal's row, before the edge rule
--   goal_col: its goal's column, after the edge rule
--   goal_row: its goal's row, after the edge rule
--   lnd_wanted: the box the goal rounds to; none if empty
--   lnd_given: the box given
--   was_moved: 1 if the box given is not the box wanted
--   goal_to_given: how far the goal is from the middle of the box given, in boxes
--   from_kind: the kind of box it starts from
--   given_kind: the kind of box given
--   was_drawn: 1 if the box given was drawn
CREATE VIEW v_landing AS
SELECT cmb_key, cmb_motion, lnd_target, lnd_number, lnd_trail_start, h.box_col AS at_col, h.box_row AS at_row,
    1.0 * lnd_across_sum / cmb_divisor AS average_across, 1.0 * lnd_down_sum / cmb_divisor AS average_down,
    1 AS average_forward, h.box_col + 1.0 * lnd_across_sum / cmb_divisor AS raw_col,
    h.box_row + 1.0 * lnd_down_sum / cmb_divisor AS raw_row, lnd_goal_across / (2.0 * cmb_divisor) AS goal_col,
    lnd_goal_down / (2.0 * cmb_divisor) AS goal_row, lnd_wanted, lnd_given,
    coalesce(lnd_wanted <> lnd_given, 1) AS was_moved,
    sqrt(pow(lnd_goal_across / (2.0 * cmb_divisor) - g.box_col, 2)
         + pow(lnd_goal_down / (2.0 * cmb_divisor) - g.box_row, 2)) AS goal_to_given,
    h.box_kind AS from_kind, g.box_kind AS given_kind,
    EXISTS (SELECT 1 FROM drawn WHERE dwn_drw_number = lnd_target AND dwn_number = lnd_given) AS was_drawn
FROM landing JOIN combination ON cmb_id = lnd_cmb_id
    JOIN box h ON h.box_lay_id = cmb_lay_id AND h.box_number = lnd_number
    JOIN box g ON g.box_lay_id = cmb_lay_id AND g.box_number = lnd_given;

-- v_crossing: a position whose goal passed a side of the matrix before the edge rule: which side, and how far past
--   cmb_key: the setting
--   lnd_target: the draw forecast
--   lnd_number: the number it starts from
--   raw_col: its goal's column, before the edge rule
--   raw_row: its goal's row, before the edge rule
--   past_left: how far past the left side, in boxes; none if it did not pass it; 0 exactly on the outer edge
--   past_right: the same, the right side
--   past_top: the same, the top
--   past_bottom: the same, the bottom
--   lnd_wanted: the box it then wanted, after the edge rule
--   lnd_given: the box given
CREATE VIEW v_crossing AS
SELECT cmb_key, lnd_target, lnd_number, raw_col, raw_row, CASE WHEN left_by >= 0 THEN left_by END AS past_left,
    CASE WHEN right_by >= 0 THEN right_by END AS past_right, CASE WHEN top_by >= 0 THEN top_by END AS past_top,
    CASE WHEN bottom_by >= 0 THEN bottom_by END AS past_bottom, lnd_wanted, lnd_given
FROM (SELECT cmb_key, lnd_target, lnd_number, lnd_wanted, lnd_given,
          box_col + 1.0 * lnd_across_sum / cmb_divisor AS raw_col,
          box_row + 1.0 * lnd_down_sum / cmb_divisor AS raw_row,
          -(2 * (box_col * cmb_divisor + lnd_across_sum) + cmb_divisor) / (2.0 * cmb_divisor) AS left_by,
          (2 * (box_col * cmb_divisor + lnd_across_sum) - (2 * lay_cols - 1) * cmb_divisor) / (2.0 * cmb_divisor)
              AS right_by,
          -(2 * (box_row * cmb_divisor + lnd_down_sum) + cmb_divisor) / (2.0 * cmb_divisor) AS top_by,
          (2 * (box_row * cmb_divisor + lnd_down_sum) - (2 * lay_rows - 1) * cmb_divisor) / (2.0 * cmb_divisor)
              AS bottom_by
      FROM landing JOIN combination ON cmb_id = lnd_cmb_id JOIN layout ON lay_id = cmb_lay_id
          JOIN box ON box_lay_id = cmb_lay_id AND box_number = lnd_number)
WHERE left_by >= 0 OR right_by >= 0 OR top_by >= 0 OR bottom_by >= 0;

-- v_trail: one step back of one position's path, for the settings that move APART. A link that is missing shows as NULL
--   cmb_key: the setting
--   lnd_target: the draw forecast
--   lnd_number: the number the position starts from
--   step_back: 1 for the latest arrow, 2 for the one before it, up to the arrows averaged
--   arrow_ends_at_draw: the draw this arrow ends at
--   from_number: the number it comes from, in the draw before that
--   to_number: the number it ends at
--   had_equal: 1 if another pairing of those two draws was as good
CREATE VIEW v_trail AS
WITH steps (n) AS (VALUES (1), (2), (3), (4), (5))
SELECT cmb_key, lnd_target, lnd_number, n AS step_back, lnd_target - n AS arrow_ends_at_draw,
    CASE n WHEN 1 THEN a.lnk_companion WHEN 2 THEN b.lnk_companion WHEN 3 THEN c.lnk_companion
        WHEN 4 THEN d.lnk_companion ELSE e.lnk_companion END AS from_number,
    CASE n WHEN 1 THEN lnd_number WHEN 2 THEN a.lnk_companion WHEN 3 THEN b.lnk_companion
        WHEN 4 THEN c.lnk_companion ELSE d.lnk_companion END AS to_number,
    CASE n WHEN 1 THEN a.lnk_had_equal WHEN 2 THEN b.lnk_had_equal WHEN 3 THEN c.lnk_had_equal
        WHEN 4 THEN d.lnk_had_equal ELSE e.lnk_had_equal END AS had_equal
FROM landing JOIN combination ON cmb_id = lnd_cmb_id AND cmb_motion = 'APART' JOIN steps ON n <= cmb_arrows
    LEFT JOIN link a ON a.lnk_lay_id = cmb_lay_id AND a.lnk_pairing = cmb_pairing
        AND a.lnk_drw_number = lnd_target - 1 AND a.lnk_number = lnd_number
    LEFT JOIN link b ON n >= 2 AND b.lnk_lay_id = cmb_lay_id AND b.lnk_pairing = cmb_pairing
        AND b.lnk_drw_number = lnd_target - 2 AND b.lnk_number = a.lnk_companion
    LEFT JOIN link c ON n >= 3 AND c.lnk_lay_id = cmb_lay_id AND c.lnk_pairing = cmb_pairing
        AND c.lnk_drw_number = lnd_target - 3 AND c.lnk_number = b.lnk_companion
    LEFT JOIN link d ON n >= 4 AND d.lnk_lay_id = cmb_lay_id AND d.lnk_pairing = cmb_pairing
        AND d.lnk_drw_number = lnd_target - 4 AND d.lnk_number = c.lnk_companion
    LEFT JOIN link e ON n >= 5 AND e.lnk_lay_id = cmb_lay_id AND e.lnk_pairing = cmb_pairing
        AND e.lnk_drw_number = lnd_target - 5 AND e.lnk_number = d.lnk_companion;

-- v_arrow: one arrow: a number's movement from its companion in the draw before, for a matrix and a pairing, measured
--   lnk_lay_id: the matrix
--   lnk_pairing: the pairing
--   lnk_drw_number: the draw it ends at
--   from_number: the number it comes from
--   to_number: the number it ends at
--   across: boxes across, to the right
--   down: boxes down
--   distance: its length in boxes, across and down together
--   length_3d: its length with its one draw forward too
--   direction: its direction in degrees: 0 to the right, 90 down, 180 or -180 to the left, -90 up; NULL if it stood
--     still
--   turned: how far that is from the direction of the arrow before it on the same path, in degrees from -180 to 180,
--     a turn towards the clock's way above 0; NULL if either stood still, or there is none before
CREATE VIEW v_arrow AS
WITH arrow AS (
    SELECT lnk_lay_id, lnk_pairing, lnk_drw_number, lnk_companion, lnk_number, n.box_col - b.box_col AS across,
        n.box_row - b.box_row AS down
    FROM link JOIN box n ON n.box_lay_id = lnk_lay_id AND n.box_number = lnk_number
        JOIN box b ON b.box_lay_id = lnk_lay_id AND b.box_number = lnk_companion)
SELECT lnk_lay_id, lnk_pairing, lnk_drw_number, a.lnk_companion AS from_number, lnk_number AS to_number, a.across,
    a.down,
    sqrt(a.across * a.across + a.down * a.down) AS distance,
    sqrt(a.across * a.across + a.down * a.down + 1) AS length_3d,
    CASE WHEN a.across <> 0 OR a.down <> 0 THEN degrees(atan2(a.down, a.across)) END AS direction,
    (SELECT CASE WHEN (a.across <> 0 OR a.down <> 0) AND (e.box_col <> f.box_col OR e.box_row <> f.box_row)
        THEN degrees(atan2((e.box_col - f.box_col) * a.down - (e.box_row - f.box_row) * a.across,
                           (e.box_col - f.box_col) * a.across + (e.box_row - f.box_row) * a.down)) END
     FROM link p JOIN box e ON e.box_lay_id = p.lnk_lay_id AND e.box_number = p.lnk_number
         JOIN box f ON f.box_lay_id = p.lnk_lay_id AND f.box_number = p.lnk_companion
     WHERE p.lnk_lay_id = a.lnk_lay_id AND p.lnk_pairing = a.lnk_pairing AND p.lnk_drw_number = a.lnk_drw_number - 1
         AND p.lnk_number = a.lnk_companion) AS turned
FROM arrow a;

-- v_average_arrow: the average arrow of one of the seven positions of a forecast, measured
--   cmb_key: the setting
--   lnd_target: the draw forecast
--   lnd_number: the number it starts from
--   average_across: boxes across, to the right
--   average_down: boxes down
--   distance: its length in boxes, across and down together
--   length_3d: its length with its one draw forward too
--   direction: its direction in degrees, as in v_arrow; NULL if it is still
--   from_side_before: how many boxes from the nearest side it starts
--   from_side_after: how many boxes from the nearest side the box given is
CREATE VIEW v_average_arrow AS
SELECT cmb_key, lnd_target, lnd_number, 1.0 * lnd_across_sum / cmb_divisor AS average_across,
    1.0 * lnd_down_sum / cmb_divisor AS average_down,
    sqrt(1.0 * lnd_across_sum * lnd_across_sum + lnd_down_sum * lnd_down_sum) / cmb_divisor AS distance,
    sqrt((1.0 * lnd_across_sum * lnd_across_sum + lnd_down_sum * lnd_down_sum) / (cmb_divisor * cmb_divisor) + 1)
        AS length_3d,
    CASE WHEN lnd_across_sum <> 0 OR lnd_down_sum <> 0 THEN degrees(atan2(lnd_down_sum, lnd_across_sum)) END
        AS direction,
    h.box_from_side AS from_side_before, g.box_from_side AS from_side_after
FROM landing JOIN combination ON cmb_id = lnd_cmb_id
    JOIN box h ON h.box_lay_id = cmb_lay_id AND h.box_number = lnd_number
    JOIN box g ON g.box_lay_id = cmb_lay_id AND g.box_number = lnd_given;

-- v_centre_step: one movement of the centre of a draw's seven boxes, from the draw before
--   lay_id: the matrix
--   drw_number: the draw it ends at
--   centre_col: the centre's column at that draw
--   centre_row: the centre's row at that draw
--   moved_across: how far it moved across since the draw before
--   moved_down: how far it moved down
CREATE VIEW v_centre_step AS
SELECT n.cen_lay_id AS lay_id, n.cen_drw_number AS drw_number, n.cen_col_sum / 7.0 AS centre_col,
    n.cen_row_sum / 7.0 AS centre_row, (n.cen_col_sum - b.cen_col_sum) / 7.0 AS moved_across,
    (n.cen_row_sum - b.cen_row_sum) / 7.0 AS moved_down
FROM centre n JOIN centre b ON b.cen_lay_id = n.cen_lay_id AND b.cen_drw_number = n.cen_drw_number - 1;

-- v_forecast: a forecast beside what was drawn, and beside the last draw simply repeated
--   cmb_key: the setting
--   fct_target: the draw forecast
--   fct_seven: the seven forecast
--   drawn_seven: the seven drawn
--   last_seven: the seven of the draw before
--   repeats_last: 1 if the forecast is just the draw before again
--   fct_hits: main numbers right
--   fct_supplementaries: supplementaries it had
--   fct_division: the highest division reached
--   fct_points: its points
--   last_hits: what the draw before, repeated, would have had right
CREATE VIEW v_forecast AS
WITH sevens (drw, seven) AS (SELECT dwn_drw_number, group_concat(printf('%02d', dwn_number), ' ' ORDER BY dwn_number)
                             FROM drawn GROUP BY dwn_drw_number)
SELECT cmb_key, fct_target, fct_seven, n.seven AS drawn_seven, b.seven AS last_seven,
    fct_seven = b.seven AS repeats_last, fct_hits, fct_supplementaries, fct_division, fct_points,
    (SELECT count(*) FROM drawn x JOIN drawn y ON y.dwn_number = x.dwn_number AND y.dwn_drw_number = fct_target
     WHERE x.dwn_drw_number = fct_target - 1) AS last_hits
FROM forecast JOIN combination ON cmb_id = fct_cmb_id JOIN sevens n ON n.drw = fct_target
    JOIN sevens b ON b.drw = fct_target - 1;

-- v_scoreboard: a setting after a draw: its totals so far and its places; those level share a place
--   fct_target: the draw just scored
--   cmb_key: the setting
--   fct_hits_so_far: its hits up to and with that draw
--   fct_points_so_far: its points up to and with that draw
--   place_by_hits: its place by hits, 1 for the most
--   place_by_points: its place by points, 1 for the most
CREATE VIEW v_scoreboard AS
SELECT fct_target, cmb_key, fct_hits_so_far, fct_points_so_far,
    rank() OVER (PARTITION BY fct_target ORDER BY fct_hits_so_far DESC) AS place_by_hits,
    rank() OVER (PARTITION BY fct_target ORDER BY fct_points_so_far DESC) AS place_by_points
FROM forecast JOIN combination ON cmb_id = fct_cmb_id;

-- v_follower: a follower at a draw: what it knew, whom it followed and why, and what it earned on that one draw
--   fol_rule: FOLLOW_HITS or FOLLOW_POINTS
--   fol_target: the draw it chose for
--   known_up_to_draw: the last draw it had seen
--   followed: the setting it followed
--   its_hits_before: that setting's hits up to the draw before
--   its_points_before: that setting's points up to the draw before
--   settled_by: how it was chosen: LED ALONE, THE OTHER SCORE, or THE PUBLISHED ORDER
--   fol_level_first: how many were level on the follower's own score
--   fol_level_second: how many of those were level on both
--   seven_followed: the seven numbers it then held
--   hits_earned: the main numbers right on that draw
--   division_earned: the highest division reached on that draw, 0 for none
--   points_earned: the points earned on that draw
--   hits_earned_so_far: what it had earned since it began, hits
--   points_earned_so_far: what it had earned since it began, points
CREATE VIEW v_follower AS
SELECT fol_rule, fol_target, fol_target - 1 AS known_up_to_draw, cmb_key AS followed,
    p.fct_hits_so_far AS its_hits_before, p.fct_points_so_far AS its_points_before,
    CASE WHEN fol_level_first = 1 THEN 'LED ALONE' WHEN fol_level_second = 1 THEN 'THE OTHER SCORE'
        ELSE 'THE PUBLISHED ORDER' END AS settled_by, fol_level_first, fol_level_second, f.fct_seven AS seven_followed,
    f.fct_hits AS hits_earned, f.fct_division AS division_earned, f.fct_points AS points_earned,
    sum(f.fct_hits) OVER so_far AS hits_earned_so_far, sum(f.fct_points) OVER so_far AS points_earned_so_far
FROM follower_choice JOIN combination ON cmb_id = fol_cmb_id
    JOIN forecast f ON f.fct_cmb_id = fol_cmb_id AND f.fct_target = fol_target
    JOIN forecast p ON p.fct_cmb_id = fol_cmb_id AND p.fct_target = fol_target - 1
WINDOW so_far AS (PARTITION BY fol_rule ORDER BY fol_target);

-- v_two_edges: a draw on which the two edge rules, all else the same, gave different sevens
--   cmb_lay_id: the matrix
--   cmb_pairing: the pairing, or TOGETHER
--   cmb_arrows: the arrows averaged
--   fct_target: the draw forecast
--   comes_back_seven: the seven when a goal comes back on the other side
--   stops_seven: the seven when a goal stops at the edge
--   comes_back_hits: the first one's hits
--   stops_hits: the second one's hits
CREATE VIEW v_two_edges AS
SELECT a.cmb_lay_id, a.cmb_pairing, a.cmb_arrows, x.fct_target, x.fct_seven AS comes_back_seven,
    y.fct_seven AS stops_seven, x.fct_hits AS comes_back_hits, y.fct_hits AS stops_hits
FROM combination a JOIN combination b ON b.cmb_id = a.cmb_id + 1 JOIN forecast x ON x.fct_cmb_id = a.cmb_id
    JOIN forecast y ON y.fct_cmb_id = b.cmb_id AND y.fct_target = x.fct_target
WHERE a.cmb_edge = 'COMES_BACK' AND x.fct_seven <> y.fct_seven;

-- v_same_seven: a draw and a seven that more than one setting gave for it
--   fct_target: the draw forecast
--   fct_seven: the seven
--   settings: how many settings gave it
--   fct_hits: its hits
--   which: the settings, in the published order
CREATE VIEW v_same_seven AS
SELECT fct_target, fct_seven, count(*) AS settings, min(fct_hits) AS fct_hits,
    group_concat(cmb_key, ', ' ORDER BY cmb_id) AS which
FROM forecast JOIN combination ON cmb_id = fct_cmb_id GROUP BY fct_target, fct_seven HAVING count(*) > 1;

-- v_top_and_worst: a setting and a draw: its seven, and the seven it would choose last by each rule, side by side
--   cmb_key: the setting
--   fct_target: the draw forecast
--   top_seven: the forecast
--   top_hits: its hits
--   top_points: its points
--   worst_by_cost: the last seven by cost; NULL if WORST was not made
--   worst_by_cost_hits: their hits
--   worst_by_cost_points: their points
--   worst_by_density: the last seven by density
--   worst_by_density_hits: their hits
--   worst_by_density_points: their points
CREATE VIEW v_top_and_worst AS
SELECT cmb_key, fct_target, fct_seven AS top_seven, fct_hits AS top_hits, fct_points AS top_points,
    c.wst_seven AS worst_by_cost, c.wst_hits AS worst_by_cost_hits, c.wst_points AS worst_by_cost_points,
    d.wst_seven AS worst_by_density, d.wst_hits AS worst_by_density_hits, d.wst_points AS worst_by_density_points
FROM forecast JOIN combination ON cmb_id = fct_cmb_id
    LEFT JOIN worst c ON c.wst_cmb_id = fct_cmb_id AND c.wst_target = fct_target AND c.wst_rule = 'COST'
    LEFT JOIN worst d ON d.wst_cmb_id = fct_cmb_id AND d.wst_target = fct_target AND d.wst_rule = 'DENSITY';

-- v_where: a setting and a kind of box: how often it was given, beside its fair share and beside luck
--   cmb_key: the setting
--   kind: INSIDE, EDGE, CORNER, END or BESIDE_EMPTY
--   boxes: how many boxes of the matrix are of that kind
--   times_given: how often the forecasts fell there
--   share_of_fair: that over an even share: 1 is even, above 1 is drawn to such boxes
--   luck_share_of_fair: the same, on average over the invented fair histories: what the calculation itself does
--   spreads_from_luck: how many of luck's spreads the times lie from luck's usual
--   times_hit: how many of those were then drawn
--   times_drawn_there: how many numbers were drawn there in all, forecast or not
CREATE VIEW v_where AS
SELECT cmb_key, g.plc_place AS kind, g.plc_boxes AS boxes, g.plc_times AS times_given,
    1.0 * g.plc_times * numbers / (positions * g.plc_boxes) AS share_of_fair,
    g.plc_usual * numbers / (positions * g.plc_boxes) AS luck_share_of_fair,
    CASE WHEN g.plc_spread > 0 THEN (g.plc_times - g.plc_usual) / g.plc_spread END AS spreads_from_luck,
    h.plc_times AS times_hit, n.plc_times AS times_drawn_there
FROM place g JOIN combination ON cmb_id = g.plc_cmb_id
    JOIN place h ON h.plc_lay_id = g.plc_lay_id AND h.plc_cmb_id = g.plc_cmb_id AND h.plc_stage = 'HIT'
        AND h.plc_place = g.plc_place
    JOIN place n ON n.plc_lay_id = g.plc_lay_id AND n.plc_cmb_id = -1 AND n.plc_stage = 'NEXT'
        AND n.plc_place = g.plc_place
    JOIN (SELECT 7 * count(*) AS positions FROM draw WHERE drw_is_target = 1)
    JOIN (SELECT count(*) AS numbers FROM box GROUP BY box_lay_id LIMIT 1)
WHERE g.plc_stage = 'GIVEN' AND g.plc_place IN ('INSIDE', 'EDGE', 'CORNER', 'END', 'BESIDE_EMPTY');

-- v_final: a setting at the end
--   cmb_key: the setting
--   cmb_motion: APART or TOGETHER
--   cmb_lay_id: the matrix
--   cmb_pairing: the pairing, or TOGETHER
--   cmb_arrows: the arrows averaged
--   cmb_edge: the edge rule
--   hits: all its hits
--   points: all its points
--   prizes: how many draws reached a division
--   by_division: how many reached each, Division 1 first: 8x42 9x101 is Division 8 at 42 draws and Division 9 at 101
--   place_by_hits: its place by hits; those level share one
--   place_by_points: its place by points
CREATE VIEW v_final AS
SELECT cmb_key, cmb_motion, cmb_lay_id, cmb_pairing, cmb_arrows, cmb_edge, hits, points, prizes,
    (SELECT group_concat(fct_division || 'x' || times, ' ' ORDER BY fct_division)
     FROM (SELECT fct_division, count(*) AS times FROM forecast WHERE fct_cmb_id = cmb_id AND fct_division > 0
           GROUP BY fct_division)) AS by_division,
    rank() OVER (ORDER BY hits DESC) AS place_by_hits, rank() OVER (ORDER BY points DESC) AS place_by_points
FROM combination JOIN (SELECT fct_cmb_id, sum(fct_hits) AS hits, sum(fct_points) AS points,
                           sum(fct_division > 0) AS prizes FROM forecast GROUP BY fct_cmb_id) ON fct_cmb_id = cmb_id;

-- v_ranking: a setting's TOP or one of its WORSTs at the end, each an entry of its own, ranked with all the others; and
--     what it gives for the next draw. Those with the same total share a place
--   cmb_id: the setting's number, its place in the published order
--   cmb_key: the setting
--   selection: TOP; or COST or DENSITY, WORST by that rule
--   points: its prize points over all the draws
--   hits: its main numbers right over all the draws
--   by_division: how many of its draws reached each division, as in v_final; - for none
--   place_by_points: its place among all the entries by points
--   place_by_hits: its place among all the entries by hits
--   next_draw: the draw after the last one used, not drawn yet
--   next_seven: the seven it gives for that draw, the lowest first
CREATE VIEW v_ranking AS
WITH entry (id, kind, hits, points) AS (
        SELECT fct_cmb_id, 'TOP', sum(fct_hits), sum(fct_points) FROM forecast GROUP BY fct_cmb_id
        UNION ALL SELECT wst_cmb_id, wst_rule, sum(wst_hits), sum(wst_points) FROM worst GROUP BY wst_cmb_id, wst_rule),
    reached (rch_id, rch_kind, division, times) AS (
        SELECT fct_cmb_id, 'TOP', fct_division, count(*) FROM forecast WHERE fct_division > 0 GROUP BY 1, 3
        UNION ALL SELECT wst_cmb_id, wst_rule, wst_division, count(*) FROM worst WHERE wst_division > 0
                  GROUP BY 1, 2, 3),
    won (won_id, won_kind, won_words) AS (
        SELECT rch_id, rch_kind, group_concat(division || 'x' || times, ' ' ORDER BY division) FROM reached
        GROUP BY 1, 2)
SELECT cmb_id, cmb_key, kind AS selection, points, hits, ifnull(won_words, '-') AS by_division,
    rank() OVER (ORDER BY points DESC) AS place_by_points, rank() OVER (ORDER BY hits DESC) AS place_by_hits,
    (SELECT run_last_draw + 1 FROM run) AS next_draw, nxt_seven AS next_seven
FROM entry JOIN combination ON cmb_id = id LEFT JOIN won ON won_id = id AND won_kind = kind
    LEFT JOIN next_forecast ON nxt_cmb_id = id AND nxt_selection = kind;
