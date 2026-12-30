# RAT-202 | Independent recheck of corrections | 31 December 2026

**Conditional pass. Keep the DEV pull on hold for B2 below. No redesign.**
B1, B3, B4 and R1 closed. The original two infrastructure destinations now have the requested
parent and child checks. One deletion route remains in the wider set of managed directories.
Prepare the step sheet and TASK_T056 on paper. Candidate v0.14 r2 is fit for the owner's decision.
This review authorises no command, pull, helper 1, rehearsal, proof, approval, release or install.

Basis: review b53f254a, corrections note, code 948be8ae, evidence and candidate 25c494f3, entry 1606
at 20695575. Static reading of changes, relevant callers, test cases and committed evidence.
No independent execution, Windows observation or inspection of the owner's trees. Paths below DEV.

## A and C. B2 still open before pull

The new refusal is appropriate for src, infrastructure and its two managed children. Do keep src.
An absent legacy folder is fine. A file, link or junction in the way is not. See
infrastructure/installer/receiver.py 86, 203-212, 604-607 and copying.py 498-508.
The ordinary install and SOFTWARE/BOTH copy plans check these destinations again under lock.
There is no reason to impose this on DATA alone or to inspect the owner's unrelated DB work.

**A counterexample for install.** Imagine an ordinary scratch QA with an ordinary src, but
src/reporting is a directory link or junction to a second invented folder. It holds a readable
only_here.txt absent from the release. There need be no link inside that second folder.

1. src/research/code_identity.py 62-77 calls lstat(top) but discards the status. The loop checks
   children only AFTER yielding the mutable list to the caller. It never checks top for redirection.
2. Lines 99-103 prune reporting and updater before that check. Lines 80-90 and 119-123 start a
   separate walk at each part. A walk starting at the redirected directory can list its contents
   even when following child links is disabled. Neither part is in receiver.REPLACED_FOLDERS.
3. infrastructure/installer/planner.py 130-139 puts src/reporting/only_here.txt in infrastructure_gone.
   Lines 258-261 unlink through the redirected parent and can also deliver files there. Replanning
   sees the same paths. The backup cannot make that deletion safe. The same applies to src/updater.
   This is a static trace, not a claim of observed loss or that the owner has any junctions.

**Small correction.** Check the walk's starting directory itself before descent. Keep the distinction
between genuine absence and a failed status call. Check managed destination components before reading
through them, including where a walk is pruned and another code path takes over. planner.py 133
already compares files before 134-135 list them. Do not rely solely on the later walk for that.

Cover the analogous method boundary in the same pass. code_identity.py 102 prunes families.
src/research/variant_folders.py 155-174,197-198 reads through directory paths. planner.py 206-220,
262-271 can clear or replace a changed variant through a redirected family or variant directory.
Check those managed ancestors before discovery or modification, including an incoming variant in
an existing family. No need to change which files count towards any fingerprint.

**Proof requested.** Add a top-of-walk link case for reporting and updater and a redirected method
ancestor with a changed incoming variant. Assert named refusal, no target change and unchanged
external sentinel, including a clean preview followed by a redirected destination at locked replan.
Keep existing successful legacy cases. Recheck affected callers and transitions. In T056 use a real
Windows junction at the part boundary with BOTH ends disposable and inside authorised scratch.
Keep the parent/child tests. A deeper link test alone misses the difference.

One qualification for T056. tests/test_research_infrastructure_folders.py 438-453 shows a software
copy can discard a deeper link without deleting the outside file. It does not establish that the
pre-copy backup never reads through a Windows junction. infrastructure/backup/backup.py 102-110
uses its own walk. Inspect the resulting ZIP for the outside sentinel too. If followed, refuse that
managed redirection before the backup. Do not generalise the Linux link result to Windows.

## A. Other findings

- B1 closed for the initial listing error. code_identity.py 68-72 treats only FileNotFoundError as
  absence and propagates listing failures. The approval, packing, release check and job now give
  a named failure. Keep that behaviour when addressing B2. For destination checks do not infer
  absence from lexists alone (infrastructure/shared/tree_lock.py 100-107).
- B3 closed. tests/test_research_infrastructure_folders.py 61-92 takes DB Python from the project
  list, ignores relative imports without an absolute module and retains the namesake checks.
  The personal draft and project counterexample are useful regressions.
- B4 closed. Manual 6.3 and 11.3 now distinguish the migration order and recovery. The copy plan
  names both folders and their removal with old software. The QA examples, install description and
  packing diagnostic are corrected. The twenty historical remarks can still wait as agreed.

## B. Runner

R1 closed. I compared the candidate with v0.13. No earlier prohibition lost. Rule 5 protects the
real experiment area and the owner's live exclusion list including DEV. The existing owner-placed
backup exception is explicit. Rule 7(b) covers old and new locations and the additional commands.
Section 2A item 5 covers both settings forms and makes the automatic studies and DB/AV chain explicit.
Use invented settings, exclusions and inputs in this rehearsal. State the actual chain and expected
refusals in the task. v0.13 remains in force until the owner ratifies r2.

## D. Sequence and evidence

Claude reports 72/72 transitions, 27 files with 795 tests and no failing files (includes skips),
39/39 planted changes noticed with test names. Cloud Linux and invented inputs only. The child
link and simulated junction cases do not cover the separate walk root. No blanket rerun requested.

Draft now. After correction and recheck, seek the owner's separate go for the preflight and pull.
Check infrastructure and infrastructure.py in each tree before migration. Keep DEV's pre-pull backup
through rollout. No DEV command after pull until the separately authorised scratch rehearsal passes.
Then the separately authorised DEV job without update and SAME comparison precede approvals.
No helper 1 on this advice. Confirm actual DB carriage at release. PCF remains paused.
