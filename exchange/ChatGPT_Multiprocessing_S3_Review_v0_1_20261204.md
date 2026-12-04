# Multiprocessing S3 and S3a - independent review

4 December 2026. Exact commits 4d60b401db5181008ce1162b256a2153298908b1
and 3ee9006d0703e1029a62aec17399d3d80f6bcb92, entries680-681.
Read covering note, old/new ov1_ledger, relevant ov1_numeric
functions, job integration and timing diffs, full new tests,
work_pool.run and RAT-140 Part B. Static review, not independent
execution. Author 1097 suite cloud OK.
Independent exact Git blob comparison with ddb63f1:
work_pool.py 4da129c23233707abe12147dfd49e152d8e5525c unchanged;
ov1_numeric.py 8706e015809c35ed889a70247ad2ac065a509d40 unchanged.
Windows S1 qualification stands.

VERDICT: CONDITIONAL PASS, S3-C01..02 below. Scientific seam and
arithmetic accepted by direct comparison with the old code.
S3a timing accepted subject to small qualification below.
No redesign, method/template change or new owner decision.

Preparation weights, cohort/member/NO_PAIR ordering, X from
weights vs score lines, before/after/role audit are the same
as before. Kernel factor_table untouched, six row[x] lookups,
variance, z_text, ordered integer sums, mixture_lower/crossing
and fixed text are unchanged. No use of timing in science.
Separate series, lazy preparation and bounded deque correspond
to ordered Tasks; kept ordinary prepare fault stops further
preparation, earlier kernel refusal takes precedence, earlier
lines retained only in memory. Prevailing Blocked returns prefix;
exploratory raises. Both computations finish before write_series;
worker death during either leaves both old files intact (not
a two-file atomic disk commit if later writing itself fails).
No cache. Direct draw_line path remains. No new math required.

## S3-C01 (blocking): validate identity BEFORE raising refusal

factors_reply checks that draw is exact int, then immediately
raises kernel.Refuse for the refusal-shaped reply. The equality
to the expected draw is checked only in finish_line, which a
refusal never reaches. A wrong-draw refusal therefore becomes
an ordinary game fault rather than PoolFatal, and can take
precedence over the real kept prep fault incorrectly.
Move expected-draw equality into factors_reply BEFORE branching
(including direct draw_line and series_lines callers); the
existing work_pool task-number identity remains. No new protocol.
Targeted planted refusal for another draw at one and two workers:
PoolFatal, not Refuse; keep correct refusal and ordering tests.

## S3-C02 (blocking): semantic shape of variance and factor-one

A reply with variance [0,1], [1,0] or negative components passes
the exact-int/length check, then kernel.z_text raises Refuse
as ordinary game fault, even though the worker reply is invalid.
More seriously, a perfectly shaped factor_is_one=True reply for
nonzero weights silently discards six contributions and changes
OV-1 science. Conversely a positive variance reply for zero
weights passes. The parent already holds the frozen weights.
The registered skip is exactly V=0. Use the existing cheap exact
kernel.variance(weights) (one pass over 35/47 weights) or equivalent
minimal check, not a second expensive factor_table: validate
factor-one iff V=0 and the positive variance pair equals that
of the prepared weights. This is basic reply consistency with
the known input, not redundant calculation of the six factors.
Invalid worker reply PoolFatal before finishing a line; preserve
genuine kernel.Refuse and ordinary parent-side input errors.
Test false factor-one on nonzero weights, wrong/nonpositive
variance, real zero-factor case and nonzero case at 1/2 workers.
Existing kernel and work_pool unchanged. No need for a new
certificate or duplicating the table. C05 end-to-end equality
remains.

## Choices and qualification

Choice1: unexpected exception escaping a worker's factor task
is PoolFatal (task could not run); agreed as conservative
infrastructure failure under 6.2, ordinary kernel.Refuse stays
ordinary and ordered. Direct draw_line still raises its original
exception. This is deliberate exception-scope difference from
old serial job for unexpected kernel implementation faults;
record it in manual/error descriptions as appropriate, not
silently imply every old exception scope identical. No new
owner decision for this limited failure mode.
Choice2 S3a owner entry681 all worker phases timed, good.
Timing factor_table only, per-series count/sum/max/draw,
not CPU time/job elapsed, operational log separate. Current
counts are completed, accepted tables/lines (including
factor-one); refusal's elapsed is returned but thrown away
before timing added, and discarded/inflight work not counted.
Label as accepted/completed prefix rather than all worker
time, especially fatal partial job log. If convenient count
the valid refusal's elapsed separately; no need to change
pool to capture abandoned replies. Preserve no timing science.
S4/S5 carry same clear semantics and operational log only.
Choice3 returning six exact integers and variance, not whole
table, appropriate.

Evidence: new draw_line vs series at 1/2 (same refactored
arithmetic, not independent old engine oracle), 12 invented
draws, deferred prep and earlier refusal, malformed replies,
both actual series files at 1/2 through fill/catchup, worker
death no backup and files unchanged, retry. Current direct
death plant naturally hits exploratory first; add a prevailing-
phase death with completed exploratory calculation as part of
C05 to show neither file replaced; no duplication of other
S1 fault tests. Explicit both-game zero/NO_PAIR/held/blocked,
retirement/foreign and established prefix equality in C05
original/new1/new1/2/4 and Windows proof. S3a timing test
only exploratory nonempty job, check prevailing timing too
when using existing filled fixture, or include in C05.
S1 mechanism qualification unchanged. S4 only after focused
recheck; S5 payload/IO, S6 UTF8/manual, all gates before
installation, separate owner PC words. No PC/data or code
edits by reviewer.

END.
