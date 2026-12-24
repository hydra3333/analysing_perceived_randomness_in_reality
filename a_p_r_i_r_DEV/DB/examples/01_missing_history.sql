-- EXPLORATION, a worked example of R-052: it shows how to ask, and what it finds counts as suggestive only.
-- Copy it into DB under a name of your own and change it there. To run it, from the DB folder:
--     DB_QUERY.bat POWERBALL examples\01_missing_history.sql
--
-- MISSING HISTORY: which methods lack a scored forecast at some draws, how many, and why; then which ranking
-- reports are not in this database, and why. A method whose first target comes late is "not yet due" before it: that
-- is not a fault, but it makes two methods' whole histories unlike, which matters when they are compared (08).

SELECT vtc_var_identity AS method, vtc_state AS state, count(*) AS draws, min(vtc_drw_number) AS first_draw,
       max(vtc_drw_number) AS last_draw
FROM v_target_coverage
WHERE vtc_state <> 'FORECAST, scored'
GROUP BY vtc_var_identity, vtc_state
ORDER BY method, first_draw;

SELECT rcv_kind AS report, rcv_reason AS why_not_loaded, count(*) AS draws, min(rcv_drw_number) AS first_draw,
       max(rcv_drw_number) AS last_draw
FROM report_coverage
WHERE rcv_is_loaded = 0
GROUP BY rcv_kind, rcv_reason
ORDER BY report, first_draw;
