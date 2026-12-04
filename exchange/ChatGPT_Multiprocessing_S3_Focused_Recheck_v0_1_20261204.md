# Multiprocessing S3/S3a - focused static recheck

4 December 2026. Exact e8a4eb565b0e4d7cf09d5c0d3cfaf8139f423b4b, entry682.
Read corrections v0.1 and actual ov1_ledger, research_job and
test_research_ov1_workers diff against previous reviewed code.
Author reports 1098 whole-suite cloud tests OK; 10 OV-1 worker
tests, 23 with series tests, three runs. Static independent
review, not independent execution.

VERDICT: FINAL PASS, S3 and S3a static implementation review.
Both C01 and C02 closed. Timing qualification accepted.
No further corrections requested. S4 may proceed under GO664.

C01: factors_reply checks exact int draw equal to expected
before any branch including refusal, exact keys and finite
nonnegative float timing. Direct draw_line and ordered
series_lines supply the expected draw and weights. Wrong-draw
refusal now PoolFatal, genuine Refuse retains its ordinary
scope and precedence over later preparation fault. Planted
test at 1/2 and prior ordering tests sufficient.

C02: parent uses unchanged kernel.variance on the prepared
weights, no factor table recomputation. Factor-one accepted
only for zero variance; positive variance reply must exactly
match the kernel's reduced pair with six exact integer factors.
Refused input combined with successful worker reply is fatal.
Actual valid refusal preserved before variance check, including
table-stage refusal on otherwise valid weights. Six new planted
cases include wrong-draw refusal, false skip, incorrect/zero/
negative variance, and positive variance for cancelling weights.
Cancelling weights produce identical factor-one lines at
no/1/2 workers; nonzero cases and earlier tests retained.
Sufficient consistency checks for trusted installed code, no
new mathematical certificate or duplicate calculation needed.

S3a: accepted completed tables count (factor-one included),
sum/max and draw, distinct refused_seconds logged before
propagating valid refusal; unused/undelivered work excluded.
Both series counts now exercised in actual filled fixture.
No timing enters series lines/digests. Owner entry681 timing
for all worker phases remains binding in S4/S5. Unexpected
kernel implementation exception escaping task is PoolFatal
as agreed; record distinction in S6 manual.

Independently fetched exact blobs: work_pool.py
4da129c23233707abe12147dfd49e152d8e5525c and ov1_numeric.py
8706e015809c35ed889a70247ad2ac065a509d40 unchanged from
prior reviewed versions. S1 Windows qualification stands.
No method/template change needed.

C05 retained: original/new1/new2/new4 both games, actual
scientific equivalence and Windows integrated proof after
later slices; zero/NO_PAIR/held/blocked/retired/foreign and
established prefix, death during prevailing after exploratory
finished (neither series file replaced), as correction note
accepts. Both series calculated before write, not a new
two-file disk transaction. S4 shared laws, no cache, exact
same direct float64 walks and parent validation; timing
per entry681. S5 payload/IO, S6 UTF8/manual. No install or
real PC operation authorised by this PASS, separate owner
DEV/QA/PROD words. No living code/data edits by reviewer.

END.
