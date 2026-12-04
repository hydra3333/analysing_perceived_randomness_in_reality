# Multiprocessing S4 (fair laws) - independent review

4 December 2026. Exact commit 5ad08f3932fdbda3ec51dda0b0fe83eb694fac97, entry683.
Read covering note, fair_laws diff and unchanged RarityTails,
bracket_tails, chance_of_counts, report_job/research_job
integration, RAT-140 Part C and 6, work_pool.run, and full
new tests. Static review, not independent execution.
Author suite 1107 cloud OK before tenth S4 test; all ten
subsequently passed three times per covering note.
Independently verified work_pool.py blob
4da129c23233707abe12147dfd49e152d8e5525c and ov1_numeric.py
8706e015809c35ed889a70247ad2ac065a509d40 unchanged.

VERDICT: CONDITIONAL PASS. Two focused findings C01/C02.
Scientific refactor, no-cache architecture and normal timing
approach accepted. No redesign or new owner decision needed.

## Accepted scientific seam

Original RarityTails.advance/check untouched: same float64
initialisation, positive-term recurrence, array length, exact
rounded weights, masses converted once to floats, checks at
requested n, direct tails rather than complement. Parent exact
Fractions remain for profile mass. Correct mapping down at
upper place and up at lower place; same own-profile addition
only when lower < upper, outward allowance, caps, bracket
and log limit. All-zero requests remain exact. Other laws
unchanged. Four walks independent; no cache. One phase per
game, no nested pool, parent only writes.
Fault at n returns earlier points; parent checks down then up
at each n, before requests, MR1 before MR12. Kept MR12 prepare
LawFault after MR1, genuine LawFault ordinary shared-report
failure, inventory pending. Worker/protocol failure anywhere
fatal, even when another walk has a LawFault: conservative
and consistent with RAT-140 6.2. Unexpected task exception
fatal as agreed for S3, record in S6. Reports already written
or removed in planning are not a disk transaction; pending
inventory remains and rerun repairs. No new scientific law.

## S4-C01 (blocking): validate returned probability values

walk_reply checks exact float type but not finite probability
range. E.g. a planted +inf upper-tail value on the rounded-up
walk is accepted and min(...,1.0) in finish_bit_totals silently
turns it into 1; a negative lower-tail value can be concealed
by the positive own-profile addition. NaN can emerge as an
ordinary LawFault instead of the required PoolFatal. No need
to duplicate the recurrence: require each returned raw tail
finite and in [0, 1 + TOTAL_TOLERANCE] (the existing rounding
allowance for probability values), before constructing bounds.
Do not clip/change valid raw tails or reject legitimate
underflow to zero. Keep original arithmetic and fault order.
Also check exact str measure/name BEFORE equality (currently
compares first, e.g. a NumPy array can raise ordinary ambiguous
truth ValueError). Small targeted malformed replies at 1/2
workers including NaN, infinity, negative, above permitted
rounding and non-string identity. Reuse existing type/coverage
checks. No second walk or extra protocol layer.

## S4-C02 (timing): retain known received work on incomplete reports

make_rankings accumulates walk_timing into local ReportCounts
in finally. But make_reports raises ReportsIncomplete(counts)
after ordinary LawFault or held/failed output, and research_job
start_the_reporting_part catches Exception and returns before
say_fair_law_time. Thus even four successfully received walks
are absent from the research job log/timing line on a common
handled incomplete-report run, contrary to entry681's phase
timing goal. PoolFatal also loses an already received prefix
because local counts never return. Preserve completed/validated
walk timing through these endings using a simple job-owned
timing dict passed to the existing call, or use exception.counts
for the ordinary ending and a minimal equivalent for fatal
prefix. No timing in report bytes, no invented counts for
unreceived walks, no new file, no exception-scope change.
Ensure diagnostics cannot replace PoolFatal/owner stop and
WorkersNotGone retention. Owner stop still no job log.
At least test an ordinary incomplete report after known
completed walks (held workbook or planted LawFault), and
fatal after a validated walk if capturing prefix. Say/log
what was received, not elapsed wall time. Standalone reports
keep existing timing wording; S5 integrates its own pool and
failure handling. S4 timing on clean runs accepted.

## Evidence and later qualification

Ten tests cover both games, last-bit hex equality across
new none/1/2 and individual vs grouped requests, all-zero,
actual check failure text, ordering, 19 planted malformed
replies, timings and actual worker death/lock/no backup/retry
byte equality. Existing 1/2/4 job equivalence (where supported)
is author evidence, not original engine vs new proof. No
claim full original-vs-new equivalence yet. C05 retains
both games, real methods, full histories/extreme and narrow
tails, repeated requests, zero, all reports and OV1, original
vs new1 and new1/2/4, documented provenance differences,
Windows actual integrated launcher/lock/stop and timings.
No need repeat unaffected S1 mechanism tests solely because
used in S4. S5 payload and IO and owner timing entry681,
S6 strict UTF8/manual/error descriptions. No method/template
change needed. No install/real PC operation until later
gates and separate owner words. S5 after focused recheck.
No source/data edits by reviewer.

END.
