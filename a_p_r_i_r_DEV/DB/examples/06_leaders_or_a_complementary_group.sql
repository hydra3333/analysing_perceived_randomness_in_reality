-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\06_leaders_or_a_complementary_group.sql
--
-- THREE LEADERS AGAINST A COMPLEMENTARY GROUP OF THREE, both chosen on the draws through D alone.
--   Leaders: the three TOP tracks with the most main hits above luck through D.
--   Complementary group: the track with the most prize-winning draws through D; then the one that won at the most of
--   the draws the first did not; then the same again for the third. (One simple meaning of "complementary"; others are
--   as good.) Where no track won at a draw the group had not already, there is no further member: the group then has
--   fewer than three, and its size is shown.
-- For each group: at how many of the draws through D at least one of its three won a prize. The complementary group
-- was chosen to make that number large, so its being larger says nothing by itself: 07 shows how to look honestly,
-- on later draws. D is halfway through this game's draws, as in 07; put your own number in its place.

WITH asked (through_draw) AS (
    SELECT (gam_first_drw_number + bld_last_drw_number) / 2 FROM game CROSS JOIN build
),
wins AS (
    SELECT tkr_var_identity AS method, tkr_drw_number AS draw_number
    FROM ticket_result
    WHERE tkr_type = 'TOP' AND tkr_division > 0 AND tkr_drw_number <= (SELECT through_draw FROM asked)
),
standing AS (
    SELECT vtr_var_identity AS method, vtr_main_above_luck_so_far AS above_luck,
           row_number() OVER (PARTITION BY vtr_var_identity ORDER BY vtr_drw_number DESC) AS from_the_end
    FROM v_track_running
    WHERE vtr_type = 'TOP' AND vtr_drw_number <= (SELECT through_draw FROM asked)
),
leaders AS (
    SELECT method FROM standing WHERE from_the_end = 1 ORDER BY above_luck DESC, method LIMIT 3
),
pick_1 AS (
    SELECT method FROM wins GROUP BY method ORDER BY count(*) DESC, method LIMIT 1
),
pick_2 AS (
    SELECT method FROM wins
    WHERE draw_number NOT IN (SELECT draw_number FROM wins WHERE method IN (SELECT method FROM pick_1))
    GROUP BY method ORDER BY count(*) DESC, method LIMIT 1
),
pick_3 AS (
    SELECT method FROM wins
    WHERE draw_number NOT IN (SELECT draw_number FROM wins
                              WHERE method IN (SELECT method FROM pick_1 UNION SELECT method FROM pick_2))
    GROUP BY method ORDER BY count(*) DESC, method LIMIT 1
),
members AS (
    SELECT 'leaders' AS which_group, method FROM leaders
    UNION ALL
    SELECT 'complementary', method FROM (SELECT method FROM pick_1 UNION SELECT method FROM pick_2
                                         UNION SELECT method FROM pick_3)
)
SELECT which_group, (SELECT through_draw FROM asked) AS through_draw,
       (SELECT group_concat(method, ', ') FROM members AS listed WHERE listed.which_group = members.which_group)
           AS methods,
       count(DISTINCT method) AS group_size, count(DISTINCT draw_number) AS draws_with_a_prize
FROM members
LEFT JOIN wins USING (method)
GROUP BY which_group
ORDER BY which_group DESC;
