# R039 corrected BATs focused recheck - one remaining filename validator bug

14 December 2026. Actual b4a9048, all five revised BATs
read and compared to0651054. No DEV modifications.
B01 SELF captured before SHIFT: PASS.
C04 pull --ff-only and status RC checked: PASS.
C05 tar RC checked immediately: PASS.
C06 established target ENVIRONMENT.ini required: PASS.
B02 unsafe echo/pipe removed, offsets correct for actual
RELEASE_3900X_20261214_151524.zip (33 chars) and
PROD_3900X_20261214_152332_after_job.zip (40 chars).
However new digit-stripping loop has a CMD undefined
variable pitfall (all five validator copies in four BATs):
  for %%d in (0 1 2 3 4 5 6 7 8 9) do set "DIGITS=!DIGITS:%%d=!"
When last present digit is removed, SET undefines DIGITS.
Subsequent delayed substitution on undefined variable
does not reliably expand to empty; CMD batch expansion
can produce literal remaining substitution text (e.g. 7=).
Thus valid dates/times with no 9 can be refused.
Reference CMD parser phase5.2:
https://stackoverflow.com/questions/4094699/how-does-the-windows-command-interpreter-cmd-exe-parse-scripts/4095133
No native CMD run; static documented behavior, not a
reproduced native error. Narrow correction:
  for %%d in (0 1 2 3 4 5 6 7 8 9) do if defined DIGITS set "DIGITS=!DIGITS:%%d=!"
or use a sentinel that survives all digit stripping and
compare sentinel at end. Prefer single IF DEFINED guard.
Correct all five validator instances. No more design work.
Ordinary fixed paths and generated names assumed; no
arbitrary !/% metacharacter paths supported. Default DIR
/a-d selects files; explicit directory matching ZIP name
is outside intended input; optional simple refusal, not a
reason to expand scope. Existing checks still apply.
After guard correction and focused confirmation, owner
initial N dry run with real ordinary generated names,
including explicit backup/release if desired; no writes.
Then supervised actual --check/--show before Y. No
production failure injection, no extra infrastructure.
Scientific and target-direction safeguards unchanged.
No native execution or PC operations by reviewer.
END.
