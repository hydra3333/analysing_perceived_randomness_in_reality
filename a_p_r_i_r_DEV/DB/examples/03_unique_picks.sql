-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\03_unique_picks.sql
--
-- UNIQUE PICKS: at one draw, the numbers that exactly one method put on its TOP ticket, and whether each was drawn.
-- The draw is the last one drawn; put another number in place of the SELECT in brackets. For the draw to come
-- (the last draw + 1), was_drawn is NULL: not known.

WITH asked (draw_number) AS (
    SELECT max(drw_number) FROM draw WHERE drw_has_drawn_results = 1
)
SELECT vth_drw_number AS draw_number, vth_bar_id AS barrel, vth_number AS picked, min(vth_var_identity) AS only_method,
       max(vth_was_drawn) AS was_drawn
FROM asked
JOIN v_ticket_number_hit ON vth_drw_number = draw_number AND vth_type = 'TOP'
GROUP BY vth_drw_number, vth_bar_id, vth_number
HAVING count(*) = 1
ORDER BY barrel, picked;
