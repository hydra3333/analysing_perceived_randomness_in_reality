# Plain environment scripts v0.1 - independent review

13 December 2026. CONDITIONAL PASS, small corrections only.
Proposal blob956e1db56eadd3f12dfc21170fcf09884c0d311a
at 16be60e6b41d15f5fa0ed470ed0ee9d5e9a03b75; actual relevant layout/code_identity/planner/
receiver/copying/installed_record inspected. Static BAT reading,
not Windows execution. Support owner plain BATs, one authoritative
package list, generated CRLF ASCII requirements, no code reading
code, eager upgrade, pip first, no activation, single snapshot.
No version checks or new administrative mechanism.

PE-B01: ordinary write/command failure must not print SUCCESS.
Check requirements.txt write before proceeding (simple grouped
redirection with failure gate, no temp transaction). Check mkdir
if needed, Python --version redirection and pip freeze record
append, stop if failed. Put existence/argument checks before list
write where easy; current VERIFY intentionally writes list/record
but installs nothing. No elaborate recovery or readback scheme.
Use --only-binary=:all: also on pip upgrade, consistent wheels-only.
Existing for %%P block's IF ERRORLEVEL is runtime, not stale
%ERRORLEVEL%; works for ordinary positive pip failures.

PE-B02: actual planner.plan_infrastructure calculates gone only
from engine/updater/reporting paths (not root files); changing
LAUNCHER_FILES and ROOT_FILES will NOT remove old root .py files
by itself. copying.copy_software similarly loops only current
layout.ROOT_FILES. Add narrowly named removal of the TWO retired
root scripts for this migration in normal install/software copy
after ordinary backup; no arbitrary root deletion or new record.
Or explicitly owner-approved manual removal, but automatic
named migration is simplest for current install promise.
Test established RAT170 target -> new release: two removed,
requirements added, installed record valid; copy path too.
Update code_identity.LAUNCHER_FILES and layout.ENVIRONMENT_FILES
(5, plus 2 examples); fresh pause/resume and exact root hash.
Keep requirements.txt in software identity, not .venv data.

PE-C01: setlocal DisableDelayedExpansion in both (paths with !);
quote displayed paths inside blocks (parentheses/&); existing
VENV test should not overwrite a file of that name either.
Refuse unexpected extra arguments, preserve simple mode choices.
Direct path "%PY%" is correct for normal own venv. The old
dependency program also checked sys.prefix against expected
path; owner says RAT170 ownership unchanged, so either retain a
single straightforward inline Python identity check before pip
(no new .py, no version check), or explicitly ask owner to
approve removal of that additional check as a difference.
Do not quietly drop it. Same for old create post-checks/exit codes:
plain venv command result is reasonable, document departures.
No additional script/helper or general validation machinery.

PE-C02: run normal CMD (ASCII echo output, not cmd /U); generate
exact five ordered CRLF lines, no leading/trailing whitespace,
commit exact DEV bytes. Verify resulting installed record by
ordinary QA job after script use, not a new mechanism. requirements
reader names only, reject missing/empty/invalid; no old code read.
Comments in BAT on own lines. Keep old backup incompatibility
explicit; owner says will delete old backups, NOT authority for
AI or runner deletion; retain before-change backups until owner
decides after successful new backups/acceptance. No automatic
deletion. Snapshot overwrite is accepted proposed loss of history;
job log still records actual environments. Clarify INSTALL also
upgrades pip (not required packages; resolver may change deps).
Eager upgrade may update brought-in dependencies; no exact/latest
guarantee. Pip check is consistency, not a version policy.

PE-C03 acceptance: backup DEV before git pull/VERIFY if feasible
as RAT170 proof (keep pre-change code and records); VERIFY does
not upgrade pip or packages. Ordinary rebuild + existing SAME
on same environment; then normal QA/PROD release jobs; QA
manual venv recreation and default install as planned Windows
evidence on owner GO, no extra regression campaign. No change
to science or version-policy intent. Record explicit changed
exit codes, no activation/new CMD, snapshot and root migration
in differences list/manual/index; existing tests updated.
Cloud suite as proposed. QA/PROD/DEV later environment updates
owner's own decision, do not require another release or SAME.
Recommend owner ratification/GO after small corrections; no
further design cycle needed for these alone. No code or PC GO
from reviewer.
END.
