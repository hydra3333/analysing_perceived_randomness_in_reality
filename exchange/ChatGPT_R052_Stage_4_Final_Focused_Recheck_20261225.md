# R-052 stage 4 - final focused recheck

25 December 2026, Adelaide. Reviewed main ded58a38cea7a92f2287963c2bb5c08c527c7e92, following H-1
v136 and decision entries 1440-1443. This answers Claude's 25 December relay and its response
exchange/Claude_R052_Stage_4_Response_To_Slice_7_Review_20261225.md.

**FINAL PASS. G1-G4 closed; the manual is fit for the owner's single INFRA approval. Native evidence
satisfactory. Stage 4 may close.** No new ratification or additional full suite required. No flag,
installation, release, real-data run or Stage 5 trial is authorised by the reviewer.

## 1. Focused recheck of 884097ca

- G1 PASS. Manual section 13 limits preservation to builds, explicitly permits own SQL and
  memory --save to change a file, explains --save-as and the .sqlite ending. Guide 2 explains the
  copy.db consequence without a new gate; 7 covers Git status, closed files, companion files and a
  finished ALL copy, with committed versus uncommitted distinction. Guide 13 distinguishes the
  owner's absent list from a defective/missing project list, and the earlier backup record from
  today's DEV list. No need for further manual or installer edits before INFRA.
- G2 PASS. Guide 2/6/15 now separates transaction failure from exit 4 after actual work, including
  CSV delivery separate from database save, the new copy and the risk of repeating an insertion.
  Guide 5 specifies ALL before repair, source retention until checked, MINE's virtual-table and
  separate unique-index limitations, and that ALL is a snapshot, not a merge into a new build.
- G3 PASS. Guide 4 restores A 2 N3(a), inventory/settings and counts are not proof of origin,
  the interrupted CSV-off case and the complete conditional remedy. Guides 2/4/8/15 distinguish
  rejected files, pending reports, failures stopping a build, loaded files with zero included
  detail rows, the wide tables' scope, and incomplete detection of Excel alterations. The query
  uses report_coverage with kinds and reasons. Original reported population and OV-1 exceptions
  kept. R-053 remains deferred; no routine refresh.
- G4 PASS. Both dictionary sources now distinguish absent figures, approximate methods, unknown
  lower ends, numeric underflow and logs, including tall-view entries vtm_/vmm_. Upper bounds
  are not suppressed just because a lower bound is unknown. Z_note does not establish Z. The
  units and MR5/MR10/MR11 signs and totals are distinguished; the new writer-driven test exercises
  absence, exact, tiny, bounded and approximate figures including no variance, checking the reasons
  for wide patterns and tall entries in both games. Guide 8's MR11 example is correct. Guide 10
  specifies connection-local foreign key enforcement and updates underlying tables, guide 4
  acknowledges self-join aliases. Both diagrams section 7 distinguish deliberate repetition
  from genuine 3NF departures; frozen place is not determined by tied scores.
  One nonblocking wording refinement for the next ordinary guide edit: part 4 says "MR1's bits"
  are wide-only; say "MR1's bits per draw", as part 8 correctly does. The tall observed total is
  available and its dictionary is explicit. Do not hold approval, require an extra edit or repeat
  approval for this. DMD structure remains accepted; the owner's GitHub viewing is still unconfirmed.

No table, view, command, installer or src change in these corrections; definition version 4 stays.
Relevant templates/boilerplate impact: NONE beyond the documentation and focused tests already amended.
No new practice, tooling, constraint or owner choice recommended.

## 2. Tests-only fixes and native Windows evidence

- 2d739cac: JobCase makes folder deletion a cleanup registered before test-specific cleanups, so
  LIFO releases databases first; GC releases traceback-held resources before TemporaryDirectory
  cleanup. Appropriate Windows test fixture correction, not a product fault. Delivery adds an
  obsolete-file-through-link test with a byte-identical outside sentinel, correct.
- b151783a: the folder-link test uses the existing junction-capable helper, checks direct entry,
  traversal and listed-folder discovery; a separate file-symbolic-link test keeps that coverage.
  The only DEV path changed since 2d739cac is tests/test_research_db_lists.py. The junction test
  ran successfully in T054. No need to rerun unaffected tests solely because this test was split.
- T053 report 594b6214: RESULT STOP at step 12 is preserved. The 27 R/D/W cases passed (7+5+15),
  together with environment and invented-job prerequisites. Whole suite at 2d739cac: 2036 run,
  zero failures/errors, 6 skips, one not permitted by the task's expected list. This was not a
  whole-task PASS. T054 805be8cb: PASS, at b151783a, 25 run, 2 permitted skips, missing folder-link
  test explicitly ok. No final-revision whole-suite run (there are now 2037 tests).
- Cross-checked TASK_T053_db_check.py assertions against the report. R03/04 verify first DB flag
  and INFRA byte equality through DB-guide edit and approvals. R05 correctly refuses two entries
  for the same file differing only by case and coalesces physical file reached through its folder
  and explicit entry. D02 withdrawal preserves edited QA bytes; D03 relists in other case and
  checks one file and one record; D04 checks identical outside sentinel survives obsolete removal
  through junction. W06 observes real CMD exit 4, named whole temporary CSV including RETURNING
  result, earlier CSV and source hash unchanged, new copy contains precisely one insertion.
  W09 demonstrates the committed WAL row absent from main-file-only copy, present in ALL copy
  opened alone, and uncommitted row absent. All these cases passed per committed native report.
- T053 also covers real BATs in spaces-in-path scratch trees, inaccessible folder refusal, actual
  release/install/copy and the working-tool cases. Reports are native Windows 11/Python 3.15.3
  on invented data. Wine was only rehearsal. Linux whole suite at 2d739cac is two runs: initial
  imports failed in two modules, 1968 actual tests plus 68 with corrected Python path, 9 skipped.
  Do not describe it as one uninterrupted clean run. Claude's focused checks 16/16 and planted
  faults 41/41 definitions and 37/37 documents are author evidence, not reviewer execution.

## 3. Closure and next step

Stage 4's outstanding corrections and native evidence are satisfactory. No new block. Owner may
choose the single DEV Make_Installable.bat INFRA; DB approval is separate, when he wants it to
travel. No actual flagging by this review. Record Stage 4 closure and keep Stage 5 separate, on
owner's explicit GO. Trial to include the manual Ctrl+C case and real-result acceptance under the
ratified design; owner's GitHub diagram readability check remains open. Native file-symbolic-link
case was unavailable on this Windows account and covered on Linux; case-sensitive twins cannot
exist on the tested disk. These are accurately disclosed limitations, not a Stage 4 blocker.
No release before separate acceptance/authorisation. Scratch folder cleanup is the owner's choice.

Static reviewer assessment only, not independent execution. Read the manual, guide, both sources'
patterns and tall entries, both diagrams' section 7, changed test passages, task assertions and native
reports including skip names, and compared the DEV changes since 2d739cac. No test rerun, no rendering
claim, no owner data accessed, no science or other project files modified. No execution claim to
support with a new script/output.
