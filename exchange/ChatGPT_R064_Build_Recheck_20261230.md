# R-064 | Focused recheck of a4380b62 | 30 December 2026

**One correction remains before the DEV pull and SAME proof.** The pre-pull backup with the current
software is fine. Finish the engine correction before recalculation so the proof covers the delivered code.

## R64-4 | Partly closed

The duplicate-name, top-level, digest and map checks are useful. The 13 damaged examples do not cover
this small variation on the new good fixture in test_research_backup_exclude.py.

- Keep the whole fixture and the 64-character digest. Change the owner key mywork/two.csv to
  mywork\two.csv (one actual backslash, written as two in JSON). Keep DB/mywork/two.csv on disk.
- Use [Folders] DB on an ordinary backup. In backup_exclude.installed_files the split on "/" sees a
  single nonempty part. The returned key db/mywork\two.csv cannot match the walk's db/mywork/two.csv.
  The backup can now leave out the very file the damaged record tried to protect, without a warning.
  This is a static trace. The before_change override still protects that ordinary file.

Also, keeping named files from a structurally invalid section protects fewer files than A2's fallback.
Remove release from the owner section of the same good fixture. Under [Folders] DB an unlisted
DB/notes.txt can now be omitted when the damaged-record fallback would have kept it. The comparison
is with preserving all ordinary DB files on doubt, not with having no record.

Please reject malformed paths including backslashes, and incomplete sections, to the existing None
fallback. Check the record's expected section keys and basic types, including the project's fingerprint
when present as a section. No rehashing of files, new register or installer dependency needed.
Add both cases to the existing damaged-record loop. Assert refusal by the installer reader, the warning,
and actual ZIP membership of the affected files. Rerun the affected backup tests. No full suite requested.

## Closed

- R64-1. The recursive comparison now ignores case. Both lists and the ordinary sibling are exercised.
- R64-2. A malformed opening heading clears the previous section. Recovery and double separators covered.
- R64-3. One selection reaches the writer. The changed-list test inspects ZIP membership. As with any
  file backup, avoid editing the policy during writing since the file's bytes can still change.
- R64-5. Both defined games only, with a negative example outside them.
- A4. The copied policy is compared and the damaged delivery fails. I accept the staged-file assumption
  and the fixed experiment name for this scope.

Static review of the correction diff and committed evidence only. Claude's Linux results cover 21 test
files with skips. No independent execution, Windows evidence or operational GO from this review.
