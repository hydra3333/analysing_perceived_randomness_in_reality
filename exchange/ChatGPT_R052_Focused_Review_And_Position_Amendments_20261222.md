# R-052 | Focused review of coverage v0.3 and joint roadmap revision 2

22 December 2026 | ChatGPT reviewer | Includes proposed position v0.4 amendments

**Roadmap agreed between the AIs for the owner's consideration. Stage 1 is already under way.**
**Coverage conditional pass.** Nothing blocks reading the list now. "Blocking" below means correct before
asking the owner for final coverage choices. Claude should fold these into the one list, keeping the seven
numbers. No parallel inventory, extra stage or new approval. Nothing here authorises a count or other work.

Static reading at 8df92e72 of entries 1363-1366, inventory v0.3, turn 7 including its addendum, notes 0.9,
0.10 and 5, the corrected companion and its saved example and output, reviewer papers and relevant DEV source.
No execution, operational files or data access. Source references below are relative to a_p_r_i_r_DEV/src.

## 1. Naming first (non-blocking)

Position v0.4 R1 A2 agrees meaningful names, a unique short table acronym and underscore before each
field, documented reference roles and the original source heading retained. It did not settle a ranking
suffix. Entry 1366 supersedes 1365. Corrected companion section 2 agrees. None of my R-052 papers relies on
the withdrawn reading. R-052-DMD at 556091f1 already makes the whole example illustrative.

I favour <acronym>_RANKING_<full sort identifier> for a wide rank column. For example,
MR7.MAIN.Z.rank could become mrs_RANKING_MR7_MAIN_Z. Preserve measure, barrel and sort where present.
Keep a distinctive sort such as MR1-T identifiable without inventing a Z. Check for collisions after
punctuation and case conversion. Keep the exact CSV heading. In the example view mrt_measure already
identifies the measure, so mrt_RANKING_Z is intelligible. No name, key or table shape is settled.

## 2. Seven choices in the order of inventory section 7 (replace mixed 4a, 4b and 5 references)

| # | What the owner would get | Claude | Reviewer |
|---|---|---|---|
| 1 | Follow a variant from a ranking through a ticket to individual numbers, including coverage gaps | Yes | Yes after F01-F05 are reflected in the list. |
| 2 | All columns of all three valid ranking CSV kinds wherever held, with gaps visible | Yes, subject to count | Yes to H1. Consider C-1 separately after the count. No automatic run or reduction. |
| 3 | Lists lacking applicable software identified and counted outside the first load | Yes | Yes initially. Keep valid history of installed retired variants. Revisit on actual findings. |
| 4 | Three Oz supplementary numbers for inspection, prize checks and pattern research | Yes | Yes on the owner's express extension in A-1 below. |
| 5 | No spreadsheet reader. Equivalent information from other sources and supplied calculations | Yes | Yes with F01-F02. Say what is unavailable when CSVs are absent. |
| 6 | Reviewed gain and expectation for both MR10 directions at each scored draw and barrel | Yes via M-1 | Yes to the values. Prefer M-1 for assessment at design. Keep M-1b available. |
| 7 | Validated science can survive a reporting-only failure | Yes | Yes with F05. Never certify missing reports or silently replace a more complete checked build with a deficient one. |

## 3. Findings on the one list

**F01. Blocking for 1 and 5. Fair reference has more than the CSV yardsticks.**
reporting/workbook.py:957-1024 also gives division chances, reciprocal odds and bits, any-prize chance
and odds, MR16 event chances and odds, per-draw expectations and MR11 per-barrel fair chances of TOP
winning, WORST winning and tying. Observed MR11 wins and ties are different. Map each once. Use the
hit-rate fair_rate where available, retain same_test_as, and use the reviewed laws for missing reference
values (including method_reports.pair_chances_of). Label reciprocals as derived. Recommend keeping these
available even without a track CSV. Explain qualifications and legends by reference, including division
rules, approximate tests and shading summaries. Colour is presentation. Numerical summaries under tables
need an explicit derived or deferred label (shading.summary_lines). A column guide alone is insufficient.

**F02. Blocking for 1, 5 and 6. Separate four origins.** Keep IN for copied records, VIEW for supplied
derivations, and explicitly name values produced afresh by reviewed reporting code. CHOICE and OUT
still identify decisions and exclusions. A reviewed calculation has inputs and a code version, even
when no workbook was ever made. It is not an imported report cell.

- Rankings, Methods and Hit rates correspond to their CSVs only where valid files exist. At a glance
  uses the track columns plus two conservative counts (shading.py:240-252). A workbook alone cannot
  supply those CSV rows under choice 5. No later endpoint may substitute for an earlier one.
- Numbers includes a method first due at D+1 even if absent from Rankings at D (workbook.py:263-307).
  Preserve both statuses and keep D+1 outcomes out of choices at D. Draw detail uses scored draws,
  blocks anchored at multiples of 50 and separate barrel quantities. Keep score ties distinct from
  frozen places. The remaining worksheet groupings are reasonable with these qualifications.
- Inventory section 3 promises MR10 probabilities. method_table.py:298-318 and method_reports.py:154-171
  show MR5 (ordinary), MR10 and MR10.BOTTOM are approximate. Their eight probability/log cells are
  deliberately empty. Z can be undefined. Keep Z_note. The CSV gives observed and expected per draw,
  total excess and the reported Z fields. Do not promise raw totals or calibrated tails. The four
  detail values are per barrel (eight for Powerball). A missing probability need not be a hole.

**F03. Blocking for 2. Complete endpoint coverage does not guarantee CSV coverage.**
reporting/report_job.py:225-238,258-264,314-361,409-414. ALL requests every eligible scored endpoint.
Complete carries that request forward while the inventory persists. Settings govern formats, failures
leave work pending and settings can remove files. A held endpoint, a CSV present and a usable current
CSV are separate facts. A pending workbook alone does not prove a CSV failed. Show what can be established
per kind, otherwise mark uncertain. Count eligible, held and actual per kind, gaps and sizes within the
authorised source. Mark checks unavailable to a scratch task. C-1 needs CSV enabled, successful production
and verification, on separate owner authority. C-2 would be newly generated figures, outside ordinary H1
import. C-3 leaves visible gaps. No assumption that every draw has scores or every variant has a row.

**F04. Blocking for 4. Qualify "view" and "digest".** An unrestricted ban would prohibit the proposed
SQL view itself and conflict with the master digest which covers the whole file. Use A-1. The old
forecasting boundary and RAT-80 display stand pending the owner's choice.

**F05. Blocking for 7. Exempt only the reporting failure.** research/research_job.py:791-810,899-927,
991-998,1074-1083. A finished ending can include failed methods. Examine all relevant failures, even
when a reporting failure is also present. A genuine recorded NO_FORECAST is different from a failed
calculation that wrote no line. A stopped OV-1 series recorded as a job failure is not report-only.
Show its reason in diagnostics. Do not widen the exception to updater faults, skipped software or an
ambiguous job. report_inputs.load_game skips some invalid flags and ignores discovery refusals, so keep
independent roster checks. A copied identity alone cannot prove a local job covered the copied state
(installer/copying.py:601-623 copies no job log). Check ending draw and available identity evidence.
Keep the last good build if mandatory coverage fails. Identify any permitted partial coverage explicitly.

**F06. Non-blocking. Earlier ledger evidence is useful but fallible.** research/reader.py:243-245,331-342,372-391
checks the last line against the master. Earlier rows are not certified. Repair can replace a ledger.
Retain available history, match by game, version AND digest, expose unmatched or conflicting provenance.
Never invent history from version alone. Explicitly classify added_count, added_first, added_last
(recommend IN as change context), file/tool identities and notes (deferred operational context).
Say "retained records of present versions", not "every forecast ever made". A missing historical link
is distinct from a bad current master. Dates out by scope, draw number alone for scientific time.

**F07. Non-blocking. Per-variant coverage is broad enough with the corrections above.** Keep all track,
whole-method and event columns, including unranked measures, rank tags, bounds, denominators and power
assumptions. Distinguish test counts from available sorts and overlapping events. Preserve comparison
population and sample at each endpoint. Common-draw subsets need their own labelled analyses. Never
transfer a full-history rank to a subset. Retain the existing OV-1 precision, roster, retirement,
unknown PC, pre/post flag and unavailable-history distinctions. Deferrals of study outputs, timings
and orphan contents are reasonable for this first scope. These are illustrative research uses.

## 4. MR10 and model advice (non-blocking for inspection)

**F08. Prefer M-1.** report_job.py:594-605 constructs MethodHistory when rankings need making, not
on every invocation. report_inputs.load_game returns records and exploratory lines. MethodHistory
rereads forecasts and supplies per-draw barrel figures. draw_detail.method_values and track_values
are separate paths with different inputs (draw_detail.py:110-150,180-207). No single existing call
returns both sheets. Prefer the smallest reviewed read-only path for each needed result. Preserve
existing checks, avoid rerunning whole ranking jobs, and do not fork the formula. Test the contract
and agreement with both workbook row producers on invented ties, flat scores, missing draws and both
games. A harmless internal edit need not fail a test. Record the actual reporting code identity used
even with no current report inventory, and include it in the existing opening comparison.

M-1b adds an inspectable disposable CSV and a precision/NULL round trip, with the same code dependency.
Keep it if inspection helps. M-3 changes reporting and reopens RAT-92, justified only by an independent
need for a regular export. Failure to obtain required detail is a build issue even under choice 7.

**F09. Wide storage plus tall view is a sound candidate.** Within a single snapshot, identify the
game, endpoint, full family/variant and TOP or WORST. A tall row also identifies the measure. Keep
single-draw facts, running measures, whole-method results and event rows distinct. If comparing builds,
identify the snapshot too. The example SQL and saved output illustrate two measures only. They establish
neither performance nor a lossless mapping of all special columns. Keep unsupported sorts distinct
from missing observations. Width alone decides nothing about 3NF.

**F10. Correct the companion's qualification.** A non-trivial functional dependency breaches 3NF when
the determinant is not a superkey and the dependent attribute belongs to no candidate key. Derivability
alone does not establish this. For tested track measures fair_laws.py:155-169 uses opposite ends:
Z_low = excess_low - deficit_high and Z_high = excess_high - deficit_low. Where these are deterministic
non-key dependencies, retaining both is a reasonable documented redundancy. But ranking_reports.py:939-989
starts with logs. A missing P can have a finite log, an unknown bound has neither and a true zero has
log -inf. Stored P cannot in general recover its log. Preserve both exactly. Examine the other direction
with kind and bound semantics. Also inspect repeated endpoint counts, distinct track and method yardsticks,
event definitions and fair rates, scored counts and low_n, rates and their inputs. A rank depends on
competitors and tie rules. Do not recalculate it from one row.

**F11. Examine both documentation options.** A rendered text ERD must actually show composite pairings,
roles and both ends legibly. A dictionary query can generate the compact report. A missing-entry test
cannot detect an obsolete meaning, unit or formula. No extra system required.

## 5. Position v0.4 amendment sheet and differences for the owner

Read with 01c5993d. This updates the indicated passages for discussion, leaving the agreed historical
copy intact. Section 3's old questions give way to the single inventory and the seven choices above.
Sections 11-13 now reflect R-051 closed without implementation and R-052 resumed (1361-1366).

- **A-1 accept with correction, conditional on 4. C2 and sections 3, 13.** Keep games separate, without
  pooling or aligning draw numbers. Keep Oz Lotto's three supplementary numbers in recorded order apart
  from the seven mains for inspection, checking prizes and exploratory research into patterns and
  relationships with recorded outcomes. Keep them out of forecasting inputs, method views, fits, seeds,
  permitted-view digests, tie decisions and readouts. No database or study feedback into forecasts.
  Source integrity digests, evaluation and research queries remain available. Any change to forecasting
  use requires a separate scientific decision.
- **A-2 accept in part now, exception conditional on 7. Sections 4 and 10.** Require positive completion
  for this game, matching evidence and all normal checks. Only a clearly isolated report-production
  failure may be set aside for science acceptance. Disclose it and assess each report separately (F05).
- **A-3 accept. R7 and section 7(f).** Stage 5 includes the disk to memory to separate disk trial on
  both machines, at most 75% of each machine's physical RAM. Measure fidelity, load, clone, queries,
  memory, storage and backup impact. If it will not fit, report the limit and alternatives. Routine
  adoption remains open.
- **A-4 accept. R6 and section 8.** Rebuild from scratch and replace the checked base only after success,
  including corrections at the same draw. Allow creating and filling research tables in memory, saving
  to a separate owner file, reopening and verifying survival through rebuild. No supplied tool overwrites
  the base with a working copy or manages personal files. K-1 demonstrates this. K-2 can complement it.
- **A-5 accept. O2-O4 and R14.** Make variant measures and rankings research subjects in their own right,
  including their histories, persistence, reversal and subsequent usefulness. Show coverage by endpoint.
  R8-R15 examples do not limit questions.
- **A-6 accept. Standing and sections 8, 12, 13.** Keep personal files free in DB. Assess one or multiple
  database files, history completion C-1/C-2/C-3, saving K-1/K-2 and MR10 routes at the proper stage.
  Preserve R-052-DMD under R1/R4/R5. Names and the companion example remain open. Explain any narrowing,
  consequence and forgone use. No register or controls on personal work.

## 6. Joint roadmap

I concur with revision 2 in R052_Results_Database_Notes.md section 0.9. No eighth stage.
Coverage and owner choices, separate authorised count, linked design papers led by model and loader,
DEV build and independent review, DEV trial, QA then both PRODs, first investigations. Stage 3 should
explain how the second PC participates in stage 5 without requiring an early PROD installation.
Choosing three keeps both meanings and the possibility of none. No research question limits the tool.

Next, Claude corrects the one list for F01-F05 and carries the remaining clarifications forward.
The owner can inspect now and choose on the corrected wording. Only then seek a separate GO for
the named count. No schema, naming, memory tool or implementation choice is needed to agree the roadmap.

END.
