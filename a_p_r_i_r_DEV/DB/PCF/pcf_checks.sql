-- pcf_checks.sql: what must hold in a PCF database after a run. Each SELECT gives the faults it finds: none is a pass.
-- They begin from what SHOULD be there, by the run's own lists, so that what is missing is found as well as what is
-- wrong. :run is the run whose work is looked at, :first the first draw that is to be forecast. Above each stand its
-- name and what must hold. They show that the work fits together. They do not show that the rules are right: that is
-- for the tests.

-- CHECK complete
-- Must return no rows. Every recipe that the lists ask for, and every control, has a prediction at every draw due and
-- the next
WITH loop AS MATERIALIZED (SELECT ask_loop, ask_value FROM asked WHERE ask_run_id = :run),
way_asked AS (
    SELECT DISTINCT start.ask_value AS start, vector.ask_value AS vector,
           CASE WHEN start.ask_value = 'LAST_DRAW' AND vector.ask_value = 'ANY' THEN 'NOT_USED'
               ELSE history.ask_value END AS history
    FROM loop AS start JOIN loop AS history ON history.ask_loop = 'PRIOR_HISTORY_LENGTH_CONSIDERED'
         JOIN loop AS vector ON vector.ask_loop = 'INITIAL_VECTOR_TYPE'
    WHERE start.ask_loop = 'STARTING_NUMBERS_TYPE'),
setting AS (
    SELECT start || history || vector || circle.ask_value || '|' || share.ask_value AS name
    FROM way_asked JOIN loop AS circle ON circle.ask_loop = 'CIRCLE' JOIN loop AS share ON share.ask_loop =
        'RADIUS_SHARE'),
want AS MATERIALIZED (
    SELECT 'COMBINATION' || name || '|' || ask_value AS name FROM setting JOIN loop ON ask_loop = 'SEED'
    UNION ALL SELECT 'FIVE_SEEDS' || name || '|' FROM setting JOIN experiment ON exp_id = 'R062B'
              WHERE (SELECT COUNT(*) FROM loop WHERE ask_loop = 'SEED') = 5
    UNION ALL SELECT 'LAST' UNION ALL SELECT 'FREQUENCY'),
have AS MATERIALIZED (
    SELECT recipe, kind || COALESCE(starting_numbers || history || vector || circle || '|' || share || '|'
        || COALESCE(seed, ''), '')
           AS name FROM v_recipe),
due AS (SELECT drw_number AS number FROM draw WHERE drw_number >= :first UNION ALL SELECT MAX(drw_number) + 1 FROM draw)
SELECT want.name, number FROM want LEFT JOIN have ON have.name = want.name JOIN due
     LEFT JOIN prediction ON prd_id = number * 100000000 + recipe
WHERE prd_id IS NULL;

-- CHECK belongs
-- Must return no rows. A prediction's launches are those of its own recipe: its way, and under ANY its seed
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     JOIN recipe ON rcp_id = prd_rcp_id JOIN experiment LEFT JOIN launch_set ON lcs_id = prd_lcs_id LEFT
         JOIN way ON way_id = rcp_way_id
WHERE mad_run_id = :run AND (lcs_id IS NOT NULL) IS NOT
          (rcp_kind = 'COMBINATION' AND NOT (exp_id = 'R062B' AND way_initial_vector_type = 'ANY'))
   OR mad_run_id = :run AND lcs_id IS NOT NULL AND (lcs_way_id <> rcp_way_id
      OR lcs_sed_id IS NOT CASE way_initial_vector_type WHEN 'ANY' THEN rcp_sed_id END);

-- CHECK starts
-- Must return no rows. A set of launches has every particle of every board, each on a path of that board
SELECT lcs_id FROM made JOIN launch_set ON lcs_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     JOIN barrel LEFT JOIN start ON stt_lcs_id = lcs_id AND stt_brl_id = brl_id LEFT JOIN path ON pth_id = stt_pth_id
WHERE mad_run_id = :run
GROUP BY lcs_id, brl_id
HAVING COUNT(pth_id) <> brl_particles OR MIN(stt_particle) <> 1 OR MAX(stt_particle) <> brl_particles
    OR SUM(pth_brl_id <> brl_id) > 0;

-- CHECK flights
-- Must return no rows. A prediction of A has a flight for every number but the last ones, in order, each caught by
-- another number
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION' JOIN experiment JOIN barrel
WHERE mad_run_id = :run AND exp_keeps_flights
      AND (SELECT COUNT(*) || ' ' || MIN(flt_order) || ' ' || MAX(flt_order) || ' ' || COUNT(DISTINCT flt_number)
          FROM flight
           WHERE flt_prd_id = prd_id AND flt_brl_id = brl_id)
          IS NOT FORMAT('%d 1 %d %d', brl_numbers - brl_particles, brl_numbers - brl_particles,
              brl_numbers - brl_particles);

-- CHECK endings
-- Must return no rows. Each flight ended at a box of its own path, inside the circle of the number that caught it
SELECT flt_prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     AND prd_mad_id = mad_id JOIN flight ON flt_prd_id = prd_id JOIN barrel ON brl_id = flt_brl_id
         JOIN recipe ON rcp_id = prd_rcp_id
     JOIN field ON fld_id = rcp_fld_id JOIN target ON tgt_number = prd_tgt_number
     LEFT JOIN start ON stt_lcs_id = prd_lcs_id AND stt_brl_id = flt_brl_id AND stt_particle = (flt_order - 1) %
         brl_particles + 1
     LEFT JOIN number_before ON nbf_tgt_number = prd_tgt_number AND nbf_brl_id = flt_brl_id AND nbf_number = flt_number
     LEFT JOIN path_box ON pbx_pth_id = stt_pth_id AND pbx_launch = flt_launch AND pbx_millionths = flt_millionths
          AND pbx_tie_rank = nbf_tie_rank AND pbx_row = flt_row AND pbx_col = flt_col
WHERE mad_run_id = :run AND (pbx_number IS NOT flt_number OR NOT pbx_near < fld_size * fld_share * CASE fld_weighted
    WHEN 1
      THEN MAX(nbf_times, 1) / (1.0 * brl_particles * tgt_draws_before / brl_numbers) ELSE 1.0 END - 1e-9);

-- CHECK tickets
-- Must return no rows. A's TOP is the numbers caught first, and none of its WORST was ever caught (flights, sevens say
-- the rest)
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION' JOIN experiment
     JOIN ticket AS top ON top.tkt_prd_id = prd_id AND top.tkt_end = 'TOP'
     JOIN ticket AS worst ON worst.tkt_prd_id = prd_id AND worst.tkt_end = 'WORST' CROSS JOIN flight ON flt_prd_id =
         prd_id
WHERE mad_run_id = :run AND exp_keeps_flights
GROUP BY prd_id
HAVING GROUP_CONCAT(flt_number, ' ' ORDER BY flt_number) FILTER (WHERE flt_brl_id = 1 AND flt_order <= 7)
    IS NOT top.tkt_numbers
    OR SUM(flt_brl_id = 1 AND INSTR(' ' || worst.tkt_numbers || ' ', ' ' || flt_number || ' ') > 0) > 0
    OR MAX(flt_number) FILTER (WHERE flt_brl_id = 2 AND flt_order = 1) IS NOT top.tkt_powerball
    OR SUM(flt_brl_id = 2 AND flt_number = worst.tkt_powerball) > 0;

-- CHECK ranks
-- Must return no rows. B's TOP is the numbers with the highest counts and its WORST those with the lowest, the five
-- seeds' too
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind IN ('COMBINATION', 'FIVE_SEEDS')
         JOIN experiment
     JOIN ticket AS top ON top.tkt_prd_id = prd_id AND top.tkt_end = 'TOP'
     JOIN ticket AS worst ON worst.tkt_prd_id = prd_id AND worst.tkt_end = 'WORST'
WHERE mad_run_id = :run AND exp_id = 'R062B' AND top.tkt_numbers || '/' || worst.tkt_numbers || '/'
          || COALESCE(top.tkt_powerball, '') || '/' || COALESCE(worst.tkt_powerball, '') IS NOT (
      SELECT GROUP_CONCAT(number, ' ' ORDER BY number) FILTER (WHERE barrel = 'MAIN' AND place <= 7) || '/'
          || GROUP_CONCAT(number, ' ' ORDER BY number) FILTER (WHERE barrel = 'MAIN' AND place > brl_numbers - 7) || '/'
          || COALESCE(MAX(number) FILTER (WHERE barrel = 'POWERBALL' AND place = 1), '') || '/'
          || COALESCE(MAX(number) FILTER (WHERE barrel = 'POWERBALL' AND place = brl_numbers), '')
      FROM v_count JOIN barrel ON brl_name = barrel WHERE prediction = prd_id);

-- CHECK sevens
-- Must return no rows. Every prediction has TOP and WORST (LAST has TOP alone), each of seven different whole numbers
-- of the barrel, lowest first, with a Powerball in that game alone
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id JOIN experiment JOIN barrel ON brl_id = 1
     JOIN (SELECT 'TOP' AS which UNION ALL SELECT 'WORST') LEFT JOIN ticket ON tkt_prd_id = prd_id AND tkt_end = which
WHERE mad_run_id = :run AND (tkt_prd_id IS NULL) IS NOT (rcp_kind = 'LAST' AND which = 'WORST')
   OR mad_run_id = :run AND tkt_prd_id IS NOT NULL AND (
      (SELECT COUNT(DISTINCT value) || ' ' || COUNT(*) || ' ' || GROUP_CONCAT(value, ' ' ORDER BY value)
       FROM json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']') WHERE type = 'integer' AND value BETWEEN 1
           AND brl_numbers)
          IS NOT '7 7 ' || tkt_numbers
      OR (tkt_powerball BETWEEN 1 AND 20) IS NOT CASE exp_game WHEN 'POWERBALL' THEN 1 END);

-- CHECK ties
-- Must return no rows. Every number of every barrel stands there as it was before the draw, and the tie order has every
-- place once
SELECT mad_tgt_number FROM made JOIN barrel LEFT JOIN number_before ON nbf_tgt_number = mad_tgt_number
    AND nbf_brl_id = brl_id
WHERE mad_run_id = :run
GROUP BY mad_tgt_number, brl_id
HAVING COUNT(nbf_number) <> brl_numbers OR MIN(nbf_number) <> 1 OR MAX(nbf_number) <> brl_numbers
    OR COUNT(DISTINCT nbf_tie_rank) <> brl_numbers OR MIN(nbf_tie_rank) <> 1 OR MAX(nbf_tie_rank) <> brl_numbers;

-- CHECK bins
-- Must return no rows. For every setting, board and end the bins hold just as many catches as there were flights
SELECT number FROM (
    SELECT prd_tgt_number AS number, rcp_way_id AS way, rcp_fld_id AS kind, CASE exp_id WHEN 'R062B' THEN rcp_sed_id
        ELSE 0 END AS seed,
           COUNT(*) * exp_repeats AS runs, exp_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999 JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION'
               JOIN experiment
    WHERE mad_run_id = :run GROUP BY 1, 2, 3, 4)
JOIN barrel JOIN (SELECT 'TOP' AS which UNION ALL SELECT 'WORST') LEFT JOIN chance_bin ON bin_tgt_number = number
    AND bin_way_id = way
     AND bin_fld_id = kind AND bin_seed = seed AND bin_brl_id = brl_id AND bin_end = which
GROUP BY number, way, kind, seed, brl_id, which
HAVING COALESCE(SUM(bin_caught), 0) <> runs * CASE WHEN which = 'TOP' THEN brl_particles WHEN exp_id = 'R062B' THEN 0
                                                   ELSE brl_numbers - 2 * brl_particles END;

-- CHECK scores
-- Must return no rows. A score is of a draw that is known, and is what counting the ticket against the draws gives
-- again
SELECT scr_prd_id FROM score JOIN ticket ON tkt_prd_id = scr_prd_id AND tkt_end = scr_end JOIN prediction ON prd_id =
    scr_prd_id
     JOIN experiment LEFT JOIN draw ON drw_number = prd_tgt_number
WHERE scr_run_id = :run AND (drw_number IS NULL
   OR scr_hits || ' ' || scr_from_last || ' ' || scr_hits_from_last IS NOT (
      SELECT COUNT(now.dwn_number) || ' ' || COUNT(last.dwn_number) || ' '
             || SUM(now.dwn_number IS NOT NULL AND last.dwn_number IS NOT NULL)
      FROM json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']')
           LEFT JOIN drawn AS now ON now.dwn_drw_number = prd_tgt_number AND now.dwn_number = value
           LEFT JOIN drawn AS last ON last.dwn_drw_number = prd_tgt_number - 1 AND last.dwn_number = value)
   OR scr_extra <> CASE exp_game WHEN 'POWERBALL' THEN tkt_powerball = drw_powerball ELSE
                (SELECT COUNT(*) FROM json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']') JOIN scoring_only
                 ON sco_drw_number = prd_tgt_number AND sco_number = value) END);

-- CHECK missing
-- Must return no rows. No ticket of a draw that is known is without its score
SELECT tkt_prd_id FROM draw JOIN prediction ON prd_id BETWEEN drw_number * 100000000
     AND drw_number * 100000000 + 99999999
     JOIN ticket ON tkt_prd_id = prd_id LEFT JOIN score ON scr_prd_id = tkt_prd_id AND scr_end = tkt_end
WHERE scr_prd_id IS NULL AND :run IS NOT NULL;

-- CHECK counts
-- Must return no rows. In B every seed has a count for every number, noughts too, which the repeats and their first
-- half can give
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION' JOIN experiment JOIN barrel
     LEFT JOIN capture_count ON cnt_prd_id = prd_id AND cnt_brl_id = brl_id
WHERE mad_run_id = :run AND exp_id = 'R062B'
GROUP BY prd_id, brl_id
HAVING COUNT(cnt_number) <> brl_numbers OR MIN(cnt_number) <> 1 OR MAX(cnt_number) <> brl_numbers
    OR SUM(cnt_times) <> exp_repeats * brl_particles OR SUM(cnt_times_first_half) <> exp_repeats / 2 * brl_particles
    OR MAX(cnt_times_first_half) > exp_repeats / 2 OR MAX(cnt_times - cnt_times_first_half) > exp_repeats - exp_repeats
        / 2;

-- CHECK kept
-- Must return no rows. In B every seed has its tally of flights on each board, and its first and last ticket
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000000
     AND mad_tgt_number * 100000000 + 99999999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION' JOIN experiment JOIN barrel
     LEFT JOIN flight_tally ON tly_prd_id = prd_id AND tly_brl_id = brl_id
WHERE mad_run_id = :run AND exp_id = 'R062B' AND (tly_flights IS NOT exp_repeats * brl_particles
      OR (SELECT COUNT(*) FROM example_ticket WHERE ext_prd_id = prd_id AND 7 = (
              SELECT COUNT(DISTINCT value) FROM json_each('[' || REPLACE(ext_numbers, ' ', ',') || ']')
                  WHERE type = 'integer')) <> 2);
