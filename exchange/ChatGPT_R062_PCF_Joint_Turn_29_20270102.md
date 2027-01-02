# R-062 PCF | Joint turn 29 | Reading the A preview

2 January 2027. Independent review for the owner and Claude. I read turn 28 sections 1-5, then the opening Powerball report as transcribed in PCF_SAMPLE_REPORT_A_AS_SHOWN.txt. I wrote the following reading and page copy before opening section 6. Numbers here belong to that invented example. Generate the example from the displayed row or label it as a fixed example when controls change.

## Revision 2 | Owner feedback after the cold reading, 2 January 2027

The owner wrote, "I found the stated meaning of nearly all sectiions and how to interpret them as rather obscure."

**Please revisit all eight sections before the walkthrough.** My first review understated the problem. I knew the design and could fill in missing explanations. A person returning in a month should be able to open any section, understand why it is there and tell someone else what the result means without asking either AI or consulting the design.

My recommendation for each section is a question as the heading followed by three short sentences above the figures. Together they answer four questions.

1. What are we trying to find out?
2. How did we check it? Say what one row represents, what we counted and over how many draws.
3. What did we find? Read one example aloud using the figures on screen and a meaningful comparison.
4. What can we reasonably conclude? Say what remains uncertain, including when the figures cannot answer the question.

For the forecast and record sections, explain what the reader can do and what remains unknown. Keep the original loop names alongside everyday descriptions. Explain unfamiliar words at first use in each section. Put technical detail behind the short explanation. A reader should be able to skip it and still understand the finding.

### Suggested opening lines for the eight sections

These supersede the corresponding openings in 1c. The original cold reading is preserved below. The examples use the opening Powerball selection.

**1. Did using earlier draws help us pick more winning numbers?**  
We chose 540 ways of making a prediction before seeing the results and counted how many main numbers each got right across 200 draws. They averaged 280.42 hits, compared with 280 expected by chance and 281.79 with random directions. We see no clear benefit here from using earlier draws to choose the direction.

**2. When we start with the previous seven numbers, how many do we pick again?**  
For each TOP ticket we counted how many picks came from the previous draw. We picked 1.29 of those seven again on average, and 0.27 of the seven were both picked again and drawn again. Starting there rarely meant copying the whole previous draw.

Give the other questions in this section their own headings. **How much do two runs agree?** Changing the seed changes the random choices. Two runs starting from the last draw shared 3.75 TOP picks on average, compared with 1.40 for two independent random tickets. Agreement alone tells us nothing about winning. **Did the circles catch particles as often as expected?** Use the worked example in 1c. Keep this separate from predicting lottery numbers.

**3. Which starting choice gave the most hits on average?**  
We grouped the recipes by starting choice and kept the first seven caught (TOP) separate from the last seven left (WORST). The 420 LAST_DRAW WORST recipes averaged 282.41 hits over 200 draws, about two above the chance average of 280. That small lead gives us little reason to favour this group. Change the question when the first loop or ranking measure changes.

**4. Which individual prediction rule came first?**  
We ranked 2,760 entries by total hits, using points to break ties. The winner was a WORST entry with 325 hits and 8 points, while second place had 322 hits and 10 points. The calculation cannot tell us how often a search this large would find 325 hits by chance.

**5. Did making frequently drawn numbers easier to catch help?**  
We compared 345 pairs of TOP recipes using small circles, changing only whether past frequency altered the circle size. The weighted recipes averaged 280.07 hits against 280.89 without weighting, just under one hit fewer across 200 draws. In the large-circle comparison the difference went the other way, so this example gives no consistent advantage. Give the direction comparisons a separate question too.

**6. When did this prediction rule pull ahead?**  
We tracked total hits so far against the number expected by chance. After each block of 50 draws the lead stood at 9, 29, 39 and 45 hits, so the biggest gain came in the second block. We chose this example after seeing who won, so the shaded band cannot establish a predictive advantage.

**7. What would those same rules pick next?**  
We used the first 20 entries from the current ranking to make picks for draw 1600 using results through 1599. The first entry picked 1, 5, 7, 16, 19, 20 and 29 with Powerball 5. None of those picks has been scored for draw 1600 yet.

**8. How can I check a prediction for myself?**  
The program kept every flight for invented Powerball history 6202 in a 648 MB database. For example, for draw 1500 you can follow the first particle from 2 past two misses to its catch at 23 using the worked SQL query. That checks how a pick was made. It cannot show that the rule will work on real draws.

### Keep the explanation true as the reader explores

Use short sentence templates drawn from the same figures as the table. No AI service or new analysis engine is needed. When the game, draw range, TOP/WORST, loop order, ranking measure or selected row changes, update the affected question, example and comparison together. If a section stays on the original 200, say so prominently. Never leave a hits explanation above a points ranking. Say when entries tie, a comparison is unavailable or a draw is unscored. Keep the sample's invented-data warning visible. Do not carry a conclusion from this sample into the real report.

For the walkthrough, let the owner read each section before explaining it. Can he tell what was compared, what the example means and what he can safely infer? If the answer needs a spoken explanation, put that explanation on the page. This is a check on the writing. No new approval stage is needed.

---

## 1a. What I took away on first reading

1. The principal comparison looks uneventful. TOP with weighted circles and directions from history averaged 280.42 main hits over 200 draws, just 0.42 above chance and 1.37 behind the matched random directions. Even playing the previous draw again scored 288. I see no reason here to favour the historical directions.
2. Starting at the previous seven doesn't mean picking them. LAST_DRAW TOP carries over only 1.29 on average. Two seeds still share 3.75. The first catch band looks close to expectation. Relaunching is particularly common while finding the last Powerball.
3. LAST_DRAW WORST leads these groups on hits, by little. Its 282.41 is a group average. Even the bottom group averages 278.21. I cannot identify an advantage from the order.
4. A single WORST entry has 325 hits. Second has fewer hits and more points. Picking a leader after seeing 2,760 entries is different from following one chosen in advance. I cannot infer how frequently this high a maximum occurs.
5. Weighting goes slightly backwards for small-circle TOP and forwards for large-circle TOP. Both pairs of tickets share 5.68 numbers on average. The weighting changes some choices without a consistent gain here.
6. The selected leader finished 45 hits above expectation. Only five draws earned points. One Division 6 and four Division 9 wins explain all eight. The transcript alone doesn't show when the lead developed.
7. These are unscored picks for 1600 from the entries currently leading the historical ranking. I see no new information about which will win.
8. This identifies the example and where to look up the evidence. A 648 MB Powerball database held the flights. That gives a sense of scale, no independent verification.

## 1b. Where I lost the thread

1. Is 280.42 per draw, per recipe or all tickets together? Why 540 after 1,380? 'Matched one to one' sounds like 540 different ANY controls. 'As if matched' sounds like that same matching operation.
2. 'Nothing in common' literally means zero overlap. 1.40 is the average for independent random sevens. 'Changes' could count a removal and replacement twice. 1,960,980 flights equals 203 x 1,380 x 7. I had just been told 200. Which rows include the two later draws and the pending ticket? 'Asked' sounds like a user action. A launch count can include the first launch.
3. 'Predictions' looks like a draw count. A level can contain hundreds of recipes. A decimal division win needs explaining. Lead stays in hit units of spread even if I sort on points.
4. 'Nearly always' reads as a measured frequency. An upper bound of 100% tells me nothing about frequency. This is the most important change. The tie at the cutoff is easy to miss.
5. 'One' and 'other' force me to keep rereading the row to remember which wins when the sign is negative. Pairs of recipes and numbers shared per draw have different denominators.
6. I could mistake the band for a test of this winner or a boundary that a chance line ought never cross. The list skips draws that earned no points. The period and the next forecast are far apart in draw number.
7. 'First 20' could mean favourite tickets for the future. The plus sign needs a label. A gap from 1597 to 1600 could look like missing results.
8. 'Its number' could be draw, recipe, ticket or predicted number. Points and the division key arrive seven sections late.

## 1c. Suggested page copy

Keep the existing loop names and values in full. Keep the game, scoring period, TOP/WORST choice and sort visible over long tables. Use one persistent line at the top.

**Invented Powerball draws. Every lead here arose by chance.** We scored draws 1398-1597. The next two results are shown separately. Draw 1600 is still to come.

**Words used here**

- **Hit** means one main number right. We count the Powerball separately.
- **Division** is a prize category. 6x1 9x4 means one win in Division 6 and four in Division 9.
- **Points** give bigger wins more weight. Only the best division on each draw scores. Points aren't dollars.
- **TOP** means the first seven caught. **WORST** means the last seven left. The Powerball has its own first and last. Either ticket can win.
- **Recipe** means the choices used to make a prediction, including the seed. The **seed** lets us repeat the same random choices.
- **Chance average** is what we'd average over many fair histories. **Usual spread** is a yardstick for how much a score varies by chance. It changes with the comparison.
- **Lead** shows how far ahead or behind, in those spreads. Zero means level. A minus sign means behind.

### 1. Did directions from earlier draws help?

**What we compared.** For each draw we used only earlier results. We tried 276 settings with five seeds each. Before looking, we chose to summarise the 540 recipes using weighted circles and directions from history.

**Read it this way.** Add up each recipe's TOP hits over 200 draws, then average those totals. We got 280.42. Chance averages 280.0. With the same starts and random directions (ANY) the average was 281.79.

**Limit.** No clear gain here. The average can hide differences between recipes.

Table title **How simple choices did over the same 200 draws**. Columns **Choice | Ticket | Main hits | Points | Points if Powerball always right | Powerballs right | Division wins**. Explain LAST as replaying the previous draw. Say FREQUENCY takes the most frequent for TOP and least frequent for WORST. Put the points key here.

### 2. What did the particles pick?

**What we counted.** How often a ticket reused last draw's numbers, changed its picks or agreed with another seed.

**Example.** LAST_DRAW TOP picked 1.29 of the previous seven on average. Of those, 0.27 came up again. Two seeds shared 3.75 picks. Two independent random Powerball sevens share 1.40 on average.

**Limit.** Similar picks can rise and fall together. Agreement doesn't mean either seed predicts better.

Columns **Start | Ticket | Picks from previous draw | Of those, drawn again | New picks since previous ticket | Picks shared by two seeds**. All per seven. Use 1.04 for random Oz Lotto sevens.

**Did the circles catch as often as expected?** Each time a particle reaches a free circle it gets one chance. In the first band, 347,841 tries gave 17,461 catches. Adding up their chances gives about 17,423 expected. Already taken numbers get no try. This checks the simulation. It says nothing about lottery wins.

Columns **Board | Stage | Catch chance | Tries | Misses | Catches | Expected catches | Gap in spreads | Skipped, already taken**. Label the stages **Finding TOP** and **Continuing to find WORST**. Show **Flights | Flights needing another launch | Most launches for one flight, including first**. State the actual coverage beside each table.

### 3. Which groups did best on average?

**What we grouped.** Use the arrows to choose what to compare first. Press + to split a group. The limits hide rows only. Every recipe still counts in its group.

**Example.** The 420 LAST_DRAW WORST entries averaged 282.41 hits each over 200 draws. Division 9 averaged 3.0 wins per entry.

**Limit.** A group's place tells you about its average. Individual recipes can finish well above or below it.

Columns **Rank | Group | Ticket | Recipes | Average hits | Average points | Average points if Powerball always right | Average Powerballs right | Hit lead over chance (spreads) | Average wins by division**. Explain a blank lead where unavailable.

### 4. Which individual tickets led over these draws?

**What we ranked.** Each row follows one recipe and one ticket type over the selected draws. All eligible entries compete, including those hidden in section 3. Select a row to follow it in section 6.

**Example.** Of 2,760 entries, WORST with seed 1 came first on 325 hits and 8 points. Second had 322 hits and 10 points. Sort by points to ask a different question.

**Limit.** Searching many entries gives luck many chances. For 325 hits our calculation cannot tell how often a search this large would do as well.

Columns **Rank | Ticket | Main hits | Points | Points if Powerball always right | Powerballs right | Division wins | Chance of at least this many hits anywhere in the search (upper limit)**, then the unchanged recipe fields. Use **No useful limit** when capped at 100%, otherwise **At most ...**. Name the score actually assessed or leave the comparison unavailable. Keep the count searched visible. Show **One more entry tied at the cutoff** next to the limit.

### 5. What changed when we changed one choice?

**What we paired.** Each pair uses the same other choices. We compare the average hit totals for the first choice and the second.

**Example.** For 345 pairs of small-circle TOP recipes, weighting gave 280.07 hits against 280.89 without it. That's 0.82 fewer hits over 200 draws. The two tickets shared 5.68 picks per draw on average.

**Limit.** A small difference here could easily arise by chance. Many pairs use the same numbers and all use the same draws.

Columns **Left choice | Right choice | Ticket | Recipe pairs | Average hits left | Average hits right | Left minus right (spreads) | Shared picks per draw**.

### 6. How did this ticket do along the way?

**What the line shows.** After each draw we subtract the hits expected so far from the hits so far. Above zero means ahead. The table lists only draws that earned points.

**Example.** This WORST ticket finished at +45 (325 hits against 280 expected). Draw 1495 earned four points in Division 6. Four other draws earned one point each.

**Limit.** The shading gives a sense of variation at each draw for one recipe chosen in advance. A leader picked afterwards can stray well outside it by chance.

Label axes **Draw number** and **Hits ahead of or behind chance**. Columns **Draw | Main hits | Powerball right? | Best division | Points**.

### 7. What do the leaders pick for draw 1600?

**What you see.** These picks follow the first 20 entries in section 4 under your current choices. The ranking uses past results. The forecast uses earlier draws through 1599.

**Example.** The first WORST entry picks 1, 5, 7, 16, 19, 20 and 29, with Powerball 5. That second 5 belongs to a separate draw of the Powerball.

**Limit.** Draw 1600 has no score yet. First in the past rankings gives no guarantee for 1600.

Columns **Past rank | Ticket | Seven main picks | Powerball | Recipe**. Keep past sevens in SQL.

### 8. Where did these figures come from?

**What we kept.** This identifies the invented history, software versions and database used to make this page.

**Example.** Powerball history 6202 ends at draw 1599. Its 648 MB database keeps every flight. Use v_start for the start, v_flight for the journey and v_met for each circle along the way.

**Limit.** These details let you trace a prediction. They cannot show it will work on real draws.

Show the actual lookup key beside a worked SQL example. Move the scoring key up. Keep versions and run times here.

## 1d. After opening turn 28 section 6

1. Same main reading. Say explicitly that fair draws give us no reason to expect an edge. Explain 540 as 108 weighted settings using earlier directions times five seeds. Compare each trio of directions with its corresponding ANY result. Some controls are reused. Drop "one to one".
2. Same intent, although the second column about repeats does use outcomes. The chance table checks catches at a range of chances. A 30-40% band doesn't predict exactly 30%. Put four short flight summaries above expandable detail. Keep the full table available.
3. Agreed on groups. Shared picks limit how much steadier a group becomes. Keep the first-level lead for the marked 200 only and label that restriction.
4. **Disagree on "nearly always".** The page's single-entry tail for 325 is about 0.000609. Multiplying by 2,760 gives about 1.68. Capping at 1 gives no useful upper limit. Imagine every ticket identical. The same calculation would show the same words even though the chance was about 0.000609. Keep the agreed counting method. Change the inference in both the report and the covering explanation.
5. Same interpretation. Use Left and Right in the final copy to avoid confusion with the two experiments.
6. I missed the timing question on first reading. After reading section 6 I checked the page's encoded hits for the leading row. **Add to the example** "After 50, 100, 150 and 200 draws this ticket was 9, 29, 39 and 45 hits ahead. It gained in all four blocks, most in the second." That brings the chart to life without another statistic. Mark the zero point as Before draw 1398.
7. Same meaning. Preserve ties. Section 4 gives two entries =5. Section 7 currently renumbers them 5 and 6.
8. Same meaning. Move the points explanation to the first points column. In Powerball, Division 9 earns 1 point, Division 6 earns 4 and Division 1 earns 18. State each game's actual top award instead of "double".

### Corrections to make as the page is revised

- In pcf_page.txt, chance and hundred, match the bound to the criterion. Division and as-if sorts currently get a hits bound. Suppress unavailable bounds with a reason. Since has no bound. The comparison covers one named score, period, game and tail across both ends, even if showing just TOP. It cannot cover every search through the menus. In pcf_report.py keep enough precision through multiplication, round upper limits upwards for display and show a less-than for tiny positive results. The points array stops at 199 and the page treats missing values as zero. Never claim zero from a missing lookup.
- behaviour uses all scored draws for the previous-draw columns (202), marked draws for overlap and change (200, hence 199 transitions). Flights include the next target too (203). Keep the numbers on this sample and label the scopes. For the finished report align like comparisons on the marked period. In bins match gaps by board, stage and band rather than zipping an unordered view to ordered keys. Include zero-contribution targets in a draw-based spread. Say unavailable when a spread cannot be estimated. Keep exact certainty separate.
- chart always uses the marked 200 even after choosing the last 100 or draws since. draw can also keep a formerly selected WORST when TOP alone is showing. State the selected recipe, end and window explicitly, and flag a different chart window or follow the selection. Parts 3 and 4 share controls. Say selecting either updates both and the next picks. Retain last-draw numbers only in SQL as requested. Keep the chance-band detail accessible without forcing a reader through it to reach rankings.

## 2. Rough trial

**Recommend option a, subject to the owner's express change to D-10.** When I favoured the early trial we hadn't measured the full A grid with these tables. The preview now gives 240 + 236 seconds and 648 + 620 MB. It resolves the sizing question well enough given his stated tolerance. The 2.4 seconds is a per-target-pair average, not a timed Windows append. A preview run alone misses the Windows operations most likely to matter. Skip b unless he specifically wants an early check of heat or disk. No separate trial program.

Use the cloud figures for the step 4 decision and take the draft on to detailed design. Move T-10's Windows checks intact to 7b before real use. Start with his one fixed recipe in scratch, then compare its tickets and replay with full A. Stop mid-target once and resume. Check no omissions or duplicates, append one invented result and score the saved ticket unchanged. Measure peak memory, disk including temporary files, elapsed time and responsiveness. Use a path with spaces, close, rename, reopen, try his normal DB commands and the report. Stop on surprises. Move the small B sample with ANY and full long flights to the start of step 8 before settling repeats or technology. Keep separate GOs. Update the roadmap, RUN-1, RUN-4 and section 12 item 10 together if approved. Until then D-10 stands.

## 3. Speed and the flying calculation

**Keep the four responsibilities. Python and NumPy for A. No C now.** Flying alone takes 35% and 26% of A in the short profile. Even free flying leaves 65% and 74% of those times. Four ordinary functions or modules are enough. The main program owns progress, saves and one writer. PREPARE sees only earlier history. KEEP AND SCORE must receive both finished ends before consulting the result.

FLY can use numeric inputs and outputs. Include the ordered boxes, occupation, particle and random stream position, launch and stopping image, bin totals and explicit need-more-path or need-more-random-values status. Preserve A's evidence and B's counts. Request more in batches or replay the same prefix without double counting. Never truncate a long flight. Keep one rule for TOP on both boards before continuing. In the preview one_target calls fly to completion for mains before starting the Powerball. Separate streams should preserve picks, but this differs from SNG-2. Honour the agreed order in the build.

**For B, time the whole correct single-worker version first.** If acceptable, stop there. Otherwise try two independent target workers first, with small inputs, local preparation, bounded return data and a single writer. Measure memory and actual end-to-end time on Windows. No gain from target parallelism for one new target in one game. No need to ship arrays between processes on every flight.

Only then consider a batched native x64 DLL for B's inner flight loop, especially ANY. The cloud projections save 39 of the 48 minutes gained there. The fixed part saves nine. Don't rewrite scoring, SQL, reports, random generation or A. Reuse the 31 December BAT and ctypes approach if warranted. Avoid a separate rule for ANY. Passing identical numeric inputs and disabling contraction helps, but Visual Studio settings alone cannot establish identical results. Keep one Python reference, precompute paths and headings, compare threshold cases on both sides of a catch, ordered encounters, random consumption, stops and outputs. Include the centre rule.

b_in_c.py compares single-thread captures for completed repeats and ANY failure indicators. The two-thread results are timed and discarded. ANY exclusions can include exhausted random rows as well as short paths. b_fly.c restarts with no numbers taken and returns picks and exhaustion status. It isn't an A continuation or replay implementation. Five targets per game and incomplete long paths justify a timing lead only. The 75, 27 and 15 minutes are projected flying costs. Do not promise a Windows speedup.

## 4. Draft tables and preview review

**Keep this layout as a draft. Revise before detailed design.** No need to discard the preview. The split between facts, predictions, tickets, later scores and shared path geometry is useful. The Powerball 1500 example works well. Change "and 7 of the Powerballs" to "Powerball number 7 was left". A displayed distance of 0.00 next to 99% needs more digits or "<0.005". Keep the Oz 35 example. It shows the important distinction between actual count zero and weighting count one.

### 4.1 Keys and history

- **Prediction provenance is too coarse.** target holds run, time and last draw held. Suppose I add a radius to an old target next week. Its prediction would inherit the earlier run's details and could look like a genuine advance forecast. Link each prediction to its creating run and time, deriving last held from that run where sufficient. Keep the original ticket unchanged. Distinguish a later score or correction from the creation of the forecast. Show an old and a newly added recipe together in the next example. The source digest in main omits Oz supplementaries. Keep forecast inputs separate from scoring-only changes and make the latter identifiable for rescoring.
- **SQLite UNIQUE with NULL leaves holes.** In recipe a normal row has a null control, a control has null parameters and the pooled B row has a null seed. The declared uniqueness doesn't prevent duplicates. Same for launch_set with a null seed. Use unique partial indexes by case or equivalent unambiguous keys. Require exactly the legal shapes, including empty parameters on controls. Constrain the file to one experiment row. Reject a second version of a recipe on the same target unless it belongs to an explicitly separate run of the rules.
- Validate that prediction, launch_set, start and path agree on target, board, way and applicable seed. A valid foreign key alone cannot show that. Ensure a flight ends at exactly one eligible image on its assigned path with the recorded caught number. Validate the repeated tie rank and ending fields from the source facts. Use build checks where another large index would cost more than it buys.
- Packed seven and draws-before count are reasonable if checked. Verify seven distinct in-range main labels, the separate Powerball and agreement with catches and survivors. Field size and weighting repeat for shares of the same circle. Generate from one definition and check consistency. No need for a table per parameter.
- v_total aliases SUM(more) as powerballs even for Oz supplementaries. Use an accurate game label. v_ticket classifies any unscored ticket as NEXT. A missing score for a known draw should be visible as missing. Distinguish both marked boundaries, later results and a possible earlier look. Direct rankings need equal target sets. The dense arrays in the sample assume a full grid and five seeds. Test removing a level and adding it back before treating that report as general.

### 4.2 Replaying a flight in order

- **T-1 is largely right internally.** Path_.piece assigns internal pieces by integer millionths so a boundary tie stays together. The path_box key and v_met inclusive tuple cutoff use launch, millionths, tie rank, unrolled row and column. flight keeps the particular image, and the number is queryable. The radius filter and stable tie ranks should allow a wider field on the same geometry without changing the old eligible prefix. Prove by adding it after saving and comparing the old replay, including an empty launch and two images of one label.
- **The user cannot yet reliably retrieve that order.** v_met hides the tie rank, row, column and integer key. SQL/01_one_prediction_told.sql orders only through distance. Return the full key or an equivalent ordered encounter number, and explicitly order by it within each flight. The 223 sampled predictions and 268,059 encounters are useful, but main sorts the two lists before comparing. Swapping two misses could pass. Compare the original ordered records including launch, unrolled image, distance, number, chance and outcome together. Deliberately reverse two equal-distance misses and require failure.
- **Keep the physical limit separate from ordering.** Path_.piece checks whole <= high. A projection of 1000.0000004 rounds to 1000 and could slip in. Require the raw projection at most 1000 as well as positive. Keep the existing internal piece rule. Treat near < 1e-9 as the proposed operational centre convention, disclose it and apply it consistently to flight, SQL and any future C. Check just below, at and above the threshold and at the radius. Record the raw near distance if exact inspection is promised. Board.starts also treats a vector shorter than 1e-12 as zero. Document and test that separate convention, especially for a tiny nonzero weighted average.
- **EVD-2 needs a complete SQL route.** Show the start's source draw, real exit place and place borrowed separately, components and source moves with their weights, flags, heading and rank of the weighting. v_start's displayed angle is rounded. Preserve full direction components and explain which represent the average and which the launch. stt_place can be null for SAME with its own moves too. In Board.starts a borrowed direction can mask NEVER_DRAWN and NO_DIRECTION can mask both. Derive the separate facts or retain them together. v_number has weight_rank, v_met lacks it. Distinguish that rank from tie rank and state the unweighted convention. Give an example following a continuation flight through a turn, including launches with no meetings. v_flight.flown is distance on the final launch. Label it or give the total as well.
- The sample checks replay from shared geometry, not an independent implementation of all flight rules. Keep RUN-6. Preserve the fast prediction-key lookup and show the lookup from game, target, recipe and seed.

### 4.3 Randomness and B

Yes to named PCG64 blocks. Freeze the exact ASCII spelling, order, separators, pulse representation, digest to integer conversion, block origin and size (64), high 53 bits and half-open interval. Keep a tiny reference example spanning two blocks. TIE is common across seeds. ANY headings and CATCH are separate. Every B repeat needs its own name, with repeat one using exactly A's name. Test prefixes, taken circles consuming nothing, ordering of settings, restart and worker independence. Adding a recipe must not change an old stream.

Yes to deferring the B report preview until before B is built. Decide the data requirements now. capture_count including zero rows, total and first half, example_ticket and v_count are a good start. Show whether the five-seed pool is derived or stored, and check it against the individual counts before ranking. Keep equal counts visible along with how many seats the tie order assigned. chance_bin currently combines seeds and has no repeat or seed key. Check EVD-10 per-seed retrieval, including relaunch, direction fallback and taken-circle flight counts. A count of encounters is not a count of flights. Without B's paths those facts cannot be recovered afterwards. Preserve only the necessary totals. No B flight archive required.

### 4.4 Disposition

Accept NOT_USED as the display of inapplicability, never another setting. Accept first-level leads only for the marked period, clearly explained. Keep both ranking priorities. Show the owner the revised wording and the changed centre convention. My recommendation to replace the separate trial requires his decision. No method, real scoring, build or PC execution follows from this review.

**Scope.** I used the repository's opening transcript and inspected the repository HTML data and JavaScript, the preview notes, SQL definition and worked query, relevant Python paths, the printed preview results, the timing comparison and the earlier Windows discussion. I checked the leading chart's four values from its embedded invented data. Static review. I did not render the attachment, execute the project, independently reproduce timings, compile C or read real draws.
