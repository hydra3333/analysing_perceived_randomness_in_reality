-- ONE PREDICTION TOLD, from launch to capture. A prediction's number is its draw and then the recipe's ID: 159711110201
-- is recipe 11110201 at draw 1597. Put the one you want in all four questions (the page's section 8 gives the number of
-- any entry). Ask with one number, as here, and the answer comes at once; for a whole list of them the
-- views v_start, v_flight and v_met can take minutes.

-- Whose it is, when it was made, and what it got right. LAST and FREQUENCY have no flights.
SELECT target, part, result_then, made_at, kind, starting_numbers, history, vector, circle, share, seed, "end",
       numbers, powerball, hits, extra, division, points
FROM v_ticket
WHERE prediction = 159711110201;

-- How its particles set out.
SELECT barrel, particle, start_number, times, last_draw, place_used, ROUND(down, 3) AS down,
       ROUND(across, 3) AS across, clockwise, borrowed, no_direction
FROM v_start
WHERE prediction = 159711110201
ORDER BY barrel, particle;

-- Who was caught, in order. The first seven (one for the Powerball) are TOP; the numbers never caught are WORST.
SELECT barrel, order_of_capture, round, particle, start_number, launches, ROUND(flown, 2) AS flown, caught_by
FROM v_flight
WHERE prediction = 159711110201
ORDER BY barrel, order_of_capture;

-- Every circle met by the flights that made TOP, in the order in which they were met. To see the flights that went on
-- for WORST too, take out the part of the WHERE line from AND on.
SELECT barrel, order_of_capture, launch, ROUND(flown, 3) AS flown, number, times, ROUND(weight, 3) AS weight,
       ROUND(radius, 3) AS radius, ROUND(near, 3) AS near, ROUND(chance, 3) AS chance, outcome
FROM v_met
WHERE prediction = 159711110201 AND order_of_capture <= CASE barrel WHEN 'MAIN' THEN 7 ELSE 1 END
ORDER BY barrel, order_of_capture, launch, millionths, tie_rank, box_row, box_col;
