# RAT-171 code review - CONDITIONAL PASS

13 December 2026. Actual commits e3e6eab3dfab6e3955569f8498a20445c3dcd88c
and 07a788a74be4814915e28cf9546de47fcf30dc68 reviewed at
d598a0c15ed373bfe794876dae5649c80ec88f1b. Owner approved difference8 entry1108; do not reopen
the sys.prefix removal. Static review, no native CMD execution.

R171-B01 (blocking, very small): requirements.txt is in
installer/layout.ROOT_FILES but NOT code_identity.LAUNCHER_FILES.
Release root approval covers it; installed_record.parts_now uses
code_identity.launchers_fingerprint, which hashes only LAUNCHER_FILES.
Thus the actual QA/PROD installed record neither detects missing
requirements.txt nor a changed list (except W6 when unreadable).
A changed valid list can change the required-package checks without
the installed-software STOP. This contradicts the ratified statement
that BAT and requirements are fingerprinted root software, and the
owner's byte-identical rewrite/installed record clarification.
Simplest fix: put requirements.txt into existing LAUNCHER_FILES
(10 BATs + 1 requirements file), remove its separate addition in
layout.ROOT_FILES (no duplicate), adjust count test 11 and comments.
No new part/record/check. Existing launcher fingerprint covers it;
release approval still covers it; unchanged bytes keep record valid.
Targeted test: installed record accepts identical rewrite, detects
changed or missing requirements; ordinary install and copy tests.
No further full suite needed for this bounded correction if targeted
affected tests pass (owner's proportionate testing direction).

Other reviewed points PASS: BATs clear goto labels, setlocal
EnableExtensions DisableDelayedExpansion, quoted full path, no
activation; approved direct .venv executable, no prefix probe.
Normal CMD grouped redirect writes five ordered ASCII CRLF lines;
committed requirements blob0b520c01b8632d8a5cdc98bad6fbbc9343b10a6a
exact expected bytes; not a native execution proof.
Runtime IF ERRORLEVEL after pip show in FOR block, pip install
and check and record writes gated. VERIFY skips pip upgrade/install.
INSTALL upgrades pip first only, ordinary pip resolution; UPGRADE
eager, wheels only, no cache. No version checks. Missing venv before
write; ordinary valid modes accepted. No extra edge-case machinery.
Record one overwrite; failure gates present.
package_list names-only read, old .py form no longer read.
Both Python files deleted in second commit. Planner explicitly
adds only two retired root names to removal plan; copy removes
only those additional names; existing backup/lock sequence stays.
Fresh pause five env files, two examples; no new CMD needed.
Tests for named deletion and existing record check inspected;
do not claim actual old RAT170 tree migration exercised by
fixture that starts with new release plus old files.
Minor documentation comments in code_identity/receiver still
describe old pairs or version checks; correct alongside B01 or
next ordinary edit, no separate blocker.
Author suite reported1331 with one count assertion failure,
corrected and module rerun OK; not a clean rerun of entire suite.
No demand for full rerun. Docs amendment/index reviewed.
No new safeguards, scripts, versions or migration framework.

Recommend bounded B01 correction and focused confirmation, then
owner GO for agreed DEV VERIFY unchanged env, ordinary rebuild
and SAME, release to QA/PROD, ordinary QA venv recreation and
job as Windows evidence. Preserve owner old-backup deletion
decision as owner action only, after successful new backups.
No PC or code GO from reviewer.
END.
