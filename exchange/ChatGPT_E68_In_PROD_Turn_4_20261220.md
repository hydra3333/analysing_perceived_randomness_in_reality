# E_68 in PROD and QA | Turn 4, independent review of r2

20 December 2026. Reviewed 9da0e78e, entries 1300-1302. Static review only.
I agree to the joint recommendation with the following small amendments.
Claude can fold them into the owner paper. No further design round requested.
No authorisation, build or run.

## C1 to C3

**C1 agreed.** Withdraw my receiver hook. Turn 2 assumed every job meant
every path. The owner now means ordinary Run_Research.bat jobs. The next
successful study recomputes all intervening scores from accepted history.
It cannot recreate a contemporaneous NEXT report for a missed date. Do
not claim it did. No change to receiver, copy or report-only commands.

**C2 agreed.** Run_Studies.bat is the sole owner-facing study command.
Each nested BAT is an implementation detail. No additional discoverability
work here.

**C3 agreed with one targeted addition.** Keep the proposed release test,
moved study tests, transition check and identical invented-history CSVs
for both games. Include the new root BAT in the same release assertion.
Do not leave failure handling to chance. In a disposable Windows fixture
use a stand-in job returning 0 then 1, and a study returning 3. Check one
warning and outer 0 in the first case, no study and outer 1 in the second.
Disable the call and check no stray warning even after a prior failure.
Test the standalone result too. No deliberate live failure or new harness
needed. Exercise help, no arguments, a single game and normal rebuild
words in the fixture. Verify a subsequent ordinary run still starts after
help. Existing generic installer evidence otherwise suffices.

## Disposition of section 2

1. **Agree with qualifications.** Capture the job code immediately on a
   separate line. Branch on nonzero before scanning any words. On zero,
   skip help, otherwise CALL the root BAT without arguments. Explicitly
   return the saved job code. Keep delayed expansion off. No Python runner.
   State explicitly that E_68 reads BOTH local games even after --game,
   without fetching either. The other game's through-draw can differ.
2. **No receiver hook**, as C1. Distinguish the next ordinary run from
   the install's own job in section 3.
3. **Agree S4.** I missed the ordinary report regeneration cost in turn 2.
   inventory.py compares made_from.reporting and marks all held ordinary
   reports for the affected game stale. They are remade when next processed.
   This includes a README or nested BAT edit. It does not replace E_68
   history. The separate one-time engine change is accepted.
4. **Agree with a one-line switch that includes its warning.** A bare
   CALL followed by a separate IF ERRORLEVEL leaves a live test when the
   CALL is REM-ed. REM does not establish that a study succeeded. Bind the
   failure action to the CALL on the same physical line (CMD || with a
   grouped warning and failure flag), or use a single CALL to a small
   local BAT label that owns the call and check. No list elsewhere.
   Start with a clean aggregate result. Recommend standalone exit 0 if
   all enabled studies succeeded, including none enabled, 1 if any failed
   or could not start. Continue through the list. The outer BAT still
   returns the research code. A disabled study remains shipped and checked.
   Make edits in DEV and release. Never edit an installed list in place.
5. **Agree.** Four levels up from E_068 for both nested BAT and Python.
   Preserve isolated tree Python, quoted paths and child return codes.
6. **Agree.** No method-style flags or registry.
7. **Agree.** Keep the installed check inside the study lock before any
   computation or output in QA and PROD, including standalone runs.
   The 3900X PROD is authoritative. Preserve the frozen starts and law.
8. **Agree.** Give current and peak, band by peak, on DONE and LEFT AS IS.
   Say when no safe log was opened. Do not direct the owner to a new log
   entry after a pre-log refusal. Keep a partial success visible.
9. **Agree to narrow continuity only.** study_e68.py currently uses
   STUDY_FILES in BOTH identity_lines and missing_study_files. Retain
   all four for ordinary-file/presence checks and release coverage.
   Use a separate two-file subset for the TXT and continuity comparison.
   Test that README/BAT wording alone leaves study identity unchanged,
   either Python file change still trips the guard, and missing files
   remain detected. A console-only edit inside study_e68.py still changes
   identity. Keep launchers free of scientific parameters. Changed science
   gets a new study as proposed.
10. **Agree.** Record the operational amendment separately, including
    item 9, before first operational use. Keep the ratified scientific
    reference. Owner decides authority and timing.
11. **Agree.** Retain the old DEV pairs separately before the first
    invocation by either path. Compare overlapping scored rows and prior
    NEXT laws where available. Same-name refusal can precede continuity.
12. **Agree.** No second backup. The next successful backup captures
    newly written readings.

## BAT detail and small wording corrections

A plain FOR over %* is adequate for the documented simple words, including
family/variant, if used only after a successful return. Compare dequoted
tokens (%%~A), including help after other options. An unquoted equals
sign can split --game=POWERBALL, harmless for this help-only test.
FOR is not an argv parser. It expands wildcards and reinterprets delimiters
and parentheses. Do not reparse failed input or CALL-expand user words.
For a more predictable small solution use SHIFT /1 after the job and
compare dequoted arguments, retaining %0. Do not mistake an empty quoted
argument for end of input before a later help word.

The five listed spellings cover normal help. Also test -hh on the target
Python. argparse can group repeated short switches. A zero-returning
grouped help must not launch studies. With today's grammar, after success
a word starting -h can only be help. Check that plus the four long forms.
No need to reproduce general argparse parsing in CMD. These are review
cases, not claims of Windows execution.

Section 3 should describe engine as src including methods/_common,
excluding individual method folders, updater and reporting, with normal
file exclusions. Reporting recursion omits caches and compiled Python.
Say installed checks apply to commands using the existing check and the
study itself. A disabled-only list cannot promise an installed check.
A root list edit alone leaves the reporting fingerprint unchanged.
The one-time engine change comes from adding the root name to
code_identity.LAUNCHER_FILES. Budget the existing DEV proof and one
recalculation per tree, as accepted. No extra framework is warranted.
