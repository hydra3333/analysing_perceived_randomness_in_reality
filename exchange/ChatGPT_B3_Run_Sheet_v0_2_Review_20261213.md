# B3 run sheet v0.2 - independent review, 13 December 2026

CONDITIONAL PASS, run-sheet-only. Substantial concurrence. No code change,
new test infrastructure, full regression or second SAME proof.
Reviewed actual sheet blob be122d08d03a86bdc59371a2f47bee55e30e9ab2
at 2b35d643c3fdac31ed45888a61090f9520d19a98, entry1070, actual accepted receiver/copy/start
programs, release writer, settings/example, reader, research job,
updater, backup, planner, manual11.4, S2/S8 and decision log.
Static feasibility assessment only; no commands executed on PC.
B1/B2 remain accepted; no change to INFRA.

## Concurrence

Approve differences1 and2 in principle. Keep actual approved software
unmodified. A single accepted Powerball pair copied read-only from DEV,
then --game POWERBALL --no-update, supplies the two-game prerequisites
without live Powerball fetching. Manual11.4's exact normal seed is
both pairs from a checked PROD backup; this is a deliberately narrower
scratch-only variant, not literally that checklist. Record this and
require the source accepted/stable and the two copies successful.
No need for another DEV job or backup just to seed it.

A release made by actual DEV Make_Release and Windows tar, preliminary
--show, pause6, own environment, stage2 and ordinary first jobs are
appropriate. Release writer includes the named top directory; receiver
find_target recognises empty/paused and installed QA/PROD suffixes;
fresh job omitted. Example settings valid with separate backup roots,
workers10/spread auto. Both per-game research commands are valid;
research_job.main selects a singleton, run_locked loops only that
selection, updater receives [game_id], --no-update leaves it out.
First fresh job establishes common engine marker; second does not
discard Oz work simply because it is the other game. Reader's two
Powerball file names match. B6 repeat install verifies intended
record, no pre-change backup or rewrite if unchanged, but own
--no-update job runs both games and makes after-job backup.
C1 backup lock omitted by backup.make_backup; named and unnamed check
messages/exit codes match. Require BOTH named pair lines accepted,
not merely exit0. C2 installed fresh QA is ESTABLISHED even without
history; receiver.last_draws says no results yet if both files absent,
older_data/same_draw_differences skip absent pairs. C3 copy data
requires both accepted pairs and both science records/engine marker;
source after clean B5/B6 should meet that. QA backup then verified
copy and own job both games --no-update; reports/other ordinary work
may be owed. C4 missing scope gives exit2 plus COPY_STEPS.
No need to exercise every other copy/restore/older branch live.
Scope and choice of D:\DELETE_ME appropriate.

## B3-B01 - small safety/run-sheet correction before GO

Explicitly check B3 root DOES NOT EXIST before any mkdir, and
D:\DELETE_ME is the intended ordinary local folder, not a link or
junction. If root exists, STOP; do not reuse or remove it to make
test proceed. Owner only deletion after review, only exact B3 root.
Keep DEV quiescent from A1 through B4 seed, do not let scheduled or
other real tree jobs overlap if not desired. Verify scratch cwd
and exact target/backup paths, settings before each venv/receiver/job.
Do not run whole phase as a pasted batch with unchecked command errors.
Say to check each cd/mkdir (except expressly harmless existing source_data),
tar and copy success before any dependent command; show expected RC
for tar and both seed copies (one file copied each, RC0).
At every expected exit0/6/2 gate check result BEFORE next command.
Check empty target after --show with simple dir /a; no new scripts.
B6 explicitly identify after-job ZIP from its actual Backup made line,
use it in C1/C3 (not simply newest arbitrary directory entry).
Expect both target games no results yet in C3 plan, final
COPY COMPLETED ... clean, both accepted pairs/ordinary job results.
Require ordinary 10/auto APPLIED verified lines, no unexpected
warnings/STOP, no residual locks or STAGED folders at final check.
Use existing messages and ordinary owner observations only.
No full proof, hash campaign or extra commands beyond small checks.
These are procedural safeguards, not code problems.

## B3-D01 - one explicit scope decision: live self-repair

S2 distinguishes first fill (no trace, INIT, no warning) from repair
(rows3/4, REPAIR, W1); current B3 sheet tests first fill but NO actual
repair. Earlier entry897 proposed four live repairs, entry903 agreed
OZLOTTO-only; integrated S8 simply names live exercise and entry1064
says live fetching and repair limited to OZLOTTO. Offline suite covers
both games and all repair cases, common full-fetch path is shown
by first fill. This is not a demand for four tests or a new campaign.
Recommend one representative actual live repair, if owner agrees:
after clean B4 and before B5, owner move ONLY scratch PROD3's Oz Lotto
ledger to a separate path under B3 outside tree, keep credible results
file and its prior backup. Run_Research.bat --game OZLOTTO once.
Expect REPAIR, W1 compared held draws with whole official history,
ledger created version1 and accepted, clean job, no rebuild solely
for repair (new draws if any ordinary owed work); Powerball untouched.
Full refetch once, no retry on website STOP; no further planted cases.
Use exact expected words from actual code; no new implementation.
Alternative acceptable if owner prefers shorter route: explicitly
approve deferring actual live repair demonstration; qualify B3 as
first-fill/receiver exercise only, rely on T051 for repair logic;
do not claim actual repair was exercised. This is an owner scope
choice, not a blocker if explicitly agreed. Reviewer favours one
representative repair to close mandatory self-repair's operational
evidence, but accepts proportionate deferral. Add to differences list.
No extra Powerball fetching.

## Gate

Approve existing two differences, small B3-B01 sheet clarification,
owner D01 choice, focused confirmation then separate owner GO.
No reopen of accepted code/design. No PC GO from this review.
After B3 satisfactory evidence, real QA and PROD3900X on separate GO;
research; i5, Phase E and Python upgrade deferred.

END.
