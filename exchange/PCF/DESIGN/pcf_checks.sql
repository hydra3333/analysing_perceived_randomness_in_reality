-- pcf_checks.sql: what must hold in a PCF database. Each SELECT gives the faults it finds: none is a pass. :run is the run
-- whose work is looked at. Above each stand its name and what must hold. The program runs them after its last draw.

-- check belongs: a prediction, the run's work it is part of, its recipe and its launches are of the same draw, way and seed
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id LEFT JOIN launch_set ON lcs_id = prd_lcs_id JOIN experiment
     LEFT JOIN way ON way_id = rcp_way_id
WHERE mad_run_id = :run AND (prd_tgt_number <> mad_tgt_number OR (lcs_id IS NOT NULL AND (lcs_tgt_number <> prd_tgt_number
      OR lcs_way_id <> rcp_way_id OR COALESCE(lcs_sed_id, rcp_sed_id) <> rcp_sed_id))
      OR (rcp_kind = 'COMBINATION' AND lcs_id IS NULL AND NOT (exp_id = 'R062B' AND way_initial_vector_type = 'ANY'))
      OR (rcp_kind <> 'COMBINATION' AND lcs_id IS NOT NULL));

-- check paths: a particle's path is of its own draw and board
SELECT stt_lcs_id FROM made JOIN launch_set ON lcs_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     JOIN start ON stt_lcs_id = lcs_id JOIN path ON pth_id = stt_pth_id
WHERE mad_run_id = :run AND (pth_tgt_number <> lcs_tgt_number OR pth_brl_id <> stt_brl_id);

-- check flights: a prediction of A has a flight for every number but the last ones, in order, each caught by another number
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION' JOIN experiment JOIN barrel
WHERE mad_run_id = :run AND exp_keeps_flights
      AND (SELECT COUNT(*) || ' ' || MIN(flt_order) || ' ' || MAX(flt_order) || ' ' || COUNT(DISTINCT flt_number) FROM flight
           WHERE flt_prd_id = prd_id AND flt_brl_id = brl_id)
          IS NOT FORMAT('%d 1 %d %d', brl_numbers - brl_particles, brl_numbers - brl_particles, brl_numbers - brl_particles);

-- check endings: each flight ended at a box of its own path that holds the number that caught it
SELECT flt_prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     AND prd_mad_id = mad_id JOIN flight ON flt_prd_id = prd_id JOIN barrel ON brl_id = flt_brl_id
     JOIN start ON stt_lcs_id = prd_lcs_id AND stt_brl_id = flt_brl_id AND stt_particle = (flt_order - 1) % brl_particles + 1
     JOIN number_before ON nbf_tgt_number = prd_tgt_number AND nbf_brl_id = flt_brl_id AND nbf_number = flt_number
     LEFT JOIN path_box ON pbx_pth_id = stt_pth_id AND pbx_launch = flt_launch AND pbx_millionths = flt_millionths
          AND pbx_tie_rank = nbf_tie_rank AND pbx_row = flt_row AND pbx_col = flt_col
WHERE mad_run_id = :run AND pbx_number IS NOT flt_number;

-- check tickets: A's TOP is the numbers caught first, and none of its WORST was ever caught (flights, sevens say the rest)
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION' JOIN experiment
     JOIN ticket AS top ON top.tkt_prd_id = prd_id AND top.tkt_end = 'TOP'
     JOIN ticket AS worst ON worst.tkt_prd_id = prd_id AND worst.tkt_end = 'WORST' CROSS JOIN flight ON flt_prd_id = prd_id
WHERE mad_run_id = :run AND exp_keeps_flights
GROUP BY prd_id
HAVING GROUP_CONCAT(flt_number, ' ' ORDER BY flt_number) FILTER (WHERE flt_brl_id = 1 AND flt_order <= 7) IS NOT top.tkt_numbers
    OR SUM(flt_brl_id = 1 AND INSTR(' ' || worst.tkt_numbers || ' ', ' ' || flt_number || ' ') > 0) > 0
    OR MAX(flt_number) FILTER (WHERE flt_brl_id = 2 AND flt_order = 1) IS NOT top.tkt_powerball
    OR SUM(flt_brl_id = 2 AND flt_number = worst.tkt_powerball) > 0;

-- check ranks: B's TOP is the numbers with the highest counts and its WORST those with the lowest, the five seeds' too
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind IN ('COMBINATION', 'FIVE_SEEDS') JOIN experiment
     JOIN ticket AS top ON top.tkt_prd_id = prd_id AND top.tkt_end = 'TOP'
     JOIN ticket AS worst ON worst.tkt_prd_id = prd_id AND worst.tkt_end = 'WORST'
WHERE mad_run_id = :run AND exp_id = 'R062B' AND top.tkt_numbers || '/' || worst.tkt_numbers || '/'
          || COALESCE(top.tkt_powerball, '') || '/' || COALESCE(worst.tkt_powerball, '') IS NOT (
      SELECT GROUP_CONCAT(number, ' ' ORDER BY number) FILTER (WHERE barrel = 'MAIN' AND place <= 7) || '/'
          || GROUP_CONCAT(number, ' ' ORDER BY number) FILTER (WHERE barrel = 'MAIN' AND place > brl_numbers - 7) || '/'
          || COALESCE(MAX(number) FILTER (WHERE barrel = 'POWERBALL' AND place = 1), '') || '/'
          || COALESCE(MAX(number) FILTER (WHERE barrel = 'POWERBALL' AND place = brl_numbers), '')
      FROM v_count JOIN barrel ON brl_name = barrel WHERE prediction = prd_id);

-- check sevens: a ticket is seven different numbers of the barrel, and has a Powerball in that game alone
SELECT tkt_prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     AND prd_mad_id = mad_id JOIN ticket ON tkt_prd_id = prd_id JOIN experiment JOIN barrel ON brl_id = 1
WHERE mad_run_id = :run AND ((SELECT COUNT(DISTINCT value) FROM json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']')
          WHERE value BETWEEN 1 AND brl_numbers) <> 7 OR json_array_length('[' || REPLACE(tkt_numbers, ' ', ',') || ']') <> 7
      OR (tkt_powerball BETWEEN 1 AND 20) IS NOT CASE exp_game WHEN 'POWERBALL' THEN 1 END);

-- check ties: the tie order of a draw and barrel has every place once
SELECT nbf_tgt_number FROM made JOIN number_before ON nbf_tgt_number = mad_tgt_number JOIN barrel ON brl_id = nbf_brl_id
WHERE mad_run_id = :run
GROUP BY nbf_tgt_number, nbf_brl_id
HAVING COUNT(*) <> brl_numbers OR COUNT(DISTINCT nbf_tie_rank) <> brl_numbers OR MIN(nbf_tie_rank) <> 1 OR MAX(nbf_tie_rank) <> brl_numbers;

-- check bins: what the bins say was caught is what the flights say
SELECT bin_tgt_number FROM (
    SELECT bin_tgt_number, bin_brl_id, bin_end, SUM(bin_caught) AS caught FROM chance_bin
    WHERE bin_tgt_number IN (SELECT mad_tgt_number FROM made WHERE mad_run_id = :run) GROUP BY 1, 2, 3)
JOIN experiment JOIN barrel ON brl_id = bin_brl_id
WHERE caught <> (SELECT COUNT(*) FROM prediction JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION'
                 WHERE prd_id BETWEEN bin_tgt_number * 100000 AND bin_tgt_number * 100000 + 99999)
                * CASE WHEN exp_id = 'R062B' THEN exp_repeats * brl_particles WHEN bin_end = 'TOP' THEN brl_particles
                       ELSE brl_numbers - 2 * brl_particles END;

-- check scores: a score is what counting the ticket against the draw gives again
SELECT scr_prd_id FROM score JOIN ticket ON tkt_prd_id = scr_prd_id AND tkt_end = scr_end JOIN prediction ON prd_id = scr_prd_id
     JOIN draw ON drw_number = prd_tgt_number JOIN experiment
WHERE scr_run_id = :run AND (
      scr_hits <> (SELECT COUNT(*) FROM json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']') JOIN drawn
                   ON dwn_drw_number = prd_tgt_number AND dwn_number = value)
      OR scr_from_last <> (SELECT COUNT(*) FROM json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']') JOIN drawn
                   ON dwn_drw_number = prd_tgt_number - 1 AND dwn_number = value)
      OR scr_extra <> CASE exp_game WHEN 'POWERBALL' THEN tkt_powerball = drw_powerball ELSE
                   (SELECT COUNT(*) FROM json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']') JOIN scoring_only
                    ON sco_drw_number = prd_tgt_number AND sco_number = value) END);

-- check missing: no ticket of a draw that is known is without its score
SELECT tkt_prd_id FROM draw JOIN prediction ON prd_id BETWEEN drw_number * 100000 AND drw_number * 100000 + 99999
     JOIN ticket ON tkt_prd_id = prd_id LEFT JOIN score ON scr_prd_id = tkt_prd_id AND scr_end = tkt_end
WHERE scr_prd_id IS NULL AND :run IS NOT NULL;

-- check counts: in B every seed has a count for every number, noughts too, and together they are the repeats x the particles
SELECT prd_id FROM made JOIN prediction ON prd_id BETWEEN mad_tgt_number * 100000 AND mad_tgt_number * 100000 + 99999
     AND prd_mad_id = mad_id JOIN recipe ON rcp_id = prd_rcp_id AND rcp_kind = 'COMBINATION' JOIN experiment JOIN barrel
     LEFT JOIN capture_count ON cnt_prd_id = prd_id AND cnt_brl_id = brl_id
WHERE mad_run_id = :run AND exp_id = 'R062B'
GROUP BY prd_id, brl_id
HAVING COUNT(cnt_number) <> brl_numbers OR SUM(cnt_times) <> exp_repeats * brl_particles;
