# RAT-174 E_033 route-2 optimisation code review - PASS

14 December 2026. Actual source at 043de43, entry1137. Ratification
1136, note d3a0447, review1f054a4f. Core blob
0434f4e92d63a2c45f26fe45ffa178771126babe, tests
81291cd71db805fb7c334fdb696e10b16313c6a7.

Scientific implementation PASS. Adjugate/determinant correct for
2x2 and 3x3; raw normal matrix prepared once per step; all integer
arithmetic, skip singular, normalise denominator, strict cross-
multiplication in ascending order, use second row for cosine,
one Fraction at selected step. Independent of centred route1.
Exact source comparison confirms route_one unchanged byte for
byte and span_of/compute/verify onward unchanged. Only core
route2/helper/docstring and E011/E033 tests changed in DEV.
Shared helper and every other method unaffected; rule1119 PASS.
No template, reporting or engine change.

Frozen reference comparison: both original functions equal after
normalising reference_ names, e33 prefixes, line wrap of error
message and whitespace. No dependence on replacement adjugate.
All original substantive tests retained. New tests check 27
barrel/span cases (nine invented legal histories, three spans each),
all three configurations, exact chosen step and Fraction every
number, eight pinned examples, adjugate 2x2/3x3. Meets owner
condition. Cloud 19 family tests, planted faults, interfaces,
1360 OK/5 skipped 889s and timings are Claude-reported, not
independently rerun by reviewer.

Additional actual independent JS BigInt scratch check using
512 integers parsed from actual frozen table: seeded invented
legal histories for each 7/35,1/20,7/47, spans52,104 and FULL
452/452/239, nine cases, 306 selected step/score pairs, 75182
eligible number-step comparisons. Raw adjugate and separately
centred integer Cramer formula agree exactly on ESS (account
for factor L) and cosine coefficient at every step, and all
selected steps. PASS. This is a scratch transcription/check,
not direct execution of production Python, Windows or full suite.

## Native proof - important correction to predicted comparator output

Read actual deploy/compare_science_with_backup.py blob
28e8e3df60529b8c99b916ce63cd94fa918fc1af, forecast_engine,
variant_lists.make_header, scoring.score_content, research_job
and method_flags.settle_in_place.

Claude is right to expect RESULT: DIFFERENT / exit1, not SAME.
But "no content field" is incorrect: variant fingerprint is
inside forecast CONTENT (not its envelope). The forecast content
digest includes it; the score CONTENT references that digest.
Expected non-allowed differences ONLY:
- three E033 IN_PLACE_SINCE files: fingerprint; establishment
  dates/draws must stay identical here (same accepted draws and
  same initial establishment, assuming backup after entry1134);
- E033 forecast AND score list headers: variant_fingerprint;
- forecast lines: content.configuration.variant_fingerprint
  and content_digest;
- score lines: content.forecast_content_digest.
Time/other existing allowed differences as the tool states.
No new scientific differences: forecast permitted-view digest,
status, scores, rank, TOP/WORST, score outcomes/matches/divisions,
both OV1 series and other methods unchanged (per existing
allowed audit rules). No missing/unexpected records. Same
engine, same accepted files. No blanket exemption of content.

At current PB452/OZ239 and unchanged histories: E033 new/recomputed
PB1099 forecasts/1096 scores; OZ460/457. Comparator counts list
headers as separate findings, so changed counts expected PB
forecast1102/score1099; OZ forecast463/score460; METHODS3.
Check against actual log and backup rather than assume.
A legitimate DIFFERENT is not proof of unchanged science until
the full differences are checked. The default comparator prints
only first20 of each kind per game; summary count alone cannot
exclude a second scientific field on a later already-changed line.
Do not change the permanent comparator. For this one proof,
Claude to supply a simple read-only invocation of the same
existing tool with NAMED_AT_MOST raised (e.g. 100000) and redirect
output to owner-chosen scratch under D:\DELETE_ME, or a small
read-only summary of ALL field-name signatures. Review every
finding/signature, not first20; no new permanent mechanism.
An example from DEV, plain CMD, no modification to tool:
.venv\Scripts\python.exe -I -B -c "import sys; sys.path.insert(0, 'deploy'); import compare_science_with_backup as c; c.NAMED_AT_MOST=100000; sys.exit(c.main(sys.argv[1:]))" "<backup>" > "<scratch-log>"
Use actual paths in owner step sheet; keep exit1 expected and
check report, not an automated failure. No command run by reviewer.

Recommend owner accept code and authorise backup immediately
before recalculation, ordinary pull/job --no-update and above
read-only proof, native per-call means vs1126 separately from
reports/total elapsed. Do not rerun whole science/engine rebuild.
No release/install GO. Final RAT174 operational acceptance
conditional on expected proof and owner decision on speed gain.
No further code corrections required.

END.
