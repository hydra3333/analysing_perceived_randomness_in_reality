# Independent phase B Part 3 (PROD) qualification review

9 December 2026. FINAL QUALIFICATION PASS - PROD.
Phase B complete on both AIs' acceptance (Claude entry895).
Actual owner console at 830f01096001d65b6eb89be85017cc8f29ac85ca:
exchange/PHASE_B_evidence/phase_B_part3_PROD_owner_console_20261209.txt
blob 1fe9a6aa6f822fc4cfeb3a92338aa1c2dd384c7b.
Reviewed against accepted owner steps r1 (8574ff96), batch r1
(90ac9ba1, blob30f5be2a77a29469cf9a291f6c16a6ebc7062867,
procedure PASS8b1cf123), DEV PASS b444bff8, QA PASS4ddbe1a2,
and C PASS8d69473e. Evidence review only, not independent
execution on Windows or examination of raw local files.

3P1-3P4: initial certutil showed r0 23afc983..., corrected
before execution; second exact r1 SHA-256
f79cf7b27976a6b37c1a6eb2dd90df4cf63519350221d6672389a1c9d3db5372.
Only the r1 execution is shown; no unapproved r0 run evidenced.
HEAD F exact93d84dfa7b7a554b527f169f387f8c43b11c5f34,
scoped porcelain file zero bytes, helper blob272aa82d6a9caa6828bf8a55e14f90d30bb34239,
four flag lines, all lock checks, no preexisting evidence files.
All nine PROD settings lines correct, 10/auto and six paths.
Baseline old four and stored old engine, 64 methods; PB1594
v9 UPDATE 24474/24410, OV1 exploratory450 (1145..1594),
prevailing1 at1594; Oz1711 v9 NO_CHANGE 10842/10778,
exploratory237 (1475..1711), prevailing1 at1711.
Full master/ledger hashes match approved baseline.
BASELINE AS EXPECTED; show exact three lines, 7 infrastructure
files,0 removed,no methods; all preflights before Gate1 G.

3I1: backup PROD_20261209_191433_before_install.zip in PROD
backup root; 7 infrastructure files,0 methods; own held-lock
--no-update job 19:17..19:36, REBUILD128, 10/auto on cores
0 6 3 9 1 7 4 10 2 8, 10 distinct verified worker PIDs none
parent12000. Both expected horizons/counts and prevailing
ranges, explicit two obsolete PB reports removed, 13055 PB
and 5215 Oz report writes. After-job backup
PROD_20261209_193336_after_job.zip; END, REBUILT recap,
job and install finished, EXIT0. Gate2 G.
3I2: all four actual software identities as RAT-158, stored
engine old->new; full master and ledger hashes unchanged;
64 methods/flags, per-method counts and both series ranges
unchanged. COUNTS SAME, EXIT0, no lock. Count evidence is
not DEV's direct record-by-record SAME proof.

3I3: QA_after and PROD_after at same horizons PB1594/Oz1711,
neither REPORT_SETTINGS.ini, equal report filename inventories
13063/13063 PB and 5227/5227 Oz, zero names exclusive to either.
This resolves the earlier inventory difference for these
snapshots, not proof of byte-identical reports or its cause.
Keep observation for E; no extra reruns. Gate3 G.

3N1-3N2: correct PROD cwd; normal job 19:44..19:47,
10 distinct verified workers none parent11860; PB one search
June30..Dec9 from July1, 23 overlap matched, +0 warnings0,
0 forecasts/scores/series/reports; Oz same search window,
22 overlap matched,+1 draw1712,warnings0, grab and backup,
64 forecasts and64 scores,2 series,31 report writes.
After-job backup PROD_20261209_194613_after_job.zip; END,
job finished, EXIT0; REBUILD search RC1 (no match). Gate4 G.
3N3: LAST reports, correct PROD cwd, 10 distinct verified
workers none parent20924, both games zero writes/removals,
all asked reports current, EXIT0, no lock. Gate5 G.
No unexpected warning/error or STOP in actual job output.

3N4: correct DEV cwd; actual four software identities and
stored engine unchanged from install; 64 methods/flags.
PB1594 SHA
7664ffc3561577f03049da68d3ac27c08ef01bb0c9fd40d66b515bb041286643
v10 NO_CHANGE ledger
dc0f6ad4d4eed40ea0f573a86dda071682c066cb45f995b8a13daadc83108417
Oz1712 SHA
268404ab18755ca356b78880553e4de851474246686c7b2990dec72dcbbaa1ca
v10 UPDATE ledger
feba9bd75ec04f6949b30507c2709f6eeb4d3994c5bd264e1fc7a09521012ed9
Both full masters match Phase C and QA at same horizons.
Tree-specific ledger hashes need not match QA. Per-method
increments k0/k1 correct, PB24474/24410 unchanged,
Oz10906/10842, PB OV1 450/1 unchanged, Oz238/2 ending1712
starting1475/1711. Held PB13063/Oz5251, as QA.
All comparisons yes; NORMAL RUN AS EXPECTED EXIT0,
no lock, all five owner gates G, BAT ends exit /b 0.

All agreed Part3 criteria met. No outstanding blocking
finding. Initial wrong BAT hash was caught before execution;
no departure needing corrective work. No repeated tests
or further phase B PC steps necessary. Phase B complete;
owner may resume ordinary pulls. Retain B backups, JSONs,
consoles, and C scratch trees for D/E. Report counts/settings,
write versus held, DEV package version changes and earlier
copy regenerations remain phase E observations. The actual
PB normal run made no reports but calculated OV1 tables;
distinguish these in E rather than assert all reports remade.
No template change indicated by this qualification.

Phase D mandatory: focused self-repair specification on
Fable (owner model switch/direction), independent review,
ratification, build and qualification, installation in all
three trees. Include updater END time (entry883). Phase E
mandatory joint review after D installs, reviewer opens.
Python3.15.3 after E; further science only after D/E on GO;
ZIP parked. Normal roles, R-037 no transition authorised.
No code, data, PC run or install authorised by this review.
END.
