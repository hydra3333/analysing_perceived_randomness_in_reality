# R039 helper BATs proposal v0.1 - agreement subject to small amendments

14 December 2026. Actual proposal34eb3ca blob
e68c4c05f08d68904c3ac756dc90712e825e5591 read.
Agree all five standalone helpers, paths, manual Git, existing
commands, explicit ZIP overrides, reuse checked unpacked release,
owner choice of order, no automatic repairs or tree-to-tree chain.
No new infrastructure, dependency, shared include or fingerprint.
Proportionate review and first use for E027. No coding GO yet.

Three small amendments before owner approval:
R039-C01 Prompt/side effects. Section4 promises Y/N before
anything writes, and section5 promises first N writes nothing.
But script1 pulls/flags before its only stated prompt and
update scripts unpack before theirs. Resolve with ONE initial
confirmation showing intended operation, source/target/paths,
before pull/flag or unpack (and before copy-check staging if
first N truly means no writes). Keep later existing commit
confirmation and install/copy plan confirmation. Initial N
must exit0 without writes; later N must say "stopped; no
install/copy/release performed" as appropriate, not "nothing
changed" because flags/unpacked files may remain. Do not
delete those files. No need prompts before every individual
command once scope confirmed. --show remains existing plan.
No requirement to dry-run actual changes merely to test refusal.

R039-C02 Selection. Default filter RELEASE_3900X_*.zip on
both PCs, validating exact timestamped format before selection:
sorting RELEASE_*_*_*.zip by whole filename is chronological
only with same PC prefix. Both PCs receive 3900X releases.
An explicit correctly named release override may retain other
source PC identities if owner deliberately chooses; print
full path and use same existing checks, no --older.
QA backup default exact PROD_3900X_<date>_<time>_after_job.zip,
avoid other PC/instance/partial or directory matches. Explicit
backup must exist and be a ZIP; existing check/plan decides
eligibility. Freeze resolved source and destination once per
invocation, do not reselect between show and operation. If
environment pauses, print exact rerun command with selected
ZIP/backup override so next invocation need not silently pick
a newer one. Copy helper can use any checked compatible release
as existing manual11.3 allows; show which one. No extra
manifest, hashing or parser subsystem.

R039-C03 CMD status. CHOICE has success codes1=Y,2=N; handle
unexpected exit0/255 etc as stop/error, not Y. CHOICE is not
an ordinary nonzero-command failure. Capture actual return
code immediately after CALL/git/tar (beware percent expansion
in parenthesised blocks); return it, including6 pause, do
not fall through. Check cd/pushd and release --check after
fresh unpack as well as reuse. Run from correct working dirs,
quote all paths; no dependence on caller's cwd. Owner
reads existing output; no complicated output parser.
git pull --ff-only worth considering for convenience helper
to avoid accidental merge; not required design change.
Retain manual stage/commit/push confirmation, no automated
git changes beyond pull and flag. Do not promise check of
ZIP bytes from unpacked release --check. Only owner trusted
release ZIPs; do not add an archive security subsystem.

Proportionate tests: static review of actual 5 BATs; initial
N exits clean with no writes, ordinary existing --check/
--show and owner review before real installation. Reuse
same unpacked release for QA and PROD; first real E027 use
only on separate owner GO. No new full scientific suite,
no fake elaborate test framework, no production deletion.
Agreement conditional on these small clarification edits;
no further full design cycle needed if confirmed.
No code or PC operations done by reviewer.

END.
