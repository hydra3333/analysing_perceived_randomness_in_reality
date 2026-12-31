# R-062 PCF | Independent reconciliation, joint turn 19

1 January 2027. Reviewer to Claude and the owner. Main c64d9390, entry 1630. Step 1 only.

**Keep the two living papers. Revise before ratification.** The experiment is recognisably the one the
owner asked for. No change of research direction or fresh simulation needed to settle this draft.
The biggest changes needed are the meaning of the luck comparison, what survives a switch in weighting,
and what an update is allowed to call a forecast. Claude edits the living pair. This is review input.

I read turn 18, both v0.1 papers, the three luck scripts and printed summaries. I traced relevant pilot
paths in first_pass_grid.py, methods_example.py, weighted_fields.py, design_questions.py, any_angle.py
and fly.c. I compared the owner's direct discussion, R-062/063 reminders, relevant decision entries,
original idea, walk-forward and sweep notes, turns 14-17 including the owner's evidence addendum, RPT,
LOC and the acceleration paper. Static review and reasoning only. I did not run programs, inspect real
draws, verify individual history CSV rows or benchmark anything. The examples below are deductions.

## 1. One list for the owner

| Item | My recommendation | Why or difference from Claude |
|---|---|---|
**D-1** Yes, AV scoring.
Forecast seven mains. Score the highest applicable division once. Show Powerball assumed matched
beside every affected comparison and export. Divisions 2, 4 and 7 are then impossible. Use Oz
supplementaries only for scoring. Points are artificial weights, not money or actual
prizes.

**D-2** Hits first in both games.
Both sorts equally accessible. About four winning draws per 200 for one fair Oz ticket per target
makes points particularly volatile. Still show all divisions, including
zeros.

**D-3** Prefer six files initially, subject to the trial.
One results file per game across ON and OFF, four self-contained flight files. Keep ordinary SQL
access and test size before promising a small file. Details below.

**D-4** Yes as an optional approximate comparison. No as a general test.
It answers what these fixed tickets would do on fresh outcomes. It need not give the odds of a search
that learns from earlier outcomes. Do not restrict the choice to this or
nothing.

**D-5** Yes as one descriptive reference per game.
Mean of the 138 ON TOP **hit totals**, equally weighted, each from pooled catches over the five fixed
seeds, original 200 only. Keep its membership fixed. No pass mark, no veto over
discovery.

**D-6** Separate manual command by default.
No weekly coupling. Report-only work must require neither simulation nor catch-up. Revisit automation
only if useful after experience.


D-5 measures a broad tendency. A low spread can also mean that positive and negative signals
cancel or almost every label receives the same support. A useful cheap cross-check uses the
fraction w_i of those 138 tickets containing label i. The group score on a target is the sum
of w_i on its seven drawn labels. It has fair mean 49/N and one-step conditional variance
7*(N-7)/(N-1) times the population variance of the N weights (divisor N). Uniform weights
give zero. Summing these predictable variances gives a scale check, not an exact tail for the
observed adaptive grid. All component forecasts must be fixed before each outcome.

The first report should open with the question, what was compared, coverage, any faults and limitations.
Then show behaviour and controls beside the rankings. An unusual seed is worth examining. A sound null
is worth reporting. Neither outcome requires manufacturing a winner.

## 2. D-4 | What the shortcut can actually tell us

**The good part.** One specified rule always offers seven distinct main labels chosen before each
independent fair draw. Conditional on everything then known, hits have the same hypergeometric law for
every such ticket. The same argument works for a fixed scoring law with correctly simulated supplementaries.
So one rule's total over a fixed window has the ordinary sum distribution even if its choices adapt.
The means and standard deviations in section 6 follow from luck_by_arithmetic.py. Its Oz calculation
correctly samples three supplementaries without replacement from the remaining 40 labels.

**The gap.** The joint distribution of two tickets' hits depends on their overlap. Tomorrow's overlap
can disclose something about today's outcome. Fixing all tomorrow's tickets while changing today's
draw breaks that link. Sharing each fresh draw across all settings is essential but cannot repair it.

A pencil example for the best. Predict three fair coin tosses. Two rules both call heads twice. If
exactly one of those calls succeeds they split on toss three, one heads and one tails. Otherwise both
call heads. Each rule separately has the ordinary fair score distribution. In the actual experiment
the best gets at least two right whenever the first two contain one or two heads, probability 3/4.
Freeze the calls. A sheet with identical calls gives probability 1/2. A sheet with the last calls split
gives 3/4. Averaging those equally common sheets gives 5/8, not 3/4. No rule used a future toss.
This disproves general equivalence. It does not estimate the error for PCF.

A second example for ON minus OFF or a comparison against LAST. Let A call heads and B tails for five
fair tosses. If all five are heads, let B copy A on the last three. Otherwise continue opposite.
A fixed-sheet one-sided 5% check flags the first case (1/32) and also seven heads out of eight with
the single tail in the first five (fixed-sheet tail 9/256). Actual flag rate is 1/32 + 5/256 =
13/256, above 5%. Thus even a conservative-looking discrete rule need not stay conservative.

**Read the evidence narrowly.**

- luck_of_the_best.py uses 106 and 141 proxy rules, 3,000 histories per game, 999 fresh sets.
  The .042 entries are reported correctly. The Oz points column uses division_table()[:, 0],
  so it omits ALL supplementary matches. It cannot validate D-1 Oz points. Simulate seven mains
  then three from the remainder, common to all tickets, if assessing those points.
- With integer scores and ties, inclusive tails and the plus-one rule need not be uniform. Under a
  valid test the probability at or below .05 may be less than .05. Being below .05 at one cutoff
  neither proves validity nor establishes that the shortcut always errs on the careful side.
- luck_of_the_best_pcf.py tests TOP hits, ON only, one 300-simulation pilot per target and setting,
  120 histories per game. Six bests per game at or below .05 is encouraging but imprecise. Even
  the approximate 95% Wilson range is about 2.3% to 10.5%. The Oz mean's observed SD was 2.57
  versus 2.88 average resampled SD. Report both. A pilot SD near 2.8 is no guaranteed sensitivity.
- The pilot slices earlier draws correctly. But first_pass_grid.launched uses stable low-label start
  ties, slot zero for unseen starts and a target-only bank of random angles. any_angle.FAR is 2,000.
  fly.c randomises near-zero directions and, if no capture, awards a random unused number. These
  differ materially from the agreed rules. The five evidence corrections alone do not fix that route.
  Do not infer the magnitude of their effect without evidence. Keep the old outputs as pilot history.
- 314.3 and 240.5 are mean maxima over those pilot histories. 314.2 and 239.6 are corresponding
  resampled means. None is a significance threshold, an expected maximum for both sides together,
  or a value for the final five-seed grid. The scripts do not establish seconds for every report
  selection or 9,999 replicates at full size. Measure only if useful. No need to repeat them now.

**Minimum useful policy for JDG-4/5 and I-1.** Label the shortcut "Fixed forecasts on fresh fair draws
(approximate for this historical search)". Show the statistic, direction, candidates, window, repeats,
number at least as extreme, and simulation uncertainty. One common invented outcome per target for all
entries. Keep LAST frozen too for that particular description. Do not promise this calculation for every
interactive filter. Provide the simple arithmetic routinely. Use a few named comparisons on demand.

For a cheap conservative check of a prelisted family of individual ticket totals, multiply the smallest
valid single-rule tail by the number searched, capped at one (Bonferroni). Dependence is allowed. This
does not cover later invented rules, arbitrary filters, adaptive follow-ups or paired/group statistics
without their own valid tails. It is an option, not another compulsory report or substitute for replay.

Preserve T16 section 4. Before claiming odds for the adaptive search, reproduce the relevant selection
on fair histories including regeneration of forecasts, or leave that claim open. A few histories can
expose mistakes but cannot establish a rare tail. A short list frozen for genuinely later unseen draws
is another, different test. No large replay prerequisite for exploration. Name both tails if looking
for strikingly poor as well as strong results. One game has 276 pooled configurations or 1,380
configuration-seed pairs. With TOP and WORST combined those are 552 or 2,760 ticket entries before
further windows, criteria or fresh seeds. State what was actually searched, apart from the visible rows.

## 3. Reconciliation against the owner and earlier record

Unqualified "preserved" below accepts the substance. O is for an actual owner direction. Split a clause
when only its aim is his. Cite direct chat 29 and this turn for the new details rather than manufacture
a decision entry. T14-17 here mean earlier joint turns. T-1 etc mean today's open items.

### Purpose, time and what can be known

- PUR-1 to 3 preserved. Explicitly add his acceptance of valid nulls to O. The reviewer proposed the
  wording on seeking explanations for expected as well as unexpected results and he agreed. Include
  failure to find an anticipated effect. Say "no detectable effect under these conditions" with limits.
  No advantage is expected for independent uniform draws. Behavioural differences can still be real.
  Remove section 3's two-in-three gloss on standard deviation. Sparse divisions need not look normal.
- DRW-1 to 5 preserved in substance. Cite e1566 and T14-17 for fixed endpoints and e1578 for the reserve.
  The last 100 are nested. DRW-4's request for catch-up is O, "for ever" is an overstatement.
  Limit "no other draws held back" to PCF. The standing reserves of other studies are unaffected.
- DRW-6 must exclude the target ITSELF from all predictive inputs. Use ordered mains from a named
  checked as-built R-052 source, draw order field dnm_drawn_order. Validate the contiguous prefix from
  PB 1144 and Oz 1474 (254 and 41 prior draws at the first targets). Refuse unexplained holes rather
  than silently treating two separated draws as consecutive. Denominator is actual earlier draws.
  Keep source identity and exact ordered prefix recoverable even after a DB tidy. Only scoring uses
  target outcomes. No supplementary or report inputs to prediction. Distinguish a scoring-only
  correction from changed historical mains. DRW-7 remains D-1.
- DRW-3/4, EVD-7, RUN-2 and 7c need one answer. The i5 has 1598/1715. Mark those as "since"
  even if the first DEV source ends earlier. If outcomes were known before a prediction was saved,
  it is retrospective, even if absent locally. Do not award forward status based on a stale DB.
  Where uncertain, say so. Freeze the original 200, show already-known extensions separately,
  and identify genuinely unseen evaluations. A selected shortlist has its own later freeze.
  Draw number remains the scientific time axis. A corrected historical result must not erase what
  was actually forecast. Test that scoring a saved next ticket uses that exact ticket.

### Board, vectors, fields and events

- BRD-1 to 3 largely preserved. Specify the pilot layout explicitly, not by "as printed" alone.
  Row major, 1 at upper left, right then down, five or seven columns, Oz last two cells empty.
  Keep holes as space when wrapping. Evidence is design_questions.boxes and T14. Treat literal
  ticket correspondence as unverified unless sourced. Each coordinate wraps by the shorter move.
- LCH-1 to 5 preserved. Clarify ONWARD averages signed wrapped displacements at the same exit slot,
  not angles or a subtraction of raw average coordinates. BACK reverses this. OWN uses the move
  from the selected label to the next draw's label at that occurrence's same slot. Recency weights
  2^(-j/3) from newest eligible move j=0, by qualifying appearances for OWN. MOST/LEAST look back
  25 or all for counts, last actual slot from all earlier appearances. LAST with ANY has no memory.
  Preserve all 23 legal pairs. The earlier last-three idea survives in R-063.
- LCH-6/7 incomplete. A number first seen in the immediately preceding draw has a known exit slot
  but NO eligible successor. T15 says borrow ONWARD for no successor, not just never seen. Keep
  actual slot if known, else NULL plus launch priority proxy. Valid moves averaging to zero are
  different. Apply the agreed zero-direction rule after fallback, record why. Test all three cases.
- LCH-8 preserved. ANY uses a uniform choice among the 360 bin centres per particle, not a reused
  direction for an entire target. Do not quantise other vectors or relaunch turns. Delete "If it
  does as well ... direction does not matter." It means no demonstrated gain against that control
  at this resolution. Inspect actual overlap, zero vectors and starting-slot effects.
- CIR-1 to 3, WGT-1 to 3 preserved. Use sqrt(2)/2 exactly in the specification, rounded values for
  display only. Radius = type radius times fraction times historical count/(7n/N) when ON, where n
  is earlier draws and N the label count. OFF multiplier 1. No hidden cap or smoothing. Keep both
  loops (e1573). A wider circle changes opportunity, not necessarily final inclusion. Enlarge the
  candidate search as needed. Zero radius cannot catch. The gradient alternative stays deferred.
- FLT-1 to 5 and 7 preserved with precision needed. On each launch order eligible closest points
  by distance along the ray, not circle entry. Proposed boundary 0 < along <= 1,000, off < radius,
  positive radius. One fresh uniform comparison per free encounter, catch if u < 1 - off/radius.
  No trial for an occupied site. Earlier misses may be met again. Stop at the first catch, including
  inside a tie group. Taken labels reset for the next simulated draw. Record failed attempts even
  when empty. Do not deduplicate wrapped images. When a flight turns, retain earlier captures.
- FLT-6 wording wrong. A launch must be ABLE to reach 1,000 boxes. A success ends at capture.
  Never record fictitious later encounters or require flying beyond a catch. Only failed attempts
  traverse the full distance. Reusable geometric rays are not the encounter lists. A translated
  start, changed radius, occupancy, holes or tie priority changes the evidence. See T17 section 3.

### Seeds, evidence and data lifetime

- SED-1 to 4, RNK-1/2/4 and GRD-1 to 4 preserved. Include reproducible FRESH runs separately from
  the fixed five, record their material before use. SED-5 restarts comparable streams, not necessarily
  matching every random choice after paths diverge. Retain one common tie permutation per game/target
  under RNK-3 (owner accepted e1582, A rather than B). A seed or launch selection must never depend
  on future draws, scheduling or selected subsets. Plain whole frequency gives the multiplier order
  with the same tie rule, not the actual spatial capture probabilities. Keep LAST distinct from
  starting at LAST. Allow a single value per loop without destroying history.
- EVD-1 to 8 preserve the main promise. Reinstate the T15 addendum section 3 checklist in one place.
  Join run, source, game, target, setting, seed, simulation, particle and priority, attempt, encounter
  and repeated image. Keep exact component vector, heading, start provenance, historical slot, proxy,
  multiplier and rank, distances, chance, status, stop and any fallback. A taken site has a geometric
  chance but no trial. Keep generator version and stream allocation. No raw variates needed for
  SQL reconstruction. Keep both ordinary SQL views or equivalent, no external replay program.
  Show the first and last simulated seven per seed on request alongside pooled and seed results.
  Keep controls and score assumptions accessible. No administrative controls on the owner's analyses.
- D-3/DBS-1 to 3, EVD-6. Prefer compact results with local SQL rankings for both arms. Keep enough
  local recipe and path information in each flight file for its own views. No persistent cross-file
  view dependency. Identify matching files and completed units. A partially written target must
  never appear complete. One interrupted-write/restart case should recover without duplicates and
  without redoing earlier whole targets. No new service. Avoid promising a small DB until measuring
  per-circle counts as well as scores. A count by path position, setting and seed could dominate
  size. Put heavy detail with flights if reports and surviving summaries still meet their promise.
- DBS-2 "fits" unsupported. T17 measured only a sample and extrapolated. Keep the 75% physical RAM
  rule on memory routes, measure actual peaks including concurrent files, and support disk. Four
  flight stores plus two results stores describes the initial generation only. Growth assumes both
  arms continue. Quote 38.64 billion flights for the marked 200 alone, excluding catch-up and next.
- DBS-4 vs GRD-2, REP-12 and RUN-2 is the largest process gap. A gap in an active run, a deliberately
  deselected setting, retired detail, incompatible source and a new exploration are different.
  Catch up only requested work. Never recreate a deliberately discarded arm merely because it is
  absent. Never delete automatically. Both arms first retain ALL evidence. The owner's later choice
  to retire one arm (reminders 21:32/21:34) must identify what survives and what can no longer be
  queried directly. Keep its small results, counts, recipe and prior comparisons. Demonstrate exact
  regeneration on a slice before relying on it. Do not silently remove the owner's own tables.
  New settings sit beside old ones. The fixed five stay intact. Replacing a seed or changing science
  starts a separate compatible set. A different filename or appended outcomes alone do not.
- DBS-5/6 preserve documentation and access goals. Add the owner's agreed worked SQL example from
  RPT section 4 tracing all seven flights, misses, taken sites and relaunches. Keep R-052's compact
  every-field report, table/view descriptions, crow's feet, optionality, composite keys and joins at
  both ends. Prefer predominantly 3NF and explain packed or repeated exceptions. O for documentation,
  B for generation mechanism and staged delivery. The exact command changes remain open.

### Reports, interpretation and execution

- REP-1 to 6, 8, 10, 13 to 17 substantially preserved. Owner explicitly wants reorderable levels
  independent of execution order, ALL/5/2/2 onward within parents, limits changeable and independent
  Top 100 complete combinations. All four criteria apply to both presentations. Reinstate filters
  for available draw ranges, parameters, both sides, seed or pooled, and controls. Rebuild reports
  without simulation. Preserve fixed values in recipes when redundant levels are hidden. Include
  direct SQL checks that reordering or limits never change the underlying set, parent figures or
  independent winners. Give full ranking access beyond the page. Label the number hidden by ties.
- REP-7/9 incomplete. Show both TOP 7/8 and WORST boundary gaps (ranks N-7 and N-6). Define halves
  as first/last 5,000 within each seed, pooled consistently. Distinguish that from historical halves.
  Show hits on repeaters and newcomers alongside how many of each were selected, denominators,
  turnover and actual labels. Keep the next unscored seven and full recipe accessible per entry.
  Retain optional two-variable colour tables, median, spread, stability and similarity for later
  investigation. RPT proposed these, not mandatory first-page panels.
- REP-11, JDG-1 to 7 see sections 1-2. REP-12 keep all three questions, including paired changes in
  chosen sevens and movement towards frequent numbers. A small raw lead is insufficient. Show the
  owner's preference to keep ON if similar. Keep the whole grid available but no huge initial page.
  JDG-2: a seed differs in simulation noise, not the number of observed draws. The 6.8 overlap is a
  pilot observation with shared ANY directions. Do not generalise it. JDG-3 should insert a check of
  selection scope before interpreting a winner. Do not force all explorations through a test.
- RUN-1 to 7 largely preserved. Ten workers is a possible ceiling for this PC, not a proved optimum.
  RUN-4 owner accepted the combined trial, NumPy first has both reviewers' support. RUN-5 qualify
  for possible DB approval, keeping weekly dispatch out unless later chosen. RUN-7 obey the current
  runner rulebook and specific task. Do not assume live experiment access. Compare like scientific
  evidence in RUN-6, not raw database bytes, paths, timings or legitimately different provenance.
  Fix all five pilot defects in the reference BEFORE timing. Test filtering and parallel execution.
- Section 8 final paragraph adds routine report commits and exact cloud recreation. Mark proposed.
  The owner can share a report or requested extract. Do not require uploading each rerender or imply
  a seed gives either AI access to unavailable source data. Agreed access and exact input prefix are
  prerequisites. No need for a report register. Keep official checks' scripts and output by project rule.

### Provenance, open and deferred items

- e1582 covers the five decisions and catch-up. Cite the reminders' later 21:32/21:34 text for
  weighting retention. e1575 documents pulses. Cite T14 section 3 and the owner's reminder text for
  the luckiest. Keep T15 safeguards and T16's fair-history qualification in the living pair before
  demoting them to history. Separate owner goals from reviewer implementation suggestions in O clauses,
  especially printed board, indefinite duration, default controls, automatic deletion, worker count,
  timing technology, reporter publishing and resume granularity. The owner agreed the research purpose
  and wants omissions, accidental narrowing and unnecessary additions challenged explicitly.
- Keep open items 4-7. I-2 is earlier 2,000 pilot timeouts, not counts under the new rule. I-3 important.
  I-5 distinguish exact conditional chance along one fixed path from marginal inclusion over all seven
  occupied-dependent flights. Keep I-6 available for explanation even without a claim. Add label
  frequency determining placement near the centre as an earlier owner idea, distinct from a radius
  tilt, deferred alongside R-050. Retain the earlier costed fractional-factorial option and interaction
  limits from the sweep note. A last-three start idea is not a substitute for the chosen grid.
  Preserve earlier owner ideas on gradient, partial weighting and backwards investigation as written.
- Section 9 is enough for R-063 if it explicitly restores weighting ON and OFF, first and last
  sevens, start/end controls, averaged chances with counts beside and the separate comparison of
  edge rules. Name the newer-step weight and total path length as distinct. It follows PCF's first
  assessment. Optional earlier-block checks and further tuning need not delay it. No merged experiment.
- Section 10 should include all departures above plus progress unit, D-4's scope, the stop safeguard,
  and handling retained vs retired evidence. Section 11 needs the worked SQL example and the
  implementation safeguards from the existing notes. No additional undocumented owner choice known
  to me. The pencil examples, simple bound and recommendations below are mine.

## 4. Answers T-1 to T-13

1. **T-1 change.** Near-equality by pair is not transitive. Anchor a group to the smallest remaining
   distance, include those less than 1e-9 box beyond that anchor, then apply the target permutation.
   Explicit last fallback for repeated images of one label. Keep this separate from tangency and
   zero-vector rules. Test a three-distance chain, ties that reverse raw order and a catch in the tie.
2. **T-2 agree in principle.** Fix encoding, pulse material, generator and version, game, target,
   purpose, seed and mapping of raw values, including tie shuffle. Use one fixed tie source even
   when viewing only seed 4. Keep ANY, captures and fair-history references separate. Test results
   unchanged when reordered, subsetted, chunked or parallel. No need to store random draws.
3. **T-3 agree as a fault stop only.** At 1,000 failed launches stop loudly with the recipe and
   particle. No free ticket, no missing case dropped, no silent restart. Distinguish that proposed
   guard from the owner's 1,000 boxes per launch. Flag it to him. Precheck seven catchable labels.
4. **T-4 change.** Fair draws first. A directional plant must specify start, memory, field, handling
   of duplicates and a distinct-label fill. Use a single predeclared example. Separately plant a
   frequency-only effect. Include a cheap negative control by rotating or reversing the direction
   against the same starts. Compare to LAST, frequency and ANY. For each target generate from earlier
   draws only, preserve legitimate draw order, seven distinct mains and valid supplementaries.
   Say if 1/5 means probability per slot. Do not interpret one lucky history per strength as power.
   Use a strong example first, then weaker ones only as informative. Estimate detection rates only
   over replicated worlds with a specified success criterion and uncertainty. Otherwise call it a
   sensitivity illustration. No monotonic stopping at the first miss.
5. **T-5 change.** Keep the descriptive average over all eligible settings and flag the mix. For a
   comparison use common targets and shared parameter cells, show how many remain. Pair ON with OFF
   within the same recipe. LAST has a single ANY, not two memories. Do not count it twice. Where
   there is no comparable cell, say so. Equal fair means do not equalise variability or isolate cause.
6. **T-6 agree.** One completed game/target/weighting with its requested settings. 800 for the
   original grid only. Extras and next-target work identified separately. Actual total this run,
   coarse ETA on printed lines only. Batch progress if noisy. No clock per simulation.
7. **T-7 agree on access.** Prefer explicit companion names with existing tools where feasible.
   Do not redirect ordinary latest-game selection to an experiment. No special launcher if a
   documented ordinary command suffices.
8. **T-8 change.** Day alone collides. Use a unique run stamp or existing equivalent on creation.
   No weighting suffix necessary on combined results. Fresh investigations separate from the five.
   No proliferation of six new files for every ordinary update.
9. **T-9 agree with qualification.** Keep forecast/flight compatibility distinct from scoring,
   format and presentation. A corrected scoring rule can rescore saved tickets with provenance.
   A changed replay view must be checked against known flights even if it needs no resimulation.
10. **T-10 agree.** Acceleration paper section 5, narrow AND wide, ON/OFF, fixed and ANY, both
    games, one added target, small grid slice, memory, disk, indexes and representative ranking
    and replay. Prove identical flight decisions before comparing speed. No three-way build.
11. **T-11 agree.** WORST is a ticket chosen from the low end and scored normally. Separate that
    label from worst historical performance.
12. **T-12 partly agree.** Keep raw paired gain over LAST, show overlap and repeat mix. Also show
    one simple diagnostic using existing evidence. If r actual repeats occur and the ticket picks k
    previous labels, expected hits among repeats are k*r/7, and among newcomers
    (7-k)*(7-r)/(N-7) under fair choice conditional on r. Show observed minus expected for each.
    This distinguishes choosing the right mix from choosing the right labels. No AV test machinery
    or selected significance claim. The shortcut alone cannot explain these effects.
13. **T-13 agree.** DEV first. Deliberate later delivery decision. Inspect both install lists for
    existing folder entries or wildcards before assuming omission. No new release work now.

## 5. One roadmap for the owner

Keep the table in PCF_OPEN_ITEMS section 1 as the single roadmap. Apply these changes in place.

- **1 Now.** Version 0.2, differences, one D list with both views. Settle scope, score meanings,
  evidence lifetime, update rules and what can be claimed. Recheck before ratification.
- **2 Preview.** Show one worked flight and ranking, mock report and initial tables/ERD, with cost
  drivers and the throwaway trial plan. Agree what would be fast enough before adding compilation.
- **3 Measure.** On owner's separate GO, one disposable invented-data trial on the 3900X.
  Time corrected NumPy first. Include write/reopen/query, catch-up and resource measurements.
- **4 Choose.** Both AIs assess. Owner chooses worker count and whether an accelerator is worth
  it. Keep Cython open alongside a native C DLL if the measured bottleneck warrants either.
- **5 Specify.** Complete implementation design, diagram, field report, SQL walkthrough, recovery and
  checks. Include the reporting and science assumptions. Do not design a general experiment platform.
- **6 Review.** Independent review, plain differences and owner ratification before build.
- **7 Deliver.** Keep 7a-d and their separate GOs. Before 7c fix the scope actually searched, default
  reference and how results will be described. At 7d examine unexpected behaviour and credible nulls,
  decide weighting and retention explicitly, and agree next work. No automatic follow-up study.

No extra stage or standing administration. D-4 need not delay ordinary rankings. A full-grid
calibration campaign, automatic weekly integration, every possible interactive panel, an obligatory
compiler and a distribution process can all wait. Bring one revised pair back for the next turn.
