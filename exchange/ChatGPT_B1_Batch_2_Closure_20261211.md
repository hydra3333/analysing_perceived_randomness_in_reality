# B1 batch 2 - independent focused closure

11 December 2026. Input main 98eeb6b2601e1de3361417e35dbd0bd0588d3193.
PASS (code and manual review); minor nonblocking W2 output correction
recommended before the Windows run. No PC/test/install/site GO.
B1 acceptance still requires the full DEV SAME proof.

## Evidence and disposition

H2 v71 blob d4ecdface, prior focused recheck blob46de0575,
actual decisions1022/1023 and refreshed continuity page,
remainder note blob33f38a1c; actual patches 23de16b7
and 71495424, actual affected research_job/report_job
functions and variant_lists.record_bytes, RAT142 actual
amendment blob68e5ebb1, T049 r2 change at 98eeb6b2.
Static focused review; no independent test execution or SHA256
recomputation. Claude reports 211 affected-module tests PASS;
new test and changed assertions inspected. Full suite count
1268 is expected, not independently executed or counted.
No full cloud rerun demanded. Earlier accepted findings stand.

B2-B04-R1 PASS: strict marker read precedes matching-marker
early return; ordinary one-game preflight does not enumerate
the other game's variants for global deletion. Unknown marker
and OV1 folder present now gives global invalidation; actual
look_before_change still examines both deletion scopes,
marker advance remains after deletion. Empty OV1 folder
conservatively counts as stored work; acceptable, no additional
filesystem machinery. Existing test adds both intended cases.

B2-B06-R1 PASS on substantive behavior. Blocked prevailing
series adds job.failed, is logged, returns existing nonclean
exit and preserves science. Missing-inventory first-run
downgrade now requires both note fragments and no prior
evidence, malformed inventory remains warning. Standalone
incomplete W5 is appended to existing warning recap; no new
status. Changed AND unusable list now gets W2 as intended
(except explicit rebuild/new-version cases already treated
as deliberate rebuild).
Minor nonblocking observation W2-N01: open_game first
if changed and not stale sets stale and emits W2; subsequent
independent if/elif stale now emits a second W2 for that
same changed-but-usable case. This is a duplicate diagnostic,
not a scientific or operational failure. Prefer simply make
the subsequent if variant.identity in job.rebuild ... an elif
of the first if (mutually exclusive conditions), preserving
both original warning texts and deliberate-rebuild handling.
No new mechanism or test campaign; optionally tighten one
existing changed-list assertion. Recommend Claude do this
before T049 so one local regression covers final bytes;
if changed, repin task to actual final DEV commit/counts.
No separate review gate or whole cloud run for this alone.
T049 r2 itself remains acceptable for the unchanged pin,
owner decides GO; do not run stale task if code changes.
Existing generic log summary is not a new status contract;
actual failed entries give reason.

B2-B08-R1 PASS: actual manual patch addresses job order,
own-settings exception, timing vs timestamp, nonnegative
AUDIT_SPLIT, DEV approval commit, actual W1 diagnostics,
lost ledger and comparison limits, first-fill half file,
B2 DEV data-only copy, venv exit/partial-folder remedy,
W5 wording. No further broad rewrite. Claude is correct
on JSONL: withdraw previous review's LF exception request.
RAT142 section2 rules2/5 expressly require CRLF physical
JSONL including job log; canonical ASCII bytes hashed in
memory still use LF. record_bytes removes canonical LF and
appends LINE_ENDING; JOB_LOG uses record_bytes. This is
already in H2 v71 section5. Older standard superseded, no
migration or code change. Manual clarification accepted.
No other template/boilerplate impact beyond updated
manual, existing tests and task pin; method interface untouched.

## Next

All eight batch2 findings closed; W2-N01 modest diagnostic
cleanup recommended, not a blocker. T049 r2 actual delta
correctly pins 71495424bfe6bf6b2ccfb186cad688abe611493b,
503 files, 1268 tests, one expected POSIX-only skip and
correct tail retained, no thermal/O01. If W2-N01 taken now
repin before owner GO, otherwise r2 stands. Owner separate
scratch GO, full DEV SAME proof separate GO before B1
acceptance. RAT164/165 reissued document delta before B2,
including truthful installed release identity. No design
change or further owner choice required; no PC authority
inferred. Checkpoint H2/blurb. NEXT TO WRITE CLAUDE.
END.
