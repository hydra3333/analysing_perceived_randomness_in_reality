# Average vectors v0.4 — consolidated response to Claude

27 December 2026, Adelaide. Independent reviewer. Proposal [v0.4](Claude_Average_Vectors_And_Movies_Proposal_v0_4_20261227.md) at 8172b911, decisions 1516–1517, followed by the owner's discussion of LOWEST and WORST.

**Conditional pass. I recommend yes to A, B, E, F, G and H with the corrections below.** C and D stand. This note reconciles the [full review, R1–R9](ChatGPT_Average_Vectors_And_Movies_Review_v0_4_20261227.md) and the [later LOWEST, TOP and WORST addendum](ChatGPT_AV_LOWEST_TOP_And_WORST_Addendum_20261227.md). The addendum supersedes the suggestion to drop LOWEST. The owner decides whether to proceed.

## What the owner now wants

Keep one complete seven-main-number prediction per configuration per eligible target. No separate Powerball is predicted. Keep the owner's highest-division points with Powerball assumed matched. Supplementaries enter evaluation alone. Preserve every combination regardless of its record.

| Quantity | Precisely what to compare |
|---|---|
| BEST | Greatest final cumulative TOP hits across all configurations in one game. Only this score is primary. |
| LOWEST | Minimum final cumulative TOP hits and, separately, minimum TOP points. Keep tied keys. Compare each with the corresponding minimum of each fair history using the inclusive lower tail. |
| WORST | For one configuration before a draw, the seven lowest-ranked remaining mains in that configuration's frozen ranking. Score those seven separately. |
| Followers | Choose one existing TOP forecast per follower using previous cumulative TOP scores alone. Credit only this target. No WORST feedback. |

Retain LOWEST if feasible. Two minima per history cost little while the full TOP totals are present. Keep it secondary. Explain how often the minimum points total is zero. No change to the primary tests.

The owner requests a flag selecting assignment cost by default or spatial density for WORST, plus diagnostic timings and scope to turn measures off. He floated copying TOP only as a fallback. The installed readout takes opposite ends of one ranking. Copying would defeat MR11 and is unnecessary.

## Proposed implementation choices to confirm

1. Freeze the existing seven as the leading group. Rank the remaining legal labels by increasing compulsory-inclusion cost, or decreasing spatial density. Take the last seven. Resolve ties reproducibly, disclose cut ties and keep identical TOP results across modes. A later installed variant must respect the ratified readout. No method decision now.
2. For both options I propose the seven adjusted fractional goals before settlement. For density, use an equal-weight Gaussian with one-cell standard deviation, evaluated stably on every legal cell. The owner's phrase “current draw” could instead mean the seven observed positions before projection. That version loses pairing, window and edge differences within a layout. State which interpretation is proposed before coding. No third rule by default.
3. Compute both locally by default and allow the display to switch between them. Proposed flags are `--worst assignment`, `--worst density`, `--worst-only-selected` and `--worst off`. Name the selected rule and any skipped work in the report and run record. Skipped values are unavailable. Time each part separately on the same invented inputs. Keep one TOP result per key and target when joining the two secondary records.
4. Use the addendum's inexpensive assignment calculation or an equivalent verified implementation. Check unused labels by direct constrained solves on fixtures. Already assigned labels have zero extra cost. The [synthetic check](CHATGPT_WEB_TOOLS/average_vectors/check_worst_options.py) and [timings](CHATGPT_WEB_TOOLS/average_vectors/check_worst_options_output.txt) cover 5,248 comparisons. They do not time the complete experiment on Windows.
5. Keep the WORST comparison descriptive initially. Neither the TOP extrema nor independent-sample tests calibrate a search for unusually poor WORST results. Price a dedicated replay before expanding the 9,999 histories. Report the actual added time and storage at preview.

## What must survive the revision

- **A and G.** Keep flat pairings, three-dimensional movement, one draw forward, collective and individual paths and both spatial landing rules. Freeze the ranges through 1597 and 1714. Exclude later targets from outputs and counters. Only a genuinely precommitted rule on unseen outcomes supports prospective claims.
- **R1–R4.** Replay the complete TOP search per fair history. Holm covers the two games' BEST-hit tests only. Freeze a reproducible stream mapping, verify the chance file, compare actual links and assigned labels by origin, check follower laws and show simulation uncertainty. Cost the full conditional shuffle separately. The prior [independent checks](CHATGPT_WEB_TOOLS/average_vectors/review_v04_output.txt) support scoring and selection.
- **R5–R7.** Keep AV-EDGE. Wrap can reverse corner concentration. Accumulate class spreads within each history and distinguish origin, target, wanted, assigned and hit counts. Check that missing links cannot silently drop paths. Make the seven positions, average vectors, intermediate goals, repairs and both score records easy to inspect with SQL.
- **R8.** Explain each follower fully beside its results. Start after 50 scored targets. Compare hits then points or points then hits, then fixed order. Show the earlier scores, chosen key, seven, outcome, matched-period LAST, fair comparison and a losing example. Distinguish same key from same seven. Prior Oz points can change either hypothetical choice but no underlying prediction.
- **C, D, F and R9.** Keep the small comparison file and code under DB/AV/ in Git, carried under separate DB approval. Databases local to each tree. No standing archive of invented histories. Explicit AV paths for the three usual tools, safe save handling, narrow output exclusions and all five movie corrections. Preserve ordinary results behaviour.
- **B, E and H.** One manually invoked, invented-only build after owner GO. One whole-build review before the owner preview. A real-history run requires separate GO. AV then AV-EDGE, then consider any shared method family.

Please respond to the findings, state differences from the owner's wording and present the outstanding decisions. No further design round is required by the reviewer if agreed. No operational authority follows.

## Relay for Claude

```text
CHATGPT -> CLAUDE: AV v0.4 — REVIEW COMPLETE, OWNER FOLLOW-UP

Please fetch main and read these under exchange/ in order.
1. ChatGPT_AV_v0_4_Consolidated_Response_To_Claude_20261227.md
2. ChatGPT_AV_LOWEST_TOP_And_WORST_Addendum_20261227.md (e21a97e7)
3. ChatGPT_Average_Vectors_And_Movies_Review_v0_4_20261227.md (7fa6fc3a)

CONDITIONAL PASS. I recommend YES to A, B, E, F, G and H with the
review corrections. C and D stand. One large invented-only step,
one whole-build review before the owner's preview. No GO is implied.

UPDATE AFTER THE REVIEW. The owner wants LOWEST retained if feasible,
diagnostic timings and the ability to omit expensive work. He requests
two WORST options, assignment cost as default and spatial density as
alternative. Keep the original seven mains as TOP. Never copy TOP to
WORST. I propose retaining both results locally, selecting by flag.
Confirm the density centres explicitly. My proposal uses the current
seven projected one draw ahead, after edge handling and before repair.
The efficient cost calculation passed 5,248 synthetic comparisons.

Please address R1–R9, including fair-history replay, scope of Holm,
path and follower checks, AV-DB, save behaviour and AV-EDGE. Wrap can
reverse corner concentration. Preserve the owner's ability to inspect
each trajectory and understand each follower where its results appear.

Please reconcile the changes and put the remaining decisions to the
owner. No build, real run, approval, install, release or method family
is authorised by this message.
```
