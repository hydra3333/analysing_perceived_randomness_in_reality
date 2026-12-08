# Independent task-file review - T047 r0

9 December 2026. ChatGPT independent reviewer.
**CONDITIONAL TASK PASS - focused r1 requested. No PC GO.**
Reviewed commit 1458aca3354ad12c0dce2902aa1440c58697a6a3, entry 868,
TASK_T047.md blob 80835bc2d58a772c367c332069d9e641e4ddc010,
TASK_T047_gate.py blob 3f5db3da183d3b6eddc7af0db907425862d1ddc9.
Read the full task and helper, relevant actual tree_tools, tree_parts,
backup, environment scripts, manual section 9, retirement suite
test, rulebook v0.10, RAT-159 and entries 865-868. Static review;
no PC, no live site, no independent execution. Author's cloud trial
is useful, not Windows launcher/own-environment evidence.

## 1. Agreement with choices in entry 868

1. Accept planted ledger damage only in invented A3 scratch trees.
   The helper calls the shared last-line check and catches the expected
   LedgerFault, reporting PASS when the planted damage is found.
   It is not a system launcher deliberately run to refuse. Backup,
   checked copy (valid PROD source) and Restore are legitimate recovery
   commands expected to succeed, not prohibited refusal tests.
   Clarify "no command of the system is run on a planted fault":
   no research/report/update command is launched to consume the bad
   pair; recovery commands run against the damaged tree but do not
   accept that bad pair. Only step43 is a planted launcher refusal,
   kind (ii); accept it, omit other two as proposed. No rulebook change.
2. Accept seven own environments with the task's shared scratch cache,
   as required for actual launchers and phase C handoff. No separate
   repeat suite per environment. Current-day packages may differ
   from DEV's 88 packages in T046; do not assert identical environments.
3. Accept report timestamp distinction; postcopy science comparisons
   and successful destination jobs appropriate. Source PROD snapshots
   compare report bytes too when no source job ran.
4. Accept expected cut SHA-256s, known accepted history comparison,
   STOP and investigate difference, not assume previous record right.
   The author trial and T046 actual source evidence support the
   pinned prefix. No actual site claim yet.

Entry867 implemented correctly: no mandatory heat monitoring, O01,
READY or THERMAL GO. Owner can always stop or shut down; STOP ends
task, no retry, cleanup or runner process ending/Ctrl+C/lock removal.
No automatic reinstatement of heat policy. T047 independent scope,
not T046 rerun. Software 14bfffff and revised launcher fingerprint.

## 2. Required refinements

T47-B01 - make the snapshot proof fail closed and its scope truthful.
snapshot() and no_lock() use os.walk without onerror. os.walk silently
passes over a folder it cannot enumerate; a comparison can falsely
say SAME or no lock while omitting files. This is material to claims
of whole part-by-part restoration and unchanged source. Use the
existing backup.files_to_back_up pattern (onerror raising OSError)
in both walks; fault STOP via existing main. Keep scope excluding
.venv, __pycache__, lock file (checked separately), not a security
framework. Snapshot includes transitory_data as actual backup does,
which matters because Windows environment scripts make dependency
snapshots there (cloud shared Python trial didn't). No exclusion for
those files merely to get SAME. Source/destination comparisons
must explicitly delimit intentional changes. Existing fixed
scratch paths and ordinary root check sufficient, no general
link-hardening project. Record snapshot scope in report.

T47-B02 - phase A4 cut and handoff acceptance. Actual helper cut()
filters rows by date to count kept, then takes that many leading
rows. Its checks of number sequence in filtered rows and next row
date are useful but not direct check of dates of EVERY retained and
omitted row of actual cut bytes. Given known canonical histories and
pinned hashes this probably passes correctly; make the simple prefix
operation literal: require 0 < n < total, all actual prefix dates
before cutoff, all suffix dates on/after, consecutive prefix draw
IDs, actual last date and usual-start condition. (Or equivalent
one contiguous prefix check.) No all-history new audit.
Compare step59's full source identity (master SHA, version, range/count)
to T046's two reported pairs, plus ledger SHA if convenient; any
difference STOP for review, not declare newer history wrong. Owner
has been told no real DEV jobs; this is the same snapshot basis.
Expected PB source v8 1144..1593/450, master eb203a2737d59ebdd630d9862b7b4c0848d35b70d068529557bd2b76c4c8dd03;
Oz v8 1474..1711/238, master 97660cb8cc51a0e657846a5469f0f6adccc4d43b980c70cdc8b22ff0586331c6.
Expected cut PB 1567/424 May28, Oz1684/211 May26 with task's
full SHA values. Keep synthetic INIT labelled, UTC created now,
no fabricated source/backup/grab; reader full acceptance. Confirm
both fresh trees again at end (empty not touched after step56)
and leave both plus kept cut evidence and relevant environment
evidence until C completed/reviewed. Step62 currently "owner
deletes the rest when reviewer has read the report": do NOT delete
kept handoff records needed by C; A3 alone may be removed after
review, C sets and evidence retained until C review. No promotion
of any scratch data to real trees. C actual GO separate.

## 3. Bounded refinements / evidence limitations

T47-C01 - local retirement boundary: steps33-36 all three trees have
same accepted horizons, so the live exercise cannot distinguish
each local next draw from an erroneous common next draw. Do not
claim it does. The existing
tests/test_research_tree_moves.py
test_a_method_is_retired_in_every_tree_that_has_it_from_that_trees_own_next_draw_after_a_backup_of_each
actually tests QA two draws ahead of DEV, different boundary and
no early deletion, passed in T046 full Windows suite. Reuse that
evidence; no need to advance another tree and ripple later expected
counts solely for this. Task's own steps33 and34 check counts, not
line hashes at Retire.bat itself. Add a small check of exact
forecast/score hash lists unchanged from mr_*_0 to mr_*_1, expected
new flag from each recorded last+1, then existing 1-drop and 0-drop
tests. This is the specific claim "nothing earlier changed" across
both command and application, not more science runs. If choosing
not to add, explicitly narrow claim to after flags written and cite
suite's earlier evidence. Prefer cheap hash comparison.

T47-C02 - remedy and source evidence. Step46 omits manual section9
step1 explicit Backup.bat after planting DEV fault. Copy makes its
own prebackup; thus no unprotected write, but if claiming "as written"
add explicit DEV Backup and expected name, as QA/PROD already do.
After remedies in steps40/46, prove PROD unchanged against prodJ
(all snapshot parts, no lock), and DEV settings/software/installable
preserved after DEV remedy (cheap snapshot check), show acceptance
and the successful no-update child job, not a claim exact rollback
when reseeding. Check backups by actual printed names; existing
Restore.check_backup verifies ZIP and names/role before mutation.
Restore comparisons before venv recreation, after job zero forecasts/
scores, sufficient. Keep QA/PROD set-aside trees; never run anything
on them except step43's permitted refusal. For step37 next-draw
retirement 3 forecasts/3 scores in both, actual MR lines unchanged.
F11 --show/no-op expected text and subsequent replacement evidence
sufficient, no new-method test. Do not claim every unselected part
is byte-identical when job regenerates reports/records or flags;
narrow claims to actual named comparisons.

T47-C03 - small procedure/report corrections: section2A range
currently 2..60 but step61 invokes borrowed interpreter with scratch
cwd for outside compare; include 61. Environment script tail
captures final success and exit, but not necessarily warnings or
actual scratch Python/package versions; record per-environment
Python version, package manifest identity and key package versions
from installer-created scratch transitory_data/dependency_snapshots
(or concise read-only helper, using permitted own Python where
appropriate); keep full logs and capture expected installer package
change warnings separately from unexpected errors. No new downloads
except named scripts, no pip by runner, no dependency changes.
Existing scripts have host-specific source-allowed policy on 3900X
until future ZIP Q4; not a new decision to replace now. Seven
environments acceptable. No blanket claim every warning seen if only
tail shown. Explicit --no-update on all research and child routes,
record relevant start line where present. Consider report file
length but preserve actual requested evidence. Do not expand task.

## 4. Accepted other parts

Steps1-32 correct pin, partial methods with engine independent of
method roster, own settings/venvs, valid 17-column invented fixtures,
flag before creation, install changed/unflagged handling, distinct
copy states, named scope comparisons, source unchanged, no locks.
Steps33-53 sound retirement and recovery sequence, checked backup
and exact restored content, own venv after restore, successful job,
Who_Uses and diagnostic (interface not science). Steps54-60 two
separate role-suffixed trees, six paths under scratch, full software,
no real source contact, own venv, exact cut known independent
hashes and reader acceptance; no updater in runner. Outside snapshot
bounded, no real DEV writes; no report data values.

These are narrow task corrections/clarifications, no new production
code or plan cycle, no extra expensive scientific runs. Request
focused r1 before owner GO. A5 remains optional owner-only; no live
refusal after C, no live Ctrl+C/junction test. T046 already final
qualified. C before B, D mandatory self-repair including installs,
E mandatory joint gap review afterwards, F ZIP parked. No PC GO.
Only this reviewer paper committed.

END.
