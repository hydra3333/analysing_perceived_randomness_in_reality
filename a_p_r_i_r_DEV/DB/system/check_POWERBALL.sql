-- ======================================================================================================
-- WHAT THIS FILE IS FOR
--   The checks on a finished results database of POWERBALL (R-052): each is one query that returns the rows at
--   fault, and no row when the database is sound. A build runs them all on the database it has made and fails
--   if one returns a row; the build's validation report then names the check and shows its rows.
-- WHICH GAME, AND WHICH VERSION OF THE DEFINITION
--   POWERBALL. Version 4, the version of definition_POWERBALL.sql beside it. When a newer version replaces this
--   file, it moves to DB\system\archive as check_POWERBALL_v0004.sql.
-- WHICH PART OF THE DESIGN IT CARRIES OUT
--   doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.2.
-- WHAT RUNS IT, AND AFTER WHAT
--   The loader of DB_BUILD, through DB\system\db_checks.py, after the game's data has been loaded and before
--   the database is given its name. Each check is an ordinary query, and can be run by itself on any database
--   of this version.
-- WRITTEN BY HAND, OR MADE BY A TOOL
--   By hand. But for this header it is the same file as check_OZLOTTO.sql: each check reads the game's own rows
--   (its barrels, its count of supplementaries), so the same query serves both games.
-- HOW TO READ IT
--   A check begins with a line "-- CHECK <name>"; the comment under it says what it must return; then comes its
--   one query. Every column a check returns begins chk_. The two checks SQLite makes itself (PRAGMA
--   foreign_key_check and PRAGMA integrity_check) are run by the loader beside these. So are the checks that
--   need the files a database was built from, which cannot be asked of the database alone: each TARGET line's
--   digest worked out afresh, the science identity's own counts and digests, and every line of both OV-1 files.
--   A ranking CSV's own checks (its headings, keys, forms and counts) are made on the whole file before a row
--   of it is loaded (DB\system\db_report_files.py); the last five checks here hold what was loaded together.
-- ======================================================================================================

-- ---------------------------------------------------------------- the two rows every other check reads

-- CHECK one_build_row_and_one_game_row
--   Must return no rows. A row names the build table or the game table and says how many rows it has, where it
--   must have exactly one; or says that the build names a game that is not this database's.
SELECT 'build' AS chk_what, count(*) AS chk_rows FROM build HAVING count(*) <> 1
UNION ALL
SELECT 'game', count(*) FROM game HAVING count(*) <> 1
UNION ALL
SELECT 'the build names another game: ' || bld_gam_id, 1
FROM build WHERE bld_gam_id NOT IN (SELECT gam_id FROM game);

-- ---------------------------------------------------------------- the draws

-- CHECK draw_numbers_run_unbroken
--   Must return no rows. There is exactly one draw for each number from the game's first draw through N + 1,
--   where N is the build's last accepted draw. A row is a draw number that is missing, or one that is not expected.
WITH RECURSIVE expected (exp_number) AS (
    SELECT gam_first_drw_number FROM game
    UNION ALL
    SELECT exp_number + 1 FROM expected WHERE exp_number <= (SELECT bld_last_drw_number FROM build))
SELECT 'missing' AS chk_what, exp_number AS chk_drw_number
FROM expected WHERE exp_number NOT IN (SELECT drw_number FROM draw)
UNION ALL
SELECT 'not expected', drw_number
FROM draw WHERE drw_number NOT IN (SELECT exp_number FROM expected);

-- CHECK draw_result_flag
--   Must return no rows. drw_has_drawn_results is 1 for every draw through N and 0 for N + 1, the pending draw.
--   A row is a draw whose stored flag says otherwise.
SELECT drw_number AS chk_drw_number, drw_has_drawn_results AS chk_has_drawn_results
FROM draw
WHERE drw_has_drawn_results <> (drw_number <= (SELECT bld_last_drw_number FROM build));

-- CHECK drawn_numbers_complete
--   Must return no rows. Every draw that has results has every number of each of its roles once, in drawn order
--   1 to the role's count: the main barrel's count of mains, one Powerball where the game has that barrel, and
--   the game's count of supplementaries. A row is a draw and a role with the count wanted and what was found; a
--   wanted count of 0 means the game has no such role.
WITH role_count (rc_role, rc_wanted) AS (
    SELECT 'MAIN', bar_drawn_count FROM barrel WHERE bar_id = 'MAIN'
    UNION ALL
    SELECT 'POWERBALL', bar_drawn_count FROM barrel WHERE bar_id = 'POWERBALL'
    UNION ALL
    SELECT 'SUPPLEMENTARY', gam_supplementary_count FROM game WHERE gam_supplementary_count > 0)
SELECT drw_number AS chk_drw_number, rc_role AS chk_role, rc_wanted AS chk_wanted,
       count(dnm_number) AS chk_found, max(dnm_drawn_order) AS chk_last_drawn_order
FROM draw
CROSS JOIN role_count
LEFT JOIN drawn_number ON dnm_drw_number = drw_number AND dnm_role = rc_role
WHERE drw_has_drawn_results = 1
GROUP BY drw_number, rc_role, rc_wanted
HAVING count(dnm_number) <> rc_wanted OR max(dnm_drawn_order) IS NOT rc_wanted
UNION ALL
SELECT dnm_drw_number, dnm_role, 0, count(*), max(dnm_drawn_order)
FROM drawn_number
WHERE dnm_role NOT IN (SELECT rc_role FROM role_count)
GROUP BY dnm_drw_number, dnm_role;

-- CHECK drawn_number_in_range
--   Must return no rows. Every number drawn lies within its barrel's range. A row is a number that does not.
SELECT dnm_drw_number AS chk_drw_number, dnm_role AS chk_role, dnm_drawn_order AS chk_drawn_order,
       dnm_number AS chk_number, bar_low AS chk_low, bar_high AS chk_high
FROM drawn_number
JOIN barrel ON bar_id = dnm_bar_id
WHERE dnm_number NOT BETWEEN bar_low AND bar_high;

-- CHECK pending_draw_has_no_number
--   Must return no rows. The pending draw has no number. A row is a draw without results that has some.
SELECT dnm_drw_number AS chk_drw_number, count(*) AS chk_numbers
FROM drawn_number
JOIN draw ON drw_number = dnm_drw_number
WHERE drw_has_drawn_results = 0
GROUP BY dnm_drw_number;

-- ---------------------------------------------------------------- the keys that must be there, and no others

-- CHECK target_coverage
--   Must return no rows. For every variant and every draw from its first target through N + 1 there is exactly
--   one TARGET line, and none before; every FORECAST through N has a score; a NO_FORECAST and the pending draw
--   have none. A row is a variant and a draw at which v_target_coverage shows a hole or a contradiction.
SELECT vtc_drw_number AS chk_drw_number, vtc_var_identity AS chk_var_identity, vtc_state AS chk_state
FROM v_target_coverage
WHERE vtc_state LIKE 'HOLE:%' OR vtc_state LIKE 'CONTRADICTION:%';

-- CHECK first_target_is_declared
--   Must return no rows. A variant's first target (F) is the game's first draw plus the earlier draws its
--   declaration asks for in this game. A row is a variant whose F is another draw, or that declares no minimum
--   for this game.
SELECT var_identity AS chk_var_identity, var_first_target_drw_number AS chk_first_target,
       gam_first_drw_number + vgm_minimum_earlier_draws AS chk_declared
FROM variant
CROSS JOIN game
LEFT JOIN variant_game ON vgm_var_identity = var_identity AND vgm_game = gam_id
WHERE var_first_target_drw_number IS NOT gam_first_drw_number + vgm_minimum_earlier_draws;

-- CHECK counted_from_follows_established
--   Must return no rows. Where a variant's established draw (E) is known, the fingerprint recorded with it is the
--   variant's own, and the draw the variant counts from is E + 1. A row is a variant for which either differs.
SELECT var_identity AS chk_var_identity, var_established_drw_number AS chk_established,
       var_counted_from_drw_number AS chk_counted_from,
       var_in_place_fingerprint = var_fingerprint AS chk_fingerprint_is_its_own
FROM variant
WHERE var_established_drw_number IS NOT NULL
  AND (var_counted_from_drw_number IS NOT var_established_drw_number + 1
       OR var_in_place_fingerprint <> var_fingerprint);

-- CHECK last_target_and_last_scored
--   Must return no rows. A variant's last target and last scored draw, as the science identity records them, are
--   those of its lines in this database. A row is a variant for which either differs.
WITH last_line (ll_var_identity, ll_last_target, ll_last_scored) AS (
    SELECT var_identity,
           (SELECT max(fct_drw_number) FROM forecast WHERE fct_var_identity = var_identity),
           (SELECT max(scg_drw_number) FROM scoring WHERE scg_var_identity = var_identity)
    FROM variant)
SELECT var_identity AS chk_var_identity, var_last_target_drw_number AS chk_recorded_last_target,
       ll_last_target AS chk_last_target, var_last_scored_drw_number AS chk_recorded_last_scored,
       ll_last_scored AS chk_last_scored
FROM variant
JOIN last_line ON ll_var_identity = var_identity
WHERE var_last_target_drw_number IS NOT ll_last_target OR var_last_scored_drw_number IS NOT ll_last_scored;

-- ---------------------------------------------------------------- each forecast

-- CHECK forecast_numbers_complete
--   Must return no rows. A FORECAST has every number of each barrel once, in places 1 to the barrel's size, each
--   place once. A row is a FORECAST and a barrel with the count wanted and what was found.
SELECT fct_drw_number AS chk_drw_number, fct_var_identity AS chk_var_identity, bar_id AS chk_bar_id,
       bar_high - bar_low + 1 AS chk_wanted, count(fnm_number) AS chk_numbers, min(fnm_number) AS chk_lowest,
       max(fnm_number) AS chk_highest, max(fnm_frozen_place) AS chk_last_place
FROM forecast
CROSS JOIN barrel
LEFT JOIN forecast_number ON fnm_drw_number = fct_drw_number AND fnm_var_identity = fct_var_identity
                         AND fnm_bar_id = bar_id
WHERE fct_status = 'FORECAST'
GROUP BY fct_drw_number, fct_var_identity, bar_id, bar_low, bar_high
HAVING count(fnm_number) <> bar_high - bar_low + 1 OR min(fnm_number) IS NOT bar_low
    OR max(fnm_number) IS NOT bar_high OR max(fnm_frozen_place) IS NOT bar_high - bar_low + 1;

-- CHECK forecast_scores_never_rise
--   Must return no rows. Along the places of a ranking the method's scores never rise. A row is a place whose
--   score is greater than the score of the place before it.
SELECT later.fnm_drw_number AS chk_drw_number, later.fnm_var_identity AS chk_var_identity,
       later.fnm_bar_id AS chk_bar_id, later.fnm_frozen_place AS chk_frozen_place,
       earlier.fnm_forecast_score AS chk_score_of_the_place_before, later.fnm_forecast_score AS chk_score
FROM forecast_number AS later
JOIN forecast_number AS earlier ON earlier.fnm_drw_number = later.fnm_drw_number
                               AND earlier.fnm_var_identity = later.fnm_var_identity
                               AND earlier.fnm_bar_id = later.fnm_bar_id
                               AND earlier.fnm_frozen_place = later.fnm_frozen_place - 1
WHERE later.fnm_forecast_score > earlier.fnm_forecast_score;

-- CHECK tickets_complete
--   Must return no rows. A FORECAST has a TOP and a WORST ticket in each barrel, each with as many numbers as the
--   barrel has drawn, in positions 1 to that count. A row is a ticket with the count wanted and what was found.
WITH ticket_type (tt_type) AS (VALUES ('TOP'), ('WORST'))
SELECT fct_drw_number AS chk_drw_number, fct_var_identity AS chk_var_identity, bar_id AS chk_bar_id,
       tt_type AS chk_type, bar_drawn_count AS chk_wanted, count(tkn_number) AS chk_numbers,
       max(tkn_position) AS chk_last_position
FROM forecast
CROSS JOIN barrel
CROSS JOIN ticket_type
LEFT JOIN ticket_number ON tkn_drw_number = fct_drw_number AND tkn_var_identity = fct_var_identity
                       AND tkn_bar_id = bar_id AND tkn_type = tt_type
WHERE fct_status = 'FORECAST'
GROUP BY fct_drw_number, fct_var_identity, bar_id, tt_type, bar_drawn_count
HAVING count(tkn_number) <> bar_drawn_count OR max(tkn_position) IS NOT bar_drawn_count;

-- CHECK top_is_the_first_places
--   Must return no rows. TOP is the first places of the ranking, in order: its number in position p is the number
--   in place p. A row is a number of a TOP ticket that is in another place. No tie is broken again.
SELECT tkn_drw_number AS chk_drw_number, tkn_var_identity AS chk_var_identity, tkn_bar_id AS chk_bar_id,
       tkn_position AS chk_position, tkn_number AS chk_number, fnm_frozen_place AS chk_frozen_place
FROM ticket_number
JOIN forecast_number ON fnm_drw_number = tkn_drw_number AND fnm_var_identity = tkn_var_identity
                    AND fnm_bar_id = tkn_bar_id AND fnm_number = tkn_number
WHERE tkn_type = 'TOP' AND fnm_frozen_place <> tkn_position;

-- CHECK worst_is_the_last_places_from_the_back
--   Must return no rows. WORST is the last places of the ranking taken from the back: its number in position 1
--   is the number in the last place, position 2 the place before it, and so on. A row is a number of a WORST
--   ticket that is in another place.
SELECT tkn_drw_number AS chk_drw_number, tkn_var_identity AS chk_var_identity, tkn_bar_id AS chk_bar_id,
       tkn_position AS chk_position, tkn_number AS chk_number, fnm_frozen_place AS chk_frozen_place,
       bar_high - bar_low + 2 - tkn_position AS chk_place_wanted
FROM ticket_number
JOIN forecast_number ON fnm_drw_number = tkn_drw_number AND fnm_var_identity = tkn_var_identity
                    AND fnm_bar_id = tkn_bar_id AND fnm_number = tkn_number
JOIN barrel ON bar_id = tkn_bar_id
WHERE tkn_type = 'WORST' AND fnm_frozen_place <> bar_high - bar_low + 2 - tkn_position;

-- CHECK no_forecast_has_nothing_beneath
--   Must return no rows. A NO_FORECAST has no number (and so no ticket; target_coverage shows that it has no
--   score). A row is a NO_FORECAST with how many numbers lie beneath it.
SELECT fct_drw_number AS chk_drw_number, fct_var_identity AS chk_var_identity, count(*) AS chk_numbers
FROM forecast
JOIN forecast_number ON fnm_drw_number = fct_drw_number AND fnm_var_identity = fct_var_identity
WHERE fct_status = 'NO_FORECAST'
GROUP BY fct_drw_number, fct_var_identity;

-- ---------------------------------------------------------------- each score

-- CHECK scoring_names_its_forecast
--   Must return no rows. The forecast digest a score carries is the digest of the forecast it stands beneath.
--   A row is a score that names another forecast.
SELECT scg_drw_number AS chk_drw_number, scg_var_identity AS chk_var_identity,
       scg_fct_content_digest AS chk_digest_in_the_score, fct_content_digest AS chk_digest_of_the_forecast
FROM scoring
JOIN forecast ON fct_drw_number = scg_drw_number AND fct_var_identity = scg_var_identity
WHERE scg_fct_content_digest <> fct_content_digest;

-- CHECK scoring_has_two_results
--   Must return no rows. A score has exactly two results, its TOP ticket's and its WORST ticket's. A row is a
--   score with how many it has.
SELECT scg_drw_number AS chk_drw_number, scg_var_identity AS chk_var_identity, count(tkr_type) AS chk_results
FROM scoring
LEFT JOIN ticket_result ON tkr_drw_number = scg_drw_number AND tkr_var_identity = scg_var_identity
GROUP BY scg_drw_number, scg_var_identity
HAVING count(tkr_type) <> 2;

-- CHECK ticket_result_fields_fit_the_game
--   Must return no rows. The Powerball matches are filled in exactly where the game has a Powerball barrel, the
--   supplementary matches exactly where the game has supplementaries, and a division is 0 (no prize) or one of
--   the game's own. A row is a result that breaks one of the three.
SELECT tkr_drw_number AS chk_drw_number, tkr_var_identity AS chk_var_identity, tkr_type AS chk_type,
       tkr_powerball_matches AS chk_powerball_matches, tkr_supplementary_matches AS chk_supplementary_matches,
       tkr_division AS chk_division
FROM ticket_result
CROSS JOIN game
WHERE (tkr_powerball_matches IS NOT NULL) <> EXISTS (SELECT 1 FROM barrel WHERE bar_id = 'POWERBALL')
   OR (tkr_supplementary_matches IS NOT NULL) <> (gam_supplementary_count > 0)
   OR (tkr_division <> 0 AND tkr_division NOT IN (SELECT dvn_number FROM division));

-- CHECK main_and_powerball_matches_agree_with_the_draw
--   Must return no rows. A result's stored counts of main hits and, in Powerball, of the Powerball are the counts of
--   the ticket's numbers that were drawn in their own barrel, worked out afresh from the ticket and the draw. The
--   stored counts are kept as they are; this only holds them. A row is a result whose stored count differs, with
--   the barrel.
WITH afresh (af_drw_number, af_var_identity, af_type, af_bar_id, af_matches) AS (
    SELECT vth_drw_number, vth_var_identity, vth_type, vth_bar_id, sum(vth_was_drawn)
    FROM v_ticket_number_hit
    GROUP BY vth_drw_number, vth_var_identity, vth_type, vth_bar_id)
SELECT tkr_drw_number AS chk_drw_number, tkr_var_identity AS chk_var_identity, tkr_type AS chk_type,
       bar_id AS chk_bar_id, af_matches AS chk_afresh,
       CASE bar_id WHEN 'MAIN' THEN tkr_main_matches ELSE tkr_powerball_matches END AS chk_stored
FROM ticket_result
CROSS JOIN barrel
LEFT JOIN afresh ON af_drw_number = tkr_drw_number AND af_var_identity = tkr_var_identity AND af_type = tkr_type
                AND af_bar_id = bar_id
WHERE CASE bar_id WHEN 'MAIN' THEN tkr_main_matches ELSE tkr_powerball_matches END IS NOT af_matches;

-- CHECK supplementary_matches_agree_with_the_draw
--   Must return no rows. Where a result carries a count of supplementary matches, it is the count of the ticket's
--   main numbers that were drawn as supplementaries, worked out afresh from the ticket and the draw. A row is a
--   result whose stored count differs.
WITH afresh (af_drw_number, af_var_identity, af_type, af_matches) AS (
    SELECT vth_drw_number, vth_var_identity, vth_type, sum(vth_supplementary_drawn_order > 0)
    FROM v_ticket_number_hit
    WHERE vth_bar_id = 'MAIN'
    GROUP BY vth_drw_number, vth_var_identity, vth_type)
SELECT tkr_drw_number AS chk_drw_number, tkr_var_identity AS chk_var_identity, tkr_type AS chk_type,
       tkr_supplementary_matches AS chk_stored, af_matches AS chk_afresh
FROM ticket_result
LEFT JOIN afresh ON af_drw_number = tkr_drw_number AND af_var_identity = tkr_var_identity AND af_type = tkr_type
WHERE tkr_supplementary_matches IS NOT NULL AND tkr_supplementary_matches IS NOT af_matches;

-- ---------------------------------------------------------------- the method figures

-- CHECK method_figures_complete
--   Must return no rows. Every score has one row of method figures for each barrel. A row is a score and a
--   barrel with none.
SELECT scg_drw_number AS chk_drw_number, scg_var_identity AS chk_var_identity, bar_id AS chk_bar_id
FROM scoring
CROSS JOIN barrel
LEFT JOIN method_draw_figure ON mdf_drw_number = scg_drw_number AND mdf_var_identity = scg_var_identity
                            AND mdf_bar_id = bar_id
WHERE mdf_drw_number IS NULL;

-- CHECK method_figure_means
--   Must return no rows. Each mean is its total over the count of numbers drawn from the barrel. A row is a
--   figure whose mean mid-rank or mean frozen place is not.
SELECT mdf_drw_number AS chk_drw_number, mdf_var_identity AS chk_var_identity, mdf_bar_id AS chk_bar_id,
       mdf_mean_mid_rank AS chk_mean_mid_rank, mdf_mid_rank_total / bar_drawn_count AS chk_mid_rank_wanted,
       mdf_mean_frozen_place AS chk_mean_frozen_place,
       CAST(mdf_frozen_place_total AS REAL) / bar_drawn_count AS chk_frozen_place_wanted
FROM method_draw_figure
JOIN barrel ON bar_id = mdf_bar_id
WHERE mdf_mean_mid_rank <> mdf_mid_rank_total / bar_drawn_count
   OR mdf_mean_frozen_place <> CAST(mdf_frozen_place_total AS REAL) / bar_drawn_count;

-- CHECK mid_rank_total_agrees_with_the_view
--   Must return no rows. The stored total of the drawn numbers' mid-ranks is the sum of v_forecast_number_rank's
--   mid-ranks over the numbers drawn from that barrel (a supplementary is not one), so that the view and the
--   reviewed figure hold each other. A row is a figure whose stored total differs from the view's.
WITH from_the_view (fv_drw_number, fv_var_identity, fv_bar_id, fv_total) AS (
    SELECT vfr_drw_number, vfr_var_identity, vfr_bar_id, sum(vfr_mid_rank)
    FROM v_forecast_number_rank
    JOIN drawn_number ON dnm_drw_number = vfr_drw_number AND dnm_bar_id = vfr_bar_id AND dnm_number = vfr_number
                     AND dnm_is_supplementary = 0
    GROUP BY vfr_drw_number, vfr_var_identity, vfr_bar_id)
SELECT mdf_drw_number AS chk_drw_number, mdf_var_identity AS chk_var_identity, mdf_bar_id AS chk_bar_id,
       mdf_mid_rank_total AS chk_stored, fv_total AS chk_from_the_view
FROM method_draw_figure
LEFT JOIN from_the_view ON fv_drw_number = mdf_drw_number AND fv_var_identity = mdf_var_identity
                       AND fv_bar_id = mdf_bar_id
WHERE mdf_mid_rank_total IS NOT fv_total;

-- ---------------------------------------------------------------- the two OV-1 series

-- CHECK ov1_six_logs_a_line
--   Must return no rows. Every line of a series has six log entries, one for each lambda, a line whose factor is
--   exactly one too. A row is a line with how many it has.
SELECT ovl_ovs_id AS chk_ovs_id, ovl_drw_number AS chk_drw_number, count(ovg_ovd_index) AS chk_logs
FROM ov1_line
LEFT JOIN ov1_log ON ovg_ovs_id = ovl_ovs_id AND ovg_drw_number = ovl_drw_number
GROUP BY ovl_ovs_id, ovl_drw_number
HAVING count(ovg_ovd_index) <> 6;

-- CHECK ov1_a_weight_for_each_main_number
--   Must return no rows. Every line of a series has one weight for each number of the main barrel. A row is a
--   line with the count wanted and what was found.
SELECT ovl_ovs_id AS chk_ovs_id, ovl_drw_number AS chk_drw_number, bar_high - bar_low + 1 AS chk_wanted,
       count(ovw_number) AS chk_weights, min(ovw_number) AS chk_lowest, max(ovw_number) AS chk_highest
FROM ov1_line
CROSS JOIN barrel
LEFT JOIN ov1_weight ON ovw_ovs_id = ovl_ovs_id AND ovw_drw_number = ovl_drw_number
WHERE bar_id = 'MAIN'
GROUP BY ovl_ovs_id, ovl_drw_number, bar_low, bar_high
HAVING count(ovw_number) <> bar_high - bar_low + 1 OR min(ovw_number) IS NOT bar_low
    OR max(ovw_number) IS NOT bar_high;

-- ---------------------------------------------------------------- the ranking reports

-- CHECK every_draw_is_a_report_endpoint_with_its_three_kinds
--   Must return no rows. Every draw of the database is a report endpoint, and has exactly one row of
--   report_coverage for each of the three kinds of CSV, whatever was kept. A row is a draw with how many kinds it
--   has, or an endpoint or a coverage row of something that is no draw.
SELECT drw_number AS chk_drw_number, count(rep_drw_number) AS chk_endpoints, count(rcv_kind) AS chk_kinds
FROM draw
LEFT JOIN report_endpoint ON rep_drw_number = drw_number
LEFT JOIN report_coverage ON rcv_drw_number = rep_drw_number
GROUP BY drw_number
HAVING count(rep_drw_number) = 0 OR count(rcv_kind) <> 3
UNION ALL
SELECT rep_drw_number, 1, 0 FROM report_endpoint WHERE rep_drw_number NOT IN (SELECT drw_number FROM draw)
UNION ALL
SELECT rcv_drw_number, 0, 1 FROM report_coverage
WHERE rcv_drw_number NOT IN (SELECT rep_drw_number FROM report_endpoint);

-- CHECK a_loaded_report_is_of_a_draw_that_is_eligible_held_and_not_pending
--   Must return no rows. A CSV is loaded only for a draw a report can run to, which the inventory holds and does
--   not mark pending; and what the inventory says is known for every draw or for none. A row is a loaded CSV
--   whose endpoint says otherwise, or a database whose endpoints are known for some draws only.
SELECT rcv_drw_number AS chk_drw_number, rcv_kind AS chk_kind, rep_is_eligible AS chk_is_eligible,
       rep_is_held AS chk_is_held, rep_is_pending AS chk_is_pending
FROM report_coverage
JOIN report_endpoint ON rep_drw_number = rcv_drw_number
WHERE rcv_is_loaded = 1 AND NOT (rep_is_eligible = 1 AND rep_is_held IS 1 AND rep_is_pending IS 0)
UNION ALL
SELECT min(rep_drw_number), 'held is known for some draws only', NULL, count(rep_is_held), NULL
FROM report_endpoint
HAVING count(rep_is_held) NOT IN (0, count(*));

-- CHECK a_report_has_rows_only_where_it_is_loaded
--   Must return no rows. A track file's own facts and a method file's are there for exactly the draws whose CSV
--   of that kind is loaded, and no row of the three row tables is of a draw whose CSV is not. A row names the
--   table and the draw.
SELECT 'track_ranking' AS chk_table, trr_drw_number AS chk_drw_number FROM track_ranking
WHERE trr_drw_number NOT IN (SELECT rcv_drw_number FROM report_coverage
                             WHERE rcv_kind = 'TRACKS' AND rcv_is_loaded = 1)
UNION ALL
SELECT 'method_ranking', mtr_drw_number FROM method_ranking
WHERE mtr_drw_number NOT IN (SELECT rcv_drw_number FROM report_coverage
                             WHERE rcv_kind = 'METHODS' AND rcv_is_loaded = 1)
UNION ALL
SELECT 'report_coverage: a loaded ' || rcv_kind || ' file has no facts of its own', rcv_drw_number
FROM report_coverage
WHERE rcv_is_loaded = 1
  AND ((rcv_kind = 'TRACKS' AND rcv_drw_number NOT IN (SELECT trr_drw_number FROM track_ranking))
    OR (rcv_kind = 'METHODS' AND rcv_drw_number NOT IN (SELECT mtr_drw_number FROM method_ranking)))
UNION ALL
SELECT DISTINCT 'hit_rate', hit_drw_number FROM hit_rate
WHERE hit_drw_number NOT IN (SELECT rcv_drw_number FROM report_coverage
                             WHERE rcv_kind = 'HIT_RATES' AND rcv_is_loaded = 1);

-- CHECK the_fair_reference_agrees_with_the_hit_rate_files
--   Must return no rows. Wherever a hit-rate file gives a fair rate, it is the fair reference's own rate of that
--   event, the same number; and its expectation is the track's scored draws times that rate. A row is a hit rate
--   with the file's figures and the reference's.
SELECT hit_drw_number AS chk_drw_number, hit_var_identity AS chk_var_identity, hit_type AS chk_type,
       hit_evt_id AS chk_evt_id, hit_fair_rate AS chk_file_fair_rate, evt_fair_rate AS chk_fair_rate,
       hit_expected AS chk_file_expected, hit_scored * evt_fair_rate AS chk_expected
FROM hit_rate
JOIN event ON evt_id = hit_evt_id
WHERE hit_fair_rate IS NOT NULL
  AND (hit_fair_rate <> evt_fair_rate
    OR hit_expected IS NULL
    OR abs(hit_expected - hit_scored * evt_fair_rate) > 0.000000001 * (1 + abs(hit_expected)));

-- CHECK the_fair_reference_agrees_with_the_track_files_luck
--   Must return no rows. Wherever a track file gives luck's main hits or luck's prizes, each is the track's
--   scored draws times the fair reference's own figure a draw. A row is a track with the file's figures and the
--   reference's.
SELECT trk_drw_number AS chk_drw_number, trk_var_identity AS chk_var_identity, trk_type AS chk_type,
       trk_main_luck AS chk_file_main_luck, trk_scored * bar_fair_hits_a_draw AS chk_main_luck,
       trk_prize_luck AS chk_file_prize_luck, trk_scored * gam_fair_any_prize AS chk_prize_luck
FROM track_result
CROSS JOIN game
JOIN barrel ON bar_id = 'MAIN'
WHERE (trk_main_luck IS NOT NULL
       AND abs(trk_main_luck - trk_scored * bar_fair_hits_a_draw) > 0.000000001 * (1 + abs(trk_main_luck)))
   OR (trk_prize_luck IS NOT NULL
       AND abs(trk_prize_luck - trk_scored * gam_fair_any_prize) > 0.000000001 * (1 + abs(trk_prize_luck)));
