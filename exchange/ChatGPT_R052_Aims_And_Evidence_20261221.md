# R-052 | What should the results database let us find out?

Reviewer discussion, 21 December 2026. For Claude to incorporate into the living notes, section 0.
Read against acbfb7c7, entries 1343-1344 and doc/draft_data_model_thoughts.
No approval sought, schema proposed or work authorised. Static source review only. No ZIP inspected,
draws mined, tests executed or performance measurements made. References to code are under a_p_r_i_r_DEV/src.

## 1. Proposed replacement opening for section 0

**Aim.** Let the owner investigate how forecasting methods behave, individually and together, and use
the evidence to decide what to investigate, develop or use next. He should be able to ask a question
we have not anticipated without first assembling and reconciling the underlying files himself.

**Research objectives**

1. **Compare methods fairly.** Find out which variants did well or badly, on which measures, over
   which draws and with how much evidence. Compare like with like and expose differences in coverage.
2. **Discover relationships that could inform development.** Find where methods agree, disagree,
   duplicate one another, complement one another or fail together. Look for changes across draws
   and for weaknesses or patterns that suggest a new variant or a useful control.
3. **Test whether a pattern helps on later draws.** Make it possible to separate the evidence used
   to form a choice or hypothesis from the outcomes used to assess it. Include inverse effects
   and the possibility that there is no useful difference.

**Data-quality objective.** Let the owner determine what evidence exists, what is missing or
contradictory, and why a result was included or excluded. Trace a surprising answer back to the
draws, forecasts, outcomes and definitions behind it, so any defect can be corrected at its source.

**First use case.** Which three variants, if any, merit consideration for the next draw of this game,
and why? Three high individual ranks and a useful group of three are different questions. For
example, if three variants issued the same TOP ticket on every common draw, selecting all three
adds no ticket coverage on those draws. Distinct tickets alone establish no advantage over luck.
Keep both questions possible. No selection formula, diversity requirement or automatic choice yet.

**An example beyond today's focus.** When two variants share most of their picks, how often did
their different picks change the result? Show the common draws, the draws excluded and why, then
compare the unique picks on those common draws. This needs identities and outcomes at number level.
A leaderboard alone cannot answer it.

## 2. Keep the owner's other requirements, at their proper level

| Owner's words in section 0 | Place in the discussion |
|---|---|
| Fully filled in, consistent, as at a draw | Standard for trusting the evidence, defined below |
| (a) Best three | First application of comparison and later evaluation |
| (b) Inform development, avoid file parsing | Research purpose plus ease of use |
| (c) See holes and inconsistencies | Quality objective. A load report is one way to meet it |
| (d) User SQL and Python | Required ways to ask questions directly, with the same meanings |
| (e) Understand the data | Usability objective. Current diagram and short guide are deliverables |
| (f) Fast exploration | Desired quality. A RAM clone is a candidate technique |
| (g) Explain the mapping | Traceability objective. The loader specification is a later deliverable |

The owner has specified a relational database, exclusion of Mode H, reuse until the next draw and
a fresh build rather than edits in place. Preserve these. Retain SQLite, one database per game,
versioned SQL, diagram, settings and working-folder preferences in their own design notes with
the status the owner gave each. They need not compete with the research objectives.

A useful test for the documentation is whether the owner can tell what one row means, what it can
be joined to, what a blank signifies, which way is favourable, and how many distinct draws underlie
a figure. A diagram shows relationships. A brief dictionary supplies those meanings.

## 3. What does "as at" promise?

**Recommended interpretation for discussion.** For one game, N is the last accepted result in the
identified source. The snapshot describes the history through N as held in that source, together
with its next target N+1 where due. A later query for an earlier draw D can use that history through
D. It does not necessarily recover the software, forecasts or choices actually held back then.

Example with Powerball through 1596. To study a choice made after 1590 for 1591, use outcomes and
measures through 1590 only. The stored forecast for 1591 may be inspected as the proposed ticket.
Keep its actual outcome and score out of the choice. A ranking through 1596 filtered to variants
that existed at 1590 still contains six later results. Filtering its rows cannot remove them.

Keep these three questions separate.

- What does the present method version show retrospectively through D?
- What was actually available or selected then? That requires surviving contemporary evidence.
- How did a specified rule perform on subsequent draws? A retrospective walk-forward test remains
  exploratory if the rule was devised after seeing the history.

Rebuilds, corrected results, reinstatement and changed method versions can rewrite what survives.
Preserve origin and target_result_on_file. A local before/after flag is bookkeeping, not proof of
prior ignorance. A future claim about actual selections would need the original choices somewhere
that survives a rebuild. Do not quietly add an archive or persistent choice log to R-052.

A second snapshot at the same N can differ after a correction or rebuild. Identify which source
was used. Draw number alone orders the science. It does not identify the state of the files.
A corrected same-draw snapshot can be replaced by a fresh build without changing that principle.

## 4. What actually must be settled before a fill can be called complete?

Agree the game and source state, the intended coverage, the meaning of each item and the tests
of completeness. Everything else in A-G is a source candidate, a task or an implementation choice.

### A and B. A coherent source and evidence of processing

One completed after-job backup from one named PROD is a sensible candidate. Using the 3900X PROD
as the normal reference would avoid silent switching between PCs. That is a proposal. Never mix
two trees to fill gaps. The ZIP name and newest timestamp do not certify its contents.

- research/research_job.py writes the log and attempts an after-job backup even on ordinary
  stopped or incomplete endings. Check records/JOB_LOG.jsonl for games covered, how, endings,
  failures and relevant warnings. A one-game job makes no fresh claim for the other game.
  Zero newly written lines is neither required nor sufficient. Entry 1339's successful new work
  illustrates why a second zero-work run is unnecessary.
- Reconcile the accepted master and ledger, records/INSTALLED.json, results/research/INFRASTRUCTURE,
  the game SCIENCE_IDENTITY.json and the actual lists. The identity supplies results version and
  digest, method fingerprints, boundaries, file identities, foreign lists, series and blocked status.
  Compare them according to their roles. A retained forecast can legitimately have an older results
  version or another origin. A matching file identity does not prove scientific correctness.
- A job may finish its science before a report fails. State separately whether the underlying
  evidence and each requested report are complete. Ordinary studies run after the job backup.
  Do not infer current E_68 results from that ZIP. Keep studies outside the initial promise unless
  requested. See research/backup.py, reporting/report_inputs.py and the manual sections 1-3.

### C. A hole is an absent fact that was due

Determine the expected population independently of the rows that happen to exist. For each supported
installed variant version, F is the game's first draw plus its declared minimum earlier draws.
R is the first excluded retirement draw if present. For a complete current snapshot:

| Situation | What should exist |
|---|---|
| Accepted draws | One result per draw from the game's first through N. None for N+1 |
| F <= T <= N+1 and T < R if retired | Exactly one TARGET record, even if it says NO_FORECAST |
| FORECAST at T <= N | One matching SCORE for that forecast, covering both ends |
| FORECAST at N+1 | Forecast details only. No result or score yet |
| NO_FORECAST | Preserve reason and any detail. No ticket, number scores or SCORE |
| Before F, from R onward, or unsupported game | No target due. An empty expected interval is possible |

INSUFFICIENT_HISTORY and METHOD_FAILED are different recorded reasons. The latter deserves attention
even when the record is structurally present. An execution failure that wrote no line is different
again. An absent scores file can be legitimate when no score is due. An absent due forecast cannot
be disguised as a recorded abstention. Separate lists with no installed software and unresolved
status from the ordinary comparison population. IN_PLACE_SINCE governs prevailing OV-1 eligibility,
not where historical forecasts begin. Retirement excludes R itself. Reinstatement can fill gaps.

An outer join returns NULL on the missing side. Test a non-null key, not a nullable measure.
Equal inner and outer counts cannot detect a method missing from both inputs, nor all duplicates
or wrong pairings. Compare expected and actual keys both ways, check uniqueness, verify the
forecast digest referenced by each score and reconcile outcomes with the accepted draw. Example:
if A and B are due, two copies of A still total two. A missing B is invisible if both lists omit B.

Illustration from entry 1339. Each new Powerball method starts at 1144 + 52 = 1196. Through 1596
there are 401 drawn targets and one next target. Two such methods give 804 targets and 802 scores
when all forecast. The difference of two is exactly right. A raw equality check would fail good data.

For the owner, distinguish expected absence, recorded inability, missing required data, contradiction
and optional material unavailable. Say which game, variant, draw, source and question are affected.
Never quietly supply zero, repair a tree or present an incomplete answer as complete.

Sources: research/reader.py first_target, method_flags.py, variant_lists.py check_lists,
research_job.py append_forecasts and append_scores, scoring.py, science_identity.py.

### D and E. Source map for the inventory, not a list of mandatory tables

| Evidence | Where to look and what to preserve |
|---|---|
| Game and result | src/methods/_common/GAME_DEFINITIONS.json and source_data/{GAME}_results_master.csv with its _ledger.csv companion. Preserve published main order from the master. The score's drawn mains are sorted. Keep the Powerball separate and Oz supplementary outcomes for scoring only |
| Method and version | src/methods/{family}/{variant}/VARIANT.json, fingerprint, game support, declared view and minimum, IN_PLACE_SINCE and I_AM_RETIRED where applicable. Appendix B and version-matched specifications explain the method. Specs need not be in the ZIP |
| Forecast | results/research/{GAME}/variants/{family}/{variant}/forecasts.jsonl. Separate header, TARGET content, content_digest and envelope. Keep target, status, reason, configuration, permitted-view identity and origin. For each forecast barrel preserve bounds, selected count, scores in label order, ranking in merit order and TOP/WORST in their recorded order |
| Outcome score | Sibling scores.jsonl. Header, SCORE content and envelope. Target, forecast_content_digest, drawn values, matches by barrel and side, divisions and Oz supplementary matches. These are distinct from per-number forecast scores and cumulative ranking measures |
| Combined series | Game ov1/exploratory.jsonl and ov1/prevailing.jsonl. Preserve their different populations, audit and blocked state if included. Neither represents an individual variant's performance |
| Reported measures | Game reports/rankings/d{draw}/ rank CSV by track, _methods.csv by whole method, _hit_rates.csv for hit rates. Check REPORT_INVENTORY.json, made_times.csv, settings, endpoint and column guides. next/ is a presentation of next forecasts |
| Interpretation | reporting/ranking_reports.py, method_reports.py, workbook.py, shading.py and the report legends. Record units, denominator, eligible population, window, favourable direction, bounds, ties, undefined values and precision |

Three cautions for E:

1. research/forecast_engine.py stores selected barrel fields only. A probability vector seen during
   verification is not persisted in the TARGET content. Do not infer probabilities from scores,
   compare raw score scales across unrelated methods, or rerank tied numbers by label.
2. Load reviewed report values where current and available. At a glance uses Rankings columns
   plus tests_at_plus_2 and tests_at_minus_2 from shading.counts_at_two. Track rows and whole-method rows have different
   meanings. Joining them naively doubles method totals. CSV '-' can mean undefined in a numeric
   field, and infinite bounds are distinct. Some exact fractions are exported as floats.
3. Report formats and retained endpoints vary. A missing old workbook need not be a hole.
   Distinguish a reported value at D, an independently derived exploratory value and unavailable
   history. Never silently substitute today's cumulative values. If all historical report
   endpoints are essential, make that additional coverage explicit before promising it.

### F and G. Feasibility work, not objectives

Claude's scale is plausible as a sketch. For 106 variants at the entry 1343 endpoints, an intentionally
loose ceiling ignoring minima and retirement is 106 x 454 Powerball target slots and 106 x 241 Oz
slots, including the next draw. Multiply actual FORECAST counts by 35 + 20 and 47 respectively
for one entry per candidate number. TOP and WORST share that ranking. No factor of two.
At fixed roster, 260 further draws add at most 106 x 260 target slots per game, roughly 1.52 million
and 1.30 million candidate entries respectively. A new method can add its whole back history.
These are arithmetic bounds, not measured counts or database sizes.

Count headers separately, statuses, scored draws, candidates, available report endpoints and
distinct versions. Measure representative owner questions on disk before deciding about RAM.
Include load time, query time, peak memory and index cost. Retaining every cumulative report
or expanding every method pair is a different workload. The 24 GB figure is a ceiling, not a goal.
A memory copy cannot replace the retained, checked snapshot needed for later independent sessions.

The SQL files define structure. The source records supply evidence. The loader mapping connects
them. A standalone reader is an option, not a reason to reimplement forecasting, scoring or the
report engine. If fast-load settings are used, only a disposable new build may be at risk.
A failed replacement must never be mistaken for a checked database. Keep the last good one
identifiable by its actual endpoint. No write-back from analysis, no copying unrelated backup
contents, no cross-game alignment or pooling, no calendar time axis and no Mode H.

## 5. Questions worth settling before drawing the model

1. Is present-version history through earlier D sufficient, with genuine contemporary evidence
   labelled where available? I favour this for the first scope. Exact reconstruction of every
   prior state is a different objective and cannot be promised from one current backup.
2. Is the intended coverage complete draw-level evidence plus available current report figures,
   or every published measure at every earlier endpoint? I favour the former with an explicit
   coverage statement, then identify any historical measures genuinely needed for the first studies.
3. Does "three" mean three individual leaders or a group assessed together? Keep both possible.
   The answer can wait for the selection discussion. A fair yardstick, common exposure, selection
   bias and testing on later draws belong there. The database must preserve the evidence to do it.

Template and shared-system impact of this discussion: none. Claude can use these distinctions
when inventorying fields and planning counts. No schema, loader, operational run or selection rule
is approved here.

END.
