-- Average vectors: a TRIAL of the companion database of proposal v0.3, section 4, to measure its size and its queries.
-- One database for each game. INVENTED draws only. Not the final definition. Each table and view says what ONE ROW is.
CREATE TABLE run (                      -- run: one row: what this database was made from, and by which rules
    run_game TEXT NOT NULL, run_source TEXT NOT NULL, run_first_draw INTEGER NOT NULL, run_last_draw INTEGER NOT NULL,
    run_first_target INTEGER NOT NULL, run_follow_from INTEGER NOT NULL, run_rules TEXT NOT NULL, run_made TEXT NOT NULL) STRICT;
CREATE TABLE layout (                   -- lay: a matrix
    lay_id TEXT NOT NULL PRIMARY KEY, lay_rows INTEGER NOT NULL, lay_cols INTEGER NOT NULL, lay_empty INTEGER NOT NULL,
    lay_also TEXT) STRICT, WITHOUT ROWID;                       -- the same line stood on end: 35x1 for 1x35
CREATE TABLE box (                      -- box: a number's place in a matrix
    box_lay_id TEXT NOT NULL REFERENCES layout, box_number INTEGER NOT NULL, box_col INTEGER NOT NULL, box_row INTEGER NOT NULL,
    box_ends INTEGER NOT NULL,          -- 0 inside, 1 at an end one way, 2 at an end both ways (a side one box long does not count)
    box_from_side INTEGER NOT NULL,     -- boxes from the nearest side
    box_beside_empty INTEGER NOT NULL,  -- 1: an empty box is next to it, across, down or cornerwise
    PRIMARY KEY (box_lay_id, box_number)) STRICT, WITHOUT ROWID;
CREATE TABLE combination (              -- cmb: a way of forecasting, with its settings
    cmb_id INTEGER NOT NULL PRIMARY KEY,                        -- the published order, which settles a follower's last ties
    cmb_key TEXT NOT NULL UNIQUE, cmb_motion TEXT NOT NULL, cmb_lay_id TEXT NOT NULL REFERENCES layout, cmb_pairing TEXT NOT NULL,
    cmb_arrows INTEGER NOT NULL, cmb_edge TEXT NOT NULL) STRICT;
CREATE TABLE draw (                     -- drw: a draw
    drw_number INTEGER NOT NULL PRIMARY KEY, drw_place INTEGER NOT NULL, drw_is_target INTEGER NOT NULL) STRICT;
CREATE TABLE drawn (                    -- dwn: a main number of a draw, in the order published
    dwn_drw_number INTEGER NOT NULL REFERENCES draw, dwn_number INTEGER NOT NULL, dwn_order INTEGER NOT NULL,
    PRIMARY KEY (dwn_drw_number, dwn_number)) STRICT, WITHOUT ROWID;
CREATE TABLE scoring_only (             -- sco: a supplementary: used to score, NEVER to forecast or to pair
    sco_drw_number INTEGER NOT NULL REFERENCES draw, sco_number INTEGER NOT NULL, PRIMARY KEY (sco_drw_number, sco_number)) STRICT, WITHOUT ROWID;
CREATE TABLE link (                     -- lnk: a number of a draw, and its companion in the draw before, for a matrix and a pairing
    lnk_lay_id TEXT NOT NULL, lnk_pairing TEXT NOT NULL, lnk_drw_number INTEGER NOT NULL, lnk_number INTEGER NOT NULL,
    lnk_companion INTEGER NOT NULL, lnk_had_equal INTEGER NOT NULL,     -- 1: another pairing of these two draws was as good
    PRIMARY KEY (lnk_lay_id, lnk_pairing, lnk_drw_number, lnk_number)) STRICT, WITHOUT ROWID;
CREATE TABLE landing (                  -- lnd: one of the seven positions of a forecast, from the number it starts at to the box it is given
    lnd_cmb_id INTEGER NOT NULL REFERENCES combination, lnd_target INTEGER NOT NULL, lnd_number INTEGER NOT NULL,
    lnd_trail_start INTEGER,            -- the number its trail began at, that many arrows ago; none when all move together
    lnd_across_sum INTEGER NOT NULL, lnd_down_sum INTEGER NOT NULL,     -- the arrows added up, exactly; the average is this / divisor
    lnd_goal_col REAL NOT NULL, lnd_goal_row REAL NOT NULL,             -- after the edge rule
    lnd_wanted INTEGER,                 -- the box the goal rounds to; none when that box is empty
    lnd_given INTEGER NOT NULL,         -- the box given, after the seven were settled together
    PRIMARY KEY (lnd_cmb_id, lnd_target, lnd_number)) STRICT, WITHOUT ROWID;
CREATE TABLE forecast (                 -- fct: a combination's seven for a target draw, and how they did
    fct_cmb_id INTEGER NOT NULL REFERENCES combination, fct_target INTEGER NOT NULL, fct_seven TEXT NOT NULL,
    fct_was_settled INTEGER NOT NULL,   -- 1: two wanted one box, or one wanted an empty box
    fct_hits INTEGER NOT NULL, fct_supplementaries INTEGER NOT NULL, fct_division INTEGER NOT NULL, fct_points INTEGER NOT NULL,
    fct_hits_so_far INTEGER NOT NULL, fct_points_so_far INTEGER NOT NULL,       -- after this target
    PRIMARY KEY (fct_cmb_id, fct_target)) STRICT, WITHOUT ROWID;
CREATE INDEX forecast_target ON forecast (fct_target, fct_seven);
CREATE TABLE follower_choice (          -- fol: what a make-believe follower chose for a target draw
    fol_rule TEXT NOT NULL, fol_target INTEGER NOT NULL, fol_cmb_id INTEGER NOT NULL REFERENCES combination,
    fol_level_first INTEGER NOT NULL,   -- how many combinations were level on its first comparison
    fol_level_second INTEGER NOT NULL,  -- how many of those were still level on its second
    PRIMARY KEY (fol_rule, fol_target)) STRICT, WITHOUT ROWID;

CREATE VIEW v_landing AS                -- one row: one of the seven positions of a forecast, stage by stage
SELECT cmb_key, cmb_motion, cmb_lay_id, cmb_pairing, cmb_arrows, cmb_edge, lnd_target, lnd_number, lnd_trail_start, h.box_col AS at_col, h.box_row AS at_row,
    1.0 * lnd_across_sum / (cmb_arrows * CASE cmb_motion WHEN 'TOGETHER' THEN 7 ELSE 1 END) AS average_across,
    1.0 * lnd_down_sum / (cmb_arrows * CASE cmb_motion WHEN 'TOGETHER' THEN 7 ELSE 1 END) AS average_down, 1 AS average_forward,
    h.box_col + 1.0 * lnd_across_sum / (cmb_arrows * CASE cmb_motion WHEN 'TOGETHER' THEN 7 ELSE 1 END) AS raw_col,
    h.box_row + 1.0 * lnd_down_sum / (cmb_arrows * CASE cmb_motion WHEN 'TOGETHER' THEN 7 ELSE 1 END) AS raw_row,
    lnd_goal_col, lnd_goal_row, lnd_wanted, lnd_given, coalesce(lnd_wanted <> lnd_given, 1) AS was_moved,
    sqrt((lnd_goal_col - g.box_col) * (lnd_goal_col - g.box_col) + (lnd_goal_row - g.box_row) * (lnd_goal_row - g.box_row)) AS goal_to_given,
    h.box_ends AS from_ends, g.box_ends AS given_ends, g.box_from_side AS given_from_side,
    EXISTS (SELECT 1 FROM drawn WHERE dwn_drw_number = lnd_target AND dwn_number = lnd_given) AS was_drawn
FROM landing JOIN combination ON cmb_id = lnd_cmb_id JOIN box h ON h.box_lay_id = cmb_lay_id AND h.box_number = lnd_number
    JOIN box g ON g.box_lay_id = cmb_lay_id AND g.box_number = lnd_given;

CREATE VIEW v_crossing AS               -- one row: a position whose average arrow passes a side: which, and how far past
SELECT *, max(-0.5 - raw_col, 0) AS past_left, max(raw_col - lay_cols + 0.5, 0) AS past_right, max(-0.5 - raw_row, 0) AS past_top,
    max(raw_row - lay_rows + 0.5, 0) AS past_bottom
FROM v_landing JOIN layout ON lay_id = cmb_lay_id
WHERE raw_col <= -0.5 OR raw_col >= lay_cols - 0.5 OR raw_row <= -0.5 OR raw_row >= lay_rows - 0.5;

CREATE VIEW v_trail AS                  -- one row: one step back of one position's trail (step 1 is the latest arrow)
WITH RECURSIVE steps (n) AS (VALUES (1), (2), (3), (4), (5))
SELECT cmb_key, lnd_target, lnd_number, n AS step_back, lnd_target - n AS arrow_ends_at_draw,
    CASE n WHEN 1 THEN lnd_number WHEN 2 THEN a.lnk_companion WHEN 3 THEN b.lnk_companion WHEN 4 THEN c.lnk_companion ELSE d.lnk_companion END AS to_number,
    CASE n WHEN 1 THEN a.lnk_companion WHEN 2 THEN b.lnk_companion WHEN 3 THEN c.lnk_companion WHEN 4 THEN d.lnk_companion ELSE e.lnk_companion END AS from_number,
    CASE n WHEN 1 THEN a.lnk_had_equal WHEN 2 THEN b.lnk_had_equal WHEN 3 THEN c.lnk_had_equal WHEN 4 THEN d.lnk_had_equal ELSE e.lnk_had_equal END AS had_equal
FROM landing JOIN combination ON cmb_id = lnd_cmb_id AND cmb_motion = 'APART' JOIN steps ON n <= cmb_arrows
    JOIN link a ON a.lnk_lay_id = cmb_lay_id AND a.lnk_pairing = cmb_pairing AND a.lnk_drw_number = lnd_target - 1 AND a.lnk_number = lnd_number
    JOIN link b ON b.lnk_lay_id = cmb_lay_id AND b.lnk_pairing = cmb_pairing AND b.lnk_drw_number = lnd_target - 2 AND b.lnk_number = a.lnk_companion
    JOIN link c ON c.lnk_lay_id = cmb_lay_id AND c.lnk_pairing = cmb_pairing AND c.lnk_drw_number = lnd_target - 3 AND c.lnk_number = b.lnk_companion
    JOIN link d ON d.lnk_lay_id = cmb_lay_id AND d.lnk_pairing = cmb_pairing AND d.lnk_drw_number = lnd_target - 4 AND d.lnk_number = c.lnk_companion
    JOIN link e ON e.lnk_lay_id = cmb_lay_id AND e.lnk_pairing = cmb_pairing AND e.lnk_drw_number = lnd_target - 5 AND e.lnk_number = d.lnk_companion;

CREATE VIEW v_scoreboard AS             -- one row: a combination after a target draw: totals so far, and its place (equals share a place)
SELECT fct_target, cmb_key, fct_hits_so_far, fct_points_so_far, rank() OVER (PARTITION BY fct_target ORDER BY fct_hits_so_far DESC) AS place_by_hits,
    rank() OVER (PARTITION BY fct_target ORDER BY fct_points_so_far DESC) AS place_by_points
FROM forecast JOIN combination ON cmb_id = fct_cmb_id;

CREATE VIEW v_follower AS               -- one row: a follower at a target draw: who led BEFORE it, how it was settled, what was EARNED
SELECT fol_rule, fol_target, fol_target - 1 AS known_up_to_draw, cmb_key AS followed, p.fct_hits_so_far AS its_hits_before, p.fct_points_so_far AS its_points_before,
    fol_level_first, fol_level_second, CASE WHEN fol_level_first = 1 THEN 'led outright' WHEN fol_level_second = 1 THEN 'level, settled by the other score'
    ELSE 'level on both, first in the published order' END AS settled_by, f.fct_seven AS seven_followed, f.fct_hits AS hits_earned, f.fct_division AS division_earned,
    f.fct_points AS points_earned, sum(f.fct_hits) OVER w AS hits_earned_so_far, sum(f.fct_points) OVER w AS points_earned_so_far
FROM follower_choice JOIN combination ON cmb_id = fol_cmb_id JOIN forecast f ON f.fct_cmb_id = fol_cmb_id AND f.fct_target = fol_target
    JOIN forecast p ON p.fct_cmb_id = fol_cmb_id AND p.fct_target = fol_target - 1 WINDOW w AS (PARTITION BY fol_rule ORDER BY fol_target);

CREATE VIEW v_two_edges AS              -- one row: a target draw on which the two edge rules, all else the same, gave different sevens
SELECT a.cmb_lay_id, a.cmb_pairing, a.cmb_arrows, x.fct_target, x.fct_seven AS comes_back_seven, y.fct_seven AS stops_seven, x.fct_hits AS comes_back_hits, y.fct_hits AS stops_hits
FROM combination a JOIN combination b ON b.cmb_lay_id = a.cmb_lay_id AND b.cmb_pairing = a.cmb_pairing AND b.cmb_arrows = a.cmb_arrows AND b.cmb_edge = 'STOPS'
    JOIN forecast x ON x.fct_cmb_id = a.cmb_id JOIN forecast y ON y.fct_cmb_id = b.cmb_id AND y.fct_target = x.fct_target
WHERE a.cmb_edge = 'COMES_BACK' AND x.fct_seven <> y.fct_seven;

CREATE VIEW v_where AS                  -- one row: a combination and a kind of box: how often it was started from, given, and given and drawn
SELECT cmb_key, cmb_lay_id, cmb_pairing, cmb_arrows, cmb_edge, given_ends, count(*) AS times_given, sum(was_drawn) AS times_drawn,
    (SELECT count(*) FROM box WHERE box_lay_id = cmb_lay_id AND box_ends = given_ends) AS boxes_of_that_kind
FROM v_landing GROUP BY cmb_key, given_ends;
