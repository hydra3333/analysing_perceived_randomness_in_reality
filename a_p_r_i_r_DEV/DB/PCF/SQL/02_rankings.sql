-- THE RANKINGS of the page, whole, over the 200 test draws. v_total has one row for an entry: a recipe's TOP or WORST.
-- Draws after the test draws are in v_ticket (part = 'LATER'). Each of these takes some seconds.

-- The first 100 entries by hits, then points. Equal ones share a place.
SELECT RANK() OVER (ORDER BY hits DESC, points DESC) AS place, "end", hits, points, points_as_if, extra, draws_won,
       starting_numbers, history, vector, circle, share, seed
FROM v_total
WHERE kind = 'COMBINATION'
ORDER BY place
LIMIT 100;

-- One loop by itself: the average of ALL the entries of each value. Put any other loop in place of vector, twice.
SELECT vector, "end", COUNT(*) AS entries, ROUND(AVG(hits), 2) AS hits, ROUND(AVG(points), 2) AS points
FROM v_total
WHERE kind = 'COMBINATION'
GROUP BY vector, "end"
ORDER BY hits DESC;

-- The two controls: the last draw again, and the numbers drawn most and least so far.
SELECT kind, "end", draws, hits, points, points_as_if, extra, draws_won
FROM v_total
WHERE kind <> 'COMBINATION';
