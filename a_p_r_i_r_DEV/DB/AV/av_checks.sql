-- av_checks.sql: what a finished database of the study AV must satisfy. Each check is one query that returns the rows
-- at fault, and no row when the database is sound. av_database.py asks them all before it gives a database its name;
-- each can be asked of any AV database by itself. The form is that of DB\system\check_<GAME>.sql (db_checks.py).
-- They COUNT as well as compare, so that a row that is missing is found too, and work the scores and the followers'
-- choices out a second time, from the draws and the numbers written, not from what the program kept.
-- What concerns WORST finds nothing to look at where WORST was not made.

-- CHECK the_run_is_the_study
--   Must return no rows. A row says that the run is not the study as fixed: its first draw, first draw forecast, first
--   draw followed, last draw (of REAL draws: the tests run a shorter INVENTED game), or how many combinations it has.
SELECT run_game AS chk_game, run_first_draw AS chk_first, run_first_target AS chk_first_target,
    run_first_followed AS chk_first_followed, run_last_draw AS chk_last,
    (SELECT count(DISTINCT cmb_key) FROM combination) AS chk_settings
FROM run LEFT JOIN (SELECT 'POWERBALL' AS game, 1144 AS first, 1597 AS last, 500 AS settings
                    UNION ALL SELECT 'OZLOTTO', 1474, 1714, 600) ON game = run_game
WHERE run_first_draw IS NOT first OR run_first_target IS NOT first + 6 OR run_first_followed IS NOT first + 56
    OR (run_kind = 'REAL' AND run_last_draw IS NOT last)
    OR (SELECT count(DISTINCT cmb_key) FROM combination) IS NOT settings;

-- CHECK draws_run_unbroken
--   Must return no rows. A row says that the draws are not exactly those from the run's first to its last.
SELECT count(*) AS chk_draws, min(drw_number) AS chk_first, max(drw_number) AS chk_last FROM draw
HAVING count(*) <> (SELECT run_last_draw - run_first_draw + 1 FROM run)
    OR min(drw_number) <> (SELECT run_first_draw FROM run) OR max(drw_number) <> (SELECT run_last_draw FROM run);

-- CHECK targets_begin_where_the_run_says
--   Must return no rows. A row is a draw marked as forecast that should not be, or the other way about.
SELECT drw_number AS chk_draw FROM draw JOIN run WHERE drw_is_target <> (drw_number >= run_first_target);

-- CHECK every_draw_has_seven_mains_in_places_1_to_7
--   Must return no rows. A row is a draw without seven different main numbers in the places 1 to 7.
SELECT drw_number AS chk_draw, count(dwn_number) AS chk_mains
FROM draw LEFT JOIN drawn ON dwn_drw_number = drw_number GROUP BY drw_number
HAVING count(dwn_number) <> 7 OR count(DISTINCT dwn_order) <> 7 OR min(dwn_order) <> 1 OR max(dwn_order) <> 7;

-- CHECK supplementaries_are_whole_and_apart
--   Must return no rows. A row is a draw without its supplementaries (three in Oz Lotto, none in Powerball), or one of
--   whose supplementaries is a main number of the draw.
SELECT drw_number AS chk_draw, count(sco_number) AS chk_supplementaries, count(dwn_number) AS chk_also_main
FROM draw JOIN run LEFT JOIN scoring_only ON sco_drw_number = drw_number
    LEFT JOIN drawn ON dwn_drw_number = drw_number AND dwn_number = sco_number
GROUP BY drw_number
HAVING count(sco_number) <> CASE run_game WHEN 'OZLOTTO' THEN 3 ELSE 0 END OR count(dwn_number) > 0;

-- CHECK every_box_is_in_its_place
--   Must return no rows. A row is a matrix without a box for every number, or a box out of its column or row.
SELECT box_lay_id AS chk_matrix, box_number AS chk_number FROM box JOIN layout ON lay_id = box_lay_id
WHERE box_col <> (box_number - 1) % lay_cols OR box_row <> (box_number - 1) / lay_cols
UNION ALL
SELECT lay_id, count(box_number) FROM layout LEFT JOIN box ON box_lay_id = lay_id GROUP BY lay_id
HAVING count(box_number) <> lay_rows * lay_cols - lay_empty;

-- CHECK every_draw_has_seven_arrows_for_each_matrix_and_pairing
--   Must return no rows. A row is a draw after the first without seven arrows, from seven different numbers.
SELECT lay_id AS chk_matrix, p.column1 AS chk_pairing, drw_number AS chk_draw, count(lnk_number) AS chk_arrows
FROM layout CROSS JOIN (VALUES ('DIST'), ('SQUARES'), ('DRAWN'), ('FAR')) p CROSS JOIN draw
    LEFT JOIN link ON lnk_lay_id = lay_id AND lnk_pairing = p.column1 AND lnk_drw_number = drw_number
WHERE drw_number > (SELECT run_first_draw FROM run) GROUP BY lay_id, p.column1, drw_number
HAVING count(lnk_number) <> 7 OR count(DISTINCT lnk_companion) <> 7;

-- CHECK every_arrow_joins_two_draws_and_repeats_stand_still
--   Must return no rows. A row is an arrow that does not go from a number of the draw before to a number of its draw,
--   or that moves a number drawn in both.
SELECT lnk_lay_id AS chk_matrix, lnk_pairing AS chk_pairing, lnk_drw_number AS chk_draw, lnk_number AS chk_number
FROM link LEFT JOIN drawn n ON n.dwn_drw_number = lnk_drw_number AND n.dwn_number = lnk_number
    LEFT JOIN drawn b ON b.dwn_drw_number = lnk_drw_number - 1 AND b.dwn_number = lnk_companion
    LEFT JOIN drawn s ON s.dwn_drw_number = lnk_drw_number - 1 AND s.dwn_number = lnk_number
WHERE n.dwn_number IS NULL OR b.dwn_number IS NULL OR (s.dwn_number IS NOT NULL AND lnk_companion <> lnk_number);

-- CHECK every_draw_has_its_centre_in_every_matrix
--   Must return no rows. A row is a draw whose centre in a matrix is missing, or is not the middle of its seven boxes.
SELECT lay_id AS chk_matrix, dwn_drw_number AS chk_draw FROM layout JOIN box ON box_lay_id = lay_id
    JOIN drawn ON dwn_number = box_number
    LEFT JOIN centre ON cen_lay_id = lay_id AND cen_drw_number = dwn_drw_number
GROUP BY lay_id, dwn_drw_number
HAVING sum(box_col) IS NOT min(cen_col_sum) OR sum(box_row) IS NOT min(cen_row_sum);

-- CHECK every_forecast_is_there_and_is_its_seven_boxes
--   Must return no rows. A row is a setting and a draw without a forecast, without seven positions in seven different
--   boxes, or whose written seven is not those boxes.
SELECT cmb_key AS chk_setting, drw_number AS chk_target, c.n AS chk_positions
FROM combination CROSS JOIN draw LEFT JOIN forecast ON fct_cmb_id = cmb_id AND fct_target = drw_number
    LEFT JOIN (SELECT lnd_cmb_id AS id, lnd_target AS target, count(*) AS n, count(DISTINCT lnd_given) AS k,
                   group_concat(printf('%02d', lnd_given), ' ' ORDER BY lnd_given) AS seven
               FROM landing GROUP BY lnd_cmb_id, lnd_target) c ON c.id = cmb_id AND c.target = drw_number
WHERE drw_is_target = 1 AND (c.n IS NOT 7 OR c.k <> 7 OR fct_seven IS NOT c.seven);

-- CHECK nothing_is_forecast_outside_the_range
--   Must return no rows. A row is a forecast for a draw that is not one of the draws to forecast.
SELECT fct_cmb_id AS chk_setting, fct_target AS chk_target FROM forecast LEFT JOIN draw ON drw_number = fct_target
WHERE drw_is_target IS NOT 1;

-- CHECK positions_start_from_the_draw_before
--   Must return no rows. A row is a position that starts from a number the draw before did not have.
SELECT lnd_cmb_id AS chk_setting, lnd_target AS chk_target, lnd_number AS chk_number
FROM landing LEFT JOIN drawn ON dwn_drw_number = lnd_target - 1 AND dwn_number = lnd_number WHERE dwn_number IS NULL;

-- CHECK every_path_is_whole
--   Must return no rows. A row is a path with a gap in it, with fewer arrows than its setting averages, or that does
--   not begin at the number its position says it does.
SELECT cmb_key AS chk_setting, t.lnd_target AS chk_target, t.lnd_number AS chk_number, count(from_number) AS chk_arrows
FROM v_trail t JOIN combination USING (cmb_key)
    JOIN landing l ON l.lnd_cmb_id = cmb_id AND l.lnd_target = t.lnd_target AND l.lnd_number = t.lnd_number
GROUP BY cmb_id, t.lnd_target, t.lnd_number
HAVING count(from_number) <> cmb_arrows OR count(to_number) <> cmb_arrows
    OR max(CASE WHEN step_back = cmb_arrows THEN from_number END) IS NOT l.lnd_trail_start;

-- CHECK every_position_that_moves_apart_has_a_path
--   Must return no rows. A row says how many steps of paths there are, and how many there should be: seven positions,
--   for each arrow averaged, at every draw forecast.
SELECT count(*) AS chk_steps, (SELECT 7 * sum(cmb_arrows) FROM combination WHERE cmb_motion = 'APART')
    * (SELECT sum(drw_is_target) FROM draw) AS chk_should_be FROM v_trail
HAVING count(*) <> (SELECT 7 * sum(cmb_arrows) FROM combination WHERE cmb_motion = 'APART')
    * (SELECT sum(drw_is_target) FROM draw);

-- CHECK arrows_add_up
--   Must return no rows. A row is a position whose arrows' sum is not the way from its path's beginning to where it
--   starts; or, when the seven move together, not the way of the centre.
SELECT cmb_key AS chk_setting, lnd_target AS chk_target, lnd_number AS chk_number
FROM landing JOIN combination ON cmb_id = lnd_cmb_id
    LEFT JOIN box n ON n.box_lay_id = cmb_lay_id AND n.box_number = lnd_number
    LEFT JOIN box s ON s.box_lay_id = cmb_lay_id AND s.box_number = lnd_trail_start
    LEFT JOIN centre a ON a.cen_lay_id = cmb_lay_id AND a.cen_drw_number = lnd_target - 1
    LEFT JOIN centre b ON b.cen_lay_id = cmb_lay_id AND b.cen_drw_number = lnd_target - 1 - cmb_arrows
WHERE lnd_across_sum IS NOT CASE cmb_motion WHEN 'APART' THEN n.box_col - s.box_col
                                            ELSE a.cen_col_sum - b.cen_col_sum END
    OR lnd_down_sum IS NOT CASE cmb_motion WHEN 'APART' THEN n.box_row - s.box_row
                                           ELSE a.cen_row_sum - b.cen_row_sum END;

-- CHECK a_goal_is_in_the_box_it_wants
--   Must return no rows. A row is a goal more than half a box from the middle of the box it wants, either way; one that
--   wants, or is given, a number that is not in the matrix; or one said to want an empty box where the matrix has none,
--   or where the goal lies inside a number's box.
SELECT cmb_key AS chk_setting, lnd_target AS chk_target, lnd_number AS chk_number
FROM landing JOIN combination ON cmb_id = lnd_cmb_id JOIN layout ON lay_id = cmb_lay_id
    LEFT JOIN box w ON w.box_lay_id = cmb_lay_id AND w.box_number = lnd_wanted
    LEFT JOIN box g ON g.box_lay_id = cmb_lay_id AND g.box_number = lnd_given
WHERE g.box_number IS NULL OR CASE WHEN lnd_wanted IS NULL
    THEN lay_empty = 0 OR EXISTS (SELECT 1 FROM box b WHERE b.box_lay_id = cmb_lay_id
        AND abs(lnd_goal_across - 2 * cmb_divisor * b.box_col) < cmb_divisor
        AND abs(lnd_goal_down - 2 * cmb_divisor * b.box_row) < cmb_divisor)
    ELSE w.box_number IS NULL OR abs(lnd_goal_across - 2 * cmb_divisor * w.box_col) > cmb_divisor
        OR abs(lnd_goal_down - 2 * cmb_divisor * w.box_row) > cmb_divisor END;

-- CHECK scores_are_those_of_the_draw
--   Must return no rows. A row is a forecast whose hits or supplementaries are not those of the numbers written in it.
SELECT fct_cmb_id AS chk_setting, fct_target AS chk_target, fct_hits AS chk_hits, count(dwn_number) AS chk_found
FROM forecast JOIN (VALUES (1), (4), (7), (10), (13), (16), (19)) p
    LEFT JOIN drawn ON dwn_drw_number = fct_target AND dwn_number = CAST(substr(fct_seven, p.column1, 2) AS INTEGER)
    LEFT JOIN scoring_only ON sco_drw_number = fct_target
        AND sco_number = CAST(substr(fct_seven, p.column1, 2) AS INTEGER)
GROUP BY fct_cmb_id, fct_target
HAVING count(dwn_number) <> fct_hits OR count(sco_number) <> fct_supplementaries;

-- CHECK divisions_and_points_follow_from_the_scores
--   Must return no rows. A row is a score, of a forecast or of a WORST, whose division is not the highest that its hits
--   and supplementaries reach (written out here; the Powerball matched), or whose points are not the owner's for that
--   division: the lowest 1, one more for each above it, Division 1 double.
WITH scored (hits, more, division, points) AS (
        SELECT fct_hits, fct_supplementaries, fct_division, fct_points FROM forecast
        UNION SELECT wst_hits, wst_supplementaries, wst_division, wst_points FROM worst),
    prize (game, won, needs, reached) AS (VALUES
        ('POWERBALL', 7, 0, 1), ('POWERBALL', 6, 0, 3), ('POWERBALL', 5, 0, 5), ('POWERBALL', 4, 0, 6),
        ('POWERBALL', 3, 0, 8), ('POWERBALL', 2, 0, 9), ('OZLOTTO', 7, 0, 1), ('OZLOTTO', 6, 1, 2),
        ('OZLOTTO', 6, 0, 3), ('OZLOTTO', 5, 1, 4), ('OZLOTTO', 5, 0, 5), ('OZLOTTO', 4, 0, 6), ('OZLOTTO', 3, 1, 7))
SELECT hits AS chk_hits, more AS chk_supplementaries, division AS chk_division, points AS chk_points
FROM scored JOIN run
WHERE division IS NOT ifnull((SELECT min(reached) FROM prize WHERE game = run_game AND won = hits AND needs <= more), 0)
    OR points IS NOT CASE division WHEN 0 THEN 0 WHEN 1 THEN CASE run_game WHEN 'OZLOTTO' THEN 14 ELSE 18 END
        ELSE CASE run_game WHEN 'OZLOTTO' THEN 8 ELSE 10 END - division END;

-- CHECK totals_so_far_add_up
--   Must return no rows. A row is a forecast whose totals so far are not its setting's scores added up.
SELECT chk_setting, chk_target FROM (
    SELECT fct_cmb_id AS chk_setting, fct_target AS chk_target, fct_hits_so_far - sum(fct_hits) OVER so_far AS h,
        fct_points_so_far - sum(fct_points) OVER so_far AS p
    FROM forecast WINDOW so_far AS (PARTITION BY fct_cmb_id ORDER BY fct_target))
WHERE h <> 0 OR p <> 0;

-- CHECK followers_chose_by_the_scores_before_the_draw
--   Must return no rows. A row is a draw a follower should have followed, from the 51st forecast on, without the choice
--   its rule gives from the scores before that draw alone: the most of its own score, then the most of the other, then
--   the first in the published order.
WITH before AS (
        SELECT rule, fct_target + 1 AS target, fct_cmb_id AS id,
            CASE rule WHEN 'FOLLOW_HITS' THEN fct_hits_so_far ELSE fct_points_so_far END AS one,
            CASE rule WHEN 'FOLLOW_HITS' THEN fct_points_so_far ELSE fct_hits_so_far END AS two
        FROM forecast CROSS JOIN (SELECT 'FOLLOW_HITS' AS rule UNION ALL SELECT 'FOLLOW_POINTS') JOIN run
        WHERE fct_target + 1 BETWEEN run_first_followed AND run_last_draw),
    leading AS (SELECT *, max(one) OVER (PARTITION BY rule, target) AS most FROM before),
    level AS (SELECT *, max(two) OVER (PARTITION BY rule, target) AS most_two FROM leading WHERE one = most),
    due AS (
        SELECT rule, target, min(id) FILTER (WHERE two = most_two) AS id, count(*) AS n1,
            count(*) FILTER (WHERE two = most_two) AS n2
        FROM level GROUP BY rule, target)
SELECT rule AS chk_follower, target AS chk_target, id AS chk_should_be, fol_cmb_id AS chk_is
FROM due LEFT JOIN follower_choice ON fol_rule = rule AND fol_target = target
WHERE fol_cmb_id IS NOT id OR fol_level_first IS NOT n1 OR fol_level_second IS NOT n2;

-- CHECK followers_followed_every_draw_they_should
--   Must return no rows. A row is a follower with another number of draws than from the 51st forecast to the last.
SELECT rule AS chk_follower, count(fol_target) AS chk_draws
FROM (SELECT 'FOLLOW_HITS' AS rule UNION ALL SELECT 'FOLLOW_POINTS') JOIN run
    LEFT JOIN follower_choice ON fol_rule = rule
GROUP BY rule HAVING count(fol_target) <> run_last_draw - run_first_followed + 1
    OR min(fol_target) <> run_first_target + 50;

-- CHECK places_count_the_boxes_given
--   Must return no rows. A row is a setting and a number given another number of times than the table place says.
SELECT lnd_cmb_id AS chk_setting, lnd_given AS chk_number, count(*) AS chk_times
FROM landing JOIN combination ON cmb_id = lnd_cmb_id
    LEFT JOIN place ON plc_lay_id = cmb_lay_id AND plc_cmb_id = cmb_id AND plc_stage = 'GIVEN'
        AND plc_place = CAST(lnd_given AS TEXT)
GROUP BY lnd_cmb_id, lnd_given HAVING count(*) IS NOT min(plc_times);

-- CHECK totals_beside_luck_are_this_history_s
--   Must return no rows. A row is a total beside luck that the tables do not add up to, or one that is not there.
--   LAST's points are worked out from the draws, by the prizes written out here (hits, supplementaries, points).
WITH earns (game, won, needs, points) AS (VALUES
        ('POWERBALL', 7, 0, 18), ('POWERBALL', 6, 0, 7), ('POWERBALL', 5, 0, 5), ('POWERBALL', 4, 0, 4),
        ('POWERBALL', 3, 0, 2), ('POWERBALL', 2, 0, 1), ('OZLOTTO', 7, 0, 14), ('OZLOTTO', 6, 1, 6),
        ('OZLOTTO', 6, 0, 5), ('OZLOTTO', 5, 1, 4), ('OZLOTTO', 5, 0, 3), ('OZLOTTO', 4, 0, 2), ('OZLOTTO', 3, 1, 1)),
    repeated AS (
        SELECT target, hits, (SELECT max(points) FROM earns WHERE game = run_game AND won = hits AND needs <= more) AS p
        FROM run JOIN (
            SELECT b.dwn_drw_number + 1 AS target, count(n.dwn_number) AS hits, count(sco_number) AS more
            FROM drawn b LEFT JOIN drawn n ON n.dwn_drw_number = b.dwn_drw_number + 1 AND n.dwn_number = b.dwn_number
                LEFT JOIN scoring_only ON sco_drw_number = b.dwn_drw_number + 1 AND sco_number = b.dwn_number
            GROUP BY b.dwn_drw_number) ON target BETWEEN run_first_target AND run_last_draw),
    last_seven AS (
        SELECT 'worst_' || lower(wst_rule) AS rule, sum(wst_hits) AS hits, sum(wst_points) AS points
        FROM worst GROUP BY wst_rule, wst_cmb_id),
    found (name, value) AS (
    SELECT 'best_hits', max(hits) FROM v_final UNION ALL SELECT 'best_points', max(points) FROM v_final
    UNION ALL SELECT 'lowest_hits', min(hits) FROM v_final UNION ALL SELECT 'lowest_points', min(points) FROM v_final
    UNION ALL SELECT lower(fol_rule) || '_hits', sum(hits_earned) FROM v_follower GROUP BY fol_rule
    UNION ALL SELECT lower(fol_rule) || '_points', sum(points_earned) FROM v_follower GROUP BY fol_rule
    UNION ALL SELECT 'last_hits', sum(hits) FROM repeated UNION ALL SELECT 'last_points', total(p) FROM repeated
    UNION ALL SELECT 'last_followed_hits', sum(hits) FROM repeated JOIN run WHERE target >= run_first_followed
    UNION ALL SELECT 'last_followed_points', total(p) FROM repeated JOIN run WHERE target >= run_first_followed
    UNION ALL SELECT rule || '_hits_low', min(hits) FROM last_seven GROUP BY rule
    UNION ALL SELECT rule || '_hits_high', max(hits) FROM last_seven GROUP BY rule
    UNION ALL SELECT rule || '_points_low', min(points) FROM last_seven GROUP BY rule
    UNION ALL SELECT rule || '_points_high', max(points) FROM last_seven GROUP BY rule)
SELECT coalesce(name, bes_total) AS chk_total, value AS chk_should_be, bes_value AS chk_is
FROM found FULL JOIN beside_luck ON bes_total = name
WHERE bes_value IS NOT value;

-- CHECK chances_are_counted_from_the_invented_histories
--   Must return no rows. A row is a total whose place beside luck is not what the invented histories give, counted here
--   a second time for every total: how many did as well (or as badly, for a low one), equals counted; the chance, (1 +
--   those) / (1 + all); and the cutoff, the nearest value to the usual whose own chance is at most 1 in 20, none if
--   there is none. Or one with another number of histories than 9999, 999 for WORST; or on the wrong side; or a second
--   main question.
WITH one AS (
        SELECT 'best_hits' AS total, luk_best_hits AS value FROM luck
        UNION ALL SELECT 'best_points', luk_best_points FROM luck
        UNION ALL SELECT 'lowest_hits', luk_lowest_hits FROM luck
        UNION ALL SELECT 'lowest_points', luk_lowest_points FROM luck
        UNION ALL SELECT 'follow_hits_hits', luk_follow_hits_hits FROM luck
        UNION ALL SELECT 'follow_hits_points', luk_follow_hits_points FROM luck
        UNION ALL SELECT 'follow_points_hits', luk_follow_points_hits FROM luck
        UNION ALL SELECT 'follow_points_points', luk_follow_points_points FROM luck
        UNION ALL SELECT 'last_hits', luk_last_hits FROM luck
        UNION ALL SELECT 'last_points', luk_last_points FROM luck
        UNION ALL SELECT 'last_followed_hits', luk_last_followed_hits FROM luck
        UNION ALL SELECT 'last_followed_points', luk_last_followed_points FROM luck
        UNION ALL SELECT 'worst_cost_hits_low', luk_worst_cost_hits_low FROM luck
        UNION ALL SELECT 'worst_cost_hits_high', luk_worst_cost_hits_high FROM luck
        UNION ALL SELECT 'worst_cost_points_low', luk_worst_cost_points_low FROM luck
        UNION ALL SELECT 'worst_cost_points_high', luk_worst_cost_points_high FROM luck
        UNION ALL SELECT 'worst_density_hits_low', luk_worst_density_hits_low FROM luck
        UNION ALL SELECT 'worst_density_hits_high', luk_worst_density_hits_high FROM luck
        UNION ALL SELECT 'worst_density_points_low', luk_worst_density_points_low FROM luck
        UNION ALL SELECT 'worst_density_points_high', luk_worst_density_points_high FROM luck),
    each AS (
        SELECT bes_total AS id, value, count(*) AS times,
            sum(count(*)) OVER (PARTITION BY bes_total ORDER BY iif(bes_side = 'HIGH', -value, value)) AS reached
        FROM beside_luck JOIN one ON total = bes_total AND value IS NOT NULL GROUP BY bes_total, value),
    due AS (
        SELECT bes_total AS id, sum(times) AS histories,
            coalesce(max(reached) FILTER (WHERE iif(bes_side = 'HIGH', value >= bes_value, value <= bes_value)), 0)
                AS n,
            iif(bes_side = 'HIGH', min(value) FILTER (WHERE (1.0 + reached) / (1 + bes_histories) <= .05),
                max(value) FILTER (WHERE (1.0 + reached) / (1 + bes_histories) <= .05)) AS mark
        FROM beside_luck LEFT JOIN each ON id = bes_total GROUP BY bes_total)
SELECT bes_total AS chk_total, bes_as_extreme AS chk_as_extreme, n AS chk_should_be, bes_cutoff AS chk_cutoff,
    mark AS chk_cutoff_should_be, bes_histories AS chk_histories
FROM beside_luck JOIN due ON id = bes_total
WHERE bes_as_extreme IS NOT n OR bes_cutoff IS NOT mark OR bes_histories IS NOT histories
    OR bes_histories <> iif(bes_total GLOB 'worst_*', 999, 9999)
    OR abs(bes_chance - (1.0 + n) / (1 + histories)) > 1e-12
    OR (bes_side = 'LOW') <> (bes_total GLOB 'lowest_*' OR bes_total GLOB '*_low')
    OR bes_is_main <> (bes_total = 'best_hits');

-- CHECK every_column_is_in_the_dictionary
--   Must return no rows. A row is a column of a table or view without its words, or words for a column that is not.
SELECT coalesce(o.name, dic_object) AS chk_object, coalesce(c.name, dic_column) AS chk_column
FROM (sqlite_schema o JOIN pragma_table_info(o.name) c ON o.type IN ('table', 'view') AND o.name NOT GLOB 'sqlite_*')
    FULL JOIN (SELECT * FROM dictionary WHERE dic_column <> '') ON dic_object = o.name AND dic_column = c.name
WHERE o.name IS NULL OR dic_object IS NULL;

-- CHECK every_setting_has_two_worst_sevens_for_every_draw
--   Must return no rows. A row says that WORST was made, and there are not two of it for every forecast.
SELECT count(*) AS chk_worst FROM worst
HAVING count(*) <> CASE (SELECT run_worst FROM run) WHEN 'OFF' THEN 0 ELSE 2 * (SELECT count(*) FROM forecast) END;

-- CHECK worst_shares_nothing_with_the_forecast_and_is_scored_like_it
--   Must return no rows. A row is a WORST with fewer than seven different numbers, with a number of the forecast in it,
--   or whose hits or supplementaries are not those of its numbers.
SELECT wst_cmb_id AS chk_setting, wst_target AS chk_target, wst_rule AS chk_rule, wst_hits AS chk_hits
FROM worst JOIN forecast ON fct_cmb_id = wst_cmb_id AND fct_target = wst_target
    JOIN (VALUES (1), (4), (7), (10), (13), (16), (19)) p
    LEFT JOIN drawn ON dwn_drw_number = wst_target AND dwn_number = CAST(substr(wst_seven, p.column1, 2) AS INTEGER)
    LEFT JOIN scoring_only ON sco_drw_number = wst_target
        AND sco_number = CAST(substr(wst_seven, p.column1, 2) AS INTEGER)
GROUP BY wst_cmb_id, wst_target, wst_rule
HAVING count(dwn_number) <> wst_hits OR count(sco_number) <> wst_supplementaries
    OR count(DISTINCT substr(wst_seven, p.column1, 2)) <> 7
    OR sum(instr(fct_seven, substr(wst_seven, p.column1, 2)) > 0) > 0;
