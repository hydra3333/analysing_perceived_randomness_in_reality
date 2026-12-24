# R-052 stage 4 - focused recheck at 9ed121f5, 24 December 2026

**Conditional pass. R01-R03 clear for delivery integration. R06 and R07 need small corrections before trial.**
No slice 6 gate, owner decision or Fable question arises from these fixes. The existing GO and notification
arrangement stand. No installer review here.

## The five points raised, in request order

1. **R05 closed.** Good extension. In db_report_state.py the stale detail and the file fault detail now
   go to the report. The database keeps a neutral reason. Grouping retains the actual kinds by draw.
2. **R09 original defects closed, with one qualification.** Matching supplied objects by type and name
   fixes the lost trigger. Keep refusal with ALL for child rows that depend on a separate unique index
   made only after the inserts (A 8). Do not change the order. The new test creates empty child tables,
   however. An empty child needs no INSERT before the index exists. The blanket refusal narrows MINE
   unnecessarily there. Also a missing qualifying key is not proof that a separate index exists.
   In db_save.leans_on_an_index distinguish a valid external key from an invalid reference in the
   explanation. Prefer testing a populated child for refusal and carrying an empty one where a round
   trip succeeds. Try the replay, including the final foreign_key_check, rather than testing only export.
   Low priority before trial. No new index manager or general SQL parser.
3. **R04 closed for the cases raised.** check_luck uses the actual csv_cell formatter for fair figures
   from the project's own ranking CSVs. Accept that as a check of the writer's form. Equivalent spelling
   such as extra trailing zeros can be refused. Document that limit. Do not extend it to the owner's SQL
   or call a spelling difference a scientific disagreement. Keep N1 for proven software incompatibility.
   An unexpected database insertion fault warrants stopping, but does not itself prove N1. Preserve
   the actual diagnostic. A reproducible bad cell still belongs in file-local validation under A 7.2A.
4. **R07 partially open.** Agree with exit 4 for uncertain completion. Update DB_QUERY.bat's old
   comments on all faults and exit 4, and carry the accurate wording into slice 7. See below.
5. **R03 closed.** FORM_BY_PATH identifies just the two executables, allowing Windows case differences.
   Carry those exact paths into the standard. RAT-194 stands. No TOOLS_SOURCE.txt.

## Before trial, independent of slice 6

**R07, important.** DB/system/db_session.py:311-320 catches OSError around both os.replace and the
success announcement. The replace can succeed and say('SAVED: ...') then raise OSError. The fallback
tries to move the working file which the successful replace consumed. sound_copy:272-276 converts that
failure into NOTHING WAS SAVED and claims the original was untouched. db_query.py:521-524 can then
advise rerunning an INSERT already saved. This is a static trace, not an executed result.

Catch replacement failure only around os.replace. Report success outside sound_copy's failure handler.
For DB_QUERY record the saved path before output that can fail, or report uncertainty and instruct
inspection, including the actual --save-as destination if elsewhere. Never retry a move because printing
failed. Test a one-shot output OSError on the first SAVED line after a real replacement of an invented
database. Reopen it, verify one insertion, exit 4 and no retry advice. Keep the existing Ctrl+C cases.

**R06, small residual.** The tested OSError collisions now preserve other files. db_build.py:430-434
still sets working before db_writer.open_new claims the name at db_writer.py:91. A KeyboardInterrupt
before successful claim bypasses the OSError reset. The finally at 460-461 can then unlink a competing
file. Set the cleanup variable only after claim returns. Separate claiming from opening if simplest.
Test an interrupt in the claim after a competing file appears. The other bytes must survive.
Also pass database=True to db_session.refuse_name at db_query.py:476 for --save-as, as save_as already
does at the end. A pre-existing companion should be reported before running a long query or exporting
a CSV. The final recheck stays.

## Other findings

- R01 closed at the reader. Only a truly missing owner list is absent. Enumeration errors propagate.
  Actual release refusal without a partial ZIP and native denied access remain to demonstrate.
- R02 closed at the naming and list boundary. The SAVING name ends in .sqlite and is outside latest.
  Verify Git exclusions with slice 7.
- R08 closed for the case raised. Main CREATE VIEW names are recorded and surviving views checked
  qualified by main. Removing the redundant temporary-view condition is reasonable.
- R10 closed for the copied digests and demonstrated cloud routes. Shell readback remains native work.
- Accept the additional match check, the unchanged E + 1 rule, ledger stop, complete foreign-key
  check, virtual-table refusal and example edits. Keep the promised wide-only pointers in slice 7.
  Version 4 remains reasonable before first delivery.

## Scope

Read Claude's response in full, changed production passages at 4308b644, selected surrounding functions,
reporting writers, RAT-193 A and B passages, regression cases, evidence script changes and output
summaries at 9ed121f5. Not a full reread of unchanged code or every mutation. Claude's Linux results
include 21/21 quick checks, two Windows skips, settings 7/7 excluding the shell, working mutations
129/130 followed by 36/36 for db_query after removing the redundant condition. Keep those runs distinct.
I ran nothing. No Windows, owner-tree, full-suite or slice 6 result inferred. No operational authority.

END.
