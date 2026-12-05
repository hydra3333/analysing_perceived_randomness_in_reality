# C05 / T035 independent task review

5 December 2026. Exact main b3777c90bff747259fe4b6f65faeb3f47e7db37f, entry695 RAT-150.
Read covering note, TASK_T035.md and gate.py, design section8,
REHEARSAL_HELPER's actual copy/scratch/suite functions,
comparison tool's actual exclusions and comparisons, identity,
inventory, report planning/expected names, backup and job.
Static review; no execution or PC action. Commit changes only
task files/note/log/continuity, no production code.

## 1. RAT-150 scope

ACCEPT the owner's reduced real-data qualification. Stored
old-engine records are a valid oracle once their provenance,
input identity and completeness are established. No need
fresh original/new1/new2 real rebuild on SAME at intended
4 workers. DIFFERENT stops; preserve evidence, diagnostics
only on separate owner word. Invented tests at 1/2/4 and
special cases remain. A SAME under comparison's explicitly
allowed TIME, COMPUTED_IN, RESULTS_FILE, MADE_LATER and
AUDIT_SPLIT rules establishes the compared scientific
contents, not identical operational provenance. Cannot
infer speedup against matched old run or equality at every
worker count on real inputs. Historical PROD times are a
rough operational reference, not controlled benchmark.
No claim old records all independently recomputed now.

T035 VERDICT: CONDITIONAL PASS, focused preflight/proof
corrections C05-T01..04 below. No design or production code
change, no extra full rebuild. T036 scope qualified in 3.

## 2. Task/gate findings before owner GO

T01 (blocking) - make the old reference genuine, not just
the scratch copy compared with its own earlier copy.
seed copies git ls-files software, master/ledger and
results/research, but no records/JOB_LOG.jsonl. Hence
proof.compare reports old environment 'none recorded';
the note's assertion same packages as old is unproved.
Copy old job log read-only if present (only that named
file; never a live lock or other records). Report old/new
Python and package versions, distinguish unavailable/
different; don't assert a DIFFERENT uniquely parallelism.
Ensure actual source DEV local IN_PLACE_SINCE/I_AM_RETIRED
files (whether tracked or not) and roster/variant fingerprints
match the scratch reference, verify/copy the relevant local
flags read-only if needed; avoid copying local config or
changing the source. compare_methods currently only compares
scratch pre/post flags, not original DEV vs scratch.
Check copied identity results version, last_draw and SHA
against actual results; lists and both OV1 files' actual
size/SHA match their stored identity before rebuild;
inventory.results matches actual, reporting fingerprint
is expected installed reporting version (or explicitly
identify what original reporting software it represents),
method/status/foreign/cutoff consistency as applicable.
Confirm old report reference's expected existing file names
for held draws and workbook requests, using existing helpers;
default text_sorts digest alone doesn't prove default
formats or full file coverage. Do not demand ALL coverage
if reference has LAST only; state exact coverage. No old
rebuild needed. Use minimal checks, no new production
validation layer. A missing reference log alone need not
STOP if disclosed as unknown environment; scientific
identity/content integrity and expected coverage do.

T02 (blocking) - report comparison must detect missing and
unexpected output, not merely equal intersection/subset.
compare_reports checks every existing backup ranking file,
but any only_tree file merely counted, including unexpected
non-workbook files; absent-in-both expected report not
detected; ALL new workbooks not compared and no assertion
all scored draws actually covered. Require exact expected
ranking names against scored draws, held/workbooks_asked
and settings for the old reference, post-LAST and post-ALL,
inventory current identity, complete/pending/coverage and
one workbook per scored draw after ALL. Use report_job
expected_files/scored_draws or existing plan helpers; no
new reporting semantics. Verify no unexpected extra names
(except intentional new coverage after ALL). Check ZIP
integrity of new workbooks at least, count validated names.
Limit normalization to the specified tree-path provenance
and column widths actually affected by it where feasible;
if all column widths deliberately ignored, say clearly
this does NOT prove layout/width equivalence; inspect a
representative workbook at C05/T036. No need compare every
old workbook anew if only new workbooks added. Preserve
scientific cell/value/member checks, not broad suppression.

T03 - other reports and readonly proof (blocking for final
qualification; cheap within existing two runs).
Accept original-vs-rebuild next-draw/OV1 printout changes
in provenance/time, not arbitrary missing/changed outputs.
The gate counts/ignores every nonranking file, including
README/column explanations which do not depend on forecast
envelope times. At minimum assert expected presence of
these and print-outs; compare invariant companion text
under known provenance rules. Take a hash/name manifest
of rebuilt reports and science immediately after step8;
after ALL compare overlapping report bytes (including OV1/
next-draw and README) exactly, apart from side files/
explicitly intended new coverage. No new computation.
Science/flags/accepted master+ledger/identity unchanged
by standalone ALL (hash before/after). Inventory valid
and no pending, made_times reflects current files/status;
run file-form checker on generated project text (RAT142,
RAT148), no rewriting. This is stronger than simply trusting
report-job exit0, and uses already generated evidence.
Where differing output is genuinely expected because of
ALL, name why, don't hide entire category. Keep hashes and
actual record data local to scratch, only counts/verdicts
in report. T035 may limit old-vs-new printouts to presence
and agreed provenance exclusions if new-vs-new check
passes; no extra real rebuild requested.

T04 - observations and execution discipline.
Task uses exact known commit or verified unchanged task
and reviewed software blobs, clean tracked and relevant
local state; record actual 4 usable workers (require >=4),
no new source writes. Existing scratch helper check and
fresh folder, -I -B, TMP/TEMP, no-update, read-only DEV
copies acceptable. Direct main using DEV interpreter is
approved rulebook path, NOT launcher proof. Child process
should use -u as actual launcher does, so redirected progress
is timely. Use true child exit code (gate line and EXIT,
not grep/cat success); stop if nonzero or missing evidence.
No skip of 4-worker equality branches silently accepted;
record any skipped tests and cause. Actual work_pool and
ov1_numeric blobs checked, also updater/canonical unchanged.
Check adequate free disk before large ALL; no claim estimate
guaranteed or exact CPU load. Memory sampled aggregate RSS
includes shared pages, not unique bytes; report peak per
process, simultaneous sum, available physical memory/
paging observation if practical; no invented RAM values
if psutil missing. IPC measures parent pickles in instrumented
reports run only; largest draw files estimate reply size,
not measured worker-to-parent frame, nor all phase traffic.
Label accurately (not actual maximum IPC if not measured);
if cheap include actual receive sizes in a measuring-only
gate, not production edits. Phase times sum worker wall
durations, not serial runtime or CPU time. Keep unmodified
rebuild primary, separately label measured reports run.
No need extend owner-requested real workload. No report
must disclose actual lottery numbers; step output counts/
draw IDs permitted as metadata, no content; sanitize
unexpected errors without losing diagnostic category.

## 3. T036

Accept real launcher + Unicode path + CMD stdout/stderr bytes
+ two actual owner Ctrl+C phases (methods and reporting) +
held Excel as the real-data portion. No need force real
long rebuild at each phase or kill a real-data worker.
But RAT-150 reduces real-data rebuild/timing count; does not
by itself remove design8.2/8.3 safety gate. Need explicit
actual Windows entry-point/inherited child-lock proof:
scratch invented small tree using real BAT / destination
job via Install or Copy (or equivalent actual deploy path
with same inherited HeldLock), correct exit mapping, no
early lock release, failure and retry, kept-marker/exit5
on planted unproved outcome (safe simulation, never leave
a live worker deliberately), exit3 on actual owned worker
death using controlled planted fixture; no owner manual
kill required if agreed substitute proves same real
process/launcher path. S1 mechanism Windows gate and
suite cover short phases/startup/second interrupt; actual
integrated 1st Ctrl+C in OV1/fair laws/startup may use
small deterministic invented fixture with phase cues,
rather than costly real-data repeat. Cite exact Windows
tests proving these already, if they actually exercise
the relevant entry-point and inherited lock paths; no
duplicate tests where evidence sufficient. If only mocked
child exit codes, not sufficient for real inherited
boundary. Owner can explicitly reduce remaining Windows
safety scope if desired; don't silently call missing
qualification passed. Verify actual no worker/orphan and
lock status, no unintended log/backup, rerun SAME. For
held workbook verify NOT CURRENT/pending, close Excel
then current on rerun, no damage to held file. Include
actual launcher refusals/success, environment setup own
output and snapshot, visible escape; no pip upgrade
without owner GO, do not require live network/update.
Current T036 is a plan, not runnable or proof. Review
actual task before owner GO.

T035 corrected focused recheck then separate owner GO.
No new real rebuild beyond RAT150, no install or source
data modification. Owner RAT149 manual accepted/ratified
entry694. Ratified later timing update should state real
4-worker measurements only. No PC task started here.
PASS not GO.

END.
