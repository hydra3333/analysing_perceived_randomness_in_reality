# R-052 stage 3, paper A: the data model and the loader (v0.3, for the focused recheck)

The Claude web chat, 23 December 2026, 03:55. Written on Fable 5.2. For the reviewer's focused recheck, then the
project owner's ratification. **A design proposal: nothing here is built, installed or run in any tree, and no name
is settled.** Paper B is `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_3_20261223.md`; the two are
reviewed and ratified together. **v0.3 replaces v0.2,** built from it by named replacements.

**What changed from v0.2: the reviewer's joint review** (`d5dec404`, CONDITIONAL PASS, B1 to B8), answered finding
by finding in `exchange/Claude_R052_Stage_3_Response_To_Joint_Review_20261223.md`, **and the owner's decisions since**
(entries 1384, 1386, 1388). In this paper:
- **section 6 and choice 4's wording** (B1): the supplementary numbers are for inspection, prizes and pattern
  research, as RAT-192 says; "inspection only" was Claude's error;
- **the model, v0.2 of the sketch** (B1, B2, B4, B6): 38 tables and 8 views; five new tables; fields added; two
  faults found by running it and put right (section 11);
- **section 4.1** (B4): the diagrams and keys are generated, in their own document;
- **section 5** (B1, B4): a coverage-to-field crosswalk; every field's meaning, origin and source; the measure
  parts defined once; the report headings listed exactly;
- **section 7** (B2, B3): coverage section 6 cited as the authority; the roster first; the rule for a ranking CSV
  (7.2A), with expected keys derived independently; WORST's order; the BOTH case;
- **section 7.4** (B5) and **section 8** (B6): the five comparisons and what they may claim; his work in the file;
- **section 10** (N3): the 3900X PROD since `Run_Reports.bat ALL`;
- **one choice added for the owner, F1** (section 2); **the other sections are as in v0.2.**

**With it:**
- `exchange/Claude_R052_Stage_3_DMD_v0_2_20261223.md`: the diagrams, references and keys, generated;
- `exchange/Claude_R052_Stage_3_Field_Report_v0_2_20261223.md`: the field report, generated;
- under `exchange/CLAUDE_WEB_TOOLS/r052/`: `model_sketch_v0_2.sql`; `dictionary_seed_v0_2.py`;
  `sketch_reader_v0_2.py`; `check_model_sketch_v0_2.py`, `list_report_headings.py` and `check_single_database.py`,
  each with its output; `make_dmd.py` and `make_field_report_v0_2.py`. The v0.1 files stay, superseded.

**Basis:** the owner's decisions (RAT-192, entries 1367 to 1373), the coverage list v0.5, R-052-DMD (`556091f1`), the
reviewer's position v0.4 with A-1 to A-7, the owner's `doc/draft_data_model_thoughts`, his settings (the notes' section
3A), and the two counts (entries 1377 and 1378). A static reading of `a_p_r_i_r_DEV` at `d59029c4` for the form of
every source record. No result file was read.

## 1. In one page

- **One database file for each game, with everything in it** (his decisions): the project's data, and whatever
  research tables, views and indexes he makes there. Built whole by a loader, never patched.
- **38 tables in seven groups,** mostly in third normal form: the build and the game; the accepted results; the
  variants; forecasts and what became of them; the ranking reports; the two OV-1 series; tracing and a dictionary.
- **The owner's central row is there twice, as he described it:** `ticket_result`, one row for each draw, variant
  and type (TOP or WORST) with that ticket's matches and division; and `track_result`, one row for each draw, variant
  and type with every reported measure and ranking through that draw.
- **Every forecast is kept to the number:** each number's score and frozen place, and both tickets in order.
- **`drw_has_drawn_results`** is a stored field of the draw record, set by the loader (his requirement).
- **The loader** checks the tree's evidence first, builds a new file, and checks the finished database. Each build
  is a new file named by game, last draw and the time of the build; no build ever overwrites or removes a
  database, so his research stays with the data it was made from. A build that fails leaves no database.
- **His work can be saved and carried forward:** the schema, any table, the whole database, or his own objects
  alone as an SQL file that loads into a newer build.
- **Shown by execution on invented rows:** the sketch is valid STRICT SQL; its keys refuse what they should, each
  for its own cause; the coverage view tells seven states apart, holes and contradictions among them; a table
  of 616 fields and a view of 38 parts work (the real widths, v0.1's run).
- **Every field has a stated meaning, origin and source** (378 of them), and the diagrams, keys and field report
  are generated from the SQL, so they cannot differ from it.

## 2. What the owner is asked to weigh (each with a recommendation)

| # | The question | Recommended |
|---|---|---|
| D1 | What identifies a variant in every table? | Its text identity, such as `E_002/RECUR_MEAN_ALL_V1` |
| D2 | How are a track's measures stored? | One wide row for each draw, variant and type, with a tall view |
| D3 | How are a draw's numbers stored? | One row for each number drawn, with a view of a draw on one line |
| D4 | The naming pattern | Section 3, as a starting point |
| D5 | How are exact fractions kept? | The exact text `p/q` beside an ordinary number |
| D6 | Is the time of a build stored? | Only as the build's stamp, the same text as in the file's name |
| D7 | Where do his own research tables live? | **Decided by the owner:** in the game's own database |
| D8 | A score line repeats the draw's numbers | Checked against the results, and stored once |
| D9 | Where does the field report come from? | A dictionary table inside the database |
| F1 | One ranking CSV is absent, stale or faulty | Leave that one out, say why, load everything else |

**The alternative to each, and why it is not recommended:**

1. **D1:** a number given to each variant at each build. Smaller, but it changes whenever the roster changes, so
   research carried from one build to the next would point at the wrong variants. The text identity is the same
   in every build and every tree.
2. **D2:** one stored row for each measure. Awkward for his usual question (the values for a method and draw), and
   the tall view gives that form anyway. Section 4.6 says what the trial must confirm, and the fallback.
3. **D3:** seven or eight columns in the draw record, as his draft had it. Harder to join to forecasts and to study
   the numbers themselves, and empty at the pending draw. The view gives his one-line form.
4. **D4:** any pattern he prefers. A change of pattern is one find-and-replace before the build, and costs little
   until stage 4 begins.
5. **D5:** the number alone. It loses an exactness the reviewed code has, and saves almost nothing.
6. **D6:** no stamp inside the database. Then a file he renames or copies no longer says which build it is, and
   two builds through the same draw cannot be told apart from inside. The stamp identifies a build; nothing is
   ordered, windowed or charted by it, and the draw number stays the only time axis.
7. **D7:** no longer a question. v0.1 recommended a separate research database attached to the checked one; the
   owner chose one database with everything in it (entry 1381). Section 8.
8. **D8:** the numbers stored with every score line, 106 times a draw, all equal by the build's own check.
9. **D9:** a document kept by hand, which can drift from the database it describes.
10. **F1 (new):** stop the whole build for one bad report. He chose already (choice 7) that a report-only
    failure does not stop a game's science; this is the same choice for one file. It is not the rule for a
    heading the definition does not know, or for any failure of the science: those always stop the build (7.2A).

**The reviewer's recommendations (its review, section 3):** yes to each of D1 to D6, D8 and D9 as recommended
here, with D7 settled by the owner. It adds, and this paper takes in: keep the fingerprint beside the identity
(D1); every sort kept apart (D2); one complete one-line view and no second stored copy (D3); all view fields
prefixed, names compared without regard to case (D4); exactness never made up from a CSV's decimals (D5); the
sorted projection of a score's numbers kept available (D8); the structure generated and the meanings kept once
(D9).

## 3. Names (a proposal; nothing is settled)

- **Tables:** lower case, singular, in full words: `draw`, `forecast`, `ticket_result`.
- **Acronyms:** three letters, each used once (checked by the script): `drw`, `fct`, `tkr`. Every field begins with
  its table's acronym and an underscore (position v0.4, R1 A2).
- **A field that refers to another table** carries that table's field name after its own acronym:
  `fct_drw_number` refers to `drw_number`. A second reference to the same table says its role:
  `var_first_target_drw_number`, `var_last_scored_drw_number`.
- **A measure's fields** keep the reports' own name, with `.` and `-` written `_`: the CSV's `MR7.MAIN.Z_low` is
  `trk_MR7_MAIN_Z_low`. No two names collide after that change, in either game (checked against the committed
  column lists: 615 and 466 track fields, 216 and 122 method fields).
- **Rankings, by the owner's pattern** (the acronym, `_RANKING_`, the thing): the CSV's `MR7.MAIN.Z.rank` is
  `trk_RANKING_MR7_MAIN_Z`. The thing is the full sort, so that MR7.MAIN's three rankings (Z, RATE, RAW) stay apart
  and a sort such as MR1-T keeps its own name (the reviewer's point). A sort's tags: `trk_RANKTAGS_MR7_MAIN_Z`.
- **Views:** `v_` and a name; every field of a view carries the view's own acronym (`vtc_` for
  `v_target_coverage`). The check holds this for views as for tables.
- **Every report field follows its heading by rule,** with three exceptions that are keys (`line`, `readout` and
  `draw` become the variant, the type and the draw) and the file's own facts, which go once to the ranking's
  header table. `list_report_headings_output.txt` lists every heading of the three kinds of CSV for both games,
  from the reporting part's own column lists, with the field each becomes: 615, 216 and 32 headings for
  Powerball, 466, 122 and 32 for Oz Lotto; none repeated; no two fields the same when compared without regard to
  case (SQLite does not distinguish case in names).
- **Kept beside every name:** the exact source heading, in the dictionary (section 5.3).

## 4. The model

### 4.1 The diagrams, references and keys (R-052-DMD): generated, in their own document

**`exchange/Claude_R052_Stage_3_DMD_v0_2_20261223.md`,** made by `make_dmd.py` from what SQLite itself reports of the
sketch. v0.2 drew the diagrams by hand; the reviewer found a missing key field, a wrong minimum and a lost second
reference (B4). Generated, they cannot differ from the SQL. It holds:

1. **a Crow's Foot diagram (Mermaid) for each of the seven groups,** every table present, with every field of its
   primary key, of a reference and of another unique key, marked PK, FK and UK in the table's own order;
2. **all 38 enforced references, numbered,** each with both ends field by field in sequence, the minimum and
   maximum at each end as SQL enforces them, and whether it is identifying;
3. **apart from those, the cardinality the loader checks** (exactly two results for a score; exactly six log
   entries on a line; one figure for each barrel): SQL cannot state these, so they are not drawn;
4. **every unique key of every table,** fields in order;
5. **the joins that are real and not enforced,** with the reason for each;
6. **the supplied views:** what each reads, as a diagram, and each one's logical key.

- A diagram's line is labelled with its reference's number, since both ends written in full do not fit a line;
  the list beside it has both ends exactly.
- **No rendering is claimed.** GitHub draws the Mermaid text when the file is opened there.
- **The one place a retired variant's name can appear** in a database is an old OV-1 cohort (`ov1_member`), kept
  whole by the owner's express exception; that is why it is no foreign key.

### 4.2 What one row means, and where it comes from

Origins are those of the coverage list: IN (copied), CALC (worked out at the build by reviewed code), LOADER (set by
the loader itself).

| Table (acronym) | One row is | Key |
|---|---|---|
| `build` (bld) | this database's build; one row only | `bld_id` |
| `game` (gam) | the game; one row only | `gam_id` |
| `barrel` (bar) | a barrel that is drawn from | `bar_id` |
| `main_hit_chance` (mhc) | a count of main hits, with its chance | `mhc_hits` |
| `division` (dvn) | a prize division | `dvn_number` |
| `measure` (mea) | a measure of the reports | `mea_id` |
| `sort` (srt) | a ranking of a measure | `srt_id` |
| `event` (evt) | a kind of success (MR16) | `evt_id` |
| `results_version` (rsv) | a line of the results ledger | `rsv_version` |
| `draw` (drw) | a draw, from the first through N + 1 | `drw_number` |
| `drawn_number` (dnm) | a number drawn at a draw | draw, role, position |
| `variant` (var) | an active variant of this game | `var_identity` |
| `variant_game` (vgm) | a game a variant's declaration supports, with its minimum | variant, game |
| `forecast` (fct) | a TARGET line | draw, variant |
| `forecast_number` (fnm) | a number of a barrel in a FORECAST | draw, variant, barrel, number |
| `ticket_number` (tkn) | a number of a TOP or WORST ticket | draw, variant, barrel, type, position |
| `scoring` (scg) | a SCORE line | draw, variant |
| `ticket_result` (tkr) | a scored ticket | draw, variant, type |
| `method_draw_figure` (mdf) | a variant's figures at a scored draw, for a barrel | draw, variant, barrel |
| `report_inventory` (rin) | what the tree's report inventory says; one row, or none | `rin_id` |
| `report_setting` (rst) | a report setting in force now: context only | `rst_name` |
| `report_endpoint` (rep) | a draw that could have ranking reports | draw |
| `report_coverage` (rcv) | such a draw and a kind of CSV, whatever was kept | draw, kind |
| `track_ranking` (trr) | a track CSV's own facts | draw |
| `track_result` (trk) | a track as reported through a draw | draw, variant, type |
| `method_ranking` (mtr) | a methods CSV's own facts | draw |
| `method_result` (mth) | a whole method as reported through a draw | draw, variant |
| `hit_rate` (hit) | a track's rate of an event through a draw | draw, variant, type, event |
| `ov1_series` (ovs) | an OV-1 series | `ovs_id` |
| `ov1_lambda` (ovd) | one of a series' six lambdas | series, index |
| `ov1_line` (ovl) | a draw of a series | series, draw |
| `ov1_log` (ovg) | a lambda's figures at a draw | series, draw, index |
| `ov1_weight` (ovw) | a number's weight at a draw | series, draw, number |
| `ov1_member` (ovm) | a member of a draw's cohort | series, draw, identity |
| `ov1_computed_in` (ovc) | an audit count by tree role | series, draw, role |
| `source_file` (sfl) | a file the build read | `sfl_path` |
| `dictionary` (dic) | a field of a table or view | table, field |
| `supplied_object` (sob) | an object the build made: all else in the file is the owner's | `sob_name` |

**Where each comes from:**

- **LOADER:** `build` (the markers of coverage 2.8); `source_file`; the flag in `draw`; `report_endpoint`'s draws and
  much of `report_coverage`; `supplied_object`, written last.
- **IN `REPORT_INVENTORY.json`, the report settings and `made_times.csv` (status only):** `report_inventory`,
  `report_setting`, and the held, pending and workbook-asked marks of `report_endpoint`.
- **IN `GAME_DEFINITIONS.json`:** `game`, `barrel`. **CALC by `fair_laws.laws_of_game`:** their fair values (MR11's
  among them), `main_hit_chance`, `division`.
- **CALC from the reports' own registry:** `measure`, `sort`; and `event` from `hit_rates.events_of`.
- **IN the results ledger and file:** `results_version` (no times); `draw`; `drawn_number` in recorded order.
- **IN `VARIANT.json`, the list headers, the science identity and `IN_PLACE_SINCE`:** `variant`, `variant_game`.
- **IN `forecasts.jsonl`:** `forecast`; `forecast_number` (the line's `scores` and `ranking`); `ticket_number` (its
  `top` and `worst`).
- **IN `scores.jsonl`:** `scoring`, `ticket_result`.
- **CALC by `method_table.MethodHistory`** (choice 6, by M-1): `method_draw_figure`.
- **IN the three kinds of ranking CSV:** `track_ranking` and `track_result` (`rank_<GAME>_d<draw>.csv`);
  `method_ranking` and `method_result` (`..._methods.csv`); `hit_rate` (`..._hit_rates.csv`).
- **IN the two series files:** the seven `ov1_` tables (header and lines).
- **Supplied with the definitions:** `dictionary`.

**"Draw" has two uses in the keys, kept apart in the words:** in `forecast` and `ticket_result` it is
the draw the forecast was for; in `track_result`, `method_result` and `hit_rate` it is the draw the report runs
through. The key is the same shape, the meaning differs, and the dictionary says so for each table.

### 4.3 Third normal form, and where the model departs from it on purpose

Each departure says what is repeated, why, which value is the authority, and how the build keeps them in step.

| # | The departure | Why |
|---|---|---|
| 1 | `drw_has_drawn_results` follows from N | The owner's requirement: a real field, not a view |
| 2 | In the wide tables, sigmas and Z follow from the logarithms | The reports' own values, loaded as written |
| 3 | `mdf_mean_mid_rank`, `mdf_mean_frozen_place` follow from totals | They are the figures the workbook shows |
| 4 | An `_exact` text beside its number | Exactness kept, and a number to compute with |
| 5 | Several words in one cell: tags, missing reasons | Kept as reported; splitting would be a new reading |
| 6 | `var_family` and `var_name` beside `var_identity` | He will filter by family |
| 7 | `fnm_frozen_place` beside the score | The stored order is the authority: ties are frozen |

The authority for each, and what keeps the copies in step:
1. The accepted results. The build fails on any difference (section 7.2).
2. The CSV. Nothing is recalculated, so there is nothing to keep in step; each cell is loaded as written.
3. The reviewed code's totals. The build checks each mean against its total and the count drawn.
4. The exact text. The number is made from it by the loader.
5. The CSV. The supplied views split tags where a question needs it.
6. The identity. A CHECK in the table holds the three together.
7. The line's `ranking`. The build checks that every number of the barrel appears once and the places run 1 to its
   size.

**Dependencies documented and deliberately not split (the reviewer's N1):**

- `var_identity` and (`var_family`, `var_name`) are both keys of `variant`; the second is enforced as UNIQUE.
- A frozen place is part of an alternate key of `forecast_number` (enforced); it does not follow from the score.
- For an approximate measure Z does not follow from the tail fields, which are empty by design.
- `hit_scored`, `hit_grid_tag` and `hit_low_n` are facts of the track and repeat on each of its events, as the CSV
  has them; the build checks they are the same on every event of a track at a draw.
- A drawn number's barrel follows from its role (a CHECK holds the Powerball's; both other roles use MAIN). A
  supplementary shares the main barrel's numbers and is never a main hit.
- A report's own facts (`tracks`, the yardsticks) are held once for each draw; the build checks that the file
  repeats them identically on every row.

**Two things running the SQL corrected (v0.2 of the sketch):** a CHECK that a loaded report is current and valid
passed when either was NULL, since SQL treats an unknown as not false; it now requires each to be 1. And a table
keyed by one whole number took an empty key and gave it a number; such tables are now WITHOUT ROWID, and refuse.

**Not departures, though they may look it:** a score line's own copy of the drawn numbers is checked and not stored
(D8); a report's population counts are stored once, in `track_ranking` and `method_ranking`, not on every row.

### 4.4 The fields that are easy to misread

- **Forecast score and ticket result.** `fnm_forecast_score` is the method's own score of a number, before the draw,
  in the method's own units; scores of different variants are not comparable. `tkr_main_matches` and `tkr_division`
  are what the ticket then did. The reports' Z and ranks are a third thing: a track's standing against luck.
- **Frozen place and mid-rank.** `fnm_frozen_place` is the number's place in the ranking as stored, ties broken once
  and frozen. A mid-rank gives tied numbers the middle of the places they share. MR5.FROZEN uses the first, MR5 the
  second. The mid-rank is a view (`v_forecast_number_rank`); the two are never merged.
- **Division 0 and no row.** `tkr_division = 0` means a ticket that was scored and won nothing. A forecast with no
  `scoring` row was not scored: pending at N + 1, or a hole. A NO_FORECAST never has one.
- **`fct_result_was_on_file`.** The tree's bookkeeping when the line was written. It proves neither foreknowledge
  nor ignorance.
- **A reported rank.** `trk_RANKING_...` is the rank as reported, among the report's own population at that draw,
  which can include variants since retired. Gaps are kept and nothing is renumbered (the owner). It is NULL where
  the track is unranked in that sort. A rank is never worked out again from the rows present.
- **NULL in a report value** means what the CSV's `-` meant in that column, which the dictionary states for each:
  undefined by design (the tail fields of an approximate measure), an unknown end of a bound, or no scored draw. An
  absent row is different: no report was loaded for that draw (`report_coverage` says why).
- **`inf` and `-inf`** are stored as SQLite's infinite REAL values, as written.
- **`trk_last_ten`** is text, because its leading noughts matter.
- **`ovl_z_text`, `ovg_log_factor_text`** and the like are text exactly as supplied. A view offers a numeric reading.
- **`var_established_drw_number`** (E) is the last draw the tree held when this version was first used there. It
  differs between trees, and is NULL when not known. `var_first_target_drw_number` (F) is a different draw.

### 4.5 Types, and the owner's settings

- STRICT on every table. `PRAGMA foreign_keys = ON` and `recursive_triggers = ON` in the definition, in the loader
  and in the start-up file of every session by hand (his note that these last only for a connection).
- While loading: `journal_mode = OFF`, `synchronous = OFF`; then `PRAGMA optimize`. Safe because a failed build is
  thrown away whole.
- Draw numbers and counts: INTEGER with a CHECK. Yes and no: INTEGER, 0 or 1. SHA-256: TEXT of 64. Report decimals:
  REAL, made from the CSV's text by the same conversion Python uses to write it, so the value is the report's own
  to the last bit. Exact fractions: TEXT `p/q` beside a REAL (D5).
- `WITHOUT ROWID` where the key is the natural way in (the large tables), so that a lookup by key is one step.
- No date or time is stored anywhere, but the build's stamp as an identifier (D6). Nothing is ordered by it.
- `PRAGMA user_version` holds the definition's version, beside `bld_definition_version`.

### 4.6 The two wide tables

`track_result` has the track CSV's fields other than the file's own facts (which go once to `track_ranking`) and the
one naming column that is not imported (coverage 2.7). That is about 600 fields for Powerball and 450 for Oz Lotto;
`method_result` about 200 and 110. The sketch shows the fixed fields and one measure as the pattern.

- **The versioned SQL file stays the authority,** as the owner wants: a plain file he can read, one for each game.
- **It is made once by a small tool from the reports' own column definitions** (`ranking_reports.canonical_columns`,
  `method_reports.columns`), not typed by hand, and then committed. A test fails if the committed file and the
  reports' columns ever differ, so a new report column cannot slip past: it needs a new version of the definition.
- **The loader maps by heading, never by position.** A heading it does not know stops the build.
- **Why wide:** the owner's question is "the values for a method and draw", which is one row. Each CSV cell maps to
  one field, which is the simplest mapping to check. The tall view serves questions across measures.
- **What the trial must confirm:** that queries on such wide rows are fast enough on both PCs. If not, the fallback
  is the tall form stored, with the wide form as the view; the coverage is the same either way.

## 5. The field report, the crosswalk from the coverage list, and the dictionary

### 5.1 The field report (generated)

`exchange/Claude_R052_Stage_3_Field_Report_v0_2_20261223.md`, made by `make_field_report_v0_2.py` from the sketch and
`dictionary_seed_v0_2.py`. For every table and view: what one row is; its keys as ordered groups; each reference
it makes, by the number the diagrams use; and for every field its type, its place in the key, whether it may be
empty and what empty then means, the rule it must satisfy, its origin, its source and its meaning.

- **Every one of the sketch's 378 fields has an entry,** and no entry is without a field; the check fails
  otherwise, and fails too if a field that may be empty does not say what empty means.
- **A view's fields** take their type and emptiness from the view's stated contract, not from SQLite, which
  reports `vtc_state` as able to be empty though the view always gives it words.
- **What is given for each field, and what is not** (the reviewer asked for more columns; the response, section 4,
  says why not all): meaning, origin and source always; unit and the meaning of NULL wherever they are not plain;
  the domain as its CHECK; no default, because no field has one: the loader writes every value.
- That proves each entry is there. It cannot prove a meaning is right or still current: review does that.

### 5.2 From the coverage list to the model (both games; by the coverage list's own sections)

"Validated, stored once" means the same fact arrives from several sources, the build checks they agree, and one
field holds it. Nothing agreed in coverage v0.5 is left without a place.

- **2.1 The game and its fair reference.** The definition: `game`, `barrel`. The laws' values: the `_fair_` fields
  of `game` and `barrel` (MR11's three chances for each barrel among them), `main_hit_chance`, `division`,
  `event` (each MR16 event's chance and the measure whose test it is). The registry of measures and sorts:
  `measure`, `sort`. The "one in" odds: view `v_fair_one_in`. Dates, the holdout and Mode H: out, as decided.
- **2.2 The accepted results.** `draw` (through N + 1, with the stored `drw_has_drawn_results`); `drawn_number`
  (role, recorded position, number; the supplementaries apart from the mains); the ledger: `results_version`, the
  last line marked `rsv_is_latest`. The mains' order is labelled as coverage 2.2 has it: the published order,
  taken as the operator's drawn order by the owner's decision, not verified as physical order.
- **2.3 The variants.** The declaration: `variant` (family, name, title, description, observation view) and
  `variant_game` (each supported game and its minimum earlier draws). The fingerprint: in both list headers, the
  science identity and the software: validated, stored once (`var_fingerprint`). The lists' format: both
  headers: validated, stored once (`var_list_format`); a header's game, family and variant are validated against
  the folder it lies in. F: the forecast header, the science identity, and the game's first draw plus the
  minimum: validated, stored once (`var_first_target_drw_number`). Counted-from (E + 1):
  `var_counted_from_drw_number`. E and the fingerprint `IN_PLACE_SINCE` was written for:
  `var_established_drw_number`, `var_in_place_fingerprint`. Last target and last scored: validated against the
  lists, stored. The lists' identities (size and SHA-256): validated against `source_file`. Retirement: decides
  inclusion; named in the validation report only. The release last applied: `bld_tree_release`.
- **2.4 Forecasts.** `forecast`: target, status, reason, both digests, the fingerprint, the seed (`fct_seed`, empty
  today), and the envelope (results version and digest, where computed, the PC or NULL, the bookkeeping flag,
  the failure's text, the rerun). `forecast_number`: every label's score, and its frozen place from the stored
  ranking. `ticket_number`: TOP and WORST in recorded order. Each barrel's range and count selected: validated
  against the game's definition on every line; stored once, in `barrel`. Mid-rank: view
  `v_forecast_number_rank`.
- **2.5 Scores.** `scoring` (the forecast's digest, the envelope) and `ticket_result` (matches in each barrel, the
  supplementary matches, the division). The drawn numbers a score line repeats: checked against the results as
  sorted lists and not stored again (D8); `v_draw_sorted` gives that sorted form. Wins by division:
  `v_track_division_wins`, and the track CSV's own columns `MR0.W1` to `MR0.W9` through each draw. Which forecast
  number matched which supplementary: `v_forecast_number_hit` (every label) and `v_ticket_number_hit` (a ticket's
  picks). D: `mdf_top_less_worst_hits`.
- **2.6 The two OV-1 series.** The seven `ov1_` tables, whole and exact: both headers, six lambdas, every line,
  its six log-factors and running sums as text, the weights, the cohort as stored, the audit. The prevailing
  block: checked directly at acceptance, where it stops the build; a loaded database therefore has none, so it
  is no field.
- **2.7 The ranking reports.** Every column of the three kinds, by heading: `track_ranking` and `track_result`;
  `method_ranking` and `method_result`; `hit_rate`. `foreign_lists_ignored`: read for validation only. The account
  of coverage: `report_inventory`, `report_endpoint`, `report_coverage`; the settings now: `report_setting`; each
  column's guide words: `dic_report_words`. A report's own count of missing draws (`trk_missing`) and a hole in
  storage (`report_coverage`, `v_target_coverage`) stay different things.
- **2.8 What a build says of itself.** `build`: the tree, PC, game and N; the five markers compared at opening;
  the engine's and the reporting part's fingerprints; the latest covering job's ending; the stamp. Queryable
  coverage: `v_target_coverage` and `report_coverage`. Tracing: `source_file`, and every row's own keys.
- **Coverage sections 3 to 5** (the workbook sheet by sheet; the per-variant statistics; the ranking history):
  carried by the wide tables' every column and by `method_draw_figure`. The summary lines under the workbook's
  shaded tables stay deferred, as agreed at stage 1.
- **Never stored:** an omitted variant's name in a path, in a job's free text or in an inventory's lists. The
  inventory and the science identity are held by digest; `source_file` lists no file of an omitted variant; of
  the job log only the ending is kept, and the report-only note in the loader's own words.

### 5.3 The parts of a measure, defined once (they are the same for every measure)

The full words for every report column are the reporting part's own, from its reviewed functions
`ranking_reports.csv_columns_text`, `method_reports.columns_text` and `hit_rates.columns_text`. The build copies
them, heading by heading, into `dic_report_words`, so they are never rewritten here. In short:

- **observed, expected:** the measure's total over the track's scored draws, and what fair draws give over the
  same draws. The denominator is the track's own `scored`, through the report's draw and nothing later.
- **kind:** how the two tails are known, in the report's words ("exact", "bracket").
- **P_up, P_lo, each with a low and a high end:** the chance under fair draws of at least, and of at most, the
  observed total. The logarithm is the value the reports hold; the chance is derived from it. Two ends because
  some tails are only bracketed.
- **excess sigma, deficit sigma:** P_up and P_lo as one-sided normal sigmas.
- **Z, low and high:** the excess sigma less the deficit sigma (the low end is the low excess less the high
  deficit). Positive means more than luck gives.
- **A sort's rank:** the competition rank (1, 1, 3) among the report's own population at that draw, variants since
  retired included; ties share a rank; gaps are kept; never renumbered. Which direction is better is the
  sort's own, and is in its guide words. **Its tags:** as reported ("order not resolved").
- **What an empty cell means.** The CSVs write "-" for a value that is undefined, never for nought. It becomes
  NULL, and the dictionary says for each field which kind it is: undefined by design (the eight tail fields of an
  approximate measure), an unknown end of a bound, or no scored draw. `inf` and `-inf` are kept as infinite
  values. "yes" and "no" become 1 and 0. A whole row absent is different again: no report was loaded for that
  draw, and `report_coverage` says why.
- **Never to be done with them** (the reports' own caution): averaging sigmas, ranks or chances across tracks.

### 5.4 The dictionary table (D9)

Supplied with the definitions (the seed is its first form) and loaded at every build; `v_dictionary_report` gives
the field report as a query. The source of a field is the file and its exact heading or key path
(`content.barrels.MAIN.scores`, `envelope.computed_in.pc`).

## 6. Supplied views (each labelled derived; none stores anything)

| View | One row is |
|---|---|
| `v_draw_wide` | a draw, with all its numbers on one line, in recorded order (D3) |
| `v_draw_sorted` | a main number of a draw, in rising order, as a score line holds them (D8) |
| `v_target_coverage` | every variant at every draw: what is there and what should be |
| `v_forecast_number_hit` | every number of every FORECAST, and what the draw made of it |
| `v_ticket_number_hit` | the same for a ticket's numbers, in the ticket's order |
| `v_track_division_wins` | a track and a division: how often it won it |
| `v_track_measure` | a track, a draw and a measure (the tall form of the values) |
| `v_results_version_unmatched` | a forecast or score whose results version has no ledger line |
| `v_forecast_number_rank` | a forecast's number with its mid-rank |
| `v_track_running` | a track at a scored draw: hits so far, less luck |
| `v_method_measure` | a whole method, a draw and a measure |
| `v_track_rank`, `v_method_rank` | a track or method, a draw and a SORT: its reported rank and tags |
| `v_at_a_glance_counts` | a track through a draw: how many tests stand at 2 or beyond |
| `v_ov1_line_numeric` | a series' draw with Z as a number |
| `v_fair_one_in` | a fair chance as "one in" odds |
| `v_dictionary_report` | the field report |

- **In the sketch, and run on planted rows:** the first eight (`v_track_measure` with one measure). The other eight
  are named here and written at stage 4. Each one's logical key and sources are in the diagrams document.
- **`v_target_coverage` has a row for every included variant at every draw,** in seven states: not yet due (before
  its first target); scored; NO_FORECAST with its reason; pending (N + 1); a hole, no line; a hole, a FORECAST
  with no score; and a contradiction (a line before the first target, a score on a NO_FORECAST, or a score for
  a draw with no result). v0.2's view dropped the draws before F and could call a contradiction "scored".
- **`v_forecast_number_hit` covers every label of every forecast,** never-picked numbers included: whether the
  number was drawn in its own barrel, and for Oz Lotto which supplementary position it matched (0 for none). A
  supplementary is not a main hit, though both use the main barrel's numbers. At the pending draw both are
  NULL: not known.
- **Rankings have their own tall views,** keyed by the full sort (MR7.MAIN has three), apart from the views of
  measure values, so that counting tests never counts a measure once for each of its sorts.
- **Supplementary numbers, in the words of RAT-192 (v0.2 said "inspection only", which was wrong):** they are in
  for inspection, for checking prizes, and for exploratory research into patterns and relationships with recorded
  outcomes. They are kept out of forecasting inputs, method views, fits, seeds, permitted-view digests, tie
  decisions and readouts, and nothing found by studying them feeds back into a forecast.
- **Their limits:** `v_at_a_glance_counts` counts tested measures only, by the conservative bound, as the workbook
  does. `v_track_running` reproduces the Draw detail sheet's running totals, and blocks of 50 are a query on it.
  `v_track_division_wins` counts over all a track's scored draws; through a past draw it is a query with a
  condition, or the track CSV's own `MR0.W` columns at that draw. `v_results_version_unmatched` is normally
  empty. A view's numeric reading of exact text is a reading, not the authority.

**To be read rightly:** joining `ticket_result` to `forecast_number` multiplies each ticket by the numbers of its
barrel (35 and 20, or 47). The examples show the join and the count that goes wrong without care (R4 A2).

## 7. The loader

### 7.1 The steps

1. **Start.** Say the tree, the game and what is about to be done. Check that the Python running is the tree's
   own (the check `research_command.start` makes; `enter_tree` reads the settings and checks folders, and does not
   check the Python). Take the tree's existing lock; refuse if a command holds it.
2. **Accept the source. Coverage v0.5, section 6, is the authority and is not restated loosely here.** A game's
   science is accepted when all five of its conditions hold:
   - its accepted results agree with the last line of its ledger, and every draw's values are valid;
   - its `SCIENCE_IDENTITY.json` exists, agrees with the files and the software in the tree, and records no block
     of the prevailing series (checked directly: the identity's own comparison leaves that field out); and the
     loader's own check of the roster passes (step 3);
   - the latest local research job entry covering this game shows its own clear finished ending at the accepted
     last draw N. An earlier success never excuses a later attempt; ambiguous evidence is refused;
   - that entry records no failure that bears on this game, except as choice 7 allows;
   - the checks during and after loading pass (7.2).
   Its exceptions stand as written there: a refusal at discovery names no game and stops both; a failed backup
   after the job is not a failure of a game and is only shown; a report-only failure, clearly isolated, is set
   aside (choice 7) and shown.
3. **The roster, made by the loader itself before any reviewed reader is used.** From the declarations, the flag
   files, the installed record (in a QA or a PROD) and the lists found. The reporting part's reader is not
   enough: `load_game` discards the refusals of discovery and passes over a method whose flag files are at
   fault. Here each of those is a failure. Then the owner's rule: included is each variant with its software in
   the tree, supporting the game, and with no valid retirement file. Omitted, and named in the validation
   report only: a valid retirement (in both games), stored results with no software, a variant that does not
   support the game. A retirement file that cannot be read is a failure, never an omission.
4. **Make a new database file** under a working name that carries the build's stamp, from the versioned SQL files.
5. **Load, parents before children:** the game and its fair reference; the ledger; the draws and their numbers
   (through N, then N + 1 with no result); the variants; each variant's forecasts and scores; the method figures
   (CALC, by `report_inputs.load_game` and `method_table.MethodHistory`, counted as the reports count them); the
   report inventory and coverage; each ranking CSV that 7.2A admits; both OV-1 series; the dictionary; `build`.
   **Each source file is read and checked whole before any row of it is inserted.**
6. **Check the finished database** (7.2). On any failure the working file is removed, and no database is made.
7. **Finish:** write `supplied_object` (every object the build made); `PRAGMA optimize`; close; give the file its
   name, `DB_<GAME>_d<N>_<yyyymmdd>_<hhmmssmmm>.sqlite`: the PC's local time to the millisecond, as the owner asked,
   for example `DB_POWERBALL_d1596_20261223_025612347.sqlite`. Print and save the validation report beside it,
   under the same name. Release the lock.

- **No build overwrites, replaces or removes a database, ever** (the owner's "yes"). Every earlier database stays
  exactly as he left it, his research in it. Which to keep and which to delete is his.
- **Every file a build makes is created so that an existing name is an error;** the build then takes a new stamp.
  Only this attempt's own working file is ever removed.
- **A build that fails leaves a report of its own,** `DB_<GAME>_FAILED_<stamp>.txt`, with what was found and what
  to do. A new one each time; none is overwritten.
- **Nothing relies on rollback.** Journalling is off while loading (his setting), so a refusal by SQLite during
  insertion is a failure of the build and the working file is discarded whole.
- **A CALC value the coverage requires and the reviewed code cannot give** fails the build, choice 7
  notwithstanding.
- **BOTH:** each game is built by itself and has its own outcome and reason. A game that succeeded keeps its new
  database, usable, whatever became of the other. The command's exit is nonzero if either failed.

**It writes only inside the `DB` folder.** It runs no report, no research job and no updater, and never fills a gap.

### 7.2 The checks on the finished database

- SQLite's own: `PRAGMA foreign_key_check` and `PRAGMA integrity_check`, both clean.
- **Draws:** exactly one row for each draw from the game's first through N + 1; `drw_has_drawn_results` true through
  N and false at N + 1; each draw through N has every number of its roles once, in positions 1 to the count,
  within its barrel's range; no number at N + 1.
- **Expected keys, both ways** (the owner's inner and outer joins): for every included variant and every draw from
  its first target through N + 1 there is exactly one forecast, and none before; every FORECAST through N has a
  scoring; nothing exists outside those keys. `v_target_coverage` shows no hole and no contradiction. Missing and
  unexpected keys are each named, not only counted.
- **F:** the forecast header's first target equals the game's first draw plus the declared minimum, and the
  science identity's.
- **Each FORECAST:** every number of each barrel once; places 1 to the barrel's size, each once; the scores never
  rising along the places. **TOP is the first k places in order. WORST is the last k taken from the back: its
  first number is the last place** (`research/readout.py`: the reversed ranking's first k). Both are checked
  against the stored order as it is; no tie is broken again.
- **Each NO_FORECAST:** no number, no ticket, no score beneath it.
- **Each scoring:** its content digest is its forecast's; none at N + 1; exactly two results, TOP and WORST; the
  Powerball field filled in Powerball only and the supplementary field in Oz Lotto only; each division within
  the game's own count; its copy of the mains equals the results' as sorted lists (a score line holds them
  sorted, `research/scoring.py`; the recorded order is what is stored) (D8).
- **Method figures:** one row for each scoring and barrel, with all three fair variances; each mean equals its
  total over the numbers drawn, by the producer's own conversion; the mid-rank variance is the total's.
- **OV-1:** every line of both files is there; six log entries on every line, a factor-one line too; one weight
  for each number of the main barrel; the cohort and audit as stored. A file that is a header alone gives a
  series with no lines, which is legitimate.
- **Counts reconciled** against the science identity's own figures for each included variant (last target, last
  scored) and against the file sizes and digests it records.
- **The fair reference** agrees with each CSV's own `fair_rate` and expectations, like compared with like.

### 7.2A When a ranking CSV is loaded (new in v0.3; the reviewer's B2)

**The rule is by draw and by kind** (tracks, methods, hit rates). For every draw that could have a report, from the
first scored draw through N, and each kind, `report_coverage` holds one row, whether or not anything was ever
kept, with these facts apart:

| Fact | Where it comes from | Values |
|---|---|---|
| held, pending, workbook asked | the inventory (`report_endpoint`) | yes or no |
| present | the file is there | yes or no |
| current | the reviewed staleness rule (below) | yes, no, or not known |
| valid | the loader's checks of the file (below) | yes, no, or not examined |
| loaded | all of present, current and valid | yes or no, with the reason if no |

- **Current** is decided by `reporting/inventory.staleness`, called with the inputs the loader has itself checked:
  a CSV through D is stale if the tables limit is "everything" or a draw at or before D. No inventory, or one
  that cannot be read: not known, and not loaded. A pending workbook alone disqualifies no CSV. Nothing is
  inferred from another endpoint, from a workbook, or from the stage 2 count, which showed presence on one day.
- **Valid** means all of these, checked on the whole file before any row is inserted:
  1. every heading is one the definition knows, by name, none repeated; every column is accounted for
     (`foreign_lists_ignored` for validation only);
  2. every row is of this game and this endpoint; no key is repeated;
  3. **the file's keys are exactly the keys the writer makes, worked out independently.** A track is in a table
     through D only if its method has a target at or before D (`reporting/track_table.py`). So, from the
     loader's own roster and each method's F: the tracks file has TOP and WORST for each such method; the
     methods file has one row for each; the hit-rates file has every event of the game for each such track,
     unscored tracks included. The roster here is the report's whole population, retired methods among them,
     which a current report shares with the tree. Missing and unexpected keys are named;
  4. the file's own repeated facts (`tracks`, `tests_in_scope`, the yardsticks) are the same on every row, and
     `tracks` equals the rows;
  5. each reported rank lies between 1 and the report's own population; ties and gaps are allowed; nothing is
     ranked again;
  6. each value has its column's form (a number, a draw, yes or no, "-", `inf`).
- **Then the owner's rule is applied,** and the retained keys are checked again both ways: exactly the included
  variants due by D, and every row left out belongs to an omitted one.
- **What happens when a report is not loaded (F1, for the owner):** it is left out with its reason in
  `report_coverage` and the validation report, and everything else is loaded. The science never depends on it.
- **What always stops the build instead:** a heading the definition does not know, or a definition that does not
  fit the reporting part in the tree. Those mean the software does not fit, not that one file is bad, and columns
  must never be lost silently.

### 7.3 The validation report (a text file in `DB`, and printed)

The tree, game and N; the five acceptance conditions, each passed or the reason; what was included; **what was left
out and why** (folders with no method software; retired variants; variants that do not support the game); the
report coverage by draw and kind, with what was not loaded and why; any report-only failure set aside; a failed
backup note; the row count of each table; the time taken and the file's size. **It is the only place the omitted
names appear, with one exception the owner made:** an old OV-1 cohort is kept as stored and can name one.

### 7.4 When a database is out of date: the five comparisons at opening

Building is by the owner's explicit command. On opening, a supplied tool compares the `build` row with the tree
as it is now, marker by marker:

1. the accepted results (version and digest);
2. the science identity (digest);
3. the report inventory (digest);
4. the reporting part (fingerprint), **even where no CSV is loaded,** since its code made the stored CALC values;
5. the database software (fingerprint).

- **Each gets one of four words:** matches; differs; not loaded (the database never held it, as with no
  inventory); not checked (the tree is busy, or the evidence is missing or unreadable). Missing evidence is
  never called a match.
- **What the words do not claim.** "Differs" does not say why. A copy of a tree or a change to the installer alone
  moves no marker. Nothing is said about changes the owner has made in the file, or about the file's soundness
  now: the mark and the `build` row identify a database; they do not certify it unchanged.
- It warns; it does not refuse. A reviewed study needs a database as built, or verified (section 8).

## 8. The owner's own work: in the game's database (his direction, entry 1381)

**His words:** "I prefer a single db per game with everything in it and I save my research within the data DB that
the research was created from. If I cannot manage that DB and not lose it then I deserve what I get."

**The arrangement.** He opens a built database and works in it: his tables, indexes, views and triggers sit beside
the supplied ones in the one file.

- **Everything SQLite offers works,** because it is one file: foreign keys from his tables to the supplied ones are
  enforced, and his stored views can use any table.
- **In memory,** one database is loaded, worked in, and saved back whole to its file (or to a new one). Stage 5
  measures it on both PCs against 75% of physical RAM.
- **What is his:** every object the build did not make. Each database carries a table, `supplied_object`, written
  last by its build, naming every object that build made; everything else in that file is his, whatever the
  file's age or name. No naming rule, no registration. SQLite's own objects (`sqlite_stat1`, `sqlite_sequence`)
  are never taken for his. Shown on planted objects, a trigger and an index among them (the check's output).
- **The care of the file is his.** No supplied machinery guards a database he is working in.

**Backing up and carrying forward** (each shown by execution on invented rows; `check_single_database_output.txt`):

| What he wants saved | What he gets |
|---|---|
| The schema alone | an `.sql` file that makes the same empty database |
| A table's rows | a CSV with its headings: text quoted, numbers not, NULL an empty field |
| Everything | a second database file, a whole and sound copy |
| His own work alone | an `.sql` file: his tables, their rows, his indexes and views |

- **His own work loads into a newer build** by running that `.sql` file there. In the test his rows arrived exactly
  (empty values and quotes included), his view worked, and no foreign key was broken.
- **The contract of that file, to be proved at stage 4** (the reviewer is right that the sample's simple loop
  proves little): his tables, then their rows, then his indexes, views and triggers; names quoted; NULL, empty
  text, quotes, line ends, blobs, large whole numbers, decimals and infinite values each written so that they
  read back the same. Where an object cannot be carried faithfully, the tool says so and offers ALL instead.
- **Loading is all or nothing.** A file of SQL is run as one transaction with foreign keys checked at its end. A
  name that already exists, a supplied table that has changed under his object, or a row that refers to a
  variant since retired stops it, and the database is exactly as it was. He edits his file and runs it again.
- **A carried table is history; a carried view reads the new data.** The tool says which is which as it writes.
- **What that file does not carry,** said by the tool when it writes it: rows he added or changed in supplied
  tables, and any change he made to a supplied table's own definition. An index or view of his over a supplied
  table is his object and is carried.
- **Research is not brought up to date by carrying it.** A table he made from draws through 1596 holds what it held;
  he runs his own SQL again in the newer database if he wants it to follow.
- **If a later definition makes a name he already uses,** loading his file stops at that object with SQLite's own
  message. He renames his and loads again.

**Three consequences, stated plainly:**

1. **He can change the project's data too.** In one file nothing stops a mistaken `UPDATE` or `DELETE` on a supplied
   table. The build's checks and its validation report speak for the file **as built**. The remedy for a spoiled
   database is to build again and load his saved work.
2. **A reviewed study that relies on checked data** uses a database as built, or checks what it reads against the
   tree itself. That is the study's own business when there is such a study; nothing polices his exploration.
3. **Every database he keeps is a whole copy of the game's data.** They add to disk and to every backup of the
   tree (paper B). Stage 5 measures one; the housekeeping is his.
4. **A backup of the tree copies files as they are** (paper B, section 9). A database being written at that
   moment can be copied half-changed. For work that matters, `DB_SAVE ... ALL` makes a consistent copy by SQLite's
   own means at any time.

**Working in memory** (paper B, section 4): the database is loaded only if it fits in 75% of the PC's physical RAM
(the owner's yes, entry 1384). What was done in memory is written back only when he says, only after every
statement succeeded, and never over a file that changed on disk meanwhile.

**This changes the position's A-4** ("no supplied tool writes to a checked database after it has passed"): the
supplied tools now write his work into the database he names, at his command. They still never change a supplied
table's rows or definition, and no build touches an existing file.

## 9. The owner's draft data model, point by point (both AIs are asked for this)

| # | His point | Recommendation |
|---|---|---|
| 1 | Separate databases for the two games | Done (his decision) |
| 2 | The draw number is a major key | Yes |
| 3 | A draw record must exist, for results and predictions to link to | Yes |
| 4 | `has_drawn_results` in the draw record | Done (his requirement) |
| 5 | The draw record also holds the numbers, empty until drawn | No: rows, with a view (D3) |
| 6 | A table of official results keyed by draw number | Yes, as `drawn_number` |
| 7 | Every variant has a unique ID key | Yes: its text identity (D1) |
| 8 | A one-line and a longer description | Yes |
| 9 | Predictions keyed by draw, variant and type | Yes, with two more key parts for the numbers |
| 10 | Predictions can exist before results; some variants make none | Yes |
| 11 | Many outer joins; what does SQLite give for a missing record? | NULL; supplied views do the common ones |
| 12 | Compare counts of inner and outer joins | Yes: a check of every build |
| 13 | Holes: detect, report, say how to fix, or abort | All four |
| 14 | A database kept on disk, cloned to memory and back | Yes: one database, section 8 |
| 15 | Estimates over five years | Section 10; the trial measures |

Brief reasons:
1. An ordinary query cannot pool the games.
2. `drw_number` is the key of `draw` and part of every key that has a draw (not always its first part:
   `ov1_line`'s begins with the series). It is the only scientific time axis.
3. One row for each draw from the first through N + 1, so the pending draw's forecasts have a parent. Foreign keys
   enforce it.
4. Stored, never empty, 0 or 1. Section 7.2 checks it.
5. Rows leave no empty columns at the pending draw, and numbers then join directly to forecasts and tickets.
   `v_draw_wide` shows the draw on one line, as he pictured it.
6. Keyed by draw, role and position: one fact a row, in recorded order.
7. Stable across builds and readable in every result. A number would be neither.
8. `var_title` and `var_description`, from the variant's own declaration.
9. `ticket_result` has exactly his key. `ticket_number` adds the barrel and the position, because a ticket has
   several numbers.
10. The pending draw has forecasts and no scoring. A variant that makes no prediction has a NO_FORECAST row with
    its reason. `v_target_coverage` shows each case.
11. Every field of the missing side reads NULL. Because a stored NULL can also mean "undefined", the dictionary
    says for each field which it can be, and the views give a plain word (`pending`, `HOLE`) where it matters.
12. Shown on planted holes and contradictions (section 11), and supplied as an example for his own use. The build
    names each missing and each unexpected key; a total that agrees is not enough.
13. A hole stops the build. The validation report names the variant and draw, and the command that mends it. A
    database that loaded therefore has no hole.
14. Measured at stage 5 on both PCs.
15. Ceilings by arithmetic until then. The source CSVs' bytes do not predict memory; the projection must count
    growth in draws and in variants, each whole database he keeps, and the backups' growth.

## 10. Size (ceilings by arithmetic, not measurements)

From `size_ceilings_output_20261222.txt`, for 106 variants at today's draws:

| Rows | Powerball | Oz Lotto |
|---|---|---|
| `forecast` | 48,124 | 25,546 |
| `forecast_number` | 2,646,820 | 1,200,662 |
| `ticket_result` (two a scoring) | 96,036 | 50,880 |
| `track_result` | 96,036 | 50,880 |
| `hit_rate` | 1,344,504 | 559,680 |

- **The source files today:** about 1.5 GB in DEV for both games together (the count, entry 1377), nearly all of
  it the ranking CSVs' text. Numbers stored as numbers usually take less room than as text, and the keys repeat on
  every row and take more. No size is promised: stage 5 measures it.
- **Five more years** (about 260 draws for each game) take the held draws from 452 to about 710 for Powerball and
  from 240 to about 500 for Oz Lotto: about 1.6 times and 2.1 times today's rows at 106 variants. Every added
  variant adds its share.
- **Memory:** nothing here suggests a database near the earlier 24 GB ceiling. Whether a whole game fits in 75% of
  physical RAM on the older PC is exactly what stage 5 measures; no claim is made before then.
- **The 3900X PROD: the sequence.** At entry 1378 it held ranking reports for the latest draws only (Powerball
  1595 and 1596; Oz Lotto 1712 to 1714). The owner has since run `Run_Reports.bat ALL` there and counted again:
  Powerball through 1596 with all three CSVs present and not empty at 452 of 452 held endpoints, Oz Lotto through
  1714 at 240 of 240, `complete` true, nothing pending. **As relayed by the reviewer (entry 1387): that output is
  not in the repository.** Presence shows neither soundness nor currency. QA and the i5's PROD were not counted.
- **A sparse history stays a case the design must serve and the tests must plant:** a tree is never assumed to
  have run `ALL`. `report_coverage` then says, draw by draw, that no report was kept.
- **Each database kept is a whole copy** (section 8): the projection for disk and backups multiplies by how many
  he keeps.

## 11. What was executed, and what was not

- **Executed for v0.1, on invented rows, on Linux with SQLite 3.53.1:** `check_model_sketch.py`. That sketch made
  33 STRICT tables and 3 views; every field begins with its table's acronym; fourteen statements that must be
  refused are refused; the coverage view tells scored, NO_FORECAST, pending and a hole apart; a table of 616
  fields and a view of 38 parts work. Output: `check_model_sketch_output.txt`.
- **Executed for v0.3, on invented rows, with SQLite 3.53.1:** `check_model_sketch_v0_2.py` on the sketch v0.2:
  38 STRICT tables, 8 views, 378 fields, 38 enforced references; every field of every table and view begins
  with its acronym; the dictionary seed complete both ways; the coverage view's seven states on planted rows;
  the hit and division views; fifteen statements refused, **each tested for its expected cause**; his four
  planted objects told from the supplied ones. Every line yes. **Two of its first runs said no, and were right:**
  a CHECK passed an unknown as if it were true, and an empty whole-number key was given a number (4.3).
  `list_report_headings.py`: the reporting part's own column lists for both games, imported and not run on any
  data. `make_dmd.py` and `make_field_report_v0_2.py`: the two generated documents.
- **What these do not show** (the reviewer's N2, accepted): the sample rows show shapes, not real mappings or
  timings; the 616-field and 38-part runs show SQLite's limits are not met, nothing more; the one-file examples
  support the choice and guarantee nothing about arbitrary exports.
- **Executed for v0.2, likewise on invented rows:** `check_single_database.py`: his table, index and view inside the
  data database, his foreign key enforced; the schema, a table, the whole database and his own work each written
  out; his work loaded into a newer build; one database worked in in memory and saved back. Nine checks, all as
  expected. Its first run marked the whole-database copy wrong: the check compared the order in which SQLite
  lists objects, which that copy changes; the content was the same and the comparison was corrected (entry 1381).
- **Not executed:** anything on Windows or on a real tree; any load of a real file; any timing or size. The sketch's
  two wide tables show one measure only. The diagrams were not drawn by me: GitHub draws them when the paper is
  opened there, and whether they are legible enough is for the owner's eye and the reviewer's.

## 12. For paper B, and for stage 4

- **Paper B (v0.3):** the `DB` folder's supplied files and names; the commands; routes P1 and P3 with what
  each costs in rebuilds; the installed record's transition; the file-form and rulebook lines; backups; Git in DEV;
  how the second PC takes part in the stage 5 trial without an early PROD installation.
- **Tests at stage 4, on invented data:** each check of 7.2 with a planted fault; the owner's rule (a folder with no
  software and a retired variant left out and named; an unreadable retirement file a fault); C7's isolation (no
  forecast changes whether the `DB` folder is absent or full); agreement of the method figures with the workbook's
  own row producers; a failed build leaving no database and every existing one byte for byte the same; his work
  written out and loaded into a newer build.
- **Added by the review:** each rule of 7.2A with a planted fault, a CSV with a whole track missing above all;
  a sparse report history; BOTH with one game failing; a header-only OV-1 file; WORST's order; the awkward
  values of section 8 through MINE and back; a load that fails part way leaving the database as it was.

## 13. Differences from what the owner decided or was shown before (one line each)

- A score line's copy of the drawn numbers is checked and stored once; the coverage list had it stored (D8).
- The retirement draw and reason are used to decide inclusion and are not fields, as included variants have none.
- The build's stamp is stored as an identifier, and no other date or time (D6); the coverage list left it open,
  and v0.1 stored none.
- His research lives in the game's database (his direction); v0.1 recommended a separate file, and the position's
  A-4 had no supplied tool writing to a checked database.
- Each build makes a new file and never overwrites one (his "yes"); the position and v0.1 had a build replace the
  database in place.
- (v0.3) A ranking CSV that is absent, stale or faulty is left out with its reason and the rest is loaded (F1,
  for his decision); the coverage list said only that a stale report is not loaded.
- (v0.3) Five tables more than v0.2: `variant_game`, `report_inventory`, `report_setting`, `report_endpoint`,
  `supplied_object`; and fields added to `build`, `variant`, `forecast`, `report_coverage` and `hit_rate`.
- (v0.3) The diagrams and field report are generated documents beside the paper, no longer drawn in it.
- (v0.3) Field meanings give unit, emptiness and domain where they are not plain, not as seven columns for every
  field as the reviewer asked (the response, section 4).
- (v0.3) The supplementary numbers' purpose is restored to RAT-192's words; v0.2 had narrowed it.
- The file's name carries the stamp with milliseconds, `yyyymmdd_hhmmssmmm` (his request); the project's backups
  and releases use `yyyymmdd_hhmmss`, and are not changed.
- The numbers of a draw are rows, not columns in the draw record as his draft had them (D3).
- A variant's key is its text identity; his draft said only "a unique ID key" (D1).
- The report's population counts are held once for each draw, not on every row as the CSV has them.
- The field report is made from the definitions and is incomplete at v0.1 for plain fields.
- The ranking pattern is applied as acronym, `_RANKING_`, full sort; a tags field is added beside each (D4).
- Two more tables than the coverage list named outright: `measure` and `sort`, from the reports' own registry.

## 14. How the process went (Claude's note)

Writing the model as SQL and running it, before writing about it, caught two things a paper alone would not have: a
ticket's numbers need the barrel and position in their key, and the report's file-level facts had to leave the wide
row. The reviewer's earlier corrections on what code really does are why every source field here was read from the
code first.

For v0.2: the owner's question about one phrase in the summary ("what means ...") led in ten minutes to a simpler
design than the one recommended. The recommendation had been made to protect his work from rebuilds; a new file
for each build protects it better, with no limits to explain.

For v0.3: the review's most useful finding was that a check comparing a file with itself proves nothing. The
same holds of a diagram drawn beside the SQL it describes, which is why both are now made from the SQL. Running
the check with each refusal's cause named found two faults that "it was refused" had hidden.

END.
