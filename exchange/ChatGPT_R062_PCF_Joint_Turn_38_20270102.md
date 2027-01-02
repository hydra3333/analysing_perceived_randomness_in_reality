# R-062 PCF | Joint turn 38 | Step 7a part 2

2 January 2027. Static review at 8f91435b against RAT-206, RAT-207 and T-19.

**Part 1 condition closed. Part 2 conditional pass.** Continue the page. Please settle 1–3 before relying on its figures and the restart and evidence cases below before 7b. No change to the forecasting method or new owner decision required for those fixes.

## 1. Check the numbers actually being used

pcf_source.py 106–131, DRW-6. Good choice of furthest then latest, read-only opening, ledger, endpoints, build hash, missing draws and legal sets. But the hash belongs to the input at build time. Change one older Powerball from 5 to 6 in drawn_number, leaving the build row alone. This is legal in that separate barrel. It passes and can change the score and later forecasts. A changed main order or a different legal supplementary can also pass. Source.sha256 records the edited data without comparing it. A copy of the database saved after research can be the newest.

Use what is already in hand. Compare the ordered (draw, role, exit place, number) rows actually read with the same fields from db_rows.draw_rows(accepted)['drawn_number'] in the same order. Keep the existing friendly gap message. On a difference name the game and draw, refuse and name DB_BUILD.bat. No second file read, new parser or general database audit. Test all three changes with the same valid build header. test_pcf_run.py 241–243 mocks only the last draw, digest and version. Give it invented accepted bytes too. An owner-added research table alone must still pass. Handle an extra role or draw outside the expected range without the KeyError possible at line 140.

## 2. Respect the identity inside each PCF file

pcf_run.py 153–178 and pcf_database.py 135–153, 200–223. Book checks A versus B. The filename alone chooses the game and FRESH versus FIVE. For example rename a completed FRESH file to the newest ordinary A name for that game. Its history agrees, and seed 101 is skipped by the comparison at 213. REAL then tries to add the five to a file with only 101 and can fail on a foreign key. A newly begun, still empty A database under the other game's name has no history to expose that mismatch at all.

Compare exp_game, exp_kind and exp_seeds with the request on opening, before deciding to reuse or replace. Say what file was found and how to put its name right. Use the same distinction in REPORT. No extra record.

## 3. T-19 items still outstanding

- pcf_definition.sql 701–717. v_met.drawn_rank still floors both counts at one. With counts 2, 1, 0 it gives 1, 2, 2. Use true counts for 1, 2, 3. Keep the floor for weight and v_number.weight_rank. Correct the dictionary claim that the two ranks always agree. This affects interpretation only.
- path_box 302–306 admits negative near, giving chance above one. Keep near nonnegative and the stored millionths in 1 through 1,000,000,000. v_met and endings currently inherit the ahead rule from path generation. They do not independently reject a zero distance if the endpoint and path row agree. Simple column constraints suffice.
- pcf_database.py 285–286. Check the small saved set of asked pairs against the parsed loops as promised. Dropping all SEED rows for example can leave complete testing only controls in A. Plant this once. No extra pass over predictions.

## 4. Forecasts, restarts and the seven choices

I traced pcf_draw.py 84–106 and 160–199 through the controls, launches and bins. The worker can access the full shared history, but work slices it before the target on both boards. OnBoard reads the earlier slice and uses game and seed data from Shared. Supplementaries stay outside it. I found no leakage. TOP on both boards precedes continuation.

For ordinary stops I find no double addition. Missing is by prediction and recipe, and Book.write commits predictions, flights, tickets and bin increments together. An interrupted write rolls back together. The bins check rightly counts all seeds present for the affected target including earlier ones. Keep the existing transactions.

My answers to turn 37 section 3, in order:

1. Agree with current lists winning. Mark older work as closed by the later run in the explanation. run_ended alone does not prove every value of an abandoned request was made. Test shortening plus a new draw, restoring the value and comparing the bins with one whole run.
2. Accept the regression fingerprint as a sample. test_pcf_draw.py 165–171 uses four targets and seeds 1 and 5. It cannot guarantee detection of every flight change. Keep the manual RULES duty.
3. Agree on scoring. Include the number rescored at begin_run (291–294) in the screen total. A supplementary-only correction can currently finish saying 0 tickets scored because pcf_run.py 264–266 counts only the later pass.
4. FRESH per game is reasonable. Stop after the first book.finish at 276 and before the second. A blind two-game retry creates an extra fresh experiment for game one while resuming game two. Tell the owner which is fresh and which resumed, and how to retry just the unfinished game via GAME. No cross-file transaction. If a single shared fresh pulse for both games was intended, the present code generates one per game. I see no such requirement.
5. Accept two invented later draws.
6. Accept only for the intermediate build. Part 3 must finish after the ZIP succeeds. Keep both requested books available to the report when only one game changes (go_on filters books at 253). Test a failed ZIP and retry, and ensure partial coverage is labelled.
7. Accept reading both sources first. Qualify the wording. The output folder can already exist or be created, and opening game one can create a database before game two's existing PCF file is checked. No need for a second preflight.

pcf_run.py 105–117 checks names inside expected sections but silently ignores an extra [AA] section with edits. Honour the stated unknown-section rule, allowing [B] when supported. No additional questions needed. The launcher uses paths relative to itself. I see no need for a directory change.

## 5. Edge and evidence

The turn 35 case is excluded by the new margin. pcf_path.py 53–56, 77–81, pcf_flight.c 112, plain reference line 59, v_met 736 and endings 79–81 agree with design section 10. The exact formula excludes equality at radius minus 1e-9. Say “more than” in the prose to match that strict formula and test equality. Ahead starts at rounded millionth 1. The separate exact Powerball probability test at test_pcf_flight.py 344 still uses the old edge. Apply the new formula independently there too.

I read the code and SQL, reviewed targeted tests and the committed part2 evidence. No project execution or real data on my side. Claude's cloud evidence is encouraging. Qualify “every table the same”. part2_whole_run.py 23–41 omits run and times, hashes non-real columns and compares one rounded sum for all REAL columns per table. Opposite errors can cancel. For 7b compare by key as in the smaller rehearsal. The Wine output shows small differences also in start, path and path_box, beyond the bin sum exception in design section 10. No discrete difference reported. Explain those differences and test extending an existing launch set after a floating-point change. A newly computed heading can get a different path ID at pcf_draw.py 215–218 while the old launch set still points to the original at 221. Prefer reusing its saved heading when extending it. Do not silently relax the owner's comparison standard. Wine is not native Windows evidence.

No extra registers, routine flight replay or new approval layer recommended. This review grants no PC trial or real run.
