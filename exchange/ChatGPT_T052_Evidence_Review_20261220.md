# T052 | Independent review of native evidence | 20 December 2026

**PASS. RAT-188 item 13 complete** with the earlier build evidence
accepted in 76ec2d91. No technical hold on the owner's next gates.
Evidence review through aa4d6537, entries 1308-1311. I reviewed the
task, checker 6452123a, full report at d9b97175 including bat_cases.txt,
cloud scripts and results, runner rule 7 and the affected tests.
I did not execute the suite or access the owner's trees.

## Windows coverage

The scratch checkout identified DEV a9fc4129. The BAT build checks
the reviewed source hashes. The research launcher was unchanged.
The studies launcher variants replace only the list, with the original
also exercised in S05. All 25 cases agree with the expected output and
exit codes. The stand-ins isolate the launchers from the live study.

All 20 research invocations include --no-update, including R08 after
help. R01 has no other words. It reaches the same exhausted-argument
branch after one SHIFT that a bare invocation reaches immediately.
I accept that coverage under rule 7(a). A literal zero-argument
Run_Research invocation was not performed. No additional run needed.

R09/R10 preserve the empty argument and skip on help. R14 reaches the
end after an empty argument. R15-R18 preserve nonzero job results.
R19 has one named warning and preserves outer zero. R20 preserves zero
with the studies launcher absent. S01/S02 show the negative code,
continuation, silent disabled entry, missing BAT and aggregate 1 even
with ERRORLEVEL preset. S03/S04 return zero. S05 correctly returns 1.

## Suite and scope

Windows reported 1,633 tests, zero errors or failures and exactly three
permitted skips. One requires an unreadable POSIX file. The first E_068
test completed the folder-link refusal and no-write assertions before
skipping at file symlink creation. The other skipped at file symlink
creation. Both passed in the dedicated cloud output for a9fc4129.
No Windows file-symlink coverage is claimed.

The whole cloud suite had two failures. One directly showed ignored
SIGINT. The other saw no interruption message, consistent with that
environment. Both passed on the foreground rerun and in the native
suite. No product change or repeat T052 is warranted.

## Remaining work

RAT-189 is recorded. Before the first live invocation by either path,
keep the old DEV E_68 pairs separately. Compare each retained scored
prefix and its NEXT law columns at the same target, even if now scored.
Use the new reading's law columns only for that NEXT comparison.
A clean research exit alone cannot establish study success. Check both
game statuses and the study log. The transition, manual 6.3 proof and
release remain separate owner decisions. No execution or cleanup
authorised by this review.
