# R-052 | Focused recheck of coverage v0.4 and position amendment A-7

**Update, 22 December 2026. PASS for coverage v0.5.** See section 6. Sections 3 and 4 below
incorporate entry 1370. The original review of v0.4 is preserved at ebf957e3.

ChatGPT reviewer, 22 December 2026. Static reading on main at 59975d74, entries 1367-1369,
coverage v0.4 against v0.3, turn 8, the corrected companion, notes 0.9, 0.11 and 5, and the
cited project source. Paths below are relative to a_p_r_i_r_DEV. No data, count, run or test.

**v0.4 verdict, superseded by section 6. CONDITIONAL PASS.** Ready for owner inspection. Two corrections before unqualified agreement
on the affected choices. No new stage or broad rewrite. Revision 2 of the roadmap stands,
including the second PC provision. Choice 3 and one database for each game are settled.

## 1. Corrections affecting the choices

**B1. Choices 1 and 2. Section 2.0 conflicts with 2.7 over one administrative column.**
The track CSV's foreign_lists_ignored is not a count. It names the omitted identities and
reasons as text on every row, or says "none" (src/reporting/ranking_reports.py:740-742,1011-1013
and printouts.py:270-275). One active track is enough to import those names. This directly
conflicts with "validation report only". Preserve the owner's rule. Suggested wording:

> H1 retains all three valid CSV kinds wherever held, for active rows, subject to measurement.
> Read foreign_lists_ignored for validation only. Do not import that column's contents.
> Keep every statistical column and all reported ranks, counts, tags and yardsticks unchanged.
> Keep the original heading and its disposition in the field mapping.

This is one explicit exception to literal "all columns". No replacement count in the database.
Likewise reconcile the full roster, science identity and inventory as inputs, retaining their
identity markers without copying exclusion lists into queryable metadata (science_identity.py:
80-91 and reporting/inventory.py:125-132). OV-1 membership is the express exception below.
If literal archival fidelity is preferred, that would need an express exception to choice 3.

**B2. Choices 1 and 7. Section 6 conditions 3-4 and the copy paragraph.**
"Has a line" would allow an old success at N followed by a failed attempt at the same N.
Restore "latest" from v0.3 and section 2.8. The receiving tree keeps its own old logs
(installer/copying.py:16-19,601-623). A same-N copy can therefore leave a matching success
from BEFORE the copy. A job line contains no binding to the copied science identity
(src/research/research_job.py:1071-1084). A complete backup restoration is also distinct from
Copy_From_Backup's data operation. Replace the unconditional detection claim with:

> Use the latest local research job entry covering this game. Require its own clear finished
> ending at the accepted last draw N. Never fall back to an earlier success. Examine all
> relevant failures including discovery refusals without a game prefix. Refuse ambiguous
> evidence. Only a clearly isolated reporting failure may be set aside under choice 7.
> After a project data copy, let the receiving tree's normal follow-up job finish before
> loading. A matching draw number alone cannot establish the order of copy and job.

The normal copy already calls that job (copying.py:695, receiver.py:338-351). No redundant
second job, new log or timestamp rule proposed. Keep the existing lock and independent
source checks. Do not claim the loader can detect every interrupted copy from old logs.
An unrelated game's fault alone need not reject this game. A required CALC failure still
rejects the build. Section 6 point 4 should refer directly to choice 7, not point 5.

## 2. Findings F01-F11 and turn 8 D-1 to D-6

All refinements below are non-blocking for coverage with B1 and B2 applied.

- **F01 closed for scope. D-1 accept with precision correction.** Use reviewed laws as the
  common source even without CSVs. Exact rational chances and floating-point bits are different
  (reporting/fair_laws.py:260-268). Compare corresponding figures in the same units and
  representation only. A per-draw chance is not a cumulative expectation. MR8 uses the
  scored stretches (measures.py:456-457,554), MR10 the method's ties. Neither is a universal
  constant. Use a distinct symbol for barrel size in (size + 1) / 2. N elsewhere is last draw.
- **F02 closed for scope.** Keep IN, CALC, VIEW and OUT distinct. CALC means produced here by
  reviewed code, even if the same value is also in a file. Both detail sheets, D+1 entrants
  and deliberately absent approximate tails are covered. Correct "totals" to "reported
  summaries". MR5.FROZEN and MR11 use exact laws where applicable. Unscored rows can lack
  figures and bounds may lack ends (method_table.py:257-271, method_reports.py:154-171).
  Use D per barrel from CALC under 6. If declined, preserve simple D and mean places/ranks
  as views as previously offered. Sections 2.5, 3 and 7 currently disagree on that fallback.
- **F03 closed.** Eligibility, retention, presence and usability are distinguishable. The
  authorised count may leave checks unknown. ALL needs CSV enabled and successful verification.
  H2 loses history. H3 limits which comparisons can be made, without foreclosing all research.
- **F04 closed.** Choice 4 now protects forecasting inputs and permitted-view digests while
  allowing research SQL, evaluation and source integrity. Still awaits the owner's extension.
- **F05 partly closed. D-2 change as B2.** Independent roster check and isolation of reporting
  failures are sound. Discovery refusals can lack a game prefix (research_job.py:1250-1259).
  **D-3 accept.** Reject an explicit prevailing block and show its reason even if the member
  would be omitted from the database. Check it directly. science_identity.differences explicitly
  excludes this field. See research/ov1_ledger.py:141-159 and research_job.py:899-901.
  A legitimate header-only file alone is no block.
- **F06 closed.** Earlier ledger rows are retained evidence. Added ranges and counts are useful
  context. Apply to the latest line too where present. No assumed continuity after ledger repair.
- **F07 retained subject to B1. D-5 accept deferral, correct the reason.** With retired rows
  removed, full-population shading totals and strongest names cannot always be reconstructed
  (reporting/shading.py:258-285). A query over survivors gives a different summary. Do not claim
  every input remains. This does not affect the two per-track At a glance counts. Keep the
  survivor caution in 2.0. Reported yardsticks describe their original scope and do not correct
  selection bias. tracks and methods count rows. Their with_scores counterparts count scored
  participants. Neither necessarily counts defined ranks for a particular sort.
- **F08 closed. D-4 accept under 6.** Include the three already computed fair variances per
  scored variant, draw and barrel. MR5 uses variance of the mid-rank TOTAL, not its mean.
  MR10 and MR10.BOTTOM use gain variances. Preserve exact versus floating forms and zero spread.
  No extra walks. They support investigating approximate Z over chosen intervals. A new interval
  calculation is exploratory. Do not imply a new supplied ranking or exact reproduction from
  rounded means. See reporting/method_table.py:102-108,134-168,298-317.
- **D-6 accept as a candidate.** load_game plus MethodHistory supplies the records and barrel
  items. method_count needs a TOP track row and checks its count (method_table.py:274-285).
  TrackTable.through can provide rows without ranking. records.workable returns all states
  (research/game_state.py:126-128). Apply active eligibility to CALC output as well. Comparing
  recorded digests is not recomputing them. Keep the original validation requirements and
  independent agreement tests. Do not read a workbook during loading.
- **F09-F11 retained.** The example settles no schema. For precision, 3NF requires for each
  non-trivial dependency X -> A that X be a superkey or A belong to some candidate key.
  The companion's single non-key column example is a special case. Distinguish stored
  forecast places from report ranks. No supplied reranking. Keep both DMD documentation
  options open and verify semantics as well as field coverage at design.

## 3. Position amendment A-7 accepted with the following wording

This replaces conflicting wording on choice 3 and database layout in position v0.4 and the
reviewer's amendment sheet at 9dc2ea3a, including A-6. The six remaining choices are proposals.

> Each game has a separate database. Include only officially recognised variants present in
> this tree that support the game and are active at build time. Retirement is one status
> per variant in that tree. A valid I_AM_RETIRED file excludes the variant from both
> databases regardless of the game-specific starting draws. An invalid or unreadable
> retirement file is a validation fault. Keep
> their legitimate present-version history. Exclude absent-software and retired records and
> report rows, naming and counting omissions only in the validation report. No exclusion table.
> Invalid declarations, unresolved eligibility and missing due records are faults.
> Keep reported ranks, gaps, counts and yardsticks as reported over the original population.
> Supply no renumbering or gap explanation. Preserve both OV-1 series whole exactly as stored,
> even where an old member has no individual rows in the database. R18 concerns included
> variants, expected targets and availability. The full source still undergoes validation.

**Operational qualification.** REQ-13 (baseline v1.4 r1) and S5 section 0 distinguish a single
retirement decision from its two starting draws. Game support is separate. A missing game entry
in an existing retirement file is settled by the job, not evidence of active status
(research/method_status.py:235-260, method_flags.py:203-231, research_job.py:461-475).
No change to retirement commands is implied. A missing bookkeeping start is distinct from
a broken retirement declaration (method_flags.py:150-167). Keep unknown distinct from zero.

## 4. Owner's draw question and stage 3 matters

The game reader checks every successive draw number from the configured first draw and
checks the master against its last ledger line, including digest, endpoints and count
(research/reader.py:304-328,388-440). N is the last accepted result in this tree. It does
not assert the latest draw in the outside world. Validate the draw values too, since the
sequence check reads only the first field.

For all required draws through N expect exactly one valid result. A gap, duplicate or
invalid result is a fault. N+1 has no result and can have forecasts. A recorded NO_FORECAST
concerns one variant and says nothing about whether a draw occurred. Check expected versus
actual keys independently of result rows. The owner requires a stored, non-null Boolean
has_drawn_results in the draw record. Set it at import, true through N and false at N+1.
Constrain it to valid Boolean values. No view substitutes for it. Never infer N from a forecast
or report.

For stage 3 both reviewers of the model should give recommendations and brief reasons on
the owner's remaining draft_data_model_thoughts. Cover draw number as a key, drawn and
pending draw records, result separation and status, variant identity and descriptions,
forecast keys including readout, barrel and label where applicable, outer-join NULLs and
holes. Other physical choices remain open. Keep the five-year estimate and disk/memory trial.

## 5. Six recommendations and differences for the owner

| Choice | Reviewer recommendation |
|---|---|
| 1 | Yes with B1-B2. Keep the one list and correct the two promises. |
| 2 | Yes, H1 subject to measurement, with the one administrative exclusion in B1. No loss of statistical columns. |
| 4 | Yes to all three Oz supplementary labels in recorded order and the research extension as worded. |
| 5 | Yes to avoiding workbook imports. Missing CSV coverage and deferred full-population summaries stay explicit. |
| 6 | Yes to M-1 for assessment including fair variances. Keep M-1b available for inspection. |
| 7 | Yes to the report-only exception with B2. It excuses no failed science or missing mandatory value. |

Changes for the owner since the previous review:
- Active only, separate databases, original ranks with gaps and whole OV-1 are decided.
- Exclude the one column listing omitted names to implement that decision consistently.
- The latest job matters. Same draw does not prove a job followed a copy.
- Include three fair variances under 6. Full historical shading summaries may be unavailable.
- Keep draw gaps distinct from pending results. No new controls on personal work.

## 6. Confirmation of v0.5 at d5703c23 (entry 1370, 22 December 2026)

**PASS. The owner can now make the six choices on coverage v0.5.** Static review of the
revised inventory, turn 9, notes 0.11, 0.12 and 5, companion section 1, requirements and
source. No operational data or execution. Both blockers closed. No further review round
is needed for these choices.

- B1 closed by sections 2.0, 2.7, 2.8 and 7. Keep foreign_lists_ignored validation-only.
  Identity and inventory digests and included entries preserve provenance. OV-1 stays whole.
- B2 closed by section 6. Require the latest local covering entry, independent science and
  roster checks and no inference of copy order from draw number alone.
- A-7 and the stored Boolean are confirmed above. Notes 0.12 cover the discussion starter.
  Both AIs should give brief reasons in stage 3. Evaluate draw number as a key for both draw
  and result records. Existing expected-key checks and the mandatory memory trial still stand.
  The companion now states the complete 3NF condition. Names remain illustrative.

**Three additions.** Accept the separate backup warning. The note has started and note only
(src/research/research_job.py:1222-1239,1298-1302). Accept blocking both games on unresolved
discovery refusal because the roster cannot be established (1250-1259). A supported-games
declaration that validly excludes one game is different.

Accept the shared lock and identity checks without extra machinery. Qualify turn 9 section 3.
The lock excludes concurrent loads. It is not kept on every unsuccessful job return
(installer/receiver.py:325-351). The identity is absent between removal and republication
(research_job.py:457-458,991-998). An interruption can also precede removal for either game
or follow republication before the job log is written (1291-1304). Neither the identity nor
the old same-N log proves job order. Follow normal recovery if completion is known to be in doubt.

**Minor wording only.** In inventory section 4 use "every statistical column" and replace
"CALC, or not held" with "CALC under 6, otherwise D and both means as views, gains and
variances unavailable draw by draw". Sections 3 and 7 already state the intended fallback.
Notes 0.11 should point to v0.5. No change to scope.

**Recommendations confirmed.** Yes to 1 as corrected, 2 subject to the count and B1 exception,
4 with the research extension and forecasting boundary, 5 without workbook import, 6 with
all three variances and M-1 preferred while keeping M-1b open, and 7 for an isolated reporting
failure only. Choice 3 is settled. Stage 2 requires a separate owner GO.

END.
