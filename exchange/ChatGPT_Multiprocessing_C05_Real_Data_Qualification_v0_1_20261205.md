# C05 real-data qualification - independent final verdict

5 December 2026. Reviewed main c88bd70e29a56e59af0f6b0e09309ce7937bea8b,
entry703 and actual REPORT_T037.md, blob
7f691fd0e840afd0f1e24ff3d98bae020a52af8c.
Evidence: T035, T036 and T037 actual local runner reports,
previous reviewer documents and the owner's temperature
observations. Independent evidence review, not independent
execution on the owner's PC.

FINAL PASS: T037 and RAT150 C05 real-data qualification.
Windows full suite PASS. C05 overall remains OPEN solely
for remaining agreed operational qualification T038
(and any findings arising). No further real-data rebuild
or ALL-workbooks load test required on this evidence.
No installation or production action authorised.

## Results

T035 old/new science SAME, both games, four workers,
all forecast, score and OV1 content exact under the
approved provenance exceptions, rebuild 2003 s.
T036 corrected reports SAME: 13022 PB and 5215 Oz
ranking files, 53 MADE_LATER flags, 23/23 affected
files as-is, 16 changed bytes explained and two next-draw
names explained; companion texts equal. Original
normalizations and presence-only comparison for old/new
OV1/next-draw printouts retained. Original manifest kept.
T036 worker failure actual exit3, pending outputs kept;
T037 step2 confirms no TREE.lock after that failure.
T037 resumed invocation reports ALL --workbooks, exit0,
1041 s; all 449 PB and 237 Oz draws calculated/delivered
and workbooks present, CRC whole, no missing/unexpected
files, pending or NOT CURRENT, inventories exactly current.
Against unchanged T036 pre-ALL manifest: 744 files outside
reports unchanged; reports18261 ->18945, no removal or
change of existing files except approved two side files;
684 added, all ranking files. 19209 form checks zero faults.
Final state recovery proved under gate's scope; no claim
of independent byte comparison for every newly added
workbook against a separate serial real-data run.
Windows full suite 1148, zero failures/errors/skips,
1 vs [2,4] worker equality tests enabled. 475 copied
software files verified. Clean repository status before
and after. Reviewed hashes and living commit4dfb80af
reported as expected. No warning reported.

## Measurements

T037 successful invocation recomputed all 686 scored
draws despite previous interrupted run. 1041 s is its
own elapsed time, not a controlled clean first-fill
benchmark or measured speedup over original engine.
T036's 319s incomplete run is separate.
Six processes at most; peak summed sampled working sets
3017MB (shared pages overcounted); available at least
18GB; swap0.0->0.7GB. IPC 702 sent messages64.1MB,
718 received2925.8MB; max received8549027B, estimated
largest draw output8545677B (difference3350B).
No memory/IPC capacity problem apparent at this load.
PB ranking worker wall time3059.8s, fair laws115.2s;
Oz586.9s and22.1s. These are not serial elapsed or
CPU time. Reports sizes PB2321MB and Oz601MB.

Owner's separate screenshots and relay show marked
temperature improvement after Wraith Prism H switch
and external fan-only intake airflow. T037 runner
explicitly recorded no temperature figures supplied
to it; do not attribute owner's readings to runner
instrumentation or claim full-run maximum was measured.
No process ended during either long T037 step.
Successful monitored workload does not establish
unconditional thermal stability or unattended safety.
Maintain monitoring and prior thermal STOP precautions.

## Next

Review T038 before owner's GO: real BAT entry points,
scratch environment, Unicode/CMD streams, owner Ctrl+C,
held Excel workbook and recovery, inherited-lock
proof, remaining stop/exit contracts per agreed scope.
T036 actual worker death evidence may satisfy relevant
case where the scope matches, but does not substitute
for distinct launcher/inherited-lock/owner-stop proof.
Avoid repeating expensive real-data qualification.
After remaining gate PASS, separate owner decision on
install stages and manual timing updates. No change
to default two workers or owner intended four.

END.
