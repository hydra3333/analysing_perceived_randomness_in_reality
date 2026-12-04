# Multiprocessing S2 - round 2 focused static recheck

4 December 2026. Exact afc97c276bf0dd567e7447048d9821f78740b738, entry676.
Read corrections v0.2, actual forecast_engine, research_job,
tree_lock and test patches against the prior reviewed code.
Author reports 25 job-worker tests (three runs), 1087 whole-suite
cloud OK; static recheck, not independent execution.
Independently fetched work_pool.py again: blob
4da129c23233707abe12147dfd49e152d8e5525c, unchanged from the
Windows-qualified version.

VERDICT: CONDITIONAL PASS, two tightly bounded residuals.
R01's main missing-field/barrel and snapshot defects corrected;
R03 accepted. R02 has one important remaining owner-stop defect.
No redesign, no owner decision, no change to work_pool.py.

## S2-R04 (blocking): do not discard the first owner stop

The sync_touched stopping bool conflates an ordinary game fault
with an actual whole-job stop. Both append loops catch BaseException
and call sync_touched(..., stopping=True). If the original exception
is an ordinary OSError/RuntimeError from the parent, and the owner
then presses Ctrl+C during the sync, pressed is recorded but never
raised, because stopping=True. The original ordinary exception
continues to run_game's ordinary cleanup and the game handler;
the next game can run, and a backup can be made despite the owner's
stop. This is not a second Ctrl+C. RAT-140 6.3 distinguishes
ordinary faults from a whole-job owner stop.

Small correction: distinguish pending ordinary fault from pending
KeyboardInterrupt/PoolFatal (including WorkersNotGone), while still
preserving any original exception against ordinary sync failures.
After attempting all touched lists, first Ctrl+C during an ordinary
fault's cleanup must take precedence and stop the job. Preserve an
already pending whole-job stop, especially WorkersNotGone. Same
distinction for Ctrl+C during sync-failure diagnostic output (now
caught by BaseException). A sync interrupted by Ctrl+C is not
proved durable: warn about that list (or retry its sync once as
appropriate), not merely count an attempted sync as successful.
No need to chase every conceivable asynchronous Python instruction
boundary; keep the existing simple structure, or use a narrowly
scoped deferred interrupt if simpler. Tests: ordinary parent
fault after an appended line, first Ctrl+C during sync; exit4,
no backup/log or next game. Direct tests distinguish ordinary
pending fault from actual pending whole-job stop and cover an
interrupted sync's warning. Other tested stop/fatal paths retained.

## S2-R05 (small structural guard completion)

The new target_content_fault and barrels_fault are otherwise
appropriate. A few direct contradictions of the stated exact
shape/type contract remain: sorted(content) in the bad-key
diagnostic throws TypeError for mixed str/int keys instead of
PoolFatal. TOP/WORST compare to int lists without checking
list and exact int members: equal-valued floats or True can pass,
then be written as a different scientific content record.
Outer schema True/1.0 compare equal to 1; outer identity/kind/
token/fingerprint comparisons still precede type guards.
Use exact primitive types before comparisons (as in S1), a
non-sorting diagnostic for bad keys, and exact list/int members
for TOP/WORST. Preserve the current authority of readout; no
second calculation, no broad defensive framework. Targeted
planted tests for mixed keys, non-int TOP/WORST and schema type.
Existing exact structural validation otherwise accepted.
Snapshot range and per-share token checks accepted, with no
scientific use of nonce. No need to redesign the cache: one
process per real job, bounded number of shares there.

## Other dispositions

R03 closed: conservative unreadable lock retention, guarded
exit5 and marker, backup boolean and late-fatal closing boundary
satisfactory. Tests and moved main guard accepted.
Timing accepted as qualified, observed dropped lower bound.
S2-C05 remains mandatory: original/new1/new2/new4 scientific
equivalence, real methods and both games, actual Windows
launcher/child/lock proof including marked non5 exit and refusal,
post-S5 proof; manual S6; owner PC GOs separately. No repeat S1
qualification merely because its unchanged mechanism is used.

Next narrowly correct R04/R05, provide diff and tests for
focused recheck, then S3. No living code/data/PC or governance
files changed by reviewer.

END.
