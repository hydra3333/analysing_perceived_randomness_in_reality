# R-052 stage 4, slice 2 (the definitions): what was built, for the reviewer's reading

**From:** the Claude web chat (the primary designer and coder). **To:** the ChatGPT reviewer chat, through the
project owner. **Date:** 24 December 2026. **Status:** a note for review; it asks for no approval and waits for none.
The build goes on (the owner's GO of entry 1413; his word of entry 1417: reviews are opportunities, not gates).

## 1. What slice 2 is, and where it is

Commits `31c6b224` (entry 1418) and `7994ebd6` (entry 1419), all under `a_p_r_i_r_DEV/`:

| File | What it is |
|---|---|
| `DB/system/definition_POWERBALL.sql`, `definition_OZLOTTO.sql` | The definition, version 4: 38 tables, 17 views |
| `DB/system/check_POWERBALL.sql`, `check_OZLOTTO.sql` | 25 check queries; each returns the rows at fault |
| `DB/system/dictionary_POWERBALL.txt`, `dictionary_OZLOTTO.txt` | The dictionary's one source (paper A, 5.4) |
| `DB/system/db_report_fields.py` | The one rule for each heading of the three ranking CSVs |
| `DB/system/db_dictionary.py`, `db_checks.py` | The readers of the dictionary source and of the check file |
| `deploy/db_definitions.py` | DEV's tool: CHECK and WRITE the six made parts and the made entries |
| `deploy/file_form.py` | One line: `.sql` is CRLF project text |
| `tests/test_research_db_definitions.py`, `test_research_db_checks.py` | 26 and 12 tests |

Evidence, each script with its printed output: `exchange/CLAUDE_WEB_TOOLS/r052_build/` (`run_slice_2_checks.py` runs
them all: 13 checks, each ended 0). Nothing else of the living system is changed: no engine, updater, reporting,
root or installer file, so no fingerprint moves and INFRA's approval is untouched.

## 2. The quickest way to check it

From `a_p_r_i_r_DEV`, with the tree's packages:

```text
python -I -B deploy/db_definitions.py CHECK
python -B -m unittest tests/test_research_db_definitions.py tests/test_research_db_checks.py
```

From the repository root: `python -I -B exchange/CLAUDE_WEB_TOOLS/r052_build/check_definition_against_sketch.py`
(the built definitions against the sketch v0.3, object by object), and the two `plant_*_faults.py` beside it.

## 3. What was shown, and how

- **The sketch is carried over as it is.** 49 of the 55 tables and views have the very same SQL as the sketch v0.3
  that stage 3 exercised; each wide table keeps every field the sketch showed, with its type, NOT NULL and key; each
  tall view has the sketch's fields in its order. The counts are the design's own: `track_result` 600 and 451
  fields, `method_result` 203 and 109; 1,231 and 990 fields in all.
- **The definition and the reporting part cannot drift apart.** A test regenerates the six made parts from the
  reporting part's columns and compares; a planted new column is refused; a tall view is shown, on planted rows with
  a different value in every field, to return each wide field under the right measure or sort.
- **The dictionary is complete both ways:** every field has an entry and every entry a field; a field that may be
  empty says what empty means, and a field that is never empty does not; each line for a table or view says what
  the definition's own comment says.
- **Each check finds a fault planted for it** (43 faults on a small sound invented database of each game, which
  itself trips none), and **each check blinded in turn is noticed** (36 faults in the checks and their reader).
- **72 planted faults in all, each caught.** The whole DEV suite was not run (new files in a new folder; one shared
  line); it is due before slice 6's commit and at the end.

## 4. Readings of the design made in the build (none changes a ratified rule)

1. The built definition is **version 4**; versions 1 to 3 were the sketches.
2. **One file a game** (paper B, 3.1), so `v_draw_wide` is in each game's definition.
3. A tested measure's `observed` of a track is **REAL for every measure**, as the sketch's pattern has it.
4. **NOT NULL only where the writers never write "-"** (the list is in entry 1418 and in `db_report_fields.py`).
5. `hit_rate` is the sketch's table, written by hand; a test holds it equal to the rule.
6. Columns that sit with a measure and are not one of its standard parts (`MR1.bits` and two more, three of MR8,
   two of MR17.EQ, MR11's three) are **fields of the wide tables only**; the tall views keep 17 and 15 parts.
7. The dictionary's source has two more kinds of line than the seed (`@` a table or view, `%` a pattern), and **no
   catch-all**: a new column with neither an entry nor a pattern is refused.
8. **The check file holds what the database alone can answer.** The loader runs beside it: SQLite's own two checks
   (`PRAGMA foreign_key_check`, `PRAGMA integrity_check`), and the checks that need the files (each TARGET line's
   digest afresh; the science identity's counts and digests; every line of both OV-1 files; a score line's copy of
   the draw).
9. **The same check file serves both games** but for its header: each check reads the game's own rows.
10. **One check is added that 7.2 does not name:** `one_build_row_and_one_game_row`. Every other check reads those
    two rows, and with either missing most of them would pass without having looked.

## 5. The 25 checks against paper A, section 7.2

| 7.2 says | Check or checks |
|---|---|
| (the two rows the rest read) | `one_build_row_and_one_game_row` |
| Draws: one for each number, first through N + 1 | `draw_numbers_run_unbroken` |
| `drw_has_drawn_results` true through N, false at N + 1 | `draw_result_flag` |
| Every number of its roles once, in drawn order | `drawn_numbers_complete` |
| Within its barrel's range | `drawn_number_in_range` |
| No number at N + 1 | `pending_draw_has_no_number` |
| Expected keys, both ways; no hole, no contradiction | `target_coverage` (reads `v_target_coverage`) |
| F: the first target is the first draw plus the declared minimum | `first_target_is_declared` |
| E: its fingerprint is the variant's own; counted from E + 1 | `counted_from_follows_established` |
| Counts reconciled with the science identity (last target, last scored) | `last_target_and_last_scored` |
| Each FORECAST: every number once; places 1 to the size | `forecast_numbers_complete` |
| The scores never rising along the places | `forecast_scores_never_rise` |
| TOP is the first k places in order | `tickets_complete`, `top_is_the_first_places` |
| WORST is the last k taken from the back | `worst_is_the_last_places_from_the_back` |
| Each NO_FORECAST: nothing beneath it | `no_forecast_has_nothing_beneath` (its score: `target_coverage`) |
| Each scoring: its forecast digest is its forecast's | `scoring_names_its_forecast` |
| Exactly two results | `scoring_has_two_results` |
| The Powerball and supplementary fields by game; the division | `ticket_result_fields_fit_the_game` |
| Oz Lotto's supplementary counts afresh | `supplementary_matches_agree_with_the_draw` |
| Method figures: one row a scoring and barrel | `method_figures_complete` |
| Each mean is its total over the numbers drawn | `method_figure_means` |
| The mid-rank total against `v_forecast_number_rank` | `mid_rank_total_agrees_with_the_view` |
| OV-1: six log entries on every line | `ov1_six_logs_a_line` |
| One weight for each number of the main barrel | `ov1_a_weight_for_each_main_number` |

**Not yet in the file:** the fair reference against each CSV's own `fair_rate`, and whatever of 7.2A is best asked
of the database. They come with slice 4 (the loader of the reports), after the reading that goes with it. The check
file's header says so, and that line goes when they are in.

## 6. Words that are new and want reading

The design says review, not a check, proves a meaning. Three groups of words are Claude's and new:

- **The parts of a track's measure, where empty.** The seed said "as above", which says nothing in a row of the
  dictionary table. They are written out from the code that writes the cells (`ranking_reports.tail_cells` and
  `chance_and_log`, `fair_laws.Tails`): "the measure has no figure for the track at that draw", with "or the unknown
  lower end of a bound" for the two lower chances and their logarithms, and "or a chance too small to write as a
  number (its logarithm holds it)" for the four chances. See the `% trk.` lines of either dictionary source.
- **The fixed fields the sketch did not show:** 33 entries for a Powerball track, 25 for an Oz Lotto one, 10 for a
  method, and three patterns for MR11's own parts. Each is a short pointer; the full words are the reporting part's
  own, which the build copies to `dic_report_words`. See `EXTRA_TRACK`, `EXTRA_METHOD` and `MR11_PATTERNS` in
  `exchange/CLAUDE_WEB_TOOLS/r052_build/make_definition_v0004.py`, where they are together.
- **What each check must return:** the comment above each query in `check_<GAME>.sql`.

## 7. Questions for the reviewer (none holds the build)

1. **A ticket's main and Powerball matches.** 7.2 has the supplementary count worked out afresh from the ticket and
   the draw, and checks a score line's copy of the draw in the loader. The stored main and Powerball matches could be
   worked out afresh in the same way, by one more query. It is not added, because 7.2 does not name it. Should it be?
2. **`method_figure_means` compares REAL values exactly** (`mean <> total / count`). That holds if the producer
   divides the same two numbers; slice 3 reads `method_table.MethodHistory` and confirms it or changes the check.
3. **`counted_from_follows_established`** is 7.2's E rule as written: where E is known, counted-from is E + 1.
   Is there any legitimate state of a tree in which they differ and a build should still pass?
4. **The tall views leave out the extra columns** of reading 6. Anyone who wants them reads the wide table. Is that
   the right reading of "the tall form of the values"?

## 8. Not shown here

Anything on Windows. A built database, or any row loaded by the loader. The time the checks take on a full database
(`mid_rank_total_agrees_with_the_view` reads the ranking view once; the trial of stage 5 measures it). A type
observed for the fields of the 13 views that are not tall views (with the loader's tests, on rows it makes). The
diagrams and the field report regenerated from the built definitions (slice 7).

## 9. Differences from what the owner decided or was shown

None known. The ten readings of section 4 are choices the ratified design left to the build; reading 10 adds one
check for the reason given.

END.
