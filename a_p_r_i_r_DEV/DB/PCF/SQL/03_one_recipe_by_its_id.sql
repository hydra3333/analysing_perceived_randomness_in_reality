-- ONE RECIPE BY ITS ID. The page gives every recipe's ID; it is the same in both games and in every database. Put yours
-- in place of 11140601 in every question, and TOP or WORST as you like. Its eight figures are its settings: the first
-- question tells them. Without the last figure, which is the seed, the recipe is the same under every seed:
-- WHERE recipe / 10 = 1114060.

-- What it is: its settings, and the same in plain English.
SELECT * FROM v_recipe
WHERE recipe = 11140601;

-- How its TOP and its WORST did over the 200 test draws.
SELECT "end", draws, hits, points, points_as_if, extra, draws_won
FROM v_total
WHERE recipe = 11140601;

-- Its tickets at every draw, the next one too, with what each got right. The page does not have the numbers of past
-- tickets; here they are. prediction is the number to ask 01_one_prediction_told.sql with.
SELECT target, prediction, part, result_then, numbers, powerball, hits, extra, division, points
FROM v_ticket
WHERE recipe = 11140601 AND "end" = 'TOP'
ORDER BY target;

-- How many numbers each of these tickets shares with the draw just before it.
SELECT prd_tgt_number AS target, scr_hits AS hits, scr_from_last AS from_the_last_draw,
       scr_hits_from_last AS of_those_drawn_again
FROM score JOIN prediction ON prd_id = scr_prd_id
WHERE prd_rcp_id = 11140601 AND scr_end = 'TOP'
ORDER BY target;
