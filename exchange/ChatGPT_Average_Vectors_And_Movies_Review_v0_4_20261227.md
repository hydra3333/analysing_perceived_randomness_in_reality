# Average vectors and the movie — independent review of proposal v0.4

27 December 2026, Adelaide. Reviewed [v0.4](Claude_Average_Vectors_And_Movies_Proposal_v0_4_20261227.md) at 8172b911 and decisions 1516–1517. For the owner and Claude. This is advice, with no operational authority.

**CONDITIONAL PASS. I recommend one invented-only step 1, one reading of that whole build before the owner's preview, then a separate decision on real draws.** The experiment still asks the owner's question. Keep every combination, trajectory and score. Keep the followers separate. The main corrections concern what the evidence will support, how to reproduce it, and what the owner will actually see. No further design round needed if the qualifications below are accepted.

## Decisions for the owner

| Item | My recommendation |
|---|---|
| A | Yes with the corrections below. In particular, withdraw the universal edge conclusion and limit the statistical claims. |
| B | Yes to the single large step, invented draws only. Include the checks and preview in its scope. This review does not give the GO. |
| E | Yes. AV first, AV-EDGE after discussion of AV, then decide whether any family merits development. Neither a shortlist nor a family is due yet. |
| F | Yes to opening an AV file by explicit path through the three usual routes and to all five movie changes in §8.5. Give the shared save paths an explicit policy. Preserve ordinary results behaviour. |
| G | Yes to fixed inclusive ranges 1144–1597 and 1474–1714. A later draw is outside AV. It is fresh evidence for a new rule only under the conditions below. |
| H | Yes to manual invocation. Installation does not run it. Same inputs and rules must give the same scientific figures. A corrected historical input can change them. |

**C and D stand.** The owner has settled the storage question. Keep no whole invented histories beyond preview as a standing archive. Keep the code and small fair comparison file in Git under DEV's DB/AV/, installed with DB. Keep locally made databases beside the other databases. I withdraw my earlier outside-tree preference for this scope.

## 1. What survived the review

The original purpose survives §§1–3. AV-B follows seven paths formed by the movie's flat pairing. Each new arrow advances one draw. The mean of x raw arrows gives the endpoint difference divided by x and time component 1. A repeated number locks one pair. Its longer mean may still move. AV-A uses one translation from changes in the seven's centre. Its pre-repair displacement is independent of pairing. Do not invent individual AV-A histories. Include the centre steps explicitly in the inspection page. For the descriptive lag statistic, −½ refers to population correlation on a varying spatial coordinate under independent identical frames. The displayed finite ratio will vary. Omit a constant coordinate and report an all-zero denominator as unavailable.

All 500 and 600 configurations are retained. Counting the rotated line once, six warm-up frames, the 50 earlier scores for the followers, two landing rules and no time wrap are sensible. The paper's “for ever” should mean no setting is retired during the agreed range. There is no live next-draw product. Repeats and identical tickets across keys are legitimate.

**AV-2 corrected in C.** My direct regression gives 3, 4, 5, 9, 25, 32, 35, with 9 replacing 10. The old geometric tie also passes. **AV-3 corrected.** Both selectors now search the full game across both edges. I independently rescored all 365,000 C sets on one new invented history per game. The totals, LAST, BEST, all 398 and 185 pairs of choices, and their credits agree. This checks scoring and selection, not every trajectory.

## 2. Statistical judgement and fixed evidence

### R1 — High for interpretation. State what the two tests actually protect

The primary design is sound for a specified fair model. Replay the full search on each common history, with independent draws, uniformly sampled ordered mains without replacement within each draw and Oz extras from the remainder. Compare maximum **final cumulative main hits** with the simulated maxima, including ties. Never simulate the 500 or 600 scores independently. Record the assumption about published exit order. An anomaly in ordering, persistent label frequencies or chronology can affect the result without establishing trajectory prediction.

For each game let k count fair maxima at least as high as observed. Use (k+1)/10,000 for 9,999 histories. Sort the two probabilities, not the two hit totals. With inclusive Holm at 5%, reject the smaller only if k ≤ 249. Only then test the other at k ≤ 499. A failure at the second step leaves the first result standing. Show both raw probabilities, their counts, simulation uncertainty and the joint decision. If reporting separately from one game database, include the other game's small decision summary or label the individual comparison pending. No draw pooling.

The 5% protection applies to these two fixed tests under their null assumptions. It does not cover the earlier movie exploration, MATRIX_A, other studies, the choice to pursue this idea, or every later inspection. The owner has already seen history. Call this a historical comparison with a specified chance model. No independent historical validation is claimed. A non-rejection means this search did not stand out at this length. The planted results concern the stated continuation mechanism and unadjusted 5% cut, not power for all movement or the two-game decision. The stop plant can reward marginal concentrations.

BEST by points, both scores of both followers, LAST, coloured cells, individual periods, location patterns and any LOWEST line are secondary. They trigger no discovery. Use actual final simulation counts in the report, not 703 or 296 from the 1,000-history sizing run. Its empirical cut routine omits the plus-one correction. Use the final rule consistently. A discrete tail can be appreciably smaller than the nominal cut.

**The conditional shuffle needs a practical decision now.** “Everything is run again” is uncosted. The installed fair file cannot answer a shuffle conditioned on the owner's actual frames. A many-shuffle Python run could dwarf the quoted 3–5 minutes. My smallest solution is to keep the cheap descriptive centre shuffle, and identify the full-search shuffle as a separately timed follow-up if a primary result qualifies. Prespecify its count, seed, statistic, cost and handling of whole frames before running it. Keep exit order and evaluation information attached. A shuffle examines compatibility with exchangeable order. It cannot establish that order caused an effect or that momentum did it.

### R2 — High for any claim of fresh evidence. Enforce the boundary

Use the exact source prefix in SQL, including evaluator data. Verify the game, ordered slots, distinct legal labels, complete consecutive range and three valid disjoint Oz supplementaries. Refuse short or malformed inputs. Record a reproducible identity of the ordered prefix separately from the source database stamp. Test that appending or altering later draws leaves all AV results unchanged. Keep latest-file selection independent of AV output.

The C loop also emits one unscored set per combination after the last frame. My run found 500 and 600 such masks. The trial loader already filters them and the scored totals exclude them. Stop at the last scored target for study outputs and counters. Do not publish a forecast for 1598 or 1715 by accident. The ordinary movie remains open by the owner's decision. A draw cutoff alone cannot keep subsequent outcomes unseen. For prospective validation, record exactly which rule and predictions were frozen before the relevant outcomes were available. If intervening outcomes influenced choices, start validation later.

## 3. Can the small chance file carry the evidence?

**Yes, with conditions before producing the final file.** Twenty preselected full histories per game, a Windows preview matching a prespecified row, independent follower-law checks and targeted fixtures are proportionate. These are proposed checks, not completed evidence. I would not reinstate a 100-history archive.

### R3 — High. Make the numbered histories and comparison reproducible

- The present C program seeds once per invocation and advances its state across a batch. I confirmed batch row two differs from a single run using the next seed. A row number alone does not specify a seed. Freeze a game and history ID to stream mapping independent of batch size, worker count and order, or record each row's starting state. Document generator, draw order, supplementary stream, program revision, arguments, rule version, ranges and configuration order. Demonstrate regeneration of a non-first row and independent replay of actual ordered inputs. A Python checker that accepts C's draws is checking downstream calculations only.
- Freeze the file and procedure before the real comparison. Check exactly 9,999 distinct expected IDs per game, field and stage coverage, ranges, version, endpoints and file integrity. Reject a missing, duplicated or mismatched row. Keep a compact run record with file digest and producer revision beside the review evidence. A preview matching a row tests interoperability. It is not an independent significance result against a file containing itself.
- For one fixed past-only follower the seven currently selected have the same conditional fair law each draw, regardless of ties. Numerically convolving the combinatorial law again gives inclusive 5% hit cuts **590 and 214**, points **265 and 11**. The Oz points tail is 0.052623 at 10 and 0.028707 at 11. Check simulated tail frequencies against the law with simulation uncertainty. Do not require identical empirical cutoffs. The law cannot validate BEST, spatial counts, choices or the difference between followers. It also cannot detect a wrong selector which still uses only the past.

### R4 — Medium. “Box by box” overstates the current agreement

The 73,500 comparisons in check_av_walk.py are seven-set masks, including 1,100 unscored masks. A permutation of the seven origins' destinations leaves a mask unchanged. Likewise the trial's score totals do not demonstrate path identity. For the planned comparisons check the source-to-partner links, tied flag, raw numerators, adjusted coordinates, wanted and assigned label **by origin**, score and follower key. This can be streamed without retaining whole histories. Include the original AV-2 fixture in both routes. Test supplementary-only changes and future-only changes as promised, including the choice for the first changed target.

The C solver does not nudge the goals. Python's checking routine still uses a 1e−6 preference bonus in an auxiliary assignment. Its top-level assertion guards one cost, not each constrained subproblem. The 6.6e−9 observation concerns sampled pairings above a filtered tolerance, not a lower bound on repair costs. Use the stated unperturbed optimum, then preference count and lexicographic order within tolerance. Check all three independently on deliberately close cases. Say “exact rational goals, floating distance comparisons with tolerance”. Specify stop as clamping to endpoint centres, wrap at half-cell seams, and flat repair. A stop adjustment can occur short of a seam.

## 4. Spatial bias and the database

### R5 — Material correction to §§5, 10 and 11. The owner's idea is still live

An AV-B path ending on a side has zero or outward normal displacement there. That local fact says nothing universal about the final distribution after wrapping, rounding and resolving seven goals. Even the local statement does not transfer to AV-A. On 7×5 let 1,6,11,16,21,26,31 become 1,5,10,15,20,25,30. The shared horizontal shift is +24/7, carrying the position at 1 **inward** before repair.

Here are **final assigned** positions from my independent aggregation of the C program on 20 additional fair Powerball histories, 7×5. Each ratio compares the share of forecasts to the share of legal cells. One means evenly represented. These are examples, not significance tests.

| Pairing and window | Wrapped inside | Wrapped corner | Stopped inside | Stopped corner |
|---|---:|---:|---:|---:|
| Least distance, 2 | 0.718 | 1.588 | 0.606 | 1.925 |
| Greatest distance, 1 | 1.211 | **0.619** | 0.248 | **3.448** |
| Together, 5 | 1.002 | 0.994 | 1.003 | 0.991 |

Claude's 200-history output already shows 0.63 and 3.46 in the middle case. The direction depends on the configuration and stage. Wrap can reverse the concentration. It can also leave it almost unchanged. Under independent fair draws the expected main hits remain 49/N for any seven distinct labels chosen from the past. Realised hits and the dependence among variants can change. Replace “changes no one's hits”, “outward everywhere” and “his guess ... the other way round”. Preserve AV-EDGE.

### R6 — Medium. Match the promised spatial questions to the retained summaries

SPACE currently counts origin, wanted, given and given-and-drawn, plus side totals. It does not measure every raw and adjusted position or supply per-history class spreads. Per-box sums and squares cannot recover the spread of a sum over corners because the counts co-vary. My tiny example gives identical box moments and class sums of squares 16 versus 8.

Freeze a short dictionary before the 9,999 runs. Count the origin and the actual target separately. Record off-board raw goals, side and exact seam events, changes under stop or wrap, wanted padding, final assignments and hits. Distinguish crossings from positions crossing, since a corner can count twice. Identify an exact seam explicitly even when distance past it is zero. Separate line ends, sides, corners, interior, adjacent-to-padding and padding itself. Report unavailable where a category has no legal cells. Show invalid wants separately so their share does not disappear.

For any promised category spread, total that category **within** each history before accumulating moments. If comparing paired differences or hit rates, retain the corresponding summary directly or state that a future question needs regenerated fair histories. Keep the small file. State exactly which comparisons it supports. Neither a few moments nor a single observed run answers every future simulation question. Quote the actual sizes and backup impact after including luck tables, dictionary, centre records, indexes and the interactive report. The stand-in size and the trial database costs are good planning estimates only.

### R7 — Medium. Check completeness as well as consistency

In trial_schema.sql, v_trail joins all five links even for x=1. Removing a fifth link in my invented fixture reduced the one-step view from seven rows to six. The wrong-start count still read zero. Join only as far as needed or validate all links independently. Assert seven links and a bijection per expected frame, layout and pairing, seven positions per key and target, exactly 7x trail rows for each AV-B forecast, complete AV-A centres and the expected number of both follower rows. Compare follower keys and credits against the prior scoreboard by rule and target. A sum over the same chosen rows on both sides cannot detect a wrong choice. Make failures stop the final checker.

Make the diagram and dictionary explain which views use targets, origins or steps. In v_where the trial's times_drawn counts hits among given positions. It is not the number of actual draws in that category. Label the two distinctly. Supply the target-side counts including zeroes. Trial question 8 excludes 1x35 in both games, leaving Oz's 1x47 included. Use dimensions for both. Trial 4b groups by window, not by individual key. Supply both levels if describing both. The trial does not yet demonstrate a centre trace or all proposed views. Total scores from forecast to avoid counting them once for each position or step.

## 5. What the owner should see

### R8 — Medium. The rule must be beside each result

§3.3 is good. §6.2 drops both tie-breaks in the standalone box. I would use the following wording in both the page and the text.

> **Follow the most hits.** Before each draw, compare all combinations in this game using only the earlier draws. Take the one with the most main hits so far. For a tie take the most points among those tied, then the first in the published order. Credit only that combination's result for this one draw. Repeat the choice next draw.
>
> **Follow the most points.** Use the same earlier draws and all the same combinations. Take the one with the most prize points so far. For a tie take the most main hits among those tied, then the first in the published order. Credit only this draw's result. Repeat next draw.

Directly underneath each, give the first 50 scored forecasts as the waiting period, actual target range, hits **and** points earned, division and no-prize counts, matched-period LAST and its fair comparison. For example, the first follower targets are 1200 and 1530. Show the chosen key, prior totals, tie reason and actual credit. Include the paper's differing-choice example and a tied loss. Explain that past Oz points can affect either follower, never the component forecasts. Label assumed Powerball match. A points tally cannot establish monetary return.

Report “same combination” and “same seven” separately. The C difference count uses IDs. The 93% figure for Oz does not say the seven numbers differed that often. A changing scoreboard maximum is a description. A final winner traced back is hindsight. Each follower is an after-the-fact replay of a possible selection strategy. No choice feeds back into AV-A or AV-B. For colour references use the actual discrete probability or simulated expected number of flags. Explain the individual and full-search yardsticks separately.

## 6. Delivery and simplicity

### R9 — Resolve during step 1. Use the existing DB boundary deliberately

The ordinary project list supports one AV entry under [Folders]. I checked the real list reader on a scratch fixture. It includes code and chance text, excludes SQLite, detects a chance edit in the digests and rejects owner-list overlap. The approval and release sources use that project set. Use recognised CRLF text, keep outputs outside the listed folder and check the actual owner's list for overlap during ordinary preparation. The DB project changes need the owner's separate DB approval before release. No installer or engine change is inherent. If an INFRA-covered file such as the operations manual changes too, follow its existing approval route. No approval or release is requested now.

- The present DEV .gitignore covers SQLite, build reports and DB_MOVIE.html. It does **not** automatically exclude arbitrary AV HTML or text reports. Add narrow output patterns and keep preview and real names unmistakable. Every retained dated pair adds to subsequent backups. Give the owner an explicit preview cleanup instruction. Keep the full interactive report with its draw data local. Identify a separate aggregate evidence report for exchange so an interactive export containing the full historical input is not inadvertently committed.
- Give AV its own internal mark, supported version and single run record. Accept by explicit path only. Keep game-name discovery, source selection, DB_BUILD and DB_MOVIE on the results path. A renamed AV or unknown file must not masquerade as a results build. Use an AV opening message with game, range, rules and invented/real status. Skip R-052 currency and missing-report checks for it.
- DB_PYTHON runs a script. Its db_session.connect helper is the relevant opening route. DB_OPEN prechecks through that helper then starts a writable shell. DB_QUERY also supports memory and save. The shared db_session.sound_copy reads bld_stamp from build. New-copy naming and DB_SAVE also assume R-052 metadata. Simply relaxing the open check risks an error after the owner's work or a copy mistaken for a results database. Support AV-aware memory saves with AV names, or refuse unsupported save options before work begins. Give DB_SAVE an explicit refusal for unsupported operations, especially MINE. Do not advertise a read-only shell unless it really is opened that way. Test normal results files and both AV games, explicit paths with spaces, unrelated files and failed saves.
- Accept §8.5. Verify old page preservation on partial write and failed replacement, malformed and extra draws, hold captions and note size, and the same geometric tie on the movie and AV. Match with repeat locks on. Preserve drawn order. Keep a failed refresh visible without converting a successful DB build into failure. Exercise the BAT cases on Windows when available.

**What I would remove.** Drop LOWEST, a separate mass archive, any automatic full-search shuffle and duplicated long SQL under every cell. A linked short query per figure or view is enough. Keep the owner's path inspection, the standalone explanations, both edge rules and the small reproducible chance file. No extra model, extra score or extra approval stages.

## 7. Evidence and next action

Read v0.4 only in this round, both log entries, all seven requested sources and the associated printed outputs under exchange/CLAUDE_WEB_TOOLS/average_vectors/. Checked the DEV project list, ignore rules, list reader, approval, release, DB delivery and backup paths and relevant session, discovery, status, save, movie and command sources. The existing [technical review](ChatGPT_Average_Vectors_And_Movies_Review_20261227.md) and [owner discussion](ChatGPT_Average_Vectors_And_Movies_Response_v0_2_20261227.md) give the earlier evidence. The current owner storage decision supersedes that discussion.

Ran [review_v04.py](CHATGPT_WEB_TOOLS/average_vectors/review_v04.py) (a0cee069) and preserved [review_v04_output.txt](CHATGPT_WEB_TOOLS/average_vectors/review_v04_output.txt) (37977a97). Linux, gcc, Python, NumPy, SQLite, invented inputs only. Compiled the given C prototype and a direct fixture adapter. Checked the follower distributions, sets, scores, selection, geometry examples, spatial counts, trial SQL failure and actual list reader. I did not rerun Claude's complete simulations, trial build or Python checker. No new production code, real database, lottery site, Windows launcher, installation, release or owner preview. The final 9,999-history file, 20-history-per-game comparison and operational Python implementation remain future evidence.

**If the owner agrees,** proceed with one invented-only build incorporating the corrections and one whole-build review before the owner sees the preview. The owner then decides whether to authorise step 2. No real run is implicit.
