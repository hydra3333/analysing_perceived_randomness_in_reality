# Multiprocessing S5 - focused static recheck

4 December 2026. Exact 1dcea964178c26c254b96a167466685a27147a52, entry687.
Read correction note and actual report_job and
test_research_report_workers diffs against reviewed S5.
Author reports 13 S5 tests x3 and full cloud suite 1124 OK;
new regressions fail on 98d9bd5. Independent static review,
not independent execution.

VERDICT: FINAL PASS, S5 static implementation review.
C01/C02 and the small implementation points closed.
No further correction requested. S6 may proceed on GO664.

C01: exact str dictionary keys before set equality,
nonempty exact str descriptions, nonempty exact bytes,
exact expected names/prefixes, and parent is-not-None
branches. Malformed empty workbook failure now PoolFatal
before writing any file of its draw, at both inline and
two workers. Pending inventory and rerun evidence retained.
Seven additional direct malformed cases and integrated
regression sufficient for trusted installed code, no
duplicate science/format parsing necessary.

C02: fatal standalone branch after proved worker ending
guards timing/closing diagnostics and clock against
BaseException, returns exit3 irrespective of their failure.
Separate WorkersNotGone branch and exit5 retention unchanged;
first ordinary Ctrl+C exit4 unchanged. Four regression
cases (OSError/KeyboardInterrupt at timing/closing line)
verify exit3, released lock and unchanged job log. No
standalone backup or log introduced. Accepted. No attempt
to guarantee every possible asynchronous signal boundary.

Small points: explicit finally closes draw_replies, whose
finally closes running pool generator; early ordinary
parent write/removal fault therefore abandons outstanding
work under S1 contract, next phase settles it. On normal
completion share dropped; on failure no new message sent.
Timing docstring now distinguishes summed parallel work
from elapsed time. C05 must measure actual real payload,
first worker loading, writing and wall times, RAM/paging
at 1/2/4 on owner PC and later i5; parent write failure
followed by other game and rerun; actual report code origin
and reporting fingerprint. No new memory cap/scheduler.
These are qualification gates, not new S5 code requests.

Independently fetched exact blobs: work_pool.py
4da129c23233707abe12147dfd49e152d8e5525c and ov1_numeric.py
8706e015809c35ed889a70247ad2ac065a509d40 unchanged;
report_draws.py also unchanged since 98d9bd5.
S1 Windows qualification stands. All S2-S5 static review
findings closed. C05 integrated original/new1/new1/2/4
both-game scientific/report equivalence, actual Windows
launcher/lock/interrupt/failure proof and performance
qualification retained, not yet performed by this review.

S6 next: RAT142 explicit strict UTF8/no BOM/NUL and CRLF
living text, canonical ASCII digest bytes unchanged,
stdout/stderr/BAT path diagnostics, every reader/writer
including deployment/reporting and updater examination.
Entry665: name any updater change to owner before touching.
Manual: timing meaning and new Run_Reports exit codes,
lock/failure/backups, settings and actual usage. One
coordinated rebuild only after reviewed slices and proof,
separate owner PC GOs. No method/template change unless
actual required file-form adjustment identified and agreed.
No living code/data edits by reviewer.

END.
