-- One prediction told from launch to capture, by plain SQL. Put its number in the first statement; v_ticket gives the numbers.
-- Ask with WHERE prediction = one number, as here: the answer comes at once. A join with a list of predictions can take a minute.
CREATE TEMP TABLE chosen AS SELECT 1 AS number;

-- Whose prediction it is, of which draw, and what it got right.
SELECT target, part, starting_numbers, history, vector, circle, share, seed, "end", numbers, powerball, hits, more, division
FROM v_ticket WHERE prediction = (SELECT number FROM chosen);

-- How its particles set out.
SELECT barrel, particle, start_number, times, place, ROUND(down, 3) AS down, ROUND(across, 3) AS across, clockwise, flag
FROM v_start WHERE prediction = (SELECT number FROM chosen) ORDER BY barrel, particle;

-- Who was caught, in order. The first seven (one for the Powerball) are TOP; the numbers never caught are WORST.
SELECT barrel, order_of_capture, "end", round, particle, start_number, launches, ROUND(flown, 2) AS flown, caught_by
FROM v_flight WHERE prediction = (SELECT number FROM chosen) ORDER BY barrel, order_of_capture;

-- Every circle met by the flights that made TOP, in the order met.
SELECT barrel, order_of_capture AS flight, launch, ROUND(flown, 3) AS flown, number, times, ROUND(weight, 3) AS weight,
       ROUND(radius, 3) AS radius, ROUND(near, 3) AS near, ROUND(chance, 3) AS chance, outcome
FROM v_met WHERE prediction = (SELECT number FROM chosen) AND order_of_capture <= CASE barrel WHEN 'MAIN' THEN 7 ELSE 1 END
ORDER BY barrel, order_of_capture, launch, millionths, tie_rank, box_row, box_col;
