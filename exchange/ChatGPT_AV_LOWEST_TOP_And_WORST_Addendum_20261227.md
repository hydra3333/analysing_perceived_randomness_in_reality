# AV v0.4 review addendum — LOWEST, TOP, WORST and timings

27 December 2026, Adelaide. Owner discussion after [the v0.4 review](ChatGPT_Average_Vectors_And_Movies_Review_v0_4_20261227.md) at 7fa6fc3a. This changes my LOWEST recommendation and adds the owner's requested WORST options. Other findings stand. This is design advice for Claude. It gives no GO for step 1, a real run, a change to the installed engine or a method family.

## 1. Three different questions

| Name | What is selected | When |
|---|---|---|
| TOP | One complete prediction of the seven main numbers for a particular combination | Before each target, from the existing AV calculation |
| WORST | Seven other mains ranked lowest by that combination's chosen rule | Before the same target, from the same frozen inputs |
| LOWEST | The smallest final cumulative score achieved by any combination's ordinary TOP predictions in this game | After all common targets have been scored |

For Oz Lotto this predicts the seven mains. For Powerball this is a mains-only prediction. No separate ball is predicted. Continue to label the owner's points assumption for Powerball. No supplementaries in any ranking.

**Keep LOWEST.** The owner favours keeping it if reasonable. Record minimum cumulative TOP hits and minimum cumulative TOP points separately over all 500 or 600 combinations. Show tied keys for each observed minimum. For each of the 9,999 fair histories take its corresponding minima over the same search. Use the inclusive lower tail (1 + count of simulated minima at or below observed) / 10,000. These are two small extra integers per game and history when the final totals are already in memory. Zero points may be very common at the minimum, especially in Oz. Show the actual chance frequency. This remains secondary. No change to the two main BEST-hit tests, Holm, LAST or either follower.

**Do not copy TOP to WORST.** The owner floated this only as a possible compatibility expedient. No such expedient is needed. The AV study has its own schema. In the installed machinery, src/research/readout.py requires scores for every label and derives the first and reversed last k of one frozen ranking. A duplicate would contradict that definition, force every TOP-minus-WORST hit difference to zero and distort MR11 and the combined records. See src/research/forecast_engine.py, src/research/ov1_ledger.py, DB/system/db_rows.py, the method detail fields of DB/system/definition_POWERBALL.sql and the operations manual under a_p_r_i_r_DEV. There is no need to alter them.

## 2. Two choices for WORST, with the original TOP protected

The owner requests assignment cost as the default, spatial density as the alternative, a flag and diagnostic timings. My proposed interface is `--worst assignment` (default selection) or `--worst density`. Compute and retain both by default for the local AV runs. Let `--worst-only-selected` skip the other calculation, and `--worst off` skip both. These flags apply to the study. They do not request running both over all 9,999 fair histories. Record the choice and parameters in the run and report. Keep the two results separately identifiable. Selecting a rule changes neither the original seven nor the calculation of any other combination. No doubling of the original search. A later operational family would freeze a distinct identity per rule.

**My interpretation of “current draw”** is to use the current seven main positions **as projected one step ahead** by the selected combination. Use its seven adjusted fractional goals before joint settlement for both options. These use information available now and retain the effect of matrix, pairing, window and boundary handling. If the owner meant the seven unprojected positions, that is a different density baseline, identical across all pairings, lengths and edge rules for a given layout and draw. Explain this choice explicitly. Do not silently add a third option.

First freeze the existing AV assignment and the seven distinct legal labels it gives. Give those labels the first seven places. Order all remaining legal labels by the chosen criterion. Take the last seven as WORST. This is a single two-part ranking. In particular, the density option means lowest density **among the remaining labels**. A pure density ranking of every label might change TOP. Keep the original assignment's tie rule. Use a published deterministic rule for equally ranked labels, frozen across machines. A later installed method must use the project's ratified readout and tie convention. Check whether the boundary of WORST cuts through a tie and show this. Do not claim unique bottom choices where a rule resolved a tie.

### Assignment cost

Use the existing planar distance from each adjusted goal to each legal cell. Let C be the minimum total assignment cost, and C(n) the minimum when one of the seven must be assigned to label n. Rank smaller additional cost C(n) − C ahead of larger. The chosen TOP labels have zero penalty. Other labels can also have zero penalty through equal optima, which is why the original seven have priority. The seven largest individual penalties describe the weakest individual substitutes. They are not the solution of a different problem that maximises the joint cost of seven.

**Cheap calculation to consider.** Reuse a minimum assignment a. If row i switches from a(i) to a previously unused n, its cost change is d(i,n) − d(i,a(i)). Its old label becomes free. Another row can take that free label and release its own, or the chain can stop. Start all continuation costs b(i) at zero. For six simultaneous rounds update each b(i) to the lesser of its old value and the minimum over rows k of

    d(k,a(i)) − d(k,a(k)) + b(k).

For an **unused** n take the minimum over i of

    d(i,n) − d(i,a(i)) + b(i).

For an already assigned n return zero directly. A minimum assignment has no improving cycles. The change to a constrained optimum decomposes into alternating paths and cycles. Only the path starting at n is required. Other components cannot improve the base optimum. Dropping cycles leaves at most six further switches. This gives all extra costs in one small calculation. Handle numeric ties consistently and flag material negative values. Retain a direct constrained solver as a small fixture check. This shortcut is optional.

### Spatial density

My simple default for discussion is an equal-weight Gaussian field with standard deviation one cell. At each legal cell sum exp(−d²/2) over the seven adjusted goals, using the same flat distances in cell units. Smallest intensity among non-TOP labels goes last. Use a stable comparison on long thin layouts, for example log-sum-exp. Do not round for display before ranking. This is a spatial score, not a calibrated probability. Keep one width fixed in advance. Do not fit it by historical success. Periodic distance across seams would change the experiment.

## 3. What to store, compare and time

- Keep the existing forecast row and seven landings unchanged. Store a separate keyed secondary record for game/run, combination, target and WORST rule, with the seven, hits, supplementary matches where applicable, division, points and tie information. Keep the original ranking inputs reproducible from AV-DB. Give short queries for TOP and WORST side by side. Avoid multiplying the TOP totals when both rules are compared. An omitted calculation is unavailable, never zero. Use the same frozen goals for both. Permit switching the displayed result when both are stored without rebuilding any paths.
- Test seven legal labels per set and zero overlap, unchanged TOP and followers when switching modes, deterministic ties, equal optima, repeats, collisions, padding, line layouts, and invariance to future draws and supplementary changes. The two WORST rules can agree or disagree. Agreement does not validate either.
- Show the question “did these seven match less often than chance?” separately from “did the ordinary TOP score badly?” Score on the identical targets. A predeclared single WORST set of seven has the same fair per-target law as TOP. Its lower tail is relevant. TOP and WORST on the same draw are dependent. Do not use an independent-samples comparison. No new primary claims, no automatic selection of a WORST rule by past winnings. The existing fair file for TOP does not calibrate a search over WORST results. If such a search is requested, price and simulate that search separately. Keep WORST descriptive for now.
- Use elapsed wall-clock totals per game and major stage. Separate base geometry, settlement, assignment penalties, density, scoring, LOWEST reduction, database writes and report generation. Distinguish the one-off cloud work from a local run. Time batches, avoid logging millions of positions. Show counts, skipped work, total seconds, file sizes and timings with each option on the same invented input. Optional expensive output can be skipped by explicit setting. Keep the primary protocol fixed and label missing comparisons. No general-purpose settings framework needed.

## 4. Feasibility evidence

[check_worst_options.py](CHATGPT_WEB_TOOLS/average_vectors/check_worst_options.py) and [output](CHATGPT_WEB_TOOLS/average_vectors/check_worst_options_output.txt) use synthetic goal coordinates only. The small batched calculation agreed with independent forced-label solves for 5,248 label cases across four layouts, including tied, coincident and half-cell examples. Maximum observed absolute error was under 2e−15. For 1,024 seven-goal cases per layout, median batched times were about 2.5–3.1 ms for penalties and 0.6–0.9 ms for the simple Gaussian sum on this Linux host. Distance matrices and base assignments were already supplied. These are feasibility checks only. They exclude final ranking, tie handling, SQLite, reporting and all Windows overhead. No AV history, owner data or installed command was run.

Please incorporate these changes in the step 1 scope for the owner's decision, preserving the one whole-build review and invented preview. The experiment and AV-EDGE still precede any method-family decision.
