-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\04_joint_successes.sql
--
-- JOINT SUCCESSES AND FAILURES of two tracks, on the draws both were scored at: how often both won a prize (any
-- division), only one did, or neither; beside what would be expected if the two had nothing to do with each other and
-- each kept its own rate on those draws. Two methods may share much of their history, so "independent" is a yardstick
-- to look against, not a claim. To choose your own two, see 02.

WITH chosen (track, method, ticket) AS (
    SELECT 'A', min(var_identity), 'TOP' FROM variant
    UNION ALL
    SELECT 'B', max(var_identity), 'TOP' FROM variant
),
together AS (
    SELECT a.tkr_drw_number AS draw_number, a.tkr_division > 0 AS a_won, b.tkr_division > 0 AS b_won
    FROM ticket_result AS a
    JOIN ticket_result AS b ON b.tkr_drw_number = a.tkr_drw_number
    JOIN chosen AS first ON first.track = 'A' AND a.tkr_var_identity = first.method AND a.tkr_type = first.ticket
    JOIN chosen AS second ON second.track = 'B' AND b.tkr_var_identity = second.method AND b.tkr_type = second.ticket
),
rates AS (
    SELECT count(*) AS draws, avg(a_won) AS rate_a, avg(b_won) AS rate_b FROM together
),
outcomes (outcome, a_won, b_won) AS (
    VALUES ('both won', 1, 1), ('only A won', 1, 0), ('only B won', 0, 1), ('neither won', 0, 0)
)
SELECT outcome, count(draw_number) AS draws,
       round(max(rates.draws) * max(CASE a_won WHEN 1 THEN rate_a ELSE 1 - rate_a END)
             * max(CASE b_won WHEN 1 THEN rate_b ELSE 1 - rate_b END), 2) AS if_independent
FROM outcomes
CROSS JOIN rates
LEFT JOIN together USING (a_won, b_won)
GROUP BY outcome
ORDER BY min(CASE outcome WHEN 'both won' THEN 1 WHEN 'only A won' THEN 2 WHEN 'only B won' THEN 3 ELSE 4 END);
