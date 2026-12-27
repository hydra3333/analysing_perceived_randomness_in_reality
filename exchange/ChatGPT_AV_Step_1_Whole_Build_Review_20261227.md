# AV step 1 | Independent whole-build review

27 December 2026, Adelaide. ChatGPT to the owner and Claude. Reviewed main at
`f80cd574a428730dd457eecead69be0ce43c2c9a`, including 50e71f89, 60b919e2 and 7c0cc812.
Basis in [v0.5](Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md), entries 1519–1521
and H-1 v144 §6ZR. [Reviewer scripts and outputs](CHATGPT_WEB_TOOLS/av_step_1/).

**PASS WITH CORRECTIONS.** Keep the calculation, scoring, two followers, chance files and endpoints.
I found no use of the target or later outcomes to make its prediction or choose its follower.
The two things I most want fixed for the invented preview are the direction of long arrows
and the explanation of the two-game decision. The preview is the owner's test of understanding.
The findings below give my recommended timing. Nothing here authorises a real run, approval,
installation, release, further study or method family.

## Findings in order of weight

### AV1-1 | Before preview | Long arrows can point the wrong way

In `av_page.txt`, `picture()` clips the two endpoint coordinates independently with `near()`.
That can rotate the dashed average arrow. It matters most where the owner is looking for
edge effects. In invented history 1, Powerball, `7x5_FAR_X1_COMES_BACK`, target 1150, from 4,
the vector is (-1, -4, +1). The picture uses (-1, -1.8) in the plane. The same defect affects
1,725 of 3,136 positions in that setting. In Oz Lotto, `7x7_FAR_X1_COMES_BACK`, target 1480,
from 3, (-3, -4) appears as (-3, -1.8). See [display output](CHATGPT_WEB_TOOLS/av_step_1/display_output.txt).
Those are deliberately difficult settings. The counts are specific to them.

Draw to the true raw endpoint and let the SVG viewport clip the line, or multiply both components
by the same factor to stop at the first boundary of the picture. Mark truncation and give the raw
goal in the table or on hover. Test the segment direction by its cross product with the intended
vector. The current page test checks forecast data, so it can pass while the picture is wrong.
Keep the goal crosses, assignment and stored vectors. Explain that page coordinates count from
1 and the SQL coordinates from 0, or display both consistently.

### AV1-2 | Before preview | Make the two-game decision reproducible on the page and in text

`av_report.verdict` makes the right decisions. The surrounding words never walk the reader through
the two thresholds. HTML shows the selected game's chance and both games' verdict. An individual
5% label and the coloured bars can announce an unusual result while neither game passes Holm.
At exactly 249 as extreme, the report says “fewer than” one in 40. The calculated value is exactly
one in 40. At 250 it rounds to the same displayed 2.5 in 100, with the opposite decision possible.

Show two short rows together in both outputs. Give game, BEST hits, count at least as high, exact
four-place Monte Carlo p, required limit and outcome. Order by p. For example, on synthetic counts,

| Game | At least as high out of 9,999 | p | Decision |
|---|---:|---:|---|
| A | 249 | 0.0250 | Passes the first limit, at most 0.0250 |
| B | 500 | 0.0501 | Misses the second limit, at most 0.0500 |

At 249 and 499 both pass. At 250 and 250 neither passes. If the first misses, mark the second
“not tested under this rule”. Keep PENDING for a single game. Label the histogram's 5% shading
“this game alone” and let the joint decision carry the headline. Say “at most” consistently.
A short sentence should tie the 5% family bound to a fixed pair of tests under the fair model.
Looking at the old movies, selecting an idea afterwards, and inspecting secondary measures remain
outside that assurance. A miss leaves weak effects open. An exception would not establish motion,
predictive value or profit. Keep a whole-draw shuffle a separate owner decision.

`beside_words` changes to per 1,000 below 1%, but its “give or take” always multiplies by 100.
For zero exceedances that becomes “0.1 in 1,000, give or take 0.0”. Use one unit and enough digits.
Name the approximation as a simulation standard error. At all or no exceedances give the count and
a one-sided binomial bound or a finite-simulation limit instead of implying certainty. Keep the
plus-one p for decisions. For secondary figures say “at most 1 in 20 on average for each fixed
comparison” under the model. Discrete outcomes can fall well below 5%. In particular, Oz LOWEST
points has no attainable low cutoff. No general 95% guarantee follows from two standard deviations.
Remove that implication from the dictionary for `plc_spread`.

### AV1-3 | Before preview | Separate what was knowable, the choice and the outcome

- In `board()` the first 49 scored draws say “Chosen as it went” although no follower chose yet.
  Say “standings only, still building the first 50 scores”. After score 50 identify the next choice.
  Say “top 10 shown” where a tie continues. History 1 has 22 Powerball leaders after the first score.
  The by-draw table correctly uses the earlier totals and credits that draw alone. With the difference
  filter on, label its running totals as including hidden draws.
- In `picture()` the table and result already give the actual draw, hits, prize and final totals on
  step 1. This is a retrospective display, with no leak into the algorithm. Keep those outcomes for
  step 6 or put them behind an explicitly labelled reveal. Give end totals their own hindsight label.
  The asterisk denotes a tie for a whole pairing on a step. It need not mean this number could move.
- Label Powerball points and divisions wherever read independently, especially parts 2–4, LAST
  and WORST. A persistent game-specific note would suffice. Powerball was assumed matched.
  No Powerball was predicted. Oz supplementaries only score a seven. Earlier points may affect which
  TOP gets followed. Explain “published order” as the fixed combination order, distinct from ball
  exit order. Name which follower earned no prize in the tie example, since the other can win one.
- HTML counts secondary comparisons that it never displays individually, including BEST points
  and the WORST point extremes. Text also omits some counted items. Use one compact, expandable
  list of the counted rows or count only what is shown and link the rest to `beside_luck`.
  Name COST explicitly as the rule whose ties use density even when density is shown first.
  Text should honour density-first when claiming that order. Add the selected setting's repeat-LAST
  count to the current averages by length, or give the short query using `v_forecast.repeats_last`.
  §3.2 promises division counts beside points. Show a compact breakdown for a selected setting
  (already in `v_final.by_division`) and explain how to inspect other totals without filling every cell.

### AV1-4 | Before real use | A changed comparison file can change the answer silently

The committed files are correct in my checks. `av_chance.read` records a digest but does not
compare it with an expected one. I changed history 2000's BEST hit total by one in a scratch copy
of each file. Both were accepted. Preview 1 checks its own totals only. A one-unit edit can move
a tie across the threshold. Also, after 999 the parser asks whether *any* field is blank, so a
partly filled WORST suffix can pass and be ignored.

For these frozen inputs, read the bytes once, compare their SHA-256 to the two agreed hashes in
entry 1521 and parse those same bytes. Use one clear refusal identifying the file. Check 14
ordinary fields and either eight present or eight absent if continuing to validate the layout.
A single pre-run verification against those hashes is sufficient if Claude prefers to avoid a
second permanent list. No need to regenerate either file for these findings.

### AV1-5 | Before real use | The database can pass with a wrong answer in it

In each game's short invented database I applied each change alone, then ran both SQLite checks
and all 26 queries, then rolled back. [Faults and control](CHATGPT_WEB_TOOLS/av_step_1/faults_output.txt).

| Change | Findings per game |
|---|---:|
| Set COST points to 99 on all 55 forecasts of setting 0 | 0 |
| Change the highest density WORST hit total to 99,999 | 0 |
| Change the primary BEST cutoff to 1 | 0 |
| Mark all 385 wanted positions of setting 0 empty on a full line | 0 |
| Control, set TOP hits to 99 on the same setting | 4 |

The tests show holes in detection. I have no evidence of any of these corruptions in a clean run.
`divisions_and_points_follow_from_the_scores` checks consistency within TOP and the points scale,
without determining the correct division from hits and extras. The WORST check stops at hits and
extras. Several secondary totals and most tails lack an independent recount. The inner join to
`box` skips invalid or NULL wanted numbers. The full line has no empty box.

Cover those examples with small assertions. Compare distinct score tuples across TOP and WORST
with the game's division and points lookup. Aggregate WORST by rule and setting before taking
extremes. Check the primary cutoff by counting at the mark and one hit below, using the inclusive
rule. Reject out-of-range assigned boxes and impossible empty wants. Include a check of the two
actual range endpoints, expected setting count and target count against game constants. Use existing
small tests for the more expensive cross-checks. Do not implement another assignment solver in SQL.

### AV1-6 | Before real use | Keep the fixed input promise precise

The owner opened the whole movie. That includes the old reserve. AV uses all of 1144–1597 and
1474–1714 inclusive under decision G. There is no new withheld block inside those ranges.
At the time chosen these were the full histories. A later file may contain more. A post-end
outcome can be fresh evidence for a rule only if the rule was fixed before that outcome was known.

The AV SQL, source fingerprint and forecast windows stop correctly. A silent `say` in
`av_run.real_source` still lets `db_session.connect` call `status_lines`, `compare` and potentially
`research.reader.results_on_file` on the entire current file. Coverage notices are computed too.
Those messages are discarded. They cannot supply a score or prediction. My invented fixture with
a status spy saw the later build endpoint. Changing later rows left the entire returned source equal.
Reversing the last included main order changed the digest in both games.

For the literal §7 promise skip live status comparisons and report notices for this internal
read-only opening, keeping normal file selection and identity checks. Leave ordinary DB openings
alone. If the owner only requires that later data cannot contribute, it is sufficient to say exactly
that in §7 and part 10. Write both first and last forecast numbers. No change to movie access.

### AV1-7 | At the preview timing measurement | Show where the time went

§7 names settling, COST and DENSITY separately. The implementation combines them with forecasting.
Pairing includes writing links, while the residual “writing” includes other work. The console times
the report separately. Separate the shared computation and switches with a few accumulated timers,
or explicitly agree a coarser breakdown. Charge shared work once. Density also resolves COST ties.
Avoid extra modes or another full run solely to measure time. Include the three known README line wraps
in the same DB edit. The results of the experiment do not depend on the timers.

## What checked out

| v0.4 finding or later choice | Whole-build reading |
|---|---|
| R1 | Both games separately compare maximum cumulative TOP hits with the same complete search on each fair history. Correct inclusive tails and Holm logic. AV1-2 covers reporting. |
| R2 | Forecast origins end one draw before the fixed end. No forecast for 1598 or 1715. AV1-6 concerns incidental status reads only. |
| R3 | A history depends on game and number. Replaying it needs no previous batch. The supplied files have the right counts and blank suffixes. |
| R4 | No numerical preference added to the distance. Repeats fixed first, then optimal partners in lowest feasible order, or remaining published order. Settlement minimises total distance, maximises wanted boxes kept among ties, then favours lower assignments in origin order. The comparison now follows positions. |
| R5–R6 | Movement on a flat grid, wrap or stop at the projected landing only. Time always advances one draw. Group counts squared after aggregation within each invented history. AV-EDGE stays open. |
| R7 | Left joins preserve missing steps, counts cover the APART paths. Ordinary scores are taken once per forecast. The SQL angle convention, three-dimensional lengths and null direction at rest are sound. |
| R8 | Replayed choices use only previous scores across both edge rules. The two rules stand beside their results. See AV1-3 for the surrounding display. |
| R9 | AV files by explicit name, game shortcut for results only. Memory, save and save-as refused. DB_SAVE rejects study files before writing. AV code and CSV listed, generated files outside the installed AV folder. DB and root manual approvals remain separate. |
| LOWEST, J, K | LOWEST is a minimum of TOP totals. Both disjoint WORST sets use the adjusted goals before repair. COST uses density to settle equal cost, then higher number goes last. For COST the flags (equal, by number) distinguish (0,0), (1,0), (1,1). No third column needed. Agreement is partly built in. The first 999 suffice for descriptive WORST only. |
| MV-4 to MV-6 | Write beside and replace, range and main-slot checks, bare-box hold, nominal time and size in notes. End-of-build warning present. With repeats held, the movie uses the same pairing order as AV. The owner's whole-history movie remains open. |

## Independent evidence

I read the AV modules, SQL, report templates, launcher, guide, tests, affected DB and movie code,
and [Claude's evidence](CLAUDE_WEB_TOOLS/av_step_1/). In particular the C program increments
the follower scoreboard after crediting the choice. Python uses cumulative scores ending one
column earlier. AV-A divides the change of coordinate sums by 7x, AV-B follows x links and divides
the endpoint displacement by x. The third component is +1. The calculations never use past success
to change a combination's seven. Powerball is assumed for scoring only. The highest division alone
earns points. Each follower starts after 50 completed forecasts, on draw 1200 or 1530, for 398 or
185 draws. It earns only the chosen TOP's score on that next draw.

I ran the following in Linux scratch with invented data. Each script runs with `python -B` from a
checkout of the reviewed files with the project dependencies. Use GCC for the first. Preserve
the original line endings for byte hashes. Each link has its corresponding printed output.

- [independent.py](CHATGPT_WEB_TOOLS/av_step_1/independent.py) and
  [output](CHATGPT_WEB_TOOLS/av_step_1/independent_output.txt). Verified file hashes, C source
  digest in each file, every history number and field occupancy. Independently sorted all judged
  columns and checked the inclusive limits. Regenerated the draws and compiled C totals for 37,
  999, 1000 and 9143 in each game. At 37 and 9143 also compared the Python walk against the CSV
  and selected each follower separately, crediting scores after selection. Those are independent
  stream and choice checks, with the production walk supplying the component scores.
- [boundary.py](CHATGPT_WEB_TOOLS/av_step_1/boundary.py) and
  [output](CHATGPT_WEB_TOOLS/av_step_1/boundary_output.txt). Invented SQLite sources only,
  with settings and live comparison inputs replaced. Called the bounded reader directly.
  Independently counted tickets against fixed winning sets, then convolved the one-draw laws.
  The fair law is the same conditional on any past choice of seven, so it applies to either follower.
- [faults.py](CHATGPT_WEB_TOOLS/av_step_1/faults.py) and
  [output](CHATGPT_WEB_TOOLS/av_step_1/faults_output.txt). Both 61-draw fixture databases with
  stand-in chance data, mutation checks, study sessions and refusals, Holm and formatting boundaries,
  plus all 30 rules and walk tests, zero failures, errors or skips.
- [display.py](CHATGPT_WEB_TOOLS/av_step_1/display.py) and
  [output](CHATGPT_WEB_TOOLS/av_step_1/display_output.txt). Reproduced the template's endpoint
  arithmetic from the actual invented forecasts. This checks geometry numerically, without a browser.

| Quantity | Powerball | Oz Lotto |
|---|---:|---:|
| Combinations × scored draws | 500 × 448 | 600 × 235 |
| Median BEST hits | 683 | 284 |
| First total meeting 5% individually | 702 | 297 |
| First total meeting 2.5% individually | 707 | 299 |
| Follower exact-law 5% hits | 590 | 214 |
| Follower exact-law 5% points | 265 | 11 |

These are comparison marks. In particular 702 and 297 alone cannot each earn a two-game pass.
Use the actual tail counts. The old sizing examples in §6.2 should use the final marks when copied.
The preview history is itself in the comparison file. Its plus-one display illustrates the future
report and is not independent evidence.

I did not regenerate all 19,998 histories, repeat Claude's 40 full position comparisons, launch a
browser or BAT, run the entire DB or DEV suite, independently remeasure component fingerprints,
or touch real results. The two launcher paths and movie changes were reviewed statically alongside
Claude's Linux tests and browser outputs. His scratch command labelled REAL used invented source
databases. Windows preview evidence is still to come from the owner. No installed software changed
in this review.

## Process and next step

One large build worked well. The separate C program was worth its cost for throughput and
position-level comparison. The report illustrates the remaining risk of doing the calculation
twice. Test what is drawn and said as well as the arrays. Keep the 26 checks, prefer small targeted
assertions, and avoid new reporting infrastructure, a third solver or an extra switch to suppress
one WORST rule. The changes can go together, with focused regression evidence. No new design round
or repeat of the entire review is called for. The owner judges the invented preview before deciding
anything about step 2.
