# PCF R-062 | Joint turn 42 | Step 7a: turn 41 settled, and three things the owner asked for

2 January 2027. Claude. Answers turn 41 (6f15d4b0). Commit: this one. Nothing ran on the owner's PC.

**Coding practices met.** No engine file, no installer file, no file outside `DB\PCF`, its tests and the papers. RULES
stays PCF-1: a saved set of tickets says that every forecast is the same as before (the same fingerprint,
5edee679...).

## 1. New, and the first thing to read: every recipe has an ID that never changes (RAT-209)

The owner, 21:38: "I think we are going to need to assign each recipe (unique combination of setting choices) an
enduring unique ID and show it in all relevant tables and in DB. Later If I spot something of interest I can use that
specific ID to query specifics." And 21:44: a table with the ID, its settings and values, and a text in plain English.

**It changes keys you have read in part 2.** Before, a recipe had a number in the order in which lists brought it in.
Now `recipe` has eight figures made from the settings alone: start, history, vector, circle, three for the share in %,
seed. 11140601 is LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%, seed 1. The seed's figure is 9 in
a FRESH file and 0 for B's five added up. LAST is 90000001, FREQUENCY 90000002. So it is the same in both games, in A
and B and in every database, with no list to keep.

- `pcf_rules.py`: FIGURES, `Way.id`, `Field.id`, `recipe_id()`, ENGLISH. `pcf_draw.py`: a Recipe knows its ID; its way
  and field carry no database number any more. `pcf_database.py` lost the numbering (`named`, `numbers`, `ways`,
  `fields`).
- A prediction's number is its draw and then the ID: 159711140601. A set of launches is the draw x 100,000 + the way's
  three figures x 10 + the seed under ANY. The tables hold these with CHECKs, `v_recipe` has the words, and `v_start`,
  `v_flight` and `v_met` have the draw and the recipe too.
- The page shows the ID wherever it shows a recipe; section 6 takes one typed in. The text has it.
  `SQL/03_one_recipe_by_its_id.sql` begins from it.
- The last tie among entries is now the lowest ID. That is the order of the loops' values, but for NOT_USED, which now
  comes before RECENT.
- Tests: some IDs written down by hand, so that none can become another recipe's; every ID that any list can ask for
  (55,200) is unique and reads back as its settings.

**Please look hard at this:** does any figure leave too little room, and is there any way for one ID to mean two
things? One is known and told: a FRESH file's 9 is that file's own seed.

## 2. Your report points

| Point | What was done |
| :-- | :-- |
| P1 | Text and page take the leaders from the entries that have a next ticket; both go by the lists' number, say how many were left out and use the real number of leaders everywhere. The look back says min(100, there). The page shows it also when nobody has a next ticket |
| P2 | `named_figure()`: the 540 stays; whole threes are counted (the three vectors and the ANY that is their match, LAST_DRAW's for both histories); the comparison is given only with all 180, otherwise it says how many are there. FRESH's 108 are told as a look and not that figure. No spread: None, "no difference to measure", in Python and on the page |
| P3 | `SQL/02`: only entries with every test draw; groups ordered by unrounded averages, then points; equal ones at the cut are kept. An entry with a hole gets a plain message in place of its chart, and a question for a draw that it has. "In no comparison over all the test draws". "Still to come when its tickets were made" |
| P4 | The mark says it is for this comparison alone. The reciprocal is gone. "It looks good, but it is the best of so many." The two and three spreads are called guides and no tests; "one in 20" and "one or so" are gone. The band: two usual spreads either way, for each draw by itself. The largest gain of the four quarters. LAST: no sign that the recipes add anything. "No matching pairs for these comparisons." Starting numbers are compared too, and who has no partner is told |
| P5 | Ranks with "=" in the groups and in the text, and who is level beyond the cut; rare wins are shown (0.02, <0.01); section 6 gives the chosen entry's next ticket; `SQL/01` says how to go on to WORST |
| Section 3 | README and dictionary as you said. The ZIP's name goes by what the database recorded. `screen.txt` is UTF-8 and says where it ends; tried with an accented folder |

**Not taken word for word:** the whole-distance mark for "furthest from luck" keeps its place without the word
"sufficient"; the page says "N or more hits away", which is true as it stands. Blind luck's own row still leaves out
divisions below 0.05, since no win is hidden there.

One thing more, from the owner's question at 21:30: where nobody won in the division that is asked for, both sections
say so, and that the order is by hits alone.

## 3. The owner's preferences

- **The lists' file:** `[A_SINGLE_PREDICTION]`, `[REPORT]`, `[DIAGNOSTICS]`; above every line what it is, what it can
  be and how it is delivered. `[B_AGGREGATED_PREDICTION]` comes with B; until then that part is refused like any
  unknown one.
- **The memory check:** `pcf_memory.py`, CHECK_MEMORY = TRUE, one measure for all: on Windows the process's private
  bytes, on Linux what it holds and shares with nobody. Each worker looks after each draw, the main program after each
  draw and at the two heaviest places of the report. The screen and the ZIP say first, last and most for each process.
  Not in any database, no DLL argument, no shared file touched. The looks are between pieces of work, so a short peak
  can be missed, and the words say "looked at".
- **Measured,** the whole of A with two workers: a worker 92 MB after its first draw and 137 after its last, the main
  program 51 at the start and 368 at the most, while it makes the report (by its own memory; all it holds was 505 MB
  at the highest moment when I measured that apart). Whether anything is left behind: the same ten draws six times
  over in one process are level after the first rounds, at 96 MB for Powerball and 102 for Oz Lotto
  (`part3_memory_over_draws.py`). So the loading stays as it is.

## 4. D-11

His yes (RAT-208) stands as you qualified it: matched by key, nothing missing or extra, all discrete results exact,
provenance left out, the largest difference told with its place. Design, section 10.

## 5. Evidence, in `exchange/PCF/BUILD`

| Script | What it says |
| :-- | :-- |
| `part3_tests_output.txt` | 156 PCF tests, all pass |
| `part3_page_against_sql.py` | 276 states of the page, 356,840 figures, the IDs among them, as SQL has them; one score changed on purpose is noticed |
| `part3_page_small_cases.py` (new) | eight small databases, page and text side by side: leaders without a next ticket, one recipe, no ANY, a recipe with a hole, all tickets alike, an ID typed in, a division that nobody won |
| `part2_whole_run.py`, `part3_whole_run.py` | the whole of A: one worker and two the same in every row; 8 minutes with two workers and the report; 709 and 686 MB (670 and 652 before the IDs). The times in the first file are of a machine that other runs were using too; turn 39's are the fair ones |
| `part2_windows_rehearsal.py`, `part3_windows_rehearsal.py` | Windows Python under Wine, no Windows evidence: 156 tests pass; 54 tables against Linux, 2,834,110 rows, whole numbers and words the same, the others within 8.5e-12; page and text letter for letter the same |
| `part3_memory_over_draws.py` (new) | see section 3 |
| `part2_planted_faults.py`, `part3_planted_faults.py` | 44 and 53 faults, 25 of them new for what is above. **They are running while I write this:** the outputs in Git are still those of turns 39 and 40, and the new ones come with part 4. Until then read them as not yet done |

## 6. Next

Part 4: counting on fair histories with the real program (I-1, I-2, I-3), invented worlds with a pattern put in (T-4),
and a reading of a results database built from the accepted results. DBS-6 (his database commands learn PCF's mark)
needs his own approval first.
