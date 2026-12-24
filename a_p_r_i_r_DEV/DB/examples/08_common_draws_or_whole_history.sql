-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\08_common_draws_or_whole_history.sql
--
-- ON COMMON DRAWS, OR EACH ON ITS WHOLE HISTORY: the same two tracks compared both ways, and then the draws the fair
-- comparison leaves out, and why. When the two ways disagree, the draws only one of them was scored at are the reason.
-- To choose your own two, see 02.

CREATE TEMP TABLE chosen AS
    SELECT 'A' AS track, min(var_identity) AS method, 'TOP' AS ticket FROM variant
    UNION ALL
    SELECT 'B', max(var_identity), 'TOP' FROM variant;

WITH in_common AS (
    SELECT tkr_drw_number AS draw_number
    FROM temp.chosen
    JOIN ticket_result ON tkr_var_identity = method AND tkr_type = ticket
    GROUP BY tkr_drw_number
    HAVING count(DISTINCT track) = 2
)
SELECT track, method, ticket, count(*) AS whole_draws, round(avg(tkr_main_matches), 4) AS whole_main_hits_a_draw,
       sum(tkr_drw_number IN (SELECT draw_number FROM in_common)) AS common_draws,
       round(avg(CASE WHEN tkr_drw_number IN (SELECT draw_number FROM in_common) THEN tkr_main_matches END), 4)
           AS common_main_hits_a_draw
FROM temp.chosen
JOIN ticket_result ON tkr_var_identity = method AND tkr_type = ticket
GROUP BY track, method, ticket
ORDER BY track;

SELECT track AS not_scored_for, vtc_state AS why, count(*) AS draws_left_out, min(vtc_drw_number) AS first_draw,
       max(vtc_drw_number) AS last_draw
FROM temp.chosen
JOIN v_target_coverage ON vtc_var_identity = method
JOIN draw ON drw_number = vtc_drw_number AND drw_has_drawn_results = 1
WHERE vtc_state <> 'FORECAST, scored'
GROUP BY track, vtc_state
ORDER BY track, first_draw;
