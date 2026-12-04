# Parked ZIP design - owner relocation clarification

4 December 2026. For the next ZIP specification, when resumed.
Owner requested that mandatory venv recreation and relocation
requirements be recorded. Existing turn8 TPC-07 already says
"Recreate venv at new location (Windows venv/scripts may embed
absolute paths)" and requires the manual to correct story E.
TPC-09 already requires scratch rehearsal. This note makes the
mandatory procedure and explicit relocation acceptance test clear.
It supplements TPC-07/09, not a new shared discussion turn.

- Any DEV, QA or PROD may reside at any permitted real local
  drive/path depth, with launcher-derived root, role suffix and
  valid tree-local ENVIRONMENT.ini; no cross-tree path setting.
- After moving a tree to a different root path or PC, recreate
  its .venv at that location and reinstall the required supported
  dependencies using the existing environment BAT files. Do not
  run a moved/copied old .venv. Ensure no relevant job or scheduled
  task is running before moving; check and update local backup/
  transfer paths and any owner's Scheduled Task paths as needed.
  Preserve data, flags and local configuration. No automatic
  deletion or PC action; owner controls the move and environment.
- Acceptance: rehearse on scratch copies in different local
  drive/folder-depth locations, retaining correct role suffix;
  include DEV, QA and PROD role cases. Rebuild local environments,
  validate configuration and launch from the new roots (including
  a different current working directory), prove ordinary no-update
  operation and backup/transfer destination selection. Relocation
  alone must not invalidate scientific results: identical approved
  software, accepted inputs and compatible dependency versions
  should yield no unnecessary forecast/score recalculation. Other
  legitimate invalidations and the planned one-time migration
  rebuild still apply. Compare preserved scientific records; no
  promise of equality across arbitrary dependency changes.
- Reflect this in the operations manual, README and settings
  examples. Carry the later RAT-140/141/142 and worker-setting
  decisions into the resumed specification; do not revert them.

No design reopening, code, install, run or PC GO. Claude's turn9
remains parked under entry649. Original proposal and turn8 retained
unchanged. Claude should reference this note in the normal decision
log/continuity records and incorporate it when the owner resumes
the specification.

END.
