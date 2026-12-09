# Independent focused review - Phase B Part3 PROD batch conversion

9 December 2026. CONDITIONAL PASS of batch conversion.
Reviewed main 5292cfd70a75deef3eadcfd15f2a6b8b015b9af5,
exchange/CLAUDE_WEB_TOOLS/phaseB/part3_PROD.bat,
blob e4a1b7140099828e735569b813e1efd1c6558680.
Static CMD review only, not executed on Windows by reviewer.
Author reports inline baseline fixture checks.
Underlying r1 procedure remains accepted (8574ff96);
QA accepted4ddbe1a2. Owner's single BAT request supported.

The paths, exact pinned F/flag/helper values, baseline figures,
show plan, count/install/run commands, order, separate normal
run, report observation, evidence names, CALL and RC capture
are substantially correct. No production changes or new
qualification runs required.

P3-B01 - preserve all acceptance gates, not just exit codes.
Install can finish EXIT0 yet print a worker layout differing
from prescribed 10/auto or a nonfatal warning. Normal updater
can finish EXIT0 with date warnings; the count helper cannot
see those warnings, nor distinguish all expected job/worker
console lines. Current 3I1 immediately starts 3I2; 3N2 checks
only RC and REBUILD, immediately runs reports. 3N3 similarly
does not verify start/end lines beyond RC. Hence "every step
as expected" is not established by automated checks alone.
Smallest solution: retain automated checks already present,
and explicit owner inspection/affirmative continuation gate
immediately after Install, after normal run BEFORE reports,
and after report run BEFORE remaining checks. Prompt to
compare r1 expected console including both games, zero
warnings, exact 10/10 placement distinct PIDs, proper
--no-update and actual REBUILD128 at install, no REBUILD
normal, normal PB0/Oz1 and expected end lines; unexpected
output STOP, no retry. Can combine with existing pauses
only where it doesn't pass an unaccepted step. No need for
complex log parser. State batch is automated checks PLUS
owner checks, not fully automatic verification. Keep owner
ability to stop PC at any time; do not have BAT terminate
workers or otherwise change recovery.

P3-B02 - fail closed on Git check error and continuation.
FOR /F of git status only tests emitted stdout, not exit
status; Git error to stderr with no stdout can be taken as
clean. HEAD/BLOB variables can inherit environment values
if failed commands produce nothing. Clear variables and
capture/check command status directly (e.g. dedicated new
evidence status text file, git status redirected, RC check,
require zero bytes; likewise capture or explicit fail closed
for rev-parse). Check findstr REBUILD result distinguishes
1 no match from >=2 fault; type/read error STOP. Use explicit
G/S choice at inspection gates (G continue, S STOP), not
any key and close window (loses console). Fail closed on
anything except affirmative G. Keep existing evidence files
including saved console; no overwrite on reissue. No pull.
All actual changes still owner-run on same approved day;
another day refresh. Owner verifies exact revised SHA-256
before execution. No need to run real PROD to test script;
small static focused recheck sufficient, disclose no Windows
rehearsal. Retain evidence and no retry on STOP.

No PC GO for batch as written. Once these bounded points
resolved, recommend owner GO for Part3 only. No new engine,
no extra rebuild/test run. D/E and ordinary role gates stand.
END.
