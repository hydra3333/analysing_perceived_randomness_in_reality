# Independent task-file review - TASK_T046 r0

8 December 2026. ChatGPT independent reviewer.
**CONDITIONAL TASK PASS - focused r1 requested. No PC GO.**
Reviewed f5501699ea2ae9bad5e8e50039d027289b22258e, entry 861,
TASK_T046.md blob 777064553b285d8da41d1d8a5d212dddff592f4a and
TASK_T046_gate.py blob 864f25bebb46beca27aa644b6203e38a2fc73444.
Read all task steps and new helper, relevant code of reused T035/T042
helpers and REHEARSAL_HELPER, research_command.py, game definitions
tests, rulebook v0.10, RAT-159 and entries 757, 769, 772, 857-861.
DEV target 1948f7b1 accepted wording-only edit. Static review, no
PC or runtime tests by reviewer. Cloud trials in 861 author evidence.

## 1. Required task-level corrections

T46-B01 - direct entry point, environment and approved plan distinction.
Task purpose and covering relay incorrectly say T035 runs the same
research_command.py that the BAT runs. Actual TASK_T035_gate.py
child() (530-556) inserts scratch imports, sets standard streams, imports
research.research_job.main and calls job_main(arguments,tree); it never
runs research_command.run_command. That wrapper now contains RAT-157
definitions_refusal and also checks the tree's own Python prefix.
T035 backup calls make_backup directly, not command wrapper/lock path.
The actual science, worker placement, reader, reporting-in-job and
backup implementation are exercised; the launcher wrapper isn't.
Correct these claims in task and report. Do not call the full actual
launcher path independently qualified by A2.

Also RAT-159 plan v0.4 A1/A2 and "every scratch tree" said own Python
environment. This task instead borrows real DEV interpreter only under
rulebook 2A.7(b), as T042. That is a previously qualified permitted
scratch helper route, not a real-tree command; do not run the ordinary
launcher with borrowed Python, as its prefix guard refuses. This is
a deliberate departure from the plan's own-environment wording.
My recommendation is accept the efficient T042 route for A1/A2, on
explicit owner acceptance of this difference with the task GO, not
build two fresh envs just to repeat unchanged launchers. In particular,
it uses exactly installed DEV package versions (record), not new
ones. The suite includes actual research_command.run_command refusal
tests with faulty definitions and independent backup test, and T038
real launcher evidence. T047 actual own-venv commands and phase B
owner real launcher checks complete the affected integration boundary.
If owner does not accept the limited A2 route, draft own-env launcher
route instead. No change to rulebook, no relaxation of prohibitions.
Do not claim test equivalence from the wrapper simply because it calls
the same job_main; document exactly what is and is not exercised.

T46-B02 - O01 owner-only thermal STOP wording and relay.
Entry 769 specifically accepted T042 O01 with safe shutdown first and
held power button only as last resort if Windows cannot respond
quickly enough or temperature continues rising. r0 repeats conditional
safe shutdown but omits the last resort. Restore the full agreed
policy, explicitly owner alone, either power-off is STOP, no program
action or restart/retry. Owner's task-specific acceptance of O01
recorded in exact launch/GO wording or explicitly referenced ratified
decision in final task; no repeat omission of 772. Do not imply owner
must wait for runner/AI permission to protect equipment in emergency
or that telling runner STOP alone arrests heat. 90 C or rising earlier
remains stop rule throughout, including before PIDs. Positively
matched worker PID only as 757; no runner process endings, Ctrl+C
or lock removal. STOP leave evidence, no after-check. If forced
power-off report when possible, not a promise the runner can finish
while PC off.

## 2. Bounded task refinements (no new design or costly repeat)

T46-C01 report evidence scope and F10. Plan A2 names Run_Reports.bat
and like-for-like reports; actual job runs reports LAST as part of
research; T035 compare_reports proves inventory current, coverage,
ranking reports and companion texts byte-equivalent subject to path/
column widths and documented MADE_LATER reconstruction in memory.
OV-1 and next-draw print-outs presence only, not byte-judged (science
compared separately). T042 all-reports run need not be repeated.
Specify this scope accurately, including allowed absence of old
next-draw files due MADE_LATER; step16 expected "files by name the
same in number" must not accidentally STOP an explained difference
that comparator correctly passes. Either a lightweight scratch
standalone reports LAST command with current state check (not ALL),
using same permitted helper route if owner accepts B01, or explicitly
carry standalone real launcher regression to B as already planned and
disclose A2 departure to owner. Prefer latter to avoid unnecessary
run if no missing material evidence. No claim standalone reports
exercised in A2 when not run. Retain T035 comparator unchanged.

T46-C02 new gate's accepted_results invokes accepted_last_line, not
results_on_file. It proves final ledger agreement and raw-byte
identity; master validity and pinned file reading are separately
established by seed/reference_records and actual job/comparator.
Narrow "reader accepts" to shared last-line check; or call
results_on_file as well if desired, not required duplicate checking
given whole reference and science proof. Exact full SHA of master and
ledger in saved before/after dict, count/version/bounds checked;
satisfactory. No need to print real data or hashes of every file.
No need for an independent extra test framework.

T46-C03 minor literal/procedure corrections: 872s was T042 scratch
10-worker rebuild, not T043's 2-worker DEV real install (entry800).
Step1 and step18 read-only git commands lack EXIT lines while general
text says missing EXIT is STOP; explicitly except those or provide
consistent exit status; avoid runner guessing. Step5 allows another
equal copy count, step10 fixed 487; pinned same files so use same
actual count consistently. Gate A and all expected results remain
strict. Final report actual accepted test count/time, none skipped.
T046 scratch folder retained, not removed by runner. No new helper
writes outside scratch, no change to task's safety scope. Record
actual package provenance differences, no unsupported claim of same
environment. Seed refuses real DEV REPORT_SETTINGS.ini present; OK
given default baseline, do not read real settings or invent adaptation.

## 3. Accepted parts

- T046 scope A1+A2, T047 later A3+A4. No source contact, updater,
  real-tree operations, no unattended run, no owner PC GO.
- Pin DEV 1948f7b1, expected four full fingerprints, reviewed helper
  identities, clean Git and read-back copies. Gate after suite
  verifies 1253/0 failures/errors/skips, no lock, repository and
  identity outputs. Actual test execution and evidence required.
- T035 seed checks genuine whole reference, old stored engine
  dd4a3727f37d, unchanged method flags, real source pair, identities,
  default settings and current report inventory. No running DEV
  after pull (read-only interpreter use as above). One coherent
  snapshot, real source read only as permitted, scratch role suffix
  and all six configured paths under D:\DELETE_ME.
- 10/auto actual REBUILD, applied start-line verification of 10
  distinct workers, no unsupported CCD balance claim; actual elapsed
  and memory, summed worker calculation times labelled. Same inputs
  and local flags, science SAME with allowed audit/provenance.
- Reference backup prior to rebuild; comparison report scope as C01;
  masters and ledgers unchanged; bounded outside names/size/mtime,
  not proof of all content, status clean. STOP on missing required
  evidence or error; no retry, no after-check after STOP.
- Reuse T042 strict placement/all-workbook evidence, unchanged worker/
  reporting blobs, no repeated unrelated tests. Full suite regression
  including current reader/definitions. No live Ctrl+C or specific
  Windows junction test per owner.
- Gate helper is small, focused, no new production/template change.
  Its results output files scratch-only; ordinary scratch root checked
  by existing helper before first write, actual named commands and
  -I -B. No new runner permissions.
- Final review of actual report and owner thermal observations still
  necessary. No qualification by reading task alone.

Request focused r1 only; keep reused helpers intact unless genuinely
necessary. Clarify B01/B02 and C01-C03, then final task review and
owner GO. T047 separately reviewed. Mandatory D and E unchanged,
ZIP parked. No PC GO. This reviewer document only; no task or code edit.

END.
