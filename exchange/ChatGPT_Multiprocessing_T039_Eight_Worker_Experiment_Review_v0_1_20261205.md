# T039 eight-worker reporting experiment - independent review

5 December 2026; entry704, main df3c2d4012851825ea532a600cf71cbaf984f962.
Read TASK_T039.md blob 30aaf81ffa5ad314c086a91c222bb383b1fd1302,
unchanged gate blob 9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0,
manifest/check-after-all logic and T037 actual evidence.

FINAL PASS for separate owner GO to the scratch experiment.
No code change, research rebuild, updater, real-tree settings
change or installation. C05 real-data FINAL PASS at four
workers stands; T038 operational qualification still owed.

The task preserves a fresh reference manifest of T037's final
state, changes only scratch ENVIRONMENT.ini with explicit
CRLF settings and all scratch paths, measures ALL --workbooks,
restores four workers and compares against the manifest.
On STOP it preserves the state, including eight-worker
settings if already written. No automatic reset or retry.

Precision for judging the evidence: expect 19,689 total
manifest files (744 outside reports and 18,945 inside),
449 PB and 237 Oz workbooks, 18,945 report files in both
states, no added/removed/changed files other than the two
side-file names per game (inventory and made_times).
Thus 18,941 ordinary report files byte-identical by
size/SHA-256, not all 18,945 including volatile side files.
The side files are validated for current inventory and
coverage, not required byte-identical. Full manifest
includes restored settings bytes, scientific records and
software. This relies on owner's preserved scratch state;
not an independent historical backup of T037's added books.
Require positive evidence the eight-worker pool actually
ran (settings and process/progress evidence; distinguish
watcher/parent/Windows venv launcher from workers). If
unclear, do not claim eight-worker qualification.

T037 measured invocation 1041s, 3017MB peak summed working
sets, 2925.8MB received IPC, maximum reply 8549027 bytes.
T039 compared elapsed time is an observational comparison
of the two measured invocations, not a controlled benchmark.
Different CPU temperatures/boost, cache, disk state, prior
interrupted run and ordinary OS activity may affect timing.
Native library threads and Windows scheduling mean eight
workers need not occupy eight distinct physical cores or
specific chiplets. No prediction of heat or speed guaranteed.

T037-O01 incorporated: watched throughout load, stop at
90C or earlier unusual behaviour. Owner alone stops;
positively identify one worker of THIS scratch job (not
merely any process with --multiprocessing-fork), leave
parent/watcher alive; orderly Ctrl+C if safely available.
Wait for all owned processes to end; no stale lock removal,
cleanup, or retry until reviewed. In imminent danger shut
down safely. External fan strictly fan-only. No assumption
of unattended thermal safety. No task execution here.

Eight-worker reporting equivalence, if proved, is not
eight-worker real-data forecasting/OV1 qualification.
Recommend cheap targeted Windows equality tests 1 vs 8
on invented fixtures (review scope/commands first) before
owner considers live eight-worker setting, rather than
another expensive real rebuild unless needed. Default2,
owner's ratified four-worker installation intent unchanged.
T038 remains separate, no new GO inferred.

END.
