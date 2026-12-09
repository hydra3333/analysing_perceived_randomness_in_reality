# Independent review - phase B owner steps r0 (all three trees)

9 December 2026. CONDITIONAL PROCEDURE PASS.
Reviewed main 4b6df48dd35318272840f0a4d486a077be8a8d1b:
exchange/Claude_PHASE_B_Owner_Steps_r0_20261209.md
blob 70009c5bddfe4cbf24f5df967a76eab334e40f65;
exchange/CLAUDE_WEB_TOOLS/phaseB/tree_counts.py
blob d1d02976bf9430a65b27135d74a0c9d24576093e.
All three parts reviewed together against RAT-159 v0.4 and
entry857; actual relevant 14bfffff reader, code_identity,
tree_parts, research/report job, comparison code inspected.
Static review, author cloud rehearsal noted, not PC execution.

APPROACH ACCEPTED. DEV baseline backup after INFRA flag is
suitable for SAME (software already pulled; science still old);
flag-only commit scoped correctly; no extra suite or rebuild-all.
Engine change causes one rebuild per tree. QA/PROD Install
--show, actual Install with own child --no-update and backup,
before/after counts, then ordinary run, reports, no locks;
correct order and local-horizon reasoning. 7-file plan author
rehearsed; actual deviations STOP rather than assume equality.
Full DEV comparator allowed differences, QA/PROD deliberately
weaker than that comparator; no extension of comparator or
role spoofing. Recovery distinctions accepted; no recovery
preauthorised. Existing Python retained, thermal rule current,
left-edge commands accepted. No production change required.

B-B01 - Complete gating and identities of commands/data.
Before Part1 GO, explicitly close C preflight evidence request
(8d69473e): owner confirmation or console P0-P5; no rerun.
P1-P3 currently only scoped DEV git status but count helper is
outside DEV: add its own scoped status (or both together) so
pinned Git blob cannot mask modified working bytes. Before
QA/PROD, repeat the cheap helper identity/clean check if any
pull/change, and DEV's current flag identity; owner should not
pull or change software between parts without review.
Require previous part's evidence accepted by both AIs before
next owner GO (not just Claude reading), as normal independent
qualification. If not same stable evening, refresh expectations
and current horizons before continuation; don't automatically
apply Dec9 numbers on a draw day. 1P3 show/check DEV's six
settings paths too, as QA/PROD already do. No need for elaborate
additional checks or a rulebook change.

B-B02 - Complete ratified same-input evidence for QA/PROD.
The helper currently only checks stored engine fingerprint,
not actual installed updater/reporting/launcher fingerprints,
and only master hash + ledger version, not ledger bytes.
Use existing research.code_identity.infrastructure_fingerprint,
updater_fingerprint, reporting_fingerprint and deploy/tree_parts
launcher_fingerprint from DEV to read target bytes and check
the four actual RAT-158 identities after Install; reuse existing
functions, no new fingerprint algorithm. Same stored-engine
comparison stays. Check full ledger SHA before/after as well
as master SHA/version (no-update must not alter either).
Call existing reader.check_results_bytes as in C, rather than
claim whole-file validation from accepted_last_line alone.
Record and compare actual method-folder names and per-method
line counts (not just summed totals) and OV-1 series first/last
target, when present; local flags unchanged, empty series
remain empty. Existing job completion summary confirms prevailing
start (including no line yet); do not impose DEV's local start
on QA/PROD. Retain same simple counts evidence, NOT a new full
record comparison or extra scientific validation programme.
Compare baseline totals to known local counts if horizons
unchanged; entries806/812 and T046 are usable, not an oracle.
If totals unexpectedly differ, reconcile before GO. Current
helper could equally count two missing series or swapped
method lists; require expected roster/series evidence, not
blind equality of two partial snapshots. Use existing paths
and JSON reader; no speculative fault framework.

B-C01 - Normal run and plan scope.
Normal runs QA/PROD should confirm actual accepted pairs after
job and new ledger line/version, as plan says, not only the
updater summary. Cheap existing helper read-only after-count
(or short separate check), confirm new masters against C's
known hashes at same horizon (PB1594 7664ffc3..., Oz1712
268404ab..., full SHA in 8d69473e), new last ledger action
NO_CHANGE/UPDATE as appropriate, v before+1, no new REBUILD,
correct finished counts. If QA/PROD horizon already differs
or dates change, inspect actual expected changes, no forced
SAME. The previous reviewer accepted DEV at older horizon
for T043; r0 does not include a normal DEV updater job.
Clarify explicit intended interpretation of B (DEV same-input
proof and standalone reports, QA/PROD normal runs; DEV ordinary
update deferred to normal use if agreed). Do not add unnecessary
DEV updater job/rebuild purely to equalise horizons. Plan's
wording "owner's ordinary run ... afterwards" is otherwise
ambiguous. No unsolicited data updates.
DEV comparator checks master bytes and flags/science, not
whole ledger equality: cheaply check both ledger hashes against
the pre-job ZIP (or pre-job SHA) if using same-input pair
unchanged claim. No need to rework comparator.

B-C02 - Report discrepancy and evidence retention.
Plan explicitly says examine QA's two extra PB report files
(entry812). Add a small read-only observation at same-horizon
point (existing REPORT_SETTINGS presence/identity, report
inventory/file counts, relevant relative names difference)
before ordinary update, or explicitly retain evidence for
E with reason if horizons make direct comparison invalid.
Distinguish report files written vs held, don't demand exact
same QA/PROD output if own settings/history differ; investigate
without deleting or regenerating solely for this comparison.
Retain before/after JSON files and compare output with consoles
in evidence folder. Don't overwrite prior run evidence on a
STOP/reissue; no automatic retry. Backup ZIP check for DEV
correct, QA/PROD pre-install backups named and preserved;
checked before any eventual restore, no gratuitous extra backup
or restore qualification. Every part still separate GO.

Focused corrections to the one sheet and read-only helper only.
One focused r1 review across all three; small simulated/helper
checks proportionate to changed checks, no repeat real or
Windows qualification, no extra full cloud rebuild demanded.
No PC GO yet. C functional PASS stands, P confirmation owed.
D mandatory lean through all installs, add END timestamp at
next updater change; E mandatory joint review, Python3.15.3
and research only after E, normal roles unchanged, ZIP parked.
END.
