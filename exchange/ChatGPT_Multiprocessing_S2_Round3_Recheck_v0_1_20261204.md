# Multiprocessing S2 - round 3 focused static recheck

4 December 2026. Exact ddb63f1d0530208c3a39e07db75c44caafc0626d, entry678.
Read corrections v0.3 and actual research_job and tests diff.
forecast_engine and tree_lock unchanged from round2; work_pool.py
independently fetched, blob 4da129c23233707abe12147dfd49e152d8e5525c
unchanged from Windows-qualified 37ccd52.
Author 26 job-worker tests x3 and full suite 1088 OK in cloud.
Static review, not independent execution.

VERDICT: FINAL PASS, S2 static implementation review.
All S2-C01..04 and R01..05 closed. C05 retained as later
qualification requirements, not unresolved S2 static findings.

R04: sync_touched now takes actual pending exception, distinguishes
ordinary Exception from whole-job stop. A first Ctrl+C with an
ordinary fault pending is propagated after all touched lists are
attempted. Existing whole-job stop is preserved. Interrupted sync
retried once, unsuccessful retry warned. Ctrl+C in warning output
also recorded; ordinary diagnostic failure does not replace stop.
Both append paths use this seam. Direct case tests cover retry,
ordinary faults, Ctrl+C, PoolFatal and WorkersNotGone; end-to-end
ordinary fault followed by first Ctrl+C with both games selected
proves exit4/no log/no backup/no second game. Accepted. No claim
all asynchronous instruction interleavings are proven.

R05: exact primitive checks of outer reply schema/kind/identity/
target/token/fingerprint, named keys, target shape and barrel
shape, exact int TOP/WORST and consistency with single ranking.
Mixed-key diagnostic no longer sorts malformed keys. 18 planted
replies at 1/2 workers, fatal/no line. Accepted as sufficient
structural contract for trusted installed code, not hostile-pickle
sandbox or duplicate mathematical verification. Worker readout
remains authority. No further static corrections requested.

S2 architecture and timing accepted. Removal of eight-draw window
entry674 remains: bound4x workers, one task each, ordered
publication, N-1 view, no science changes intended. Snapshot
checks per share, independent parent view digest (parallel),
worker fingerprint, parent-only writes and sync before scoring.
Used calculation count/time and observed dropped lower bound
operational only. Own/inherited unproved-end lock retained
(marker plus exit5), no log/backup; unreadable lock kept.
PoolFatal exit3, log/no backup; owner stop exit4 no log/backup
during games; accurate late-stop wording. No fallback/retry.
No method/template change needed.

S3 OV-1 may proceed under existing owner GO664; independent
review of S3 before S4. C05 qualification retained: original
engine vs new1 and new1/2/4, both games, fixed inputs/clocks,
real methods, correction/retirement/foreign/held/retry, all
science and report equivalence subject to documented provenance
differences, full suite and actual Windows launcher/lock child
checks including marked lock/non5 and refusal, and timings.
S5 message sizes/parent I/O, S6 UTF8/manual. S1 Windows
qualification stands; S2 not yet Windows-qualified. No install,
real-data run or other PC action without owner word. One
coordinated rebuild after all slices and gates, DEV then trial
QA then PROD on separate owner GOs.

Reviewer will refresh H-2 v38 and blurb now under owner's express
advance ratification at S2 FINAL PASS. Claude records verdict,
ratification and pointers in normal records. No other files or
living code/data/PC changed by reviewer.

END.
