-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\07_choose_then_look_later.sql
--
-- CHOOSE THROUGH A DRAW D, THEN LOOK AT LATER DRAWS ONLY, beside the same question asked wrongly.
--   Right: the TOP track with the most main hits above luck a draw THROUGH D, and what it did AFTER D.
--   Wrong: the track is chosen on its whole history, the draws after D included, and then "tested" on those same later
--   draws. Its later wins are part of why it was chosen, so the later figure is biased in its favour. The two rows
--   show both answers. They can be the same track, and then the same figure: the bias is in the way of choosing.
-- D is halfway through this game's draws; put your own number in its place. Even the right way is exploration only:
-- the rule was made after the outcomes were there to be seen.

WITH asked (through_draw) AS (
    SELECT (gam_first_drw_number + bld_last_drw_number) / 2 FROM game CROSS JOIN build
),
luck AS (
    SELECT bar_fair_hits_a_draw AS hits FROM barrel WHERE bar_id = 'MAIN'
),
standing AS (
    SELECT 'right: chosen through D' AS way, 1 AS way_order, tkr_var_identity AS method,
           avg(tkr_main_matches) - (SELECT hits FROM luck) AS above_luck
    FROM ticket_result
    WHERE tkr_type = 'TOP' AND tkr_drw_number <= (SELECT through_draw FROM asked)
    GROUP BY tkr_var_identity
    UNION ALL
    SELECT 'WRONG: chosen on the later draws too', 2, tkr_var_identity, avg(tkr_main_matches) - (SELECT hits FROM luck)
    FROM ticket_result
    WHERE tkr_type = 'TOP'
    GROUP BY tkr_var_identity
),
chosen AS (
    SELECT way, way_order, method, above_luck,
           row_number() OVER (PARTITION BY way ORDER BY above_luck DESC, method) AS place
    FROM standing
)
SELECT way, (SELECT through_draw FROM asked) AS d, method, round(above_luck, 4) AS above_luck_when_chosen,
       count(tkr_drw_number) AS later_draws,
       round(avg(tkr_main_matches) - (SELECT hits FROM luck), 4) AS above_luck_later
FROM chosen
LEFT JOIN ticket_result ON tkr_var_identity = method AND tkr_type = 'TOP'
                       AND tkr_drw_number > (SELECT through_draw FROM asked)
WHERE place = 1
GROUP BY way, way_order, method, above_luck
ORDER BY way_order;
