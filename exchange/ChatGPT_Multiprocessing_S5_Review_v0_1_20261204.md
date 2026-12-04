# Multiprocessing S5 - independent static review

4 December 2026. Exact 98d9bd5bbdd2274f60d56c09d9cb63a2af1e5cd4, entry686.
Read covering note, new report_draws.py, report_job planning,
reply validation, drawing/writing loop and standalone ending,
printouts/report_bytes and research_job timing diffs,
report_inputs.load_game, science_identity, relevant GameRecords,
MethodHistory, request gathering, workbook and code identity
functions, unchanged work_pool lifecycle, full new tests,
Run_Reports.bat. Static review, not independent execution.
Author 1122 cloud suite OK; 11 new tests x3 (four-worker
branches only where CPUs permit). Independently verified
work_pool.py 4da129c23233707abe12147dfd49e152d8e5525c and
ov1_numeric.py 8706e015809c35ed889a70247ad2ac065a509d40 unchanged.

VERDICT: CONDITIONAL PASS. Scientific/report architecture
accepted; two narrow blocking findings C01/C02, qualification
watchpoints below. No redesign or owner decision needed.

## Accepted

Parent plans/removes, constructs snapshots/MethodHistory and
gathers shared law requests. Per-draw subset matches the
existing request gathering (track then method requests).
One phase, bounded ordered task delivery. Single draw or one
worker uses own records/history inline. Worker read-only
load_game validates actual stored science against identity
including fingerprints, list digests, results and both OV1
series; compare parent's exact stored identity, role set,
blocked from identity. Cache only one game's loaded inputs,
unique share token, no persisted cache. Checked current
workbook status_of uses stored facts, not state.failed;
GameRecords.workable all states. No need to transmit failed
in-memory flag to reports that do not use it. If future
reports use it, preserve the parent semantics. No cross-game
pooling. Existing kernel/format/math untouched.
Same report_bytes conversion, same name order, workbook
in-memory; parent ReportWriter only, old failed-kind prefix
written then removed including failed name, ordinary write
fault wins if earlier, other formats/draws continue. Held
workbook excluded as before, pending inventory before removals,
NOT CURRENT on completed ordinary failure. A stopped run
leaves in-flight draws pending; not atomic entire report run.
Caller-owned timings on ordinary and fatal prefix appropriate.
Standalone own lock then pool; pool exits before lock, kept
lock on WorkersNotGone; no standalone log or backup. S6
manual exit codes 3/4/5 and timing required.

## S5-C01 (blocking): malformed reply edge cases

check_draw_reply accepts empty failure strings, including a
workbook with no files and failure=''. Its parent branch
part['failure'] or put_workbook(...part['files'][0]...) then
raises IndexError (ordinary game failure), not PoolFatal. An
empty text/CSV failure can be treated as no failure by the
later truth test after removing files, so a missing format
can be marked complete. Reject empty failure descriptions
in all shapes, and branch on is not None for failure
(optional defensive clarity). Parent-produced descriptions
are always nonempty. Exact str keys before set equality for
outer and part dictionaries (same prior S2/S4 discipline,
currently only kinds keys checked). Reject empty file bytes:
all real generated text/CSV and workbooks have content; a
zero-byte reply should not be written and called current.
Keep exact expected name/order and bytes type checks; no
need to parse entire workbook or repeat scientific computation.
S6 covers actual UTF8/CRLF text output, no extra format validator
needed now. Targeted direct malformed tests and one actual
planted malformed workbook/text failure at 1/2 workers,
exit3 before writing that draw's reply, pending/rerun. Avoid
new validation machinery.

## S5-C02 (blocking): preserve standalone pool-fatal ending

run_reports catches PoolFatal after Workers context has ended,
then say_times(... quietly=True) catches Exception only, and
the closing say is unguarded. An output error in closing
message escapes instead of exit3; KeyboardInterrupt during
fatal timing/closing can go to outer KeyboardInterrupt
and replace exit3 with exit4. S1/S2 established that a
pending whole-job stop and proved worker outcome survive
diagnostic failure/second interrupt. Standalone fatal branch
should use best-effort diagnostics (including closing time
format/clock) guarded against BaseException, return
EXIT_WORKERS_FAILED regardless; retain earlier separate
WorkersNotGone branch and marker, no log/backup. Do not
swallow first owner interrupt in ordinary work. Plant fatal
then failed diagnostic output (ordinary exception and
KeyboardInterrupt), verify exit3 and released lock, no
standalone log/backup; kept-lock test remains exit5.
No changes to work_pool required.

## Qualification / small points

Explicitly close draw_replies generator on early parent loop
exit (e.g. removal of failed-kind files raises ordinary
OSError), as S1 run contract requests. CPython's current
temporary iterator normally closes on unwind; use existing
try/finally or closing pattern, no new mechanism. On ordinary
fault next phase must settle/discard in-flight tasks, not
force terminate. Existing tiny shared token abandoned on
ordinary fault acceptable for one share/game/run; worker
cache replaces on next game and process exits. Include
actual parent-write failure then next game/rerun in C05.

Timing is per draw's make_draw, not first worker's
load_game/MethodHistory initialization or IPC/publication.
Existing timing_line says parts add up to game's time; no
longer true for summed concurrent format/row computations
plus parent IO. Clarify in S6 (or now), time counters not
additive elapsed, show real initialization/IPC/write/wall
and payload sizes during C05; do not promise workbook size
is harmless solely from S1 pipe throughput. Report worker
loads whole game/history per active worker; observe peak
RAM/paging with real 64-method histories at 1/2/4 especially
i5 16GB when later qualified. No unasked memory cap or
scheduler policy. Existing 2/4 toy evidence not speed proof.
Actual report code path/fingerprint from correct tree in
Windows proof (separate reporting fingerprint from engine);
normal lock ensures immutable installed software, no need
additional runtime fingerprint mechanism absent evidence.

C05 retained: original/new1/new1/2/4 both games, real
methods/full histories, all LAST/DRAW/ALL and workbooks
(including Excel held actual Windows), failed variants,
NO_PAIR/retired/foreign/blocked, exact outputs with only
documented provenance/time differences; standalone actual
BAT spawn and Ctrl+C at active phases, no orphan, lock
including unproved and inherited as applicable, fatal and
retry, no log/backup; integrated research job equivalence
and timing. Actual real payload/IO and RAM observations.
S1 mechanism remains untouched and its Windows pass stands.
S6 afterward; no install or PC GO from this review.
No living code/data edits by reviewer.

END.
