# C05 T036 evidence and T037 continuation - independent review

5 December 2026, main df0e2c9c9de8709563201e99cdcb1b5943cfc4ea,
entry701. Read actual REPORT_T036.md (blob
acbd95cad223760b11dd17e14fd46e64255599d7), TASK_T037.md
(blob bc289996c6f0a9a8e7602e154af890f8cd96387e), relevant
gate/report_job/work_pool code. Gate blob 9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
and worker blob 4da129c23233707abe12147dfd49e152d8e5525c
unchanged, independently verified. No execution on owner PC.

T036 report equivalence PASS under the accepted comparison
scope: resume check 19005 files equal backup, 475 software
files equal; PB13022 and Oz5215 ranking reports all equal.
Oz53 moved flags across 53 methods, 23/23 as-is files
byte equal, 23 regenerated counterfactual files match,
exactly16 differing on disk, exactly2 missing next-draw
printouts explained. Eight companion texts equal. Prior
OV1/next-draw old/new presence-only and path/column-width
normalizations remain. Manifest 19005 files, 1644 MB kept.
This completes the old/new report comparison, not all C05.

T036 step5 STOP: owner reported ~99C and ended a worker.
Actual report records exit3 and unasked worker exit1 on
PB draw1430, job says workers gone, reports kept, pending
draws remain. 319s, incomplete; at most6 processes, peak
summed working sets2503MB, available at least17.9GB, swap
0.7GB unchanged. IPC sent27.3MB, received1122.2MB, largest
reply6623759 bytes. Not full-run timing. Good actual
worker-failure evidence, not independent inspection of
live processes or filesystem. T037 must check no lock and
owner confirm no remaining task processes.

T037 technical procedure PASS: no living-system or gate
change, existing agreed commands, no rebuild/updater/
install, owner GO separate. T038 retains original launcher,
owner Ctrl+C and Excel qualification scope. Reuse original
manifest, do not rebaseline. Note original manifest only
proves pre-existing files' byte equality (except approved
side files), not byte identity of newly added workbooks
from stopped run individually; final exact inventory/
coverage/CRC and suite still required. Do not claim more.
T037 timing/IPC is resumed measuring invocation only;
do not call it a clean full first-fill measurement or sum
elapsed times as controlled speedup. Prior T036 raw scratch
run_reports.txt overwritten by design, but report retains
the relevant output and measurements.

Operational correction T037-O01 (before owner GO):
Task says both unattended and watch all step4, and to end
the job's python.exe processes if CPU holds above95C.
Do not run unattended; watch sustained load, including
suite. Recommend stop at 90C (earlier if unusual).
Prefer owner's orderly stop via Ctrl+C if safely available.
If background command cannot be interrupted that way,
owner may end one positively identified worker of this
scratch job as in T036, leaving its parent alive to reap
the other workers and release its lock. Never blanket
end python.exe processes or kill parent as normal stop.
Runner never ends any process or sends Ctrl+C. On any
STOP, no further steps, no retry or unlock, verify all
processes gone and report; if imminent hardware danger
shut down safely. No assumption that H switch or Windows
99% processor state fixes the manual fixed 4GHz setup.
Clarify task wording or owner explicitly adopt this
operational qualification before GO; no code change.
C05 overall not yet PASS. No install authorised.

END.
