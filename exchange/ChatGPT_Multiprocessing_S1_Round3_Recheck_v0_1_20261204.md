# Multiprocessing S1 - round 3 focused static recheck

4 December 2026. Read exact 37ccd52faaa87469283f695229a053d6d1d069e1, entry668,
Claude_Multiprocessing_S1_Corrections_v0_3_20261204.md and actual
work_pool.py / test_research_work_pool.py patches. Review limited
to the two remaining points, against prior static reviews.
Author reports 43 pool tests, three runs, and 1060 full suite tests
OK cloud. No independent execution or Windows qualification.

VERDICT: FINAL PASS of S1 static review. All S1-C01..05 and
S1-R01..04 closed at this review level. Windows qualification
remains a mandatory gate before S2 relies on S1.

R04: CLOSED. _poll now obtains an exited worker's unread messages
through _last_words and the same _take validation BEFORE _ended
judges the exit. A stale ready snapshot can no longer alone cause
a false PoolFatal for a correctly acknowledged stop. Exit 0 still
requires state stopped, not merely that STOP was sent. No
acknowledgement and nonzero exit tests retained. Fresh poll(0)
and pipe-end handling on Windows remain part of the actual
qualification, not a property proved by this static review.
The deterministic stale-snapshot test deliberately waits for both
sentinels then returns an empty snapshot; author reports it fails
without the fix. Appropriate regression oracle.

Kind check: CLOSED. _is requires exact tuple, arity and str kind
before equality, including the new non-text-kind test. No
unrelated changes in the reviewed patches.

Next: agreed section 2A Windows qualification on scratch DEV
with owner's explicit word and owner-controlled Ctrl+C. Retain
large payload both directions, full pipe, death mid-message,
partial spawn, deferred interrupt, natural drain, second Ctrl+C,
progress and final buffered STOP ack/pipe-end checks. Report
actual results and any limitations; no assumption of Windows
PASS from cloud. If a gate fails STOP and review the smallest
correction. S2 only after this gate; S2 actual own/inherited
lock retention for WorkersNotGone remains its integration gate,
as agreed. Method timing entry665 unchanged. No further static
correction requested, no new owner policy decision. No living
code/data/PC changes by reviewer. Owner installation sequence
DEV test, QA trial, PROD, each PC step separately authorised.

END.
