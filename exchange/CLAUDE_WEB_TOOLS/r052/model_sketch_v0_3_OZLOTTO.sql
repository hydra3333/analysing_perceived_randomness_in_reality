-- ======================================================================================================
-- WHAT THIS FILE IS FOR
--   R-052 stage 3: the one supplied view whose fields differ by game, v_draw_wide, in OZLOTTO's form.
--   A SKETCH for review, version 0.3. The owner's lean (entry 1390, D3): a draw on one line, as drawn.
-- WHICH GAME, AND WHICH VERSION OF THE DEFINITION
--   OZLOTTO; definition version 3.
-- WHICH PART OF THE DESIGN IT CARRIES OUT
--   exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, section 6.
-- WHAT RUNS IT, AND AFTER WHAT
--   The check and the two generators, after model_sketch_v0_3.sql.
-- WRITTEN BY HAND, OR MADE BY A TOOL
--   By hand.
-- HOW TO READ IT
--   The same view name in both games' databases. A number's place is its drawn order WITHIN ITS KIND (the
--   mains 1 to 7; the supplementaries 1 to 3): no order across the kinds is recorded or implied. Every
--   number is NULL at the pending draw.
-- ======================================================================================================

CREATE VIEW v_draw_wide AS                    -- vdw: a draw on one row, its numbers as drawn
SELECT drw_number AS vdw_drw_number, drw_has_drawn_results AS vdw_has_drawn_results,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 1 THEN dnm_number END) AS vdw_as_drawn_ball_1,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 2 THEN dnm_number END) AS vdw_as_drawn_ball_2,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 3 THEN dnm_number END) AS vdw_as_drawn_ball_3,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 4 THEN dnm_number END) AS vdw_as_drawn_ball_4,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 5 THEN dnm_number END) AS vdw_as_drawn_ball_5,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 6 THEN dnm_number END) AS vdw_as_drawn_ball_6,
       max(CASE WHEN dnm_role = 'MAIN' AND dnm_drawn_order = 7 THEN dnm_number END) AS vdw_as_drawn_ball_7,
       max(CASE WHEN dnm_is_supplementary = 1 AND dnm_drawn_order = 1 THEN dnm_number END)
           AS vdw_as_drawn_supp_ball_1,
       max(CASE WHEN dnm_is_supplementary = 1 AND dnm_drawn_order = 2 THEN dnm_number END)
           AS vdw_as_drawn_supp_ball_2,
       max(CASE WHEN dnm_is_supplementary = 1 AND dnm_drawn_order = 3 THEN dnm_number END)
           AS vdw_as_drawn_supp_ball_3
FROM draw
LEFT JOIN drawn_number ON dnm_drw_number = drw_number
GROUP BY drw_number;
