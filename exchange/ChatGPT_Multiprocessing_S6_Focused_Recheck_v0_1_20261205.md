# Multiprocessing S6 - focused static recheck

5 December 2026. Code e9b14530cd2f38707c9f7a43bb5aca91babb8be5,
entry690; owner RAT-148 entry691, 7fdd47b1cb7aac711c5ff6436e4e91a427496fab.
Read correction note, actual diffs, relevant unchanged readers,
BAT inline Python, S1 test and worker send/exit code, decision log.
Static review, not independent execution.
Author suite 1146, 1145 OK, one S1 diagnostic race, 8/8 isolated.
Do not describe that suite as entirely green.

VERDICT: CONDITIONAL PASS, one narrow remaining file-form
item S6-R01 and S1 test-only adjustment/full rerun. C01/C03
closed; C02/C04 otherwise accepted. Owner RAT-148 accepted.
No redesign or change to qualified worker code.

C01: real exception imported at point of use; changed flags
named as byte differences with actual file/source/refusal;
job log raises Refused with location, exit2. Valid UTF8 reason
handled. Equal raw bytes still equal, comparison not a general
corruption detector. Regression coverage accepted.

C02: fixed ASCII/self-assigned ASCII echo values, replacement
decode eliminated, strict freeze comparison and snapshot
own header UTF8 CRLF. Dependency list/policy unchanged.
Pip and generated venv output third-party, no claim control
of its bytes. Preserve setup functionality, no dependency
upgrade or environment recreation without owner word.

C03: text_bytes rejects leading U+FEFF/NUL and strict
surrogates; method flag writer uses it; existing made_times
checked once before ReportWriter's first write, no append
to invalid file. Note this is not a whole-report preflight:
inventory planning/removals may already have occurred, so
do not claim all on-disk files unchanged for a failed full
report run. Existing pending/rerun semantics stand. Both
master and ledger scanned for ASCII and no NUL at engine
boundary, diagnostic file/byte, unchanged copied N-1 parser,
no numerical rules altered, no raw file rewriting. Accepted.
RAT-148 explicit owner exception: updater ledger reader does
not check NUL; no updater edit. Guard engine reader before
science/report use; no claim updater alone rejects damage.
Record exception in current manual file-form paragraph
and later handovers, not in historical RAT142 text.

C04: default say_line normalization accepted; checker
summary and manual progress/exit/backup/Excel/console
clarifications accepted in substance. Equality still to
be proved at C05; manual candidate, owner ratification
after final review. No change to historical evidence.
No text IPC pipes.

## S6-R01 - finish the setup scripts' own stream configuration

The amended dependency BAT's freeze comparison and snapshot
header Python -c commands configure stdout only. Its own
metadata-version printing command still configures neither
stream. RAT142 rule8 explicitly names BOTH streams, UTF8,
CRLF and visible backslash escape for diagnostics. A
UnicodeDecodeError traceback or sys.exit error from the
comparison can still use platform-default stderr; this is
project Python, not pip output. Finish this small omission:
configure both stdout/stderr in the inline Python commands
that emit own text (including metadata listing), with
backslashreplace for human-facing diagnostics, strict
snapshot data output. For silent prefix verification
commands, ensure own failure output follows same rule if
they can emit it; no need to change third-party interpreter
startup/pip/venv output. Include file/byte on invalid freeze
bytes rather than unnamed traceback where easy (same rule3).
Keep existing strict reading and policy; no dependency
operations. Test extracted own comparison success and error
stdout/stderr bytes, actual snapshot and Unicode path at
Windows gate. No extra framework. The manual should
explicitly note RAT-148 and scope of the updater exception.
These are the only remaining S6 items.

## S1 test timing race - test only

test_a_worker_that_ends_unasked_after_greeting_is_pool_fatal
plants a worker that exits after _hello. Parent may see
sentinel/EOF before sending, or attempt send on a closed
pipe before observing exit. _send raises PoolFatal for the
latter; both are correct under RAT140. fatal() already
asserts PoolFatal and all two workers proved gone.
Accept the two specific valid diagnostic classes (unasked
exit or could-not-send-to-worker with actual pipe closure/
broken pipe); no blanket exception suppression, no change
to lifecycle assertions or production code. Include
platform-equivalent closed pipe send wording where justified.
Run isolated repeatedly and full suite again; record original
1145/1146 and corrected test evidence. This is not a newly
discovered worker mechanism failure or reason to rework it.
Windows S1 gate stands; updated test runs in C05 full suite.

Independent exact blob verification: work_pool.py
4da129c23233707abe12147dfd49e152d8e5525c; ov1_numeric.py
8706e015809c35ed889a70247ad2ac065a509d40; updater main
ed0ff62e948849a769defb65e8b7b5219f981330 unchanged.
Canonical encoding file also unchanged from S5.
C05 remains mandatory as previously specified, including
real Windows launcher/Unicode CMD bytes, setup own output,
no dependency changes, exact scientific/report comparison
and lock/failure/retry, performance/payload/RAM. One
coordinated rebuild after gates; separate owner PC words.
No updater, source/data or PC action by reviewer.

END.
