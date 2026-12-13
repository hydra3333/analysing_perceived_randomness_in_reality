# Python version removal proposal v0.1 - focused independent review

13 December 2026. CONDITIONAL PASS, small completeness corrections.
Proposal blob68320792d2cc058358fc372cacd9dd03e6c2adac, at
f16a6af7d9d16180276f65daff6abff529094901; actual relevant source at6309eaa0 inspected.
Owner direction remove prescribed Python entirely after PROD accepted.
No configurable floor/range or new mechanism. Existing technical
bootstrap compatibility floor3.12 retained (recommend yes, owner call).
Keep own venv identity, package pins/verification, actual Python
provenance. No package upgrade in this batch.

PV-B01 completeness: receiver.environment_instructions signature and
pause_for_environment's read_list(... )['python'] must both change,
all callers including copy. release_check.py Python floor refusal
currently says "Install the Python the release's list names"; remove
that stale instruction and comments/docstrings. Shared package_list
differences callers checked: startup, release, receiver/copy. No
remaining enforcement of prescribed version intended. Inspect all
literal ['python'] references and associated tests, distinguish
actual provenance from prescribed matching. No need change the
environment probe's actual-version output. Tests prove different
Python alone no longer causes refusal/W6/pause and genuine package
mismatch still does; both old/new list reading as agreed. Keep
narrow legacy two-key list reading (ignore old python key), not a
general permissive parser; older software restored/copied as a whole
may itself still enforce its historical pin. Do not silently rewrite
old backups, add compatibility machinery or promise old code changed.

PV-C01 documentation completeness: S1 step5 explicitly names Python
and every package; frame REQ21, startup wording and environment
scripts row also do; S6 and S7 as proposed. Baseline, manual,
R036, release_check wording and tests. Record every changed place
in owner's differences list; amend current design/index only, no
history rewrite. One small targeted text search, not a new audit.

PV-C02 manual Python upgrade: owner explicitly favours manually
delete/recreate venv and install dependencies. Do not promise an
in-place patch upgrade always updates every venv or that recreation
is never necessary. Python venv docs even provide --upgrade for
in-place base Python upgrades. Use owner's simple existing procedure
for 3.15.3; no new upgrade mechanism. Actual Python logged, same
package pins, ordinary VERIFY and jobs; no separate dedicated suite,
forced rebuild or SAME for Python patch itself. Preserve needed
legacy fallback or recognise old code/venv may require old Python.

PV-D01 keep existing3.12 bootstrap technical floor, not prescribed
Python, no new floor. PV-D02 recommend one DEV existing SAME
comparison on inevitable ordinary engine fingerprint rebuild,
on unchanged3.15.2; no forced second rebuild or separate Windows
suite. This is a source change, distinct from owner R036 exception.
Targeted tests + cloud suite, static review, ordinary DEV/QA/PROD
jobs and approved release; do not carve files out of engine hash
to save one rebuild. No tests beyond proportionate existing ones.
PROD first, code and release on3.15.2, then owner manual3.15.3
upgrade, no software change or release for subsequent patch.
Both D decisions owner approval. No code/PC GO by this review.

END.
