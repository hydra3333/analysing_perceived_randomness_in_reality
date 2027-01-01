-- The first 20 recipes by hits, then points, over the marked 200 draws, TOP and WORST together; equal ones share a place.
SELECT RANK() OVER (ORDER BY hits DESC, points DESC) AS place, "end", starting_numbers, history, vector, circle, share, seed,
       hits, points, points_as_if, powerballs, draws_won
FROM v_total WHERE starting_numbers NOT LIKE 'CONTROL%'
ORDER BY place LIMIT 20;

-- One loop by itself: the average of ALL the predictions of each value. Put any other loop in its place.
SELECT circle, "end", COUNT(*) AS predictions, ROUND(AVG(hits), 2) AS hits, ROUND(AVG(points), 2) AS points
FROM v_total WHERE starting_numbers NOT LIKE 'CONTROL%'
GROUP BY circle, "end" ORDER BY hits DESC;
