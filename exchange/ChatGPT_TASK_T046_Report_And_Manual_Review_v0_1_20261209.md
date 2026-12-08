# Independent review - T046 report and measured manual timings

9 December 2026. ChatGPT independent reviewer.
**FINAL QUALIFICATION PASS - T046, RAT-159 phases A1 and A2.**
**WORDING-ONLY PASS - 14bfffff.** No further PC GO.

Reviewed REPORT_T046.md at 3662157d, blob
0e02ffb5dbcf478d387fadefdd147d0caf0ba9a8, against accepted T046 r1
and its helper (1c43b6ea, reviewer 04e41874). The reported run
commit 0d220d13 has the exact reviewed task blob 0a2fd0ee and
helper blob 66df2a8d. Owner acceptances and GO entry 864, outcome
entry 865 in 01001446. Read actual manual diff 14bfffff.
Evidence cutoff main 010014464cc59b25fad87784bd225702d168bfa0.
Independent evidence review; no reviewer execution on PC, no direct
inspection of raw scratch logs or owner's HWMonitor CSV.

## 1. Acceptance criteria

A1 PASS. Rulebook v0.10, fourteen blobs and DEV 1948f7b1 match
reviewed target. Scratch root ordinary, new task folder, 24 usable
logical processors, 410 GB free; 487/487 tracked files copied and
read back, four complete fingerprints as expected:
engine 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160
reporting db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce
updater cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6
launchers f975c9a7b150444e795ac84ae59a253f66477c1d72c340c556c70558f8fdcfad.
Python 3.15.2; full suite 1253 tests, 1314.260 s, 0 failures,
0 errors, 0 skips. GATE A PASS, no lock. Owner READY and THERMAL GO
as prescribed; O01 AGREED in starting words.

A2 PASS. Seed genuine reference, stored engine dd4a3727f37d, all
128 method flags matched, science identity matches both games'
lists and series; same Python and all 88 package versions, default
report settings, complete current report inventory.
Both master/ledger pairs pass shared last-line check before and
after: PB version 8, 1144..1593 (450); Oz version 8, 1474..1711
(238). Both master and ledger full SHA-256s and all other saved
fields identical before/after. Four accepted files copied, no
updater invocation. Reference backup made (19017 files, 279 MB,
52 s). All six settings paths scratch; 10/auto.

Actual full rebuild (128 variant directories' records invalidated),
913 s, exit 0, after-job backup, clean ending. Placement as planned
on 10 distinct physical cores, 3/2/3/2 L3 groups, APPLIED CHECK
PASS (10 distinct positive worker PIDs, not job PID). No die records,
split by die UNVERIFIED; no claim of measured CCD balance.

Scientific comparison: 64 methods, establishment/retirement flags
byte-identical, no missing/unexpected/changed records:
PB forecasts 24410, scores 24346, prevailing OV-1 2, exploratory 449;
Oz forecasts 10842, scores 10778, prevailing OV-1 3, exploratory 237.
Total 70376 forecasts and scores, 691 OV-1 lines. Only COMPUTED_IN
and TIME allowances used, neither changes scientific values. No
MADE_LATER, RESULTS_FILE or AUDIT_SPLIT allowance used. RESULT SAME.
This is preservation of scientific values on same accepted input,
not evidence of predictive success or a certificate old science
is infallible.

Reports SAME within defined comparator scope: PB 13022 ranking files,
Oz 5215 (including one workbook each), all same after allowed path/
column-width differences; eight companion texts same. Complete
coverage 449/237, inventory current, missing/unexpected/not-current/
pending all zero. All names same, no newly made-after forecasts.
OV-1 and next-draw print-outs present (six each), not byte-judged;
underlying science compared separately. No claim all workbooks
requested or whole report tree byte-identical.

Manifest 19017 files. RESULTS UNCHANGED. OUTSIDE UNCHANGED for
18672 observed files (name, size, mtime; bounded check), git status
clean. Science comparator's no-lock prerequisite satisfied.
No warnings, no STOP. Scratch retained, as required.

Only deviation: echo marker appended after first read-only git
status. Disclosed, no material consequence; ACCEPT. No need to
repeat task. Owner may remove the exact T046 scratch folder now
under ordinary owner cleanup policy, not required for next task.
Do not delete other scratch folders or original data.

Owner's reported thermal evidence: CCD0 max 75.3 C, CCD1 65.8 C,
package 71.5 C, cores 70.9 C, package power 116.8 W over 3321 s.
Accept as owner/Claude-reported log summary, not independent raw
log inspection. Adequate thermal margin for this run, not guarantee
for later runs. 913 s vs 872 s at T042, about 4.7% longer; suite
1314.260 vs 1232.456 s, 46 more tests. No performance investigation
warranted from these single runs. Memory aggregate working sets
3892 MB, not unique RAM. No repeat placement/all-workbook tests.

## 2. Manual wording

Actual diff at 14bfffffdc347361dab6af91c64ce9a090227033 is manual-only:
suite 1253 tests / 1314 s (~22 min), none skipped on this PC;
five stale 49-minute rebuild references replaced with ~15 minutes
at 10 workers, one explicitly cites 913 s/T046.
Accurate measured reference, not a guarantee for other PCs,
worker counts, later histories or real first fill including fetch.
No new scientific or operational behaviour. Author reports 89
manual-reading tests OK; reviewer did not run them.
Accept launcher fingerprint 107a2541816a in place of f975c9a7b150
(author-reported; actual diff supports scope); engine, updater,
reporting unchanged. No extra recalculation or new full-suite/rebuild
gate for these words. T046 actual qualified software 1948f7b1;
T047 should pin latest DEV commit 14bfffff and actual new launcher
fingerprint, with precise distinction from T046 evidence.
Before B, flag final INFRA after all authorised wording changes.
Decision log separate commit 01001446 (not 14bfffff) duly noted;
no correction needed for historical commit message.

## 3. Next

T046 A1/A2 complete. Owner-approved deviations entry 864:
borrowed DEV interpreter, direct job entry, standalone reports
regression at B. No claim A2 exercises actual launchers or
research_command startup/own-Python checks. A1 suite plus T047
and B are remaining integration evidence. No live updater tested;
full-history retention and real catch-up C remain outstanding.
No install or further PC GO. DEV's software pulled, stored science
still pre-RAT-158; no ordinary DEV run before B.
T047 A3/A4 task draft next, independently reviewed before owner GO.
Retain RAT-159 order A,C,B,D,E,F, mandatory self-repair D including
all three installs and subsequent mandatory joint gap review E.
ZIP parked. H-2 v49 read with entries 856-865, no new handover
requested. Only this review paper committed.

END.
