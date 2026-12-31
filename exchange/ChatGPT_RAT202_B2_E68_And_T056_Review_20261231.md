# RAT-202 | B2, E_68 and TASK_T056 | 31 December 2026

**B2 closed. Conditional pass on proceeding.** I support the E_68 archival rule and the scope
of the rehearsal. Address the import issue and the short instruction corrections below before
asking for the pull. No redesign or blanket rerun requested. No pull, helper 1, rehearsal, proof,
approval, release or installation is authorised here.

Static review at 9c8226e6, including f4318bbf, the second correction note, affected call paths,
tests, selected committed evidence, the task, its program and relevant helper code, and sheet 1.
References below DEV are relative to a_p_r_i_r_DEV. I did not run software or inspect any real tree.

## A. B2 closed for the managed folders

src/research/code_identity.py 62-82 checks the starting folder and the walk's children.
infrastructure/shared/tree_lock.py 96-116 propagates failed status checks. The decisive fix is
infrastructure/installer/receiver.py 206-220. It consumes the entire walk without pruning before
planning changes. The reporting, updater, family and variant boundaries are therefore covered
even where another walk will prune them. Install checks at 614-615, 647 and 676. SOFTWARE and BOTH
check in copying.py 504-506 on the paths at 460 and 732. The locked plan precedes backup and change.
I accept the extra refusal, including src. No scan of unrelated infrastructure siblings is needed.

The old failure output includes the missing external src_reporting/only_here.txt. The new cases in
tests/test_research_infrastructure_folders.py 439-528 cover preview and actual plans, changed
inputs and a redirection introduced between checks. The latter injection is during the first
plan's environment query, after folder validation, not literally after display. Adequate here.
Keep L1-L9 on native Windows. L12 is a separate observation about an ordinary backup.

I do not accept that a redirected game folder necessarily belongs to this tree. A QA junction
could point to PROD. copying.py 675-683 removes subtrees beneath the game. That is a pre-existing
data issue, outside this software move. No further code hold for it. Check the game folders for
redirection before a real data copy or job in a migrated tree. Stop on one and establish ownership
before doing anything there. Record this separately, without silently authorising redirected data.

## B. E_68

**Yes to the standing rule.** README_E68_STUDY.md 130-151 and manual 6.3 apply. I compared
study_e68.py with db9820c4. The changes are introductory text, import path and imports. The
collective_law_v1.py source matches. Keep the original forward starts 1594 and 1712. This is
one continuing study. No new opportunity to reset its results, accept arbitrary earlier hashes
or alter a report. The owner needs to accept the non-scientific change and the one-time move.

**E1. One new import ambiguity to remove before migration.** In
src/reporting/studies/E_068/study_e68.py 55-63, TREE_ROOT now precedes STUDY_FOLDER on sys.path.
A stray collective_law_v1.py or package in that root can supply the law while lines 361-364
record the digest of the study's own copy. That would misidentify the calculation. It is not
a claim that the owner has such a file. The infrastructure* preflight cannot detect this name.

Prefer the study's own folder first for its private import, leaving the tree root available for
infrastructure. Verify the resolved law path against the file being hashed. A focused invented
namesake test should load the study copy or refuse. If changing study_e68.py, refresh its test pin,
repeat the old/new E_68 evidence on the final bytes and update T056's expected DEV commit and
any affected counts. Do it once, before archiving. An alternative for this rollout if retaining
the present bytes is to explicitly rule out namesakes in all earlier import locations in every
tree and check actual module origin in scratch. I prefer fixing the order, without ongoing admin.

The 110/111 invented draws end before either forward start. They demonstrate the identity refusal,
recovery, rerun and continuation, not equality of the forward rows on the owner's histories.
In sheet 2 require a fresh archive destination, preserve both games' old report pairs and leave
the log. Stop on an unexpected partial set or an existing destination. Compare each latest
same-end CSV byte for byte with its saved counterpart before declaring continuity restored.
Use the same accepted history. If endpoints differ, reconcile the shared scored prefix and
previous NEXT law separately. SAME alone is not that check. Do not promise every older report
will be regenerated. The new run makes the current endpoint. Keep earlier ones.

After rehearsal in DEV, and after installation elsewhere, before the next study invocation,
is the right point. receiver.run_tree_job (343-351) calls research_command directly. It does
not start the BAT's studies. A5 deliberately exercises the warning first. R2 moves reports
before the next normal job. A clean research exit alone does not certify E_68.

I found no second continuity veto of this kind in the identity paths reviewed. The updater's
tool hash is ledger provenance. AV's mark (DB/AV/av_report.py 366-373) uses form, kind, rules,
WORST and draw identities. Engine/science, report, installation, approval and DB comparisons
still have their normal rebuild, verification or refresh consequences. This is a scoped finding.

## C. TASK_T056 and sheet 1

**T1. Fix the STOP path.** inbox/TASK_T056.md 71-75, step 2 and 212-221. If step 1 stops, or
check-scratch refuses an existing T056 or a redirected ancestor, step 13 nevertheless reads
whatever matching files are already at that path. It could append someone else's output to
the committed report. On a stop before successful scratch validation and creation by this run,
write the report from the console only. Never inspect that folder. After creation append only
logs produced by this invocation. Propagate any failed log read or append rather than letting
a final successful printf mask it. No new machinery is needed.

**T2. Start each command once.** Lines 74-75 can be read as starting the same command again
after ten minutes. Choose background at launch when needed or continue waiting on the original
process. Never relaunch it, even if the foreground connection is lost. Stop further work and
report uncertainty if its outcome cannot be established. This matters for locks and L11's ACL.

**Sheet 1.** Keep the split GO. Add DEV to the src checks. Inspect the src entry itself in each
tree as well as descendants. A listing of contents alone cannot certify its starting directory.
Keep the i5 check before its own migration. Say explicitly that A-C affect live DEV and D runs
calculations, approvals, releases and installs in scratch only. Put the C-1 status stop before
the pull line. Give the runner the actual working folder containing CLAUDE.md and inbox, with
Git commands from MAIN as specified. The ratified rulebook must be on main before the pull.
v0.13 is still there at this reading. Keep the pre-pull backup to the end of rollout.

The three task blob IDs agree with step 1. The present 2a, 3 and 4 master paths match the
stand-in substitutions. Keep the exact-version checks, SAME, old/new refusals, real junctions,
ACL restoration, actual BAT exits and R10. No additional large run needed. The step 1 checks
and counts must describe the final checkout. Neither real helper 1 nor real helper 4 is part
of this task. Do not treat scratch approvals as real approvals.

Claude's evidence reports 72/72 transitions, 814 tests across 27 files with skips and no failing
file, and 43/43 planted faults caught. Linux stand-ins and Wine are useful. Wine adjusted helper
sorting and directory changes and skipped link work. Its twelve test files are not native proof.
Windows, the real junctions, ACLs, environment setup, real draws and the owner's separate SAME
comparison remain outstanding. I request a short focused reply on E1, T1, T2 and sheet wording.
