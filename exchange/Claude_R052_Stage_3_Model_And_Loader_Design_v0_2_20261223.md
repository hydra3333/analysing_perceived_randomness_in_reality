# R-052 stage 3, paper A: the data model and the loader (v0.2, for review)

The Claude web chat, 23 December 2026, 03:00. Written on Fable 5.2. For the reviewer's review, then the project
owner's. **A design proposal: nothing here is built, installed or run in any tree, and no name is settled.**
Paper B is `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_2_20261223.md`; the two are reviewed and
ratified together (the roadmap, stage 3). **v0.2 replaces v0.1** (00:29 the same day), which no one had reviewed.

**What changed from v0.1, all from the owner's direction of 23 December (entry 1381, and his "yes" after it):**
- **One database for each game with everything in it, his research included.** The separate research database
  (K-2) is gone; D7 is decided. Section 8 is rewritten.
- **Each build makes a new file and never overwrites one:** `DB_<GAME>_d<last draw>_<yyyymmdd>_<hhmmssmmm>.sqlite`.
  Sections 1 and 7.1 are changed; nothing is "put in place" any more.
- **The build's stamp** (the same text as in the file's name) is proposed as a field of the `build` row: D6.
- **Backing up:** the schema, a table, the whole database, and his own work alone, shown by execution.
- Nothing else is changed: sections 3 to 6, 9 and 10 are as in v0.1, apart from one line each in 4.5 and 9.

**With it, all under `exchange/CLAUDE_WEB_TOOLS/r052/`:**
- `model_sketch_v0_1.sql`: the whole model as SQL, 33 tables and 3 sample views;
- `check_model_sketch.py` and its output: the sketch run in SQLite, in memory, on invented rows;
- `make_field_report.py`, which makes `exchange/Claude_R052_Stage_3_Field_Report_v0_1_20261223.md` from the sketch;
- `check_single_database.py` and its output: his work inside the data database, and each way of backing it up.

**Basis:** the owner's decisions (RAT-192, entries 1367 to 1373), the coverage list v0.5, R-052-DMD (`556091f1`), the
reviewer's position v0.4 with A-1 to A-7, the owner's `doc/draft_data_model_thoughts`, his settings (the notes' section
3A), and the two counts (entries 1377 and 1378). A static reading of `a_p_r_i_r_DEV` at `d59029c4` for the form of
every source record. No result file was read.

## 1. In one page

- **One database file for each game, with everything in it** (his decisions): the project's data, and whatever
  research tables, views and indexes he makes there. Built whole by a loader, never patched.
- **33 tables in seven groups,** mostly in third normal form: the build and the game; the accepted results; the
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
- **Shown by execution on invented rows:** the sketch is valid STRICT SQL; its keys refuse what they should; a table
  of 616 fields and a view of 38 parts work (the real widths); his check of inner against outer joins finds a
  planted hole.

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
- **Views:** `v_` and a name; their fields carry an acronym of their own (`vtc_` for `v_target_coverage`).
- **Kept beside every name:** the exact source heading, in the dictionary (section 5.3).

## 4. The model

### 4.1 The diagram (Crow's Foot; GitHub draws it from this text)

**Legend.**
- `||` exactly one; `|o` none or one; `o{` none or many; `|{` one or many. The parent is on the left.
- A solid line: the parent's whole key is part of the child's key (identifying). A dashed line: it is not.
- Each line's label names the child's joining fields. Each joins the parent's field of the same name after the
  acronym (and after a role word, where there is one): `fnm_drw_number` joins `fct_drw_number`;
  `bld_last_drw_number` joins `drw_number`. The field report gives every pair exactly ("Refers to").
- PK and FK mark key fields. Only key fields are shown; the field report has the rest.
- Enforced foreign keys only. The joins that are real but not enforced are listed after the diagrams.

```mermaid
erDiagram
    game ||..|| build : "bld_gam_id"
    draw ||..o| build : "bld_last_drw_number"
    draw ||--o{ drawn_number : "dnm_drw_number"
    barrel ||..o{ drawn_number : "dnm_bar_id"
    draw ||--o{ forecast : "fct_drw_number"
    variant ||--o{ forecast : "fct_var_identity"
    forecast ||--o{ forecast_number : "fnm_drw_number, fnm_var_identity"
    barrel ||--o{ forecast_number : "fnm_bar_id"
    forecast_number ||..o{ ticket_number : "tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_number"
    forecast ||--o| scoring : "scg_drw_number, scg_var_identity"
    scoring ||--|{ ticket_result : "tkr_drw_number, tkr_var_identity"
    scoring ||--|{ method_draw_figure : "mdf_drw_number, mdf_var_identity"
    barrel ||--o{ method_draw_figure : "mdf_bar_id"
    draw |o..o{ source_file : "sfl_drw_number"
    variant |o..o{ source_file : "sfl_var_identity"
    draw {
        INTEGER drw_number PK
        INTEGER drw_has_drawn_results
    }
    drawn_number {
        INTEGER dnm_drw_number PK,FK
        TEXT dnm_role PK
        INTEGER dnm_position PK
    }
    variant {
        TEXT var_identity PK
    }
    forecast {
        INTEGER fct_drw_number PK,FK
        TEXT fct_var_identity PK,FK
    }
    forecast_number {
        INTEGER fnm_drw_number PK,FK
        TEXT fnm_var_identity PK,FK
        TEXT fnm_bar_id PK,FK
        INTEGER fnm_number PK
    }
    ticket_number {
        INTEGER tkn_drw_number PK,FK
        TEXT tkn_var_identity PK,FK
        TEXT tkn_bar_id PK,FK
        TEXT tkn_type PK
        INTEGER tkn_position PK
    }
    scoring {
        INTEGER scg_drw_number PK,FK
        TEXT scg_var_identity PK,FK
    }
    ticket_result {
        INTEGER tkr_drw_number PK,FK
        TEXT tkr_var_identity PK,FK
        TEXT tkr_type PK
    }
    method_draw_figure {
        INTEGER mdf_drw_number PK,FK
        TEXT mdf_var_identity PK,FK
        TEXT mdf_bar_id PK,FK
    }
```

**The ranking reports** (each is "as reported through a draw"):

```mermaid
erDiagram
    draw ||--o{ report_coverage : "rcv_drw_number"
    draw ||--o| track_ranking : "trr_drw_number"
    track_ranking ||--|{ track_result : "trk_drw_number"
    variant ||--o{ track_result : "trk_var_identity"
    draw ||--o| method_ranking : "mtr_drw_number"
    method_ranking ||--|{ method_result : "mth_drw_number"
    variant ||--o{ method_result : "mth_var_identity"
    draw ||--o{ hit_rate : "hit_drw_number"
    variant ||--o{ hit_rate : "hit_var_identity"
    event ||--o{ hit_rate : "hit_evt_id"
    measure |o..o{ event : "evt_same_test_as_mea_id"
    measure ||..o{ sort : "srt_mea_id"
    track_result {
        INTEGER trk_drw_number PK,FK
        TEXT trk_var_identity PK,FK
        TEXT trk_type PK
    }
    method_result {
        INTEGER mth_drw_number PK,FK
        TEXT mth_var_identity PK,FK
    }
    hit_rate {
        INTEGER hit_drw_number PK,FK
        TEXT hit_var_identity PK,FK
        TEXT hit_type PK
        TEXT hit_evt_id PK,FK
    }
    report_coverage {
        INTEGER rcv_drw_number PK,FK
        TEXT rcv_kind PK
    }
```

**The two OV-1 series:**

```mermaid
erDiagram
    ov1_series ||--o{ ov1_line : "ovl_ovs_id"
    draw ||--o{ ov1_line : "ovl_drw_number"
    ov1_series ||--|{ ov1_lambda : "ovd_ovs_id"
    ov1_line ||--o{ ov1_log : "ovg_ovs_id, ovg_drw_number"
    ov1_lambda ||--o{ ov1_log : "ovg_ovs_id, ovg_ovd_index"
    ov1_line ||--|{ ov1_weight : "ovw_ovs_id, ovw_drw_number"
    ov1_line ||--o{ ov1_member : "ovm_ovs_id, ovm_drw_number"
    ov1_line ||--o{ ov1_computed_in : "ovc_ovs_id, ovc_drw_number"
```

**Notes on the lines.**
- A ticket's number must be one of its forecast's numbers for that barrel: that is the dashed line into
  `ticket_number`, whose own key ends in type and position (the ticket's order), not in the number.
- A scoring has exactly two ticket results, TOP and WORST, and one method figure for each barrel.
- `source_file` names a draw, a variant, both or neither, according to the file.

**Tables that stand alone** (looked up by key, with no enforced link): `main_hit_chance`, `division`,
`results_version`, `dictionary`.

**Joins that are real but not enforced** (the diagram shows enforced keys only):

| From | To | On |
|---|---|---|
| `forecast`, `scoring` | `results_version` | the results version and its SHA-256, together |
| `ov1_member` | `variant` | `ovm_variant_identity = var_identity` |
| `ticket_result` | `track_result` | draw, variant and type |
| `ticket_result` | `division` | `tkr_division = dvn_number` |
| `track_result`, `method_result` | `measure`, `sort` | by the field's name |

Why each is not enforced:
1. **Results version:** a repaired ledger can lack an old version. The gap is shown and never invented (coverage
   2.2); `v_results_version_unmatched` lists any.
2. **OV-1 cohort:** an old cohort can name a variant since retired, which has no row here (the owner, entry 1369).
3. **Ticket result and track:** a draw's own result beside the report through that draw. They are related by key
   but neither is the other's parent: one exists without the other at a draw whose CSV is not loaded.
4. **Division:** 0 means "scored, and no prize", and is not a division.
5. **Measures:** the measure is in the field's name. The tall views make it a value, which then joins to `measure`.

**Views are apart from tables:** section 6 lists each with its sources.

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
| `forecast` (fct) | a TARGET line | draw, variant |
| `forecast_number` (fnm) | a number of a barrel in a FORECAST | draw, variant, barrel, number |
| `ticket_number` (tkn) | a number of a TOP or WORST ticket | draw, variant, barrel, type, position |
| `scoring` (scg) | a SCORE line | draw, variant |
| `ticket_result` (tkr) | a scored ticket | draw, variant, type |
| `method_draw_figure` (mdf) | a variant's figures at a scored draw, for a barrel | draw, variant, barrel |
| `report_coverage` (rcv) | a draw and a kind of CSV | draw, kind |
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

**Where each comes from:**

- **LOADER:** `build` (the markers of coverage 2.8); `source_file`; the flag in `draw`; much of `report_coverage`.
- **IN `GAME_DEFINITIONS.json`:** `game`, `barrel`. **CALC by `fair_laws.laws_of_game`:** their fair values (MR11's
  among them), `main_hit_chance`, `division`.
- **CALC from the reports' own registry:** `measure`, `sort`; and `event` from `hit_rates.events_of`.
- **IN the results ledger and file:** `results_version` (no times); `draw`; `drawn_number` in recorded order.
- **IN `VARIANT.json`, the list headers, the science identity and `IN_PLACE_SINCE.json`:** `variant`.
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

## 5. The field report, the dictionary and the source mapping

1. **The compact field report:** `exchange/Claude_R052_Stage_3_Field_Report_v0_1_20261223.md`, made from the sketch by
   `make_field_report.py`: every table and view, every field, its type, its place in the key, whether it may be
   empty, and what it refers to, with the sketch's own note. **Incomplete at v0.1, and said so:** plain fields rely
   on their names; the difficult ones are in section 4.4. The wide tables' measure fields are covered by shared
   definitions (a measure's parts are the same for every measure), as R-052-DMD allows.
2. **The source mapping** is section 4.2 at table level. At field level it is the dictionary's `dic_source`: the
   file and the exact heading or key. For the CSVs that is each field's own heading; for the lists, the key's path
   in the line (`content.barrels.MAIN.scores`, `envelope.computed_in.pc`).
3. **The dictionary table** (D9) is supplied with the definitions and loaded at every build. The field report then
   becomes the output of one query, and a test fails if any field of any table or view has no entry. The reviewer's
   caution stands: such a test cannot tell that a meaning has gone out of date; review does that.
4. **For measures and rankings** the dictionary gives what R-052-DMD asks: the population compared, the denominator,
   which direction is better, the window in draws, ties and bounds. Most of it comes from the reports' own column
   words (`csv_columns_text`), reused and not rewritten.

## 6. Supplied views (each labelled derived; none stores anything)

| View | One row is |
|---|---|
| `v_draw_wide` | a draw, with its numbers on one line (D3) |
| `v_target_coverage` | a variant and a draw from its first target on: scored, NO_FORECAST, pending, or a hole |
| `v_forecast_number_rank` | a forecast's number with its mid-rank |
| `v_ticket_number_hit` | a ticket's number, and whether it was drawn |
| `v_track_running` | a track at a scored draw: hits so far, less luck |
| `v_track_measure` | a track, a draw and a measure (the tall form) |
| `v_method_measure` | a whole method, a draw and a measure |
| `v_at_a_glance_counts` | a track through a draw: how many tests stand at 2 or beyond |
| `v_results_version_unmatched` | a forecast or score whose results version has no ledger line |
| `v_ov1_line_numeric` | a series' draw with Z as a number |
| `v_dictionary_report` | the field report |

- **In the sketch today:** `v_draw_wide`, `v_target_coverage` and `v_track_measure` (the last with one measure). The
  rest are named here and written at stage 4.
- **Made from:** `v_draw_wide` from `draw` and `drawn_number`; `v_target_coverage` from `variant`, `draw`, `forecast`
  and `scoring`, by outer joins; `v_forecast_number_rank` from `forecast_number`; `v_ticket_number_hit` from
  `ticket_number` and `drawn_number`; `v_track_running` from `ticket_result` and `barrel`; the two measure views
  from the wide tables by UNION ALL, one part for each measure; `v_at_a_glance_counts` from `v_track_measure` and
  `measure`; `v_ov1_line_numeric` from `ov1_line`; `v_dictionary_report` from `dictionary`.
- **Their limits:** `v_at_a_glance_counts` counts tested measures only, by the conservative bound, as the workbook
  does. `v_track_running` reproduces the Draw detail sheet's running totals, and blocks of 50 are a query on it.
  `v_ticket_number_hit` shows, for Oz Lotto, which supplementary a number matched (choice 4: inspection only).
  `v_results_version_unmatched` is normally empty. A view's numeric reading of exact text is a reading, not the
  authority.

**To be read rightly:** joining `ticket_result` to `forecast_number` multiplies each ticket by the numbers of its
barrel (35 and 20, or 47). The examples show the join and the count that goes wrong without care (R4 A2).

## 7. The loader

### 7.1 The steps

1. **Start.** Say the tree, the game and what is about to be done. Take the tree's existing lock (position v0.4);
   refuse if a command holds it.
2. **Accept the source** by the five conditions of coverage section 6: the results against the ledger's last line;
   the science identity against the files and software, with no block recorded, and the loader's own roster check;
   the latest local job entry covering the game, finished at N; no failure that bears on the game but a report-only
   one; and the checks of step 6. Any refusal ends here, with the reason and what to do.
3. **Decide what is included** (the owner's rule): each variant with its software in the tree, supporting the game
   and with no valid retirement file. What is left out is named and counted for the validation report only.
4. **Make a new database file** under a working name (`.building`), from the versioned SQL files.
5. **Load, parents before children:** the game and its fair reference; the ledger; the draws and their numbers
   (through N, then N + 1 with no result); the variants; each variant's forecasts and scores; the method figures
   (CALC, by `report_inputs.load_game` and `method_table.MethodHistory`, counted as the reports count them); the
   three kinds of CSV for every draw whose file is valid and current; both OV-1 series; the dictionary; `build`.
6. **Check the finished database** (7.2). On any failure the working file is removed, and no database is made.
7. **Finish:** `PRAGMA optimize`; close; give the file its name, `DB_<GAME>_d<N>_<yyyymmdd>_<hhmmssmmm>.sqlite`:
   the PC's local time to the millisecond, as the owner asked, for example
   `DB_POWERBALL_d1596_20261223_025612347.sqlite`. Print and save the validation report beside it, under the same
   name. Release the lock.

- **No build overwrites, replaces or removes a database, ever** (the owner's "yes"). Every earlier database stays
  exactly as he left it, his research in it. Which to keep and which to delete is his.
- **So nothing thinner can quietly take the place of something fuller:** both files are there, and each one's
  validation report says what it holds. v0.1's rule for that case is not needed.
- **A CALC value the coverage requires and the reviewed code cannot give** fails the build, choice 7
  notwithstanding.
- **A refusal at discovery names no game, so it stops both games' builds.**

**It writes only inside the `DB` folder.** It runs no report, no research job and no updater, and never fills a gap.

### 7.2 The checks on the finished database

- SQLite's own: `PRAGMA foreign_key_check` and `PRAGMA integrity_check`, both clean.
- **Draws:** exactly one row for each draw from the game's first through N + 1; `drw_has_drawn_results` true through
  N and false at N + 1; each draw through N has every number of its roles once, valid for its barrel.
- **Expected keys, both ways** (the owner's inner and outer joins): for every included variant and every draw from
  its first target through N + 1 there is exactly one forecast; every FORECAST through N has a scoring; nothing
  exists outside those keys. `v_target_coverage` shows no hole.
- **Each forecast:** every number of each barrel once; places 1 to the barrel's size, each once; the scores never
  rising along the places; TOP the first places and WORST the last, as the reviewed code itself requires.
- **Each scoring:** its content digest is its forecast's; its copy of the drawn numbers equals the results (D8).
- **Method figures:** one row for each scoring and barrel; the means equal the totals over the numbers drawn.
- **Reports:** for each loaded CSV, the rows loaded equal the file's rows for included variants, and the rows left
  out are all of excluded variants; every heading was mapped or is the one not imported.
- **Counts reconciled** against the science identity's own figures for each included variant (last target, last
  scored) and against the file sizes and digests it records.
- **The fair reference** agrees with each CSV's own `fair_rate` and expectations, like compared with like.

### 7.3 The validation report (a text file in `DB`, and printed)

The tree, game and N; the five acceptance conditions, each passed or the reason; what was included; **what was left
out and why** (folders with no method software; retired variants); the report coverage by draw and kind, with what
was not loaded and why; any report-only failure set aside; a failed backup note; the row count of each table; the
time taken and the file's size. It is the only place the omitted names appear.

### 7.4 When a database is out of date

Building is by the owner's explicit command (agreed for the first version). On opening, the supplied start-up
compares the `build` row with the tree as it is now and says which evidence matches: the results, the science
identity, the report inventory, the reporting part, the facility's own definition. It warns; it does not refuse.

## 8. The owner's own work: in the game's database (his direction, entry 1381)

**His words:** "I prefer a single db per game with everything in it and I save my research within the data DB that
the research was created from. If I cannot manage that DB and not lose it then I deserve what I get."

**The arrangement.** He opens a built database and works in it: his tables, indexes, views and triggers sit beside
the supplied ones in the one file.

- **Everything SQLite offers works,** because it is one file: foreign keys from his tables to the supplied ones are
  enforced, and his stored views can use any table.
- **In memory,** one database is loaded, worked in, and saved back whole to its file (or to a new one). Stage 5
  measures it on both PCs against 75% of physical RAM.
- **What is his:** every object whose name the supplied definition does not make. No naming rule, no registration.
  The tools work it out by comparing the database with the definition it was built from.
- **The care of the file is his.** No supplied machinery guards a database he is working in.

**Backing up and carrying forward** (each shown by execution on invented rows; `check_single_database_output.txt`):

| What he wants saved | What he gets |
|---|---|
| The schema alone | an `.sql` file that makes the same empty database |
| A table's rows | a CSV with its headings |
| Everything | a second database file, a whole and sound copy |
| His own work alone | an `.sql` file: his tables, their rows, his indexes and views |

- **His own work loads into a newer build** by running that `.sql` file there. In the test his rows arrived exactly
  (empty values and quotes included), his view worked, and no foreign key was broken. His triggers would be
  written out the same way; the test had none.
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
2. `drw_number` is the key of `draw` and leads every key that has a draw. It is the only time axis.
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
12. Shown on a planted hole (section 11), and supplied as an example for his own use.
13. A hole stops the build. The validation report names the variant and draw, and the command that mends it. A
    database that loaded therefore has no hole.
14. Measured at stage 5 on both PCs.
15. Ceilings by arithmetic until then.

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
- **In PROD today** almost no ranking history would load (entry 1378), so the same design gives a much smaller
  database there until the owner decides about filling it.

## 11. What was executed, and what was not

- **Executed, on invented rows, on Linux with SQLite 3.53.1:** `check_model_sketch.py`. The sketch makes 33 STRICT
  tables and 3 views; every field begins with its table's acronym; fourteen statements that must be refused are
  refused, each for its own reason; the coverage view tells scored, NO_FORECAST, pending and a hole apart; a table
  of 616 fields and a view of 38 parts work. Output: `check_model_sketch_output.txt`.
- **Executed for v0.2, likewise on invented rows:** `check_single_database.py`: his table, index and view inside the
  data database, his foreign key enforced; the schema, a table, the whole database and his own work each written
  out; his work loaded into a newer build; one database worked in in memory and saved back. Nine checks, all as
  expected. Its first run marked the whole-database copy wrong: the check compared the order in which SQLite
  lists objects, which that copy changes; the content was the same and the comparison was corrected (entry 1381).
- **Not executed:** anything on Windows or on a real tree; any load of a real file; any timing or size. The sketch's
  two wide tables show one measure only. The diagrams were not drawn by me: GitHub draws them when the paper is
  opened there, and whether they are legible enough is for the owner's eye and the reviewer's.

## 12. For paper B, and for stage 4

- **Paper B (v0.2):** the `DB` folder's supplied files and names; the commands; routes P1 and P3 with what
  each costs in rebuilds; the installed record's transition; the file-form and rulebook lines; backups; Git in DEV;
  how the second PC takes part in the stage 5 trial without an early PROD installation.
- **Tests at stage 4, on invented data:** each check of 7.2 with a planted fault; the owner's rule (a folder with no
  software and a retired variant left out and named; an unreadable retirement file a fault); C7's isolation (no
  forecast changes whether the `DB` folder is absent or full); agreement of the method figures with the workbook's
  own row producers; a failed build leaving no database and every existing one byte for byte the same; his work
  written out and loaded into a newer build.

## 13. Differences from what the owner decided or was shown before (one line each)

- A score line's copy of the drawn numbers is checked and stored once; the coverage list had it stored (D8).
- The retirement draw and reason are used to decide inclusion and are not fields, as included variants have none.
- The build's stamp is stored as an identifier, and no other date or time (D6); the coverage list left it open,
  and v0.1 stored none.
- His research lives in the game's database (his direction); v0.1 recommended a separate file, and the position's
  A-4 had no supplied tool writing to a checked database.
- Each build makes a new file and never overwrites one (his "yes"); the position and v0.1 had a build replace the
  database in place.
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

END.
