-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\02_draws_in_common.sql
--
-- DRAWS IN COMMON: two tracks (a track is a method's TOP or WORST ticket), the draws both were scored at, and those
-- only one was. Any comparison of the two should be made on the draws in common, or say that it was not (08).
-- To choose your own two, put in place of all four lines in the brackets after AS, for example:
--     VALUES ('A', 'E_002/RECUR_MEAN_ALL_V1', 'TOP'), ('B', 'E_002/RECUR_MEAN_ALL_V1', 'WORST')

WITH chosen (track, method, ticket) AS (
    SELECT 'A', min(var_identity), 'TOP' FROM variant
    UNION ALL
    SELECT 'B', max(var_identity), 'TOP' FROM variant
),
scored AS (
    SELECT tkr_drw_number AS draw_number, max(track = 'A') AS has_a, max(track = 'B') AS has_b
    FROM chosen
    JOIN ticket_result ON tkr_var_identity = method AND tkr_type = ticket
    GROUP BY tkr_drw_number
)
SELECT CASE WHEN has_a AND has_b THEN 'both' WHEN has_a THEN 'only A' ELSE 'only B' END AS scored_for,
       (SELECT method || ' ' || ticket FROM chosen WHERE track = 'A') AS track_a,
       (SELECT method || ' ' || ticket FROM chosen WHERE track = 'B') AS track_b,
       count(*) AS draws, min(draw_number) AS first_draw, max(draw_number) AS last_draw
FROM scored
GROUP BY scored_for
ORDER BY scored_for;
