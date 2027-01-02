-- THE TICKETS OF ONE ENTRY at every draw, the next one too, with what each got right. The page does not have the
-- numbers of past tickets; here they are. Change the recipe's values, and TOP to WORST, as you like.
SELECT target, part, result_then, numbers, powerball, hits, extra, division, points
FROM v_ticket
WHERE starting_numbers = 'LAST_DRAW' AND history = 'RECENT' AND vector = 'EXIT_PLACE_AVERAGE'
      AND circle = 'large_radius_weighted' AND share = 60 AND seed = 1 AND "end" = 'TOP'
ORDER BY target;

-- How many numbers each ticket of that entry shares with the draw just before it.
SELECT prd_tgt_number AS target, scr_hits AS hits, scr_from_last AS from_the_last_draw,
       scr_hits_from_last AS of_those_drawn_again
FROM score JOIN prediction ON prd_id = scr_prd_id JOIN v_recipe ON recipe = prd_rcp_id
WHERE starting_numbers = 'LAST_DRAW' AND history = 'RECENT' AND vector = 'EXIT_PLACE_AVERAGE'
      AND circle = 'large_radius_weighted' AND share = 60 AND seed = 1 AND scr_end = 'TOP'
ORDER BY target;
