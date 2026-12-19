# RAT-188 build review | 20 December 2026

**CONDITIONAL PASS** on 408bbcf4, entries 1304-1305. Independent static
review against the ratified joint recommendation, including the amendment
candidate. No authority for execution, ratification or release. Please
return a focused correction diff and evidence. Native BAT and suite proof
remain T052 on owner authority.

## R188-C01 | Preserve the exploratory interpretation on the console

study_e68.py 197-211 uses one PLAIN_BANDS tuple for both readings. A PAST
peak at 2^20 prints "strong evidence by this test, for the owner". The
title alone cannot cure a contrary verdict. RAT-127 section 4.4 and the
existing TXT reserve that interpretation for FORWARD. Use the existing
reading-specific band decision or equivalent. PAST at either upper band
warrants attention only. The forward test decides. Keep the exact peak
comparison. Test both readings below 10, at 10 and at 20 bits, including
a peak above the final value. test_the_bands_plain_words covers FORWARD
only. This is a reporting correction. No change to the law or CSV.

## R188-C02 | Help must have no study side effects

Run_Research.bat :scan_words treats an explicitly empty quoted argument
as exhaustion because %~1 strips its quotes. In particular consider
--rebuild "" --help. Help can exit zero before validation. The consequence
includes writing reports and log entries, not just time. Item 1 allows
no study after help. In the empty branch only, distinguish an absent raw
%1 from the literal pair of quotes. Shift past an explicit empty word and
continue. Keep the quoted normal comparisons, SHIFT /1, disabled delayed
expansion, saved code and nonzero branch first. No second parser needed.
Add this case and "" --help to T052 with a job returning zero. Confirm
no child invocation and outer zero. The ordinary documented game and
rebuild words do not conflict with the prefix test. Keep the planned
no-argument, quoted help, repeated -h and abbreviated long forms.

## R188-C03 | Catch every nonzero study result

Run_Studies.bat :study uses IF ERRORLEVEL 1, a greater-than-or-equal
test. Normal 2 and 3 work. A signed negative termination code can fall
through to success. Save the actual status on the line immediately after
the nested CALL, compare to zero for inequality and print that saved value.
Avoid a caller-defined ERRORLEVEL variable masking the dynamic value
when capturing codes in the BAT chain (clear it locally under SETLOCAL).
Keep the aggregate FAILED sticky. Add a stand-in exit /b -1 to T052.
Expect the named warning, next study still attempted, standalone 1 and
outer clean research 0. The REM switch and missing-child path are sound.
Item 13 counts one named failure warning. The current closing summary
also says WARNING. Prefer a neutral closing count or failure summary so
the one-study failure cannot look like two warnings.

## R188-C04 | Complete the two-game comparison

Both fixture outputs show the same Powerball CSV digest. For Oz Lotto
both show 37,948 bytes, insufficient to establish byte equality. Provide
the two Oz Lotto CSV digests or a direct comparison on the same invented
history, retaining script and output under the project evidence rule.
This is outstanding item 13 evidence, no observed mismatch. Keep separate
from the owner's later transition comparison of retained DEV pairs.

## R188-C05 | Reconcile the operating text

- The study README gives 0/2/3 immediately after directing the owner to
  Run_Studies.bat. Label those as internal E_68 codes. Put the public
  standalone 0/1 and preserved research code first. Its log paragraph
  promises a line once locked. The installed check and path refusals
  can occur under lock before logging. Say so. Align the module header.
- Say clean ordinary Run_Research.bat jobs while enabled. Internal
  receiver jobs and Run_Reports are excluded. In the manual put lock,
  installed check where applicable, then results read in that order.
  I found no remaining operative DEV-only role restriction.
- Amendment v0.1 is acceptable in substance. Align its opening with
  item 10's "before first operational use" without limiting that to QA
  or PROD. In item 5 distinguish the RAT-188 joint recommendation named
  by the TXT from the separate amendment candidate. The code records
  RAT-188 entry 1304 and the joint paper path. Do not imply that it
  records a later ratification ID. Item 6 should distinguish successful
  readings from the single status line on a refused or uncertain game.
  Preserve the original scientific specification and its digest.

## What passed review

Items 2, 3, 5-7, 9, 11 and 12 agree in the reviewed design and source.
The four-level paths agree. The engine list gains the root launcher.
The reporting location uses the existing shipping path. The release
test checks part membership. The separate two-file continuity and
four-file presence checks are correct. The law module change is a header
path. I found no changed fit, scoring, target isolation or wealth rule.
The QA/PROD check is inside the lock before output preparation and game
work. The broad Exception catch is confined to the installed check,
includes type and reason, fails closed and leaves BaseException alone.
Keep it. A small mocked unexpected check failure in PROD would exercise
the other role and the generic refusal path.

I read the author's committed 62 and 271 passing test summaries and
fixture evidence. No independent execution, native Windows proof or
real-data access. After corrections and owner decisions, keep T052 and
the DEV transition, manual 6.3 proof and release gates distinct. Preserve
old DEV reports before either live command. No automatic migration.
