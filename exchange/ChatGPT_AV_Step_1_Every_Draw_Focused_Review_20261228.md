# AV step 1 | Every draw and final rankings | 28 December 2026

PASS WITH CORRECTIONS. Independent focused reading at 200079fc, code e074ab9a, log 1526-1527,
H-1 v146 section 6ZR. No REAL GO. No new simulation or whole-build review requested.

## Before the first REAL look

1. Close the unchecked-source path in DB/AV/av_run.py real_source. Choosing the largest draw
   in the filename then latest stamp is right for ordinary builds. Both sources are collected
   before either output is made. But ResultsRefused or OSError prints "not checked", assigns
   on_file = newest and proceeds. That includes a ledger disagreement. Even when readable,
   only on_file > newest is refused. A corrected master with the same last draw can leave an
   old DB in use. A DB ahead of this tree also passes. This weakens the promised comparison.

   Keep the existing reader and build_facts return values. Refuse REAL plainly on an unreadable
   or refused master/ledger. Require filename draw, bld_last_drw_number, maximum main draw and
   accepted last_draw to agree, and bld_results_sha256 to equal the reader's sha256. Explain
   whether to resolve the tree problem or make a fresh DB. No silent fallback. Use an as-built
   DB. The build digest alone cannot certify subsequent edits to drawn_number. No new register,
   lock or general DB change. This is a recommendation for the first scientific use, not an
   assertion that the owner previously specified these refusals.

   tests/test_av_database.py currently expects continuation with no results. Supply invented
   reader facts for success. Exercise refusal, equal end with changed digest, DB ahead, tree
   ahead, inconsistent DB end and a second game refused with neither output made. Retain the
   newer-stamp/shorter-history case. Keep --game for deliberate later inspection.

2. Owner decision before viewing results. Recommend one primary comparison, both games together,
   all available accepted draws at that agreed first look, endpoints chosen without looking at
   scores. No advance single-game peek. Preserve the first pair's draw numbers, input identities
   and reports before another REAL run replaces the HTML and text. A retry of identical inputs
   is the same comparison. Later looks are descriptive. The rule is still awaiting the owner.

   av_report.py FIRST_AND_LATER is a general statement, not identification of this run. verdict
   and WHAT_IT_MEANS still give the same prominent claims every time, even on updates. The
   corrected two-game threshold rule is sound for a fixed pair under the stated null. It does
   not control repeated looks or turn seen data into prospective evidence. Make both headlines
   conditional, e.g. "Against the first-look thresholds ... Only the pre-agreed first pair counts.
   Later comparisons are descriptive." Or clearly label the actual update. No automatic run log
   needed. Keep single-game PENDING. Do not derive first-run status from files still on disk.

## Accepted and precision notes

3. av_invented.history keeps base mains then base supplementaries, then appends whole draws.
   av_fair.c accumulates through each target, followers chosen before adding that target, extrema
   found anew at each length. av_chance.read checks both file digests, selects that exact last
   draw, expands frequencies and refuses outside the range. INVENTED remains at the original
   lengths. av_checks.sql correctly weights ties, inclusive tails, plus-one chances and attainable
   cutoffs, checking 999 WORST and 9,999 otherwise. It checks the distribution stored, not
   independent provenance of its length. No primary arithmetic correction found.

4. Correct the evidence wording. make_chance.py compares np.sort(first.histories[total]) with
   first.totals[total]. That proves identical marginal distributions for all 22 at base, not
   "history for history". Permuting IDs would pass. compare_later is separate paired evidence
   on five histories per game across 105 lengths. The marginal files suffice for this test.
   They cannot recover joint rankings or individual combinations for R-059. No rerun needed
   to correct the description. Preserve the original outputs as evidence.

5. usual_place is acceptable for descriptive use. Scaling the mean by target count follows
   from stationarity. Scaling SD by the square root of that ratio is approximate because forecast
   windows overlap. make_chance.py checks the longest endpoint only for found SD > 1 and quotes
   the central 95 percent of ratios. Do not claim a uniform one percent bound or exact simulation
   of every spatial cell at every length. Qualify part 7 and the short report for longer runs.
   These estimates do not feed the primary hits comparison.

6. Part 11 accepted. av_page.txt ranks each selection separately within the requested mix,
   shared primary places, secondary score then setting then kind, and offers boundary ties.
   The combined leader gets no TOP significance claim. The browser evidence reports SQL agreement
   on 11,234 and 13,343 displayed rows at base, plus a longer invented example. Keep R-058 and
   R-059 parked until the first REAL run. Understand WORST before developing AV methods.

Static review only. Read relevant source and test paths, reader and db_find contracts, and
Claude's av_step_1 generation, comparison and page evidence including other_dice_output.txt.
No independent execution, binary verification, rendering, accepted data access or Windows trial.
Owner Windows evidence is for the prior INVENTED build only. No authority for REAL or deployment.
