-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\09_a_join_that_multiplies_rows.sql
--
-- A JOIN THAT MULTIPLIES ROWS. A ticket has one result; a forecast has a row for every number of its barrels (35 and
-- 20 in Powerball, 47 in Oz Lotto). Join the two, and each result is there once for every number: a sum or a count over
-- them is that many times too large, and nothing complains. An average survives, which hides it.
--   The cure: add up each side to one row for each thing you want BEFORE joining; or ask first whether the other table
--   has one row for yours, as the last answer does. count(DISTINCT ...) cures a count and never a sum.

WITH asked (method) AS (
    SELECT min(var_identity) FROM variant
),
numbers AS (
    SELECT fnm_drw_number AS draw_number, fnm_var_identity AS method, count(*) AS numbers_scored
    FROM forecast_number
    GROUP BY fnm_drw_number, fnm_var_identity
)
SELECT 'right: the results alone' AS asked_as, count(*) AS tickets, sum(tkr_main_matches) AS main_hits
FROM asked
JOIN ticket_result ON tkr_var_identity = method AND tkr_type = 'TOP'
UNION ALL
SELECT 'WRONG: joined to every number', count(*), sum(tkr_main_matches)
FROM asked
JOIN ticket_result ON tkr_var_identity = method AND tkr_type = 'TOP'
JOIN forecast_number ON fnm_drw_number = tkr_drw_number AND fnm_var_identity = tkr_var_identity
UNION ALL
SELECT 'right: added up before the join', count(*), sum(tkr_main_matches)
FROM asked
JOIN ticket_result ON tkr_var_identity = asked.method AND tkr_type = 'TOP'
JOIN numbers ON numbers.draw_number = tkr_drw_number AND numbers.method = tkr_var_identity;

SELECT max(rows_for_one_ticket) AS rows_of_forecast_number_for_one_ticket
FROM (SELECT count(*) AS rows_for_one_ticket FROM forecast_number GROUP BY fnm_drw_number, fnm_var_identity);
