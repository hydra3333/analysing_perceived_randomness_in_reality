-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\05_ranking_at_a_past_draw.sql
--
-- A RANKING AS IT STOOD AT A PAST DRAW, as the ranking report through that draw gave it. Only draws whose track CSV was
-- loaded have one: the first answer lists the latest of them. The report's own ranks are kept, so a rank held by a
-- method retired since is missing here: a gap in the ranks is not a fault.
-- The draw is the latest loaded, and the ranking MR0 (the headline order); SELECT srt_id, srt_title FROM sort lists the
-- others. "As at draw D" is what today's methods had done through D, not what was known or in place then.

SELECT rcv_drw_number AS report_through_draw
FROM report_coverage
WHERE rcv_kind = 'TRACKS' AND rcv_is_loaded = 1
ORDER BY rcv_drw_number DESC
LIMIT 10;

WITH asked (through_draw, ranking) AS (
    SELECT max(trr_drw_number), 'MR0' FROM track_ranking
)
SELECT through_draw, ranking, vtk_rank AS place, vtk_var_identity AS method, vtk_type AS ticket, vtk_tags AS tags
FROM asked
JOIN v_track_rank ON vtk_drw_number = through_draw AND vtk_srt_id = ranking
WHERE vtk_rank IS NOT NULL
ORDER BY place, method, ticket
LIMIT 20;
