# R-052 stage 3, paper A: the data model and the loader (v0.8, RATIFIED as RAT-193)

**RATIFIED by the project owner on 24 December 2026 as RAT-193 (his "yes to all", 00:43; decision log entry 1411).**
This is `exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_7_20261224.md` (v0.7, passed by the reviewer:
`exchange/ChatGPT_R052_Stage_3_v0_7_Confirmation_20261224.md`, `ff1cb2f5`) with its status words changed and the
wording points of that confirmation taken in: in N3, "ordinary runs can leave them while all three remain and nothing
else makes them again" for "that run and every later one would leave them". No rule differs from v0.7. **How to read
it now:** every "lean" of his in it is his decision; every point put "for him to weigh" is decided as recommended (N1;
N2; N3, option (a)); "proposed" and "for his ratification" mean ratified. The names in it stay starting points, as he
leant on E9. **Ratifying it authorised no build, install or run: stage 4, the build, needs his separate GO.** The
other paper is `doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md`; the two were ratified together.

**What v0.7 changes: two sentences (N3; 7.2A).** "All three CSVs of a draw" is what it takes for old files to survive
a later reporting run. A database built straight after the CSV format is switched on, before any reporting run, can
meet even one of them. No rule changes. (`exchange/Claude_R052_Stage_3_Response_To_v0_6_Check_20261224.md` has the
rest.)

**What v0.6 changed: wording only, as the reviewer's final confirmation asked. No rule of this paper changes.** (Paper
B v0.6 does change, on the owner's directions of 23 December;
`exchange/Claude_R052_Stage_3_Owner_Directions_And_v0_6_20261223.md` lists everything.)
- **"current" is said to be current by the inventory and the settings:** a working classification, not proof of where
  a file came from (N3; 7.2A; 7.3);
- **a left-behind CSV "can survive", not "survives":** it needs all three CSVs of a draw to be left, since one missing
  makes all three again; and the cure is complete only when the database is built again after the reports are (N3;
  7.2A; 7.3);
- **check 7 "catches differences in the checked counts":** v0.5 said it catches a file made from other science, which
  is more than counting shows; and the check is set out for each of the three files in the columns that file has
  (7.2A);
- **the reviewer traced N3's sequence in the code; neither AI has run it** (section 14 said "tested").

**What v0.5 changed (the reviewer's focused check of v0.4,
`exchange/ChatGPT_R052_Stage_3_Focused_Check_v0_4_20261223.md`, `6f7f44dd`, CONDITIONAL PASS; each finding checked
independently and answered in `exchange/Claude_R052_Stage_3_Response_To_Focused_Check_20261223.md`):**
- **section 7.2A, "current":** a fourth condition (the reporting part still keeps CSVs: the format is switched on
  now); **the limit of the evidence stated plainly;** and a seventh check of each file, its counts against the
  database's own rows. The reviewer found a case that v0.4's rule would have loaded as current and was not; it is
  confirmed in the code;
- **N3, a new point for the owner** (section 2): what "current" cannot see, and the choice that follows;
- **N2:** the reviewer has withdrawn its exception; the two AIs now agree;
- **section 8:** "all or nothing" is a promise about the database, not about a CSV; what trying a carried view can and
  cannot show; and a plain warning for commands that change things when no file is named;
- **the build's reports end `.build_report.txt`** (7.1, 7.3), so that one ignore line fits them and nothing of his;
- **section 4.5:** a database in memory has its rollback journal in memory, not none;
- **section 5.1:** two dictionary entries reworded. **The sketch and its two generated documents stay at v0.3: no SQL
  changes.**

**What v0.4 took in (unchanged):**
- **the owner's leans on every open question** (entries 1390 to 1398; his words are in
  `exchange/Owner_R052_Stage_3_Leans_20261223.md` and `..._Leans_Second_Part_20261223.md`). They are leans, recorded
  as such: section 2 lists each, and what this paper now does with it, for his ratification;
- **the reviewer's second review** (`exchange/ChatGPT_R052_Stage_3_Leans_Recheck_And_Reconciliation_20261223.md`,
  `ae0a1842`, CONDITIONAL PASS) and its addendum (`exchange/Owner_Relayed_R052_Reviewer_Addendum_20261223.md`). Every
  finding is answered, one by one, in `exchange/Claude_R052_Stage_3_Response_To_Second_Review_20261223.md`;
- **Claude's own reconciliation** of both papers against everything the owner decided, leant to or kept open before:
  `exchange/Claude_R052_Stage_3_Reconciliation_v0_4_20261223.md`. It found the two losses he had already found, and
  ten smaller ones, most of them a sentence (section 13 here, section 15 of paper B).

**In this paper:**
- **the model, v0.3 of the sketch:** 38 tables and now all 17 views written and run; his drawn order, two flags and
  one-line view for each game (D3); `_FRACTION` names (D5); table and view descriptions in the dictionary (D9); four
  faults of v0.2 the reviewer found, put right (4.3);
- **section 5.3:** two patterns for a measure's parts, a track's and a method's, in the reports' own words; one did
  not fit all;
- **section 7.2A:** which draws can have a report is a set, not a range; what the inventory cannot say is stored as
  not known; a file's headings must be exactly the expected set; where one bad file is left out and where the build
  stops;
- **section 7.1:** the build's own list of what it made is written before the final checks, and the finished file is
  checked again before it takes its name;
- **section 7.4 and 8:** claims narrowed to what the evidence supports.

**With it:**
- `exchange/Claude_R052_Stage_3_DMD_v0_3_20261223.md`: the diagrams, references, keys and view contracts, generated;
- `exchange/Claude_R052_Stage_3_Field_Report_v0_3_20261223.md`: the field report, generated;
- under `exchange/CLAUDE_WEB_TOOLS/r052/`: `model_sketch_v0_3.sql` with `model_sketch_v0_3_POWERBALL.sql` and
  `model_sketch_v0_3_OZLOTTO.sql`; `dictionary_seed_v0_3.py`; `sketch_reader_v0_3.py`; `check_model_sketch_v0_3.py`,
  `map_report_headings_v0_3.py` and `check_sql_practices.py`, each with its printed output; `make_dmd_v0_3.py` and
  `make_field_report_v0_3.py`. Earlier versions stay, superseded.

**Basis:** the owner's decisions (RAT-192, entries 1367 to 1373, 1381 to 1388) and leans (1390 to 1398); the coverage
list v0.5; R-052-DMD (`556091f1`); the reviewer's position v0.4 with A-1 to A-7; the owner's
`doc/draft_data_model_thoughts`; his settings (the notes' section 3A); the two counts (entries 1377 and 1378). A
static reading of `a_p_r_i_r_DEV` at `ae018694` for the form of every source record and for each statement about the
reporting part below. No result file was read.

## 1. In one page

**What it is for (the owner's aim, kept at the head as the reviewer asks):** to let him investigate the behaviour and
performance of the forecasting methods, one by one and together, and questions nobody has thought of yet, in SQL and
Python, without assembling hundreds of files each time. The database is a tool for asking; the reviewed programs'
figures remain the project's results.

- **One database file for each game, with everything in it** (his decisions): the project's data, and whatever
  research tables, views and indexes he makes there. Built whole by a loader, never patched.
- **38 tables in seven groups,** mostly in third normal form: the build and the game; the accepted results; the
  variants; forecasts and what became of them; the ranking reports; the two OV-1 series; tracing and a dictionary.
- **The owner's central row is there twice, as he described it:** `ticket_result`, one row for each draw, variant and
  type (TOP or WORST) with that ticket's matches and division; and `track_result`, one row for each draw, variant and
  type with every reported measure and ranking through that draw.
- **Every forecast is kept to the number:** each number's score and frozen place, and both tickets in order.
- **A draw's numbers are rows,** each with its drawn order and his two flags, and **a view shows a draw on one line**
  in each game's own form (`as_drawn_ball_1` to `7`, then `powerball_ball`, or `as_drawn_supp_ball_1` to `3`).
- **`drw_has_drawn_results`** is a stored field of the draw record, set by the loader (his requirement).
- **The loader** checks the tree's evidence first, builds a new file, and checks the finished database. Each build is
  a new file named by game, last draw and the time of the build; no build ever overwrites or removes a database. A
  build that fails leaves no database.
- **His work can be saved and carried forward:** the schema, any table, the whole database, or his own objects alone
  as an SQL file that loads into a newer build.
- **Shown by execution on invented rows:** the sketch is valid STRICT SQL in both games' forms; its keys refuse what
  they should, each for its own cause, and accept the valid rows v0.2 would have refused; all seventeen views give
  what this paper says, each with the type its dictionary entry states.
- **Every field has a stated meaning, origin and source** (487 of them), and the diagrams, keys, view contracts and
  field report are generated from the SQL, so they cannot differ from it.

## 2. The owner's leans, and what this paper does with each

**Leans, not decisions, until he ratifies.** "As recommended" means the lean is v0.3's recommendation.

| # | The question | His lean (entries 1390, 1393) | In v0.4 |
|---|---|---|---|
| D1 | What identifies a variant | Keep the slash: `E_002/RECUR_MEAN_ALL_V1` | As recommended; unchanged |
| D2 | A track's measures | "robust lean yes": one wide row, with a tall view | Unchanged; the trial confirms (4.6) |
| D3 | A draw's numbers | A drawn-order field; two flags; a one-line view a game | Done: 4.2, 4.3, section 6 |
| D4 | The naming pattern | As recommended; views begin `v_` | Unchanged (they did already) |
| D5 | Exact fractions | The number's name with `_FRACTION` | Done: twelve pairs (section 3) |
| D6 | The build's stamp inside | As recommended | Unchanged |
| D7 | Where his research lives | **Decided:** in the game's database | Section 8; his `.sql` files can be run |
| D8 | A score's copy of the numbers | As recommended, in as-drawn order | Stored once; checked in every barrel |
| D9 | The field descriptions | A text file AND a table; tables and views described too | Done: section 5.4 |
| F1 | One ranking CSV absent, stale or faulty | As recommended; "say what why where loudly" | Section 7.2A and 7.3 |

**D7, his question:** "for non py queries etc I will probably save the sql's in individual files, I wonder if I can
later call them from the cmdline tool?" Yes, both ways: `DB_QUERY.bat <database> my_file.sql` runs a file and shows or
saves the answer, and inside the SQLite shell `.read my_file.sql` does the same (paper B, section 4).

**Three points are for him to weigh here, each with a recommendation (N1 and N2 from v0.4; N3 new in v0.5):**

1. **N1. Where "leave out one bad report" ends and "stop the build" begins (F1's boundary; the reviewer's proposal).
   (recommended)** Before reading any CSV, the build compares the column lists the tree's own reporting part makes
   with the lists the database's definition expects. If they disagree, the software does not fit and the build stops,
   whatever the files look like. If they agree and one file's headings are wrong, that one file is damaged: it is left
   out, named, and the rest is loaded. The same for values: one file with a value of the wrong form is left out; a
   reviewed function that fails or answers in another shape stops the build. **The alternative:** stop on any unknown
   heading in any file (v0.3). It lets one damaged old file block every build.
2. **N2. A draw the inventory marks "pending" has none of its three CSVs loaded until the reports have been run again.
   (recommended; the reviewer now agrees)** A draw stays pending when its workbook could not be replaced (open in
   Excel), and also when a reporting run was stopped part way and left an old CSV beside newly recorded inputs. The
   tree keeps nothing that tells the two apart (section 7.2A has the sequence), and the reporting part itself treats a
   pending draw as "make every kind again". So the CSVs are left out, with the reason and the remedy: close the
   workbook and run `Run_Reports.bat`. The other draws and the science are untouched. **The alternative:** load them
   where the status file agrees. It would sometimes load a stale CSV as current. The reviewer first asked for that
   and, on the sequence, has withdrawn it (`6f7f44dd`).
3. **N3. What "current" cannot see: accept a small, stated risk, with its cure named. (recommended; new, from the
   reviewer's finding)** The loader can only go by what the tree's report inventory says, and the reporting part
   writes that inventory **before** it removes the files it no longer wants. If a reporting run ends in that gap **at
   a time when the CSV format was switched off**, old CSVs can survive that the inventory no longer accounts for;
   switch the format on again, and a database built before the next reporting run would take any of them for current;
   where all three CSVs of a draw were left, ordinary runs can leave them while all three remain and nothing else
   makes them again, and would then take them for current too. No evidence the tree keeps can show it (7.2A). **What
   the design does about it:** no CSV is loaded while the format is switched off; every loaded file's counts must
   agree with the database's own rows, which catches differences in the checked counts and no more; and the limit is
   said in the guide and at the head of every validation report, with the cure. **"Current" therefore means current by
   the inventory and the settings,** not proof of where a file came from. **The choice:** (a) accept what remains,
   which needs four things together: a change that makes held reports stale, the reporting software's above all; the
   CSV format switched off; a reporting run that ends after it has written its inventory and before it has finished
   its removals (stopped in that short gap, or failing on a CSV that another program holds open); and the format
   switched on again. Where he knows or suspects that happened: close whatever holds a file open, complete one
   `Run_Reports.bat ALL` with CSV on, then build the database again, since a refresh of the reports does not change a
   database already built (recommended; the reviewer agrees: `e8b32e89`); or (b) make `Run_Reports.bat ALL`, with CSV
   on, a standing step before any build whose reported figures are to be relied on: certain, at the cost of that run's
   time each time. **Beside the choice, and not proposed here:** the same gap exists in the reports themselves today,
   database or no database. Closing it is a change to the reporting part, shared code, for a separate joint assessment
   and his decision if he wants it.

**The alternative to each of D1 to F1, and why it is not recommended** (kept from v0.3; none is lost by his leans):

1. **D1:** a number given to each variant at each build. Smaller, but it changes whenever the roster changes, so
   research carried from one build to the next would point at the wrong variants. His first thought, a dash for the
   slash, works too (all 106 names use only letters, digits and underscores); it was set aside by him because the
   engine, the reports and the OV-1 records all write the slash, so a name copied from a report would not match.
2. **D2:** one stored row for each measure. Awkward for his usual question (the values for a method and draw), and the
   tall view gives that form anyway. Section 4.6 says what the trial must confirm, and the fallback.
3. **D3:** seven or eight columns in the draw record, as his draft had it. Harder to join to forecasts and to study
   the numbers themselves, and empty at the pending draw. His lean keeps rows and adds the one-line view, which gives
   both.
4. **D4:** any pattern he prefers. A change of pattern is one find-and-replace before the build.
5. **D5:** the number alone. It loses an exactness the reviewed code has, and saves almost nothing.
6. **D6:** no stamp inside the database. Then a file he renames or copies no longer says which build it is.
7. **D8:** the numbers stored with every score line, 106 times a draw, all equal by the build's own check.
8. **D9:** a document kept by hand, which can drift from the database it describes; or the table alone, which cannot
   be read without opening a database.
9. **F1:** stop the whole build for one bad report. He chose already (choice 7) that a report-only failure does not
   stop a game's science.

**The reviewer's recommendations (`ae0a1842`, A2):** yes to each lean. It adds, and this paper takes in: drawn order
relative to the role, with no order implied across barrels (D3); the exact-only OV-1 texts kept as they are (D5); the
stamp never a scientific time axis (D6); every scored barrel checked, the TARGET line's own digest too (D8); the
dictionary's size measured (D9).

## 3. Names (a proposal; nothing is settled)

- **Tables:** lower case, singular, in full words: `draw`, `forecast`, `ticket_result`.
- **Acronyms:** three letters, each used once (checked by the script): `drw`, `fct`, `tkr`. Every field begins with
  its table's acronym and an underscore (position v0.4, R1 A2).
- **A field that refers to another table** carries that table's field name after its own acronym: `fct_drw_number`
  refers to `drw_number`. A second reference to the same table says its role: `var_first_target_drw_number`,
  `var_last_scored_drw_number`.
- **An exact fraction is two fields (his lean, D5):** an ordinary number, and beside it the same name with
  `_FRACTION`, the exact text `p/q`: `dvn_fair_chance` and `dvn_fair_chance_FRACTION`. Twelve such pairs; the check
  holds that every `_FRACTION` has its number. Text that is exact and is not a fraction keeps `_text` (`ovl_z_text`),
  with a view that reads it as a number.
- **A variant's identity keeps its slash (his lean, D1):** it is data inside quotes, never a field or a file name.
- **A measure's fields** keep the reports' own name, with `.` and `-` written `_`: the CSV's `MR7.MAIN.Z_low` is
  `trk_MR7_MAIN_Z_low`.
- **Rankings, by the owner's pattern** (the acronym, `_RANKING_`, the thing): the CSV's `MR7.MAIN.Z.rank` is
  `trk_RANKING_MR7_MAIN_Z`. The thing is the full sort, so that MR7.MAIN's three rankings (Z, RATE, RAW) stay apart. A
  sort's tags: `trk_RANKTAGS_MR7_MAIN_Z`.
- **Views:** `v_` and a name; every field of a view carries the view's own acronym (`vtc_` for `v_target_coverage`).
  In the one-line view of a draw his field names follow that acronym: `vdw_as_drawn_ball_1`, `vdw_powerball_ball`,
  `vdw_as_drawn_supp_ball_1`.
- **Every heading of every ranking CSV has exactly one disposition** (the reviewer's B4;
  `map_report_headings_v0_3_output.txt` lists all 1,483 headings of the six CSVs with theirs):

| Disposition | Meaning | Powerball: tracks, methods, hit rates | Oz Lotto |
|---|---|---|---|
| KEY | part of the row's key, under the model's name (`line` is `trk_var_identity`) | 3, 2, 4 | 3, 2, 4 |
| ONCE | a fact of the file, the same on every row: validated, stored once | 11, 10, 3 | 11, 10, 3 |
| VALIDATED | checked on every row, not stored (`game`; `retired_from`, `retired_reason`) | 3, 3, 1 | 3, 3, 1 |
| NOT IMPORTED | read for form only (`foreign_lists_ignored`: it names omitted methods) | 1, 0, 0 | 1, 0, 0 |
| ROW | stored on the row, under the name the rule gives | 597, 201, 24 | 448, 107, 24 |

- **So the wide tables have** 600 fields (Powerball) and 451 (Oz Lotto) for tracks, 203 and 109 for methods; the
  hit-rate table has 29 in both, one of them the loader's own (4.4). No two stored names are the same when compared
  without regard to case (SQLite does not distinguish case in names).
- **`retired_from` and `retired_reason` are validated and not stored:** on every retained row they must be "-",
  because an included variant is not retired. Anything else there is a contradiction and that file is left out.
- **Kept beside every name:** the exact source heading, in the dictionary (section 5.4).

## 4. The model

### 4.1 The diagrams, references and keys (R-052-DMD): generated, in their own document

**`exchange/Claude_R052_Stage_3_DMD_v0_3_20261223.md`,** made by `make_dmd_v0_3.py` from what SQLite itself reports of
the sketch. It holds:

1. **a Crow's Foot diagram (Mermaid) for each of the seven groups,** every table present, with every field of its
   primary key, of a reference and of another unique key, marked PK, FK and UK in the table's own order;
2. **all 38 enforced references, numbered,** each with both ends field by field in sequence, the minimum and maximum
   at each end as SQL enforces them, and whether it is identifying. **A table held to one row by a CHECK on its key
   (`build`, `report_inventory`) gives its parent none or one child, never many** (v0.2's generator said "many" for
   R01, R02 and R17; the reviewer was right);
3. **apart from those, the cardinality the loader checks** (exactly two results for a score; exactly six log entries
   on a line; one figure for each barrel; one endpoint row for every draw): SQL cannot state these, so they are not
   drawn;
4. **every unique key of every table,** fields in order;
5. **the joins that are real and not enforced,** with the reason for each;
6. **all seventeen supplied views:** what each reads, as a diagram; each one's logical key; and how its rows are made,
   with where a join multiplies counts. The check holds each key unique on planted rows and each list of sources equal
   to what the view's SQL names.

- A diagram's line is labelled with its reference's number; the list beside it has both ends exactly.
- **No rendering is claimed.** GitHub draws the Mermaid text when the file is opened there.
- **The one place a retired variant's name can appear** in a database is an old OV-1 cohort (`ov1_member`), kept whole
  by the owner's express exception; that is why it is no foreign key.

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
| `event` (evt) | a kind of success (MR16), with its fair chance | `evt_id` |
| `results_version` (rsv) | a line of the results ledger | `rsv_version` |
| `draw` (drw) | a draw, from the first through N + 1 | `drw_number` |
| `drawn_number` (dnm) | a number drawn at a draw | draw, role, drawn order |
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
| `report_endpoint` (rep) | a draw of this database, as an endpoint of ranking reports | draw |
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
| `supplied_object` (sob) | an object the build made, described if a table or view | `sob_name` |
| `dictionary` (dic) | a field of a supplied table or view | table, field |

**Where each comes from:**

- **LOADER:** `build` (the markers of coverage 2.8); `source_file`; the flag in `draw`; the two flags and the barrel
  of `drawn_number`; `report_endpoint`'s draws and whether a report can run to each; much of `report_coverage`;
  `supplied_object`, written **before** the final checks (7.1).
- **IN `REPORT_INVENTORY.json`, the report settings and `made_times.csv` (status only):** `report_inventory`,
  `report_setting`, and the held, pending and workbook-asked marks of `report_endpoint`, which are NULL where no
  inventory could be read.
- **IN `GAME_DEFINITIONS.json`:** `game`, `barrel`. **CALC by `fair_laws.laws_of_game`:** their fair values (MR11's
  among them), `main_hit_chance`, `division`.
- **CALC from the reports' own registry:** `measure`, `sort`; and `event` from `hit_rates.events_of`.
- **IN the results ledger and file:** `results_version` (no times); `draw`; `drawn_number` in drawn order.
- **IN `VARIANT.json`, the list headers, the science identity and `IN_PLACE_SINCE`:** `variant`, `variant_game`.
- **IN `forecasts.jsonl`:** `forecast`; `forecast_number` (the line's `scores` and `ranking`); `ticket_number` (its
  `top` and `worst`).
- **IN `scores.jsonl`:** `scoring`, `ticket_result`.
- **CALC by `method_table.MethodHistory`** (choice 6, by M-1): `method_draw_figure`.
- **IN the three kinds of ranking CSV:** `track_ranking` and `track_result` (`rank_<GAME>_d<draw>.csv`);
  `method_ranking` and `method_result` (`..._methods.csv`); `hit_rate` (`..._hit_rates.csv`).
- **IN the two series files:** the seven `ov1_` tables (header and lines).
- **Supplied with the definitions:** `dictionary`, and the descriptions in `supplied_object`.

**"Draw" has two uses in the keys, kept apart in the words:** in `forecast` and `ticket_result` it is the draw the
forecast was for; in `track_result`, `method_result` and `hit_rate` it is the draw the report runs through. The key is
the same shape, the meaning differs, and the dictionary says so for each table.

### 4.3 Third normal form, and where the model departs from it on purpose

Each departure says what is repeated, why, which value is the authority, and how the build keeps them in step.

| # | The departure | Why |
|---|---|---|
| 1 | `drw_has_drawn_results` follows from N | The owner's requirement: a real field, not a view |
| 2 | In the wide tables an exact measure's sigmas and Z follow from its logarithms | The reports' own values |
| 3 | `mdf_mean_mid_rank`, `mdf_mean_frozen_place` follow from totals | They are the figures the workbook shows |
| 4 | A `_FRACTION` text beside its number | Exactness kept, and a number to compute with (his lean) |
| 5 | Several words in one cell: tags, missing reasons | Kept as reported; splitting would be a new reading |
| 6 | `var_family` and `var_name` beside `var_identity` | He will filter by family |
| 7 | `fnm_frozen_place` beside the score | The stored order is the authority: ties are frozen |
| 8 | `dnm_is_supplementary`, `dnm_is_powerball`, `dnm_bar_id` follow from `dnm_role` | His flags (D3); joins |
| 9 | `hit_k_3_is_attainable` follows from the five cells after it | Two different empties told apart (4.4) |

The authority for each, and what keeps the copies in step:
1. The accepted results. The build fails on any difference (section 7.2).
2. The CSV. Nothing is recalculated; each cell is loaded as written. **For an approximate measure Z does not follow
   from the tails at all:** it is a normal figure of its own, and the eight tail fields are empty by design (v0.3 said
   "sigmas and Z follow from the logarithms" of every measure, which was wrong).
3. The reviewed code's totals. The build checks each mean against its total and the count drawn.
4. The exact text. The number is made from it by the loader.
5. The CSV. The supplied views split tags where a question needs it.
6. The identity. A CHECK in the table holds the three together.
7. The line's `ranking`. The build checks that every number of the barrel appears once and the places run 1 to its
   size.
8. The role. Three CHECKs in the table hold the two flags and the barrel to it, so they cannot drift (shown refused).
9. The file's cells. CHECKs hold the five numbers present exactly when it is 1, and the loader checks the five cells
   agree.

**Dependencies documented and deliberately not split (the reviewer's N1; his requirement is predominantly 3NF, not
every wide row split):**

- `var_identity` and (`var_family`, `var_name`) are both keys of `variant`; the second is enforced as UNIQUE.
- A frozen place is part of an alternate key of `forecast_number` (enforced); it does not follow from the score.
- `hit_scored`, `hit_grid_tag` and `hit_low_n` are facts of the track and repeat on each of its events, as the CSV has
  them; the build checks they are the same on every event of a track at a draw. The authority is the CSV.
- A report's own facts (`tracks`, the yardsticks) are held once for each draw; the build checks that the file repeats
  them identically on every row. **They are the report's own, over its own population:** nothing is worked out again
  from the rows kept.
- A drawn number is unique in its barrel at a draw, so a supplementary is never also a main.

**What running the SQL has corrected:**
- **v0.2 of the sketch:** a CHECK that a loaded report is current and valid passed when either was NULL (it now
  requires each to be 1); a table keyed by one whole number took an empty key and gave it a number (such tables are
  WITHOUT ROWID).
- **v0.3 of the sketch (the reviewer's findings, each now a line of the check):** a hit-rate row of a track with no
  scored draw has no fair rate in the file, and v0.2 required one; five hit-rate cells can say "not attainable at this
  n", which v0.2 could not hold apart from "no scored draw"; an inventory's `reported_to` need not be a draw of the
  database, and v0.2 made it a foreign key; what an unreadable inventory cannot say was stored as "no", and is now
  NULL.

**Not departures, though they may look it:** a score line's own copy of the drawn numbers is checked and not stored
(D8); a report's population counts are stored once, in `track_ranking` and `method_ranking`, not on every row.

### 4.4 The fields that are easy to misread

- **Forecast score and ticket result.** `fnm_forecast_score` is the method's own score of a number, before the draw,
  in the method's own units; scores of different variants are not comparable. `tkr_main_matches` and `tkr_division`
  are what the ticket then did. The reports' Z and ranks are a third thing: a track's standing against luck.
- **Frozen place and mid-rank.** `fnm_frozen_place` is the number's place in the ranking as stored, ties broken once
  and frozen. A mid-rank gives tied numbers the middle of the places they share. MR5.FROZEN uses the first, MR5 the
  second. The mid-rank is a view (`v_forecast_number_rank`); the two are never merged.
- **Drawn order.** `dnm_drawn_order` is a number's place in the published order **of its own kind**: the mains 1 to 7,
  Oz Lotto's supplementaries 1 to 3, the Powerball 1. It is taken as the operator's drawn order by the owner's
  decision and is not verified as physical order. No order across the kinds is recorded; "as_drawn_ball_3" and
  "as_drawn_supp_ball_1" say nothing about which came first.
- **Division 0 and no row.** `tkr_division = 0` means a ticket that was scored and won nothing. A forecast with no
  `scoring` row was not scored: pending at N + 1, or a hole. A NO_FORECAST never has one. In
  `v_track_division_running` a nought is a real nought, and a track with no scored draw has no row at all.
- **`fct_result_was_on_file`.** The tree's bookkeeping when the line was written. It proves neither foreknowledge nor
  ignorance.
- **A reported rank.** `trk_RANKING_...` is the rank as reported, among the report's own population at that draw,
  which can include variants since retired. Gaps are kept and nothing is renumbered (the owner). It is NULL where the
  track is unranked in that sort. A rank is never worked out again from the rows present.
- **Which way is better.** For a track's measure a positive Z is more than luck gives. For a whole method's measure Z
  is positive **in the favourable direction**, which for MR5 is a LOWER rank. A method's `excess` is the TOTAL above
  luck in that direction, not the difference of the two per-draw figures beside it (5.3).
- **Three different empties in a hit-rate row.** A track with no scored draw has no figures at all, **not even the
  file's fair rate** (`hit_fair_rate` is NULL; the event's chance is always in `evt_fair_rate`). A scored track for
  which even every draw a success would not reach 3 sigma has `hit_k_3_is_attainable = 0` and its five cells NULL: the
  file says "not attainable at this n". A chance too small for a number is NULL with its logarithm beside it.
- **`trr_tests_in_scope`** is every distinct test of the GAME in scope: the tracks' tests and the methods' tests
  together (`reporting/measures.tests_in_scope`). The track CSV's own guide describes it as the tracks' alone. The
  value is stored as reported, the guide's words are kept as they are in `dic_report_words`, and the dictionary's
  meaning says what the code computes. **Noted, not proposed:** putting the guide's words right is a change to the
  reporting part, which makes every report again; that is for another day and another decision.
- **NULL in a report value** means what the CSV's `-` meant in that column, which the dictionary states for each:
  undefined by design, an unknown end of a bound, or no scored draw. An absent row is different: no report was loaded
  for that draw (`report_coverage` says why).
- **`inf` and `-inf`** are stored as SQLite's infinite REAL values, as written (shown in the tall view on a planted
  row).
- **`trk_last_ten`** is text, because its leading noughts matter.
- **`ovl_z_text`, `ovg_log_factor_text`** and the like are text exactly as supplied. `v_ov1_line_numeric` offers a
  numeric reading; the text is the authority.
- **E, in this game.** `var_established_drw_number` is the last draw the tree held **for this game** when this version
  was first used there (`IN_PLACE_SINCE`, which holds one such draw for each game). It differs between trees and is
  NULL when not known. The other game's is in that game's database. `var_counted_from_drw_number` is where the science
  identity says the variant counts from in the prevailing OV-1 series; the build checks it is E + 1 (7.2).
  `var_first_target_drw_number` (F) is a different draw again.
- **`rep_is_eligible`** says whether a ranking report can run to a draw at all. A draw with no report because none can
  exist, and a draw whose report was never kept, are different (7.2A).

### 4.5 Types, and the owner's settings

- STRICT on every table. `PRAGMA foreign_keys = ON` and `recursive_triggers = ON` in the definition, in the loader and
  in the start-up file of every session by hand (his note that these last only for a connection).
- While loading: `journal_mode = OFF`, `synchronous = OFF`; then `PRAGMA optimize`. Safe because a failed build is
  thrown away whole. **These two belong to the loading connection alone** (only WAL would be kept in a file, and it is
  not used): a later connection to the built file has SQLite's ordinary rollback journal and full synchronous setting.
  Shown by execution (the check, part 7).
- **The settings in force on each route** (the reviewer asks that they be confirmed, not assumed; stage 4 prints them
  on each route, and the trial on both PCs):

| Route | Foreign keys, recursive triggers | Journal, synchronous | Double-quoted strings |
|---|---|---|---|
| The loader, while loading | on, on | off, off | refused (project SQL) |
| `DB_QUERY`, `DB_SAVE`, the Python helper | on, on | SQLite's defaults | his SQL: SQLite's default |
| The shell, by the supplied start-up file | on, on | SQLite's defaults | SQLite's default |
| A database worked in in memory | as its route above | journal `memory`, in memory (shown) | as its route above |

- Draw numbers and counts: INTEGER with a CHECK. Yes and no: INTEGER, 0 or 1. SHA-256: TEXT of 64 (the table checks
  the length; the loader checks that it is lower-case hexadecimal). Report decimals: REAL, made from the CSV's text by
  the same conversion Python uses to write it, so the value is the report's own to the last bit. Exact fractions: a
  REAL and its `_FRACTION` text (D5).
- `WITHOUT ROWID` where the key is the natural way in (the large tables), so that a lookup by key is one step.
- No date or time is stored anywhere, but the build's stamp as an identifier (D6). Nothing is ordered by it.
- `PRAGMA user_version` holds the definition's version, beside `bld_definition_version`; `PRAGMA application_id` is
  the facility's mark.

### 4.6 The two wide tables

`track_result` has 600 fields for Powerball and 451 for Oz Lotto; `method_result` 203 and 109 (section 3's table). The
sketch shows the fixed fields and one measure as the pattern.

- **The versioned SQL file stays the authority,** as the owner wants: a plain file he can read, one for each game.
- **It is made once by a small tool from the reports' own column definitions** (`ranking_reports.canonical_columns`,
  `method_reports.columns`), not typed by hand, and then committed. A test fails if the committed file and the
  reports' columns ever differ, so a new report column cannot slip past: it needs a new version of the definition. The
  tall views are made by the same tool.
- **The loader maps by heading, never by position** (7.2A).
- **Why wide:** the owner's question is "the values for a method and draw", which is one row. Each CSV cell maps to
  one field, which is the simplest mapping to check. The tall views serve questions across measures.
- **What the trial must confirm:** that queries on such wide rows are fast enough on both PCs. If not, the fallback is
  the tall form stored, with the wide form as the view; the coverage is the same either way.

## 5. The field report, the crosswalk from the coverage list, and the dictionary

### 5.1 The field report (generated)

`exchange/Claude_R052_Stage_3_Field_Report_v0_3_20261223.md`, made by `make_field_report_v0_3.py` from the sketch and
`dictionary_seed_v0_3.py`. For every table and view: what one row is; its keys as ordered groups; each reference it
makes, by the number the diagrams use; the rules that hold across its fields; and for every field its type, its place
in the key, whether it may be empty and what empty then means, the rule it must satisfy, its origin, its source and
its meaning. For a view: its logical key, what it reads and how its rows are made.

- **Every one of the sketch's 487 fields has an entry,** and no entry is without a field; the check fails otherwise,
  and fails too if a field that may be empty does not say what empty means.
- **Two entries are reworded by v0.5, in words only.** The sketch, its seed and the generated documents stay at v0.3,
  and these words go into the dictionary's source when it is built. `rcv_is_current`: 1 current (the draw is held, not
  pending and not stale by the reviewed rule, and the tables format is switched on now); 0 stale; NULL where the
  evidence cannot say (no inventory; a draw the inventory does not hold; a pending draw; the format switched off).
  `bld_database_fingerprint`: the fingerprint of the project's `DB` files that ran the build: in a QA or a PROD the
  installed, approved set; in DEV the working files as they stood, approved or not, and `bld_database_release` is then
  NULL.
- **A view's field states its logical type** (v0.2 printed "by the view"; the reviewer asked for a type). SQLite
  cannot report the type of a computed field, so the dictionary's source states it, and the check holds it against the
  values the view gives on the planted rows (114 of the 138 view fields had a value to judge; the rest were empty on
  those rows).
- **What is given for each field:** meaning, origin and source always; unit and the meaning of NULL wherever they are
  not plain; the domain as its CHECK; no default, because no field has one: the loader writes every value.
- That proves each entry is there. It cannot prove a meaning is right or still current: review does that.

### 5.2 From the coverage list to the model (both games; by the coverage list's own sections)

"Validated, stored once" means the same fact arrives from several sources, the build checks they agree, and one field
holds it. Nothing agreed in coverage v0.5 is left without a place.

- **2.1 The game and its fair reference.** The definition: `game`, `barrel`. The laws' values: the fair fields of
  `game` and `barrel` (MR11's three chances for each barrel among them), `main_hit_chance`, `division`, `event` (each
  MR16 event's chance and the measure whose test it is). The registry of measures and sorts: `measure`, `sort`. The
  "one in" odds: view `v_fair_one_in`. Dates, the holdout and Mode H: out, as decided.
- **2.2 The accepted results.** `draw` (through N + 1, with the stored `drw_has_drawn_results`); `drawn_number` (role,
  drawn order, his two flags, number; the supplementaries apart from the mains); the ledger: `results_version`, the
  last line marked `rsv_is_latest`. The order is labelled as coverage 2.2 has it: the published order, taken as the
  operator's drawn order by the owner's decision, not verified as physical order.
- **2.3 The variants.** The declaration: `variant` (family, name, title, description, observation view) and
  `variant_game` (each supported game and its minimum earlier draws). The fingerprint: in both list headers, the
  science identity and the software: validated, stored once (`var_fingerprint`). The lists' format: both headers:
  validated, stored once (`var_list_format`); a header's game, family and variant are validated against the folder it
  lies in. F: the forecast header, the science identity, and the game's first draw plus the minimum: validated, stored
  once (`var_first_target_drw_number`). **E and the fingerprint `IN_PLACE_SINCE` was written for, for this game:**
  `var_established_drw_number`, `var_in_place_fingerprint`. **Counted-from:** `var_counted_from_drw_number`, from the
  science identity, checked equal to E + 1. Coverage 2.3 says "for each game the establishment draw": each game's
  database holds its own, and neither holds the other's, which is that game's fact (the reviewer asked that this be
  said or changed). Last target and last scored: validated against the lists, stored. The lists' identities (size and
  SHA-256): validated against `source_file`. Retirement: decides inclusion; named in the validation report only. The
  release last applied: `bld_tree_release`.
- **2.4 Forecasts.** `forecast`: target, status, reason, both digests, the fingerprint, the seed (`fct_seed`, empty
  today), and the envelope (results version and digest, where computed, the PC or NULL, the bookkeeping flag, the
  failure's text). `forecast_number`: every label's score, and its frozen place from the stored ranking.
  `ticket_number`: TOP and WORST in recorded order. Each barrel's range and count selected: validated against the
  game's definition on every line; stored once, in `barrel`. Mid-rank: view `v_forecast_number_rank`. **One field
  beyond coverage v0.5:** `fct_rerun_name`, the envelope's `rerun` key. Its source is real (`research/game_state.py`
  reads it, as the name of a historical walk-forward rerun), and no program in the tree writes it today, so it is NULL
  in every line of today's job. It is kept so that such a line, if one exists, is not flattened; it is in the list of
  differences.
- **2.5 Scores.** `scoring` (the forecast's digest, the envelope) and `ticket_result` (matches in each barrel, the
  supplementary matches, the division). The drawn numbers a score line repeats: checked against the results in every
  barrel it records and not stored again (D8, 7.2); `v_draw_sorted` gives the sorted form. Wins by division:
  `v_track_division_running`, and the track CSV's own columns `MR0.W1` to `MR0.W9` (Powerball) or `MR0.W1` to `MR0.W7`
  (Oz Lotto) through each draw. Which forecast number matched which supplementary: `v_forecast_number_hit` (every
  label) and `v_ticket_number_hit` (a ticket's picks). D: `mdf_top_less_worst_hits`.
- **2.6 The two OV-1 series.** The seven `ov1_` tables, whole and exact: both headers, six lambdas, every line, its
  six log-factors and running sums as text, the weights, the cohort as stored, the audit. The lambdas and the variance
  pair are exact fractions and take the `_FRACTION` form with a number beside. The prevailing block: checked directly
  at acceptance, where it stops the build; a loaded database therefore has none, so it is no field.
- **2.7 The ranking reports.** Every column of the three kinds, by heading, each with its disposition (section 3):
  `track_ranking` and `track_result`; `method_ranking` and `method_result`; `hit_rate`. The account of coverage:
  `report_inventory`, `report_endpoint` (every draw, with whether a report can run to it), `report_coverage`; the
  settings now: `report_setting`; each column's guide words: `dic_report_words`. A report's own count of missing draws
  (`trk_missing`) and a hole in storage (`report_coverage`, `v_target_coverage`) stay different things.
- **2.8 What a build says of itself.** `build`: the tree, PC, game and N; the five markers compared at opening;
  whether an inventory could be read; the engine's and the reporting part's fingerprints; the latest covering job's
  ending; the stamp. Queryable coverage: `v_target_coverage` and `report_coverage`. Tracing: `source_file`, and every
  row's own keys.
- **Coverage sections 3 to 5** (the workbook sheet by sheet; the per-variant statistics; the ranking history): carried
  by the wide tables' every column and by `method_draw_figure`. The summary lines under the workbook's shaded tables
  stay deferred, as agreed at stage 1; `v_at_a_glance_counts` gives the two counts of the At a glance sheet.
- **Choice 6, and the option kept open beside it.** The figures come by M-1: the loader calls the reporting part's own
  reviewed code and stores the values. **M-1b, the owner's thought of a disposable CSV to look at before loading, is
  not built in the first version,** and it is said here so that it is not lost by silence: it would add a round trip
  of precision and of empty values on the way in. What it would have given him is there after loading without that:
  `DB_SAVE.bat <database> TABLE method_draw_figure` writes exactly that CSV. It can be added if he wants the look
  before the load.
- **Deferred at stage 1, still deferred, not rejected:** the summary lines under the workbook's shaded tables; the
  studies' reports (E_68), which need their own mapping; the job log's other content (run times, what was rebuilt and
  why); the ledger's operational fields; the rest of the installed record.
- **Never stored:** an omitted variant's name in a path, in a job's free text or in an inventory's lists. The
  inventory and the science identity are held by digest; `source_file` lists no file of an omitted variant; of the job
  log only the ending is kept, and the report-only note in the loader's own words.

### 5.3 The parts of a measure: two patterns, a track's and a method's

v0.3 gave one pattern for every measure. The reviewer showed it does not fit the method measures. The full words for
every report column are the reporting part's own, from its reviewed functions `ranking_reports.csv_columns_text`,
`method_reports.columns_text` and `hit_rates.columns_text`; the build copies them, heading by heading, into
`dic_report_words`, so they are never rewritten here. In short, from those functions' own lists (`TAIL_PARTS`,
`FIGURE_PARTS`, `PAIR_PARTS`):

**A track's tested measure (17 parts):**
- **observed, expected:** the measure's total over the track's scored draws, and fair draws' expectation of that total
  over the same draws. The denominator is the track's own `scored`, through the report's draw and nothing later.
- **kind:** how the two tails are known: "exact", "bracket" (a lower and an upper bound that enclose the tail) or
  "bound" (known only to lie below the reporting limit).
- **P_up and P_lo, each with a low and a high end, as the chance and as its logarithm (8 parts):** the chance under
  fair draws of at least, and of at most, the observed total. The logarithm is the value the reports hold; a chance
  too small for a number is "-" with its logarithm beside it.
- **excess sigma, deficit sigma, each low and high (4 parts):** P_up and P_lo as one-sided normal sigmas.
- **Z, low and high:** the excess sigma less the deficit sigma. Positive is better than luck usually allows. An end
  can be infinite.

**A whole method's measure (15 parts; MR11 has three more):**
- **observed_a_draw, expected_a_draw:** the method's figure a draw and luck's beside it (for MR10 worked from the
  method's own ties). **A per-draw figure, where a track's is a total.**
- **excess:** the TOTAL above luck **in the favourable direction**: a lower rank or place for MR5 and MR5.FROZEN, a
  greater gain for MR10, more TOP wins for MR11. It is the second key of the Z sort, and is not the difference of the
  two per-draw figures.
- **kind:** "exact" (MR5.FROZEN, MR11), "bound", or "approximate" (MR5, MR10, MR10.BOTTOM: a normal figure, not
  calibrated).
- **P_up and P_lo, low and high, chance and logarithm (8 parts):** of a result at least as FAVOURABLE, and at least as
  unfavourable. **For an approximate measure all eight are empty by design.**
- **Z_low, Z_high:** the signed Z, positive in the favourable direction. For an approximate measure it is the total
  above luck over its fair spread, the same in both fields.
- **Z_note:** why Z is undefined, where it is ("no variance: every number was scored equally"; "no paired scored
  draw").
- **MR11 only:** top_wins, worst_wins, ties (ties are left out of the sign test).

**For every measure:**
- **A sort's rank:** the competition rank (1, 1, 3) among the report's own population at that draw, variants since
  retired included; ties share a rank; gaps are kept; never renumbered. Which direction ranks first is the sort's own,
  and is in its guide words. **Its tags:** as reported ("order not resolved", "provisional key").
- **What an empty cell means.** The CSVs write "-" for a value that is undefined, never for nought. It becomes NULL,
  and the dictionary says for each field which kind it is. `inf` and `-inf` are kept as infinite values. "yes" and
  "no" become 1 and 0. A whole row absent is different again: no report was loaded for that draw.
- **The two counts at 2 or beyond** (`v_at_a_glance_counts`, as the workbook's own `shading.counts_at_two`): over a
  track's TESTED measures, each once, by the conservative end: at +2 if Z_low is at least 2, at -2 if Z_high is at
  most -2; an interval that straddles nought counts in neither.
- **Never to be done with them** (the reports' own caution): averaging sigmas, ranks or chances across tracks.

### 5.4 The dictionary: one source, a table and a readable report (his lean, D9)

**His questions:** how is it populated; do tables and views have descriptions too; how big; "perhaps store as both txt
file and in DB and choose later".

- **One source text for each game,** kept with the definitions in `DB\system` (paper B): one entry for a field, in the
  form `dictionary_seed_v0_3.py` has, and one line for each table and view saying what one row is.
- **From it, both forms:** the loader fills the `dictionary` table and the descriptions in `supplied_object` at every
  build; a DEV tool makes the readable field report, which is shipped beside the guide. A test in DEV fails if the
  source, the definition and the report are out of step. Neither form is kept by hand.
- **Tables and views are described:** `supplied_object` holds each one's acronym and what one row is;
  `v_dictionary_report` gives the whole report as a query (shown: 484 fields of 55 objects on the sketch).
- **Each field's entry in the table:** its place and type, meaning, unit, what NULL means, origin, source (the file
  and its exact heading or key path, such as `content.barrels.MAIN.scores`), and for a report's column the guide's own
  words.
- **Size, by arithmetic:** the sketch's 484 entries are 48,135 characters, about 100 a field. A game's real definition
  has about 1,230 fields (Powerball) or 990 (Oz Lotto), so about 125,000 characters, and perhaps twice that again for
  the reports' guide words: well under one megabyte. The trial measures it.

## 6. Supplied views (each labelled derived; none stores anything)

**All seventeen are now written in the sketch and run on planted rows** (v0.3 had written eight and named nine). Each
one's logical key, sources and how its rows are made are in the diagrams document; each field's type and meaning in
the field report.

| View | One row is |
|---|---|
| `v_draw_wide` | a draw on one line, its numbers as drawn, in each game's own form (D3) |
| `v_draw_sorted` | a main number of a draw, in rising order, as a score line holds them (D8) |
| `v_target_coverage` | every variant at every draw: what is there and what should be |
| `v_forecast_number_hit` | every number of every FORECAST, and what the draw made of it |
| `v_ticket_number_hit` | the same for a ticket's numbers, in the ticket's order |
| `v_forecast_number_rank` | a forecast's number with its mid-rank among tied scores |
| `v_track_division_running` | a track at one of its scored draws, and a division: its wins SO FAR |
| `v_track_running` | a track at one of its scored draws: its hits so far, less luck |
| `v_track_measure` | a track, a draw and a measure (the tall form of the values) |
| `v_track_rank` | a track, a draw and a SORT: its reported rank and tags |
| `v_method_measure` | a whole method, a draw and a measure |
| `v_method_rank` | a whole method, a draw and a SORT |
| `v_at_a_glance_counts` | a track through a draw: how many of its tests stand at 2 or beyond |
| `v_ov1_line_numeric` | a series' draw with its exact texts read as numbers |
| `v_fair_one_in` | a fair chance as "one in" odds |
| `v_results_version_unmatched` | a forecast or score whose results version has no ledger line |
| `v_dictionary_report` | the field report |

- **`v_draw_wide`, his form (D3).** The same view name in both games' databases. Powerball's: the draw,
  `has_drawn_results`, `as_drawn_ball_1` to `7`, `powerball_ball`. Oz Lotto's: the draw, the flag, `as_drawn_ball_1`
  to `7`, `as_drawn_supp_ball_1` to `3`. Every number is NULL at the pending draw. Both forms run on planted rows.
- **`v_target_coverage` has a row for every included variant at every draw,** in seven states: not yet due (before its
  first target); scored; NO_FORECAST with its reason; pending (N + 1); a hole, no line; a hole, a FORECAST with no
  score; and a contradiction (a line before the first target, a score on a NO_FORECAST, or a score for a draw with no
  result).
- **`v_forecast_number_hit` covers every label of every forecast,** never-picked numbers included: whether the number
  was drawn in its own barrel, and for Oz Lotto which supplementary it matched, by drawn order (0 for none). A
  supplementary is not a main hit, though both use the main barrel's numbers. At the pending draw both are NULL: not
  known.
- **`v_track_division_running` replaces v0.3's `v_track_division_wins`,** which the reviewer showed to be a trap: it
  counted over a track's whole history and had no draw, so no condition on it could answer "through draw D". The new
  view has one row for each of a track's scored draws and each division, with the wins and the scored draws **up to
  and including that draw and nothing later**. The check plants a later win and shows it absent from the earlier row.
  A track's latest row is its whole history.
- **Rankings have their own tall views,** keyed by the full sort (MR7.MAIN has three), apart from the views of measure
  values, so that counting tests never counts a measure once for each of its sorts.
- **Supplementary numbers, in the words of RAT-192:** they are in for inspection, for checking prizes, and for
  exploratory research into patterns and relationships with recorded outcomes. They are kept out of forecasting
  inputs, method views, fits, seeds, permitted-view digests, tie decisions and readouts, and nothing found by studying
  them feeds back into a forecast.
- **Their limits:** `v_at_a_glance_counts` counts tested measures only, by the conservative end, as the workbook does.
  `v_track_running` gives the quantity the Draw detail sheet charts, added up here in floating point; stage 4 compares
  it with that sheet's own row producer. `v_results_version_unmatched` is normally empty. A view's numeric reading of
  exact text is a reading, not the authority.

**"As at draw D": what a question through D may use (the reviewer's C4; R10 to R12 of the position).**
- The database holds the **present versions'** history. A question "through D" is retrospective: it shows what today's
  variants did through D, not what existed or was known then.
- To form a choice for draw D + 1: the draws, forecasts, scores and report rows **through D**, and the forecast for D
  + 1 itself if wanted. Never D + 1's result or score, a report through a later draw, or a count over the whole file.
- The reports' rows through D are the tree's own figures through D (`trk_drw_number = D`). The running views give
  draw-level figures through D. A plain `count(*)` over `ticket_result` does not, unless the query says
  `tkr_drw_number <= D` **before** it groups.
- Only active variants are here, so every comparison is among survivors; a reported rank still counts the retired
  among its population, and is kept as reported with its gaps.
- `fct_result_was_on_file` is bookkeeping, not proof of what was known.
- Both meanings of "three" stay open (three leaders; a complementary group). "None" is a possible answer, and so are
  an inverse effect and no effect at all. A rule devised after seeing the outcomes stays exploratory. No selection
  rule is ratified by this design; the ranking measures are themselves a subject of research.
- **A worked example of exactly this is supplied** (paper B), with a second query that would change if later wins
  leaked in, to show the difference.

**To be read rightly:** joining `ticket_result` to `forecast_number` multiplies each ticket by the numbers of its
barrel (35 and 20, or 47). The examples show the join and the count that goes wrong without care (R4 A2).

## 7. The loader

### 7.1 The steps

1. **Start.** Say the tree, the game and what is about to be done. Check that the Python running is the tree's own
   (the check `research_command.start` makes; `enter_tree` reads the settings and checks folders, and does not check
   the Python). Take the tree's existing lock; refuse if a command holds it.
2. **Accept the source. Coverage v0.5, section 6, is the authority and is not restated loosely here.** A game's
   science is accepted when all five of its conditions hold:
   - its accepted results agree with the last line of its ledger, and every draw's values are valid;
   - its `SCIENCE_IDENTITY.json` exists, agrees with the files and the software in the tree, and records no block of
     the prevailing series (checked directly: the identity's own comparison leaves that field out); and the loader's
     own check of the roster passes (step 3);
   - the latest local research job entry covering this game shows its own clear finished ending at the accepted last
     draw N. An earlier success never excuses a later attempt; ambiguous evidence is refused;
   - that entry records no failure that bears on this game, except as choice 7 allows;
   - the checks during and after loading pass (7.2).
   Its exceptions stand as written there: a refusal at discovery names no game and stops both; a failed backup after
   the job is not a failure of a game and is only shown; a report-only failure, clearly isolated, is set aside (choice
   7) and shown.
3. **The roster, made by the loader itself before any reviewed reader is used.** From the declarations, the flag
   files, the installed record (in a QA or a PROD) and the lists found. The reporting part's reader is not enough:
   `load_game` discards the refusals of discovery and passes over a method whose flag files are at fault. Here each of
   those is a failure. Then the owner's rule: included is each variant with its software in the tree, supporting the
   game, and with no valid retirement file. Omitted, and named in the validation report only: a valid retirement (in
   both games), stored results with no software, a variant that does not support the game. A retirement file that
   cannot be read is a failure, never an omission.
4. **Before any report is read: does the software fit?** The column lists the tree's reporting part makes for this
   game are compared with the definition's, heading for heading, and the reviewed functions the loader calls are tried
   on small invented inputs with known answers (N1; paper B, section 9). A difference stops the build.
5. **Make a new database file** under a working name that carries the build's stamp, from the versioned SQL files.
6. **Load, parents before children:** the game and its fair reference; the ledger; the draws and their numbers
   (through N, then N + 1 with no result); the variants; each variant's forecasts and scores; the method figures
   (CALC, by `report_inputs.load_game` and `method_table.MethodHistory`, counted as the reports count them); the
   report inventory and coverage; each ranking CSV that 7.2A admits; both OV-1 series; the dictionary. **Each source
   file is read and checked whole before any row of it is inserted,** so a bad file never leaves part of itself in the
   database.
7. **Write what the build made, then check.** `supplied_object` (every table and view, with its description) and the
   `build` row are written **first**; then the checks of 7.2 run on the complete database. (v0.3 wrote
   `supplied_object` after the checks, so the checks had not seen the finished file; the reviewer's finding.) Between
   the two, SQLite gathers its statistics (`ANALYZE`), which it uses in choosing indexes; in the trial in DEV this
   avoided a costly automatic index. (Added 25 December 2026: found by the times of that trial, stage 5, S5-5; accepted
   by the owner, decision log entries 1456 and 1465; worded so on 26 December, entry 1468.) On any failure the working file is removed, and no database is made.
8. **Finish:** `PRAGMA optimize`; close. **Open the closed file once more, read-only,** and confirm it is the database
   that was checked: SQLite finds it sound, its mark, version and `build` row are there, and no foreign key is broken.
   Only then give it its name, `DB_<GAME>_d<N>_<yyyymmdd>_<hhmmssmmm>.sqlite`, by a rename that fails if the name
   exists: the PC's local time to the millisecond, as the owner asked, for example
   `DB_POWERBALL_d1596_20261223_025612347.sqlite`. Print and save the validation report beside it, under the same name
   with the ending `.build_report.txt` in place of `.sqlite`. Release the lock.

- **No build overwrites, replaces or removes a database, ever** (the owner's "yes"). Every earlier database stays
  exactly as he left it, his research in it. Which to keep and which to delete is his.
- **Every file a build makes is created so that an existing name is an error;** the build then takes a new stamp. Only
  this attempt's own working file is ever removed.
- **A build that fails leaves a report of its own,** `DB_<GAME>_FAILED_<stamp>.build_report.txt`, with what was found
  and what to do. A new one each time; none is overwritten. (v0.4 ended both kinds of report `.txt`; the new ending
  lets Git ignore the build's reports and nothing of his: paper B, 10.2.)
- **Nothing relies on rollback.** Journalling is off while loading (his setting), so a refusal by SQLite during
  insertion is a failure of the build and the working file is discarded whole. That is why every file is checked whole
  before its first row goes in.
- **Every key of every line has a known place.** A TARGET, SCORE or OV-1 line's keys are each stored, validated, or
  left out by name (the times, which are barred). A key the definition does not know stops the build, so nothing is
  dropped silently.
- **A CALC value the coverage requires and the reviewed code cannot give** fails the build, choice 7 notwithstanding.
- **BOTH:** each game is built by itself and has its own outcome and reason. A game that succeeded keeps its new
  database, usable, whatever became of the other. The command's exit is nonzero if either failed.

**It writes only inside the `DB` folder.** It runs no report, no research job and no updater, and never fills a gap.

### 7.2 The checks on the finished database

- SQLite's own: `PRAGMA foreign_key_check` and `PRAGMA integrity_check`, both clean.
- **Draws:** exactly one row for each draw from the game's first through N + 1; `drw_has_drawn_results` true through N
  and false at N + 1; each draw through N has every number of its roles once, in drawn order 1 to the count, within
  its barrel's range; no number at N + 1.
- **Expected keys, both ways** (the owner's inner and outer joins): for every included variant and every draw from its
  first target through N + 1 there is exactly one forecast, and none before; every FORECAST through N has a scoring;
  nothing exists outside those keys. `v_target_coverage` shows no hole and no contradiction. Missing and unexpected
  keys are each named, not only counted.
- **F:** the forecast header's first target equals the game's first draw plus the declared minimum, and the science
  identity's.
- **E:** where `IN_PLACE_SINCE` can be read and names a draw for this game, its fingerprint is the variant's own and
  the science identity's counted-from draw is E + 1. A difference fails the build: it is the same difference the
  tree's own look before a job reports ("its start differs from the last record"), and a job settles it. Where the
  file is absent or cannot be read, E is "not known" and the identity's draw stands; the validation report says so.
- **Each TARGET line:** the digest stored beside its content equals a digest worked out afresh from that content by
  the engine's own function. (The writer stores it and checks it against nothing, as `research_job.py` itself says;
  the reviewer's finding.)
- **Each FORECAST:** every number of each barrel once; places 1 to the barrel's size, each once; the scores never
  rising along the places. **TOP is the first k places in order. WORST is the last k taken from the back: its first
  number is the last place** (`research/readout.py`: the reversed ranking's first k). Both are checked against the
  stored order as it is; no tie is broken again.
- **Each NO_FORECAST:** no number, no ticket, no score beneath it.
- **Each scoring:** its forecast digest is its forecast's; none at N + 1; exactly two results, TOP and WORST; the
  Powerball field filled in Powerball only and the supplementary field in Oz Lotto only; each division within the
  game's own count. **Its copy of the draw, in every barrel it records (D8):** the mains as sorted lists against the
  results' mains sorted (a score line holds them sorted, `research/scoring.py`); in Powerball, its one Powerball
  against the accepted Powerball. Oz Lotto's score lines carry supplementary match counts, not the numbers: each count
  is checked afresh from the ticket's numbers and the results' three supplementaries, and every number against its
  barrel's range.
- **Method figures:** one row for each scoring and barrel, with all three fair variances; each mean equals its total
  over the numbers drawn, by the producer's own conversion; the mid-rank variance is the total's. **And one
  cross-check that costs nothing:** the mid-rank total equals the sum of `v_forecast_number_rank`'s mid-ranks over the
  numbers drawn, so the view and the reviewed figure hold each other.
- **OV-1:** every line of both files is there; six log entries on every line, a factor-one line too; one weight for
  each number of the main barrel; the cohort and audit as stored. A file that is a header alone gives a series with no
  lines, which is legitimate.
- **Counts reconciled** against the science identity's own figures for each included variant (last target, last
  scored) and against the file sizes and digests it records.
- **The fair reference** agrees with each CSV's own `fair_rate` and expectations, like compared with like, **wherever
  the file gives one** (an unscored track's row gives none).

### 7.2A When a ranking CSV is loaded (the reviewer's B2, both reviews)

**Which draws can have a report is a set, not a range.** `reporting/report_job.scored_draws` gives it: every draw some
track of the report's population has a score for, below the results-not-current marker if there is one. A draw between
two scored draws need not be scored. The loader calls that reviewed function and stores the answer for **every draw of
the database** as `rep_is_eligible`, so that "no report can exist for this draw" and "a report could exist and none
was kept" are different facts, and a tree with no eligible draw at all is not mistaken for a tree with a lost history.

**For every draw and each kind** (tracks, methods, hit rates), `report_coverage` holds one row, whether or not
anything was ever kept, with these facts apart:

| Fact | Where it comes from | Values |
|---|---|---|
| eligible | `report_job.scored_draws` (`report_endpoint`) | yes or no |
| held, pending, workbook asked | the inventory (`report_endpoint`) | yes, no, or not known |
| present | the file is there | yes or no |
| current | the rule below | yes, no, or not known |
| valid | the loader's checks of the file (below) | yes, no, or not examined |
| loaded | all of present, current and valid | yes or no, with the reason if no |

- **An inventory that is absent or cannot be read** leaves held, pending and asked **not known** (NULL), never three
  false "no"s; `bld_report_inventory_state` says which it was. An inventory's `reported_to` is stored as found and is
  no foreign key: an obsolete value there cannot stop a build.
- **A file for a draw outside the eligible set,** or outside the database's draws altogether, is named in the
  validation report and is never loaded.
- **Current: yes only where all four hold.** The inventory **holds** the draw; the draw is **not pending**;
  `reporting/inventory.staleness`, called with inputs the loader has itself checked, does not call a tables report
  through that draw stale (stale if its limit is "everything" or a draw at or before D); **and the CSV format is
  switched on in the report settings now.** **"Current" is a working classification by the inventory and the settings.
  It is not proof of where a file came from;** being eligible, present and valid are separate facts, each kept (the
  table above).
  - **A file the inventory does not hold is a stray.** The stale rule speaks only of reports held, so its silence
    certifies nothing about a stray: not known, not loaded.
  - **A pending draw: not known, not loaded (N2).** The reporting run writes the inventory, with the inputs as they
    now are and the draws it is about to make marked pending, **before** it removes or makes any file
    (`report_job.make_rankings`). If it is stopped there, an old CSV lies beside newly recorded inputs, and the stale
    rule then sees nothing stale. If it finishes with a workbook held open in Excel, that draw also stays pending,
    with sound CSVs. **The two cannot be told apart from what the tree keeps:** take a finished run that left draw D
    pending for its workbook, then a later run, after the inputs changed, stopped before its first write. The
    inventory and the status file then read exactly as after the first run, and D's CSV is stale. So no CSV of a
    pending draw is loaded, and the reason names the remedy. `made_times.csv`'s status is stored as corroboration
    (`rcv_made_times_status`) and decides nothing. The reviewer has checked this and agrees.
  - **With the CSV format switched off now, no CSV is called current: not known, not loaded.** The reporting part then
    keeps none: whatever lies there is waiting for its next run to remove it (`report_job.expected_files`; the plan's
    removals). **The switch does not make a file stale, and a perfectly sound file can be withheld by this.** It is
    not a judgement of how the file was made, which today's switch cannot show; it is that the reporting part no
    longer answers for it. Switch the format on and run the reports to have them again.
  - **The limit of all this, said plainly (N3; the reviewer's finding, confirmed in the code).** "Current" rests on
    the inventory's word, and the inventory is written before unwanted files are removed. The reviewer's sequence: D
    is a held draw with CSVs; the reporting software changes in a way that keeps the headings and keys and changes a
    figure; the reports are run with CSV and text switched off and a workbook for the latest draw only; the run is
    stopped just after its first write of the inventory. (Or it ends there by itself: `make_rankings` passes on
    Windows' refusal to remove any file but a workbook, so a CSV held open in another program ends the run at that
    file, with the later removals not made.) D is asked for no file, so it is neither made nor marked pending; its old
    CSV was due for removal and is still there; and the inventory already names the new software, so nothing reads as
    stale. With the format off, the condition above withholds it. **But switch the format on again and nothing the
    tree keeps distinguishes that CSV from a sound one, for the reporting part itself as for the loader:** where all
    three of D's CSVs are still there, an ordinary later run finds D held, not pending, its files present and nothing
    stale, and leaves them. (Where one of the three is gone, that run makes all three again: `RankingPlan` makes a
    kind again when any of its files is missing. So old files **can** survive a later run; they do not always. **A
    build made after the format is switched on and before any reporting run can meet even one of them:** the loader
    judges each file by itself.) `Run_Reports.bat ALL` with CSV on, which makes every report again, is the simple and
    reliable cure; the affected database is then built again. The loader does not pretend otherwise: the validation
    report says what "current" rests on (7.3).
  - **A pending workbook is not a missing CSV for any other purpose:** it never marks a CSV invalid, and nothing is
    inferred from another endpoint, from a workbook, or from the stage 2 count, which showed presence on one day.
- **Valid** means all of these, checked on the whole file before any row is inserted:
  1. **its headings are exactly the set expected for this game and kind:** none missing, none unknown, none repeated,
     and every row as wide as the heading row. (Step 4 has already shown that the tree's reporting part and the
     definition agree on that set, so a difference here is this file's own.)
  2. every row is of this game and this endpoint; no key is repeated;
  3. **the file's keys are exactly the keys the writer makes, worked out independently of the file.** The writer's
     population is the reporting part's own (`records.workable`), and a method has a row in a table through D only if
     its first target is at or before D (`reporting/track_table.py`). So: the tracks file has TOP and WORST for each
     such method; the methods file has one row for each; the hit-rates file has every event of the game for each such
     track, unscored tracks included. That population includes methods since retired. Membership is never inferred
     from installed names or from who has scores. Missing and unexpected keys are named;
  4. the file's own repeated facts are the same on every row; `tracks` equals the tracks file's rows and `methods` the
     methods file's;
  5. each reported rank lies between 1 and its own population (a hit rate's rank, within its event); ties and gaps are
     allowed; nothing is ranked again;
  6. **each value has its column's form:** a number, a draw, yes or no, "-", `inf`; and in the five hit-rate columns
     from `k_3` on, the words "not attainable at this n", all five together or none (`reporting/hit_rates.py`). An
     unscored track's row has "-" in its four figures, `fair_rate` among them, and in those five.
  7. **its counts agree with the database's own rows (new in v0.5; set out for each file in v0.6).** Each of the three
     files is compared by itself, in the columns that file has, for the retained variants only, with what the loaded
     forecasts and scores give through D by plain counting. **The tracks file,** for each track: `scored`,
     `first_scored` and `last_scored`; `expected_targets` (every draw from its first target through D, a draw with no
     forecast included); `main_hits` and, in Powerball, `pb_hits`; the wins of each division (`MR0.W1` onward; a
     division of nought is no win); `made_before` and `made_after` (scored forecasts only, by whether the result was
     on file, never by a date). **The methods file,** for each method: its scored count, first and last scored draws
     and expected targets, counted once for the method and not once for each ticket; and the two tickets' main hits
     where it has a score (the file leaves them empty where it has none). **The hit-rates file:** `scored`, which
     repeats on each event's row and is never summed. Read in `reporting/track_table.py`: each is a running count of
     the stored lines and nothing else. The stored rows are walked once in draw order and the totals reused for every
     file and endpoint. A file that fails is left out as any invalid file is, and only that file. **This catches
     differences in the checked counts. It cannot check a figure the reporting code computes, such as a Z, and a
     different history with the same counts would pass.**
- **Why a report is not loaded is one of a short list of reasons,** each in plain words in `rcv_reason`: no report can
  run to this draw; none was kept; the inventory holds it and the file is missing; a file the inventory does not hold;
  the draw is pending; stale; the CSV format is switched off now; the report inventory is absent or cannot be read; or
  which check of the file failed. (v0.4 said the switch was never a reason by itself; the reviewer's sequence shows it
  must be one.)
- **Then the owner's rule is applied,** and the retained keys are checked again both ways: exactly the included
  variants due by D, and every row left out belongs to an omitted one. The file's own counts and yardsticks are stored
  as reported; none is derived from the rows kept.
- **What happens when a report is not loaded (F1, his lean):** it is left out with its reason in `report_coverage`,
  and everything else is loaded. The science never depends on it. **Said loudly, as he asks: what, why, where** (7.3).
- **What stops the build instead (N1):** the reporting part and the definition disagreeing on the columns, compared as
  sets, whatever their order; a reviewed function failing or answering in another shape. Those mean the software does
  not fit, not that one file is bad. Columns are never lost silently either way.

### 7.3 The validation report (a text file in `DB`, and printed)

The tree, game and N; the five acceptance conditions, each passed or the reason; what was included; **what was left
out and why** (folders with no method software; retired variants; variants that do not support the game); any
report-only failure set aside; a failed backup note; where E is not known; the row count of each table; the time taken
and the file's size. **It is the only place the omitted names appear, with one exception the owner made:** an old OV-1
cohort is kept as stored and can name one.

**Every ranking CSV that was not loaded is said at the head of the report and on the screen, not buried (his "say what
why where loudly"; the reviewer's F1):**

```text
RANKING REPORTS LOADED: 1,353 files of 451 draws. Each is current by this tree's report inventory and settings
  (held, not pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is
  not proof of where a file came from: the inventory cannot show a report left behind by a reporting run that
  ended while a format was switched off. If that may have happened: close any open report file, complete
  Run_Reports.bat ALL with CSV on, then DB_BUILD.bat again.
RANKING REPORTS NOT LOADED: 3 files of 1 draw. Everything else is loaded; the science is whole.
  POWERBALL draw 1590, tracks, methods, hit rates
    where:  results\research\POWERBALL\reports\rankings\d01590\
    why:    the draw is marked pending in the report inventory: its reports must still be made
    so:     this database has no reported measures or rankings through draw 1590
    to fix: close any open workbook, run Run_Reports.bat, then DB_BUILD.bat POWERBALL
```

The words are examples; each reason has its own "why" and "to fix". The first five lines are in every report that
loads any CSV: they say what "current" rests on and where that ends (N3). Files found for a draw that cannot have a
report are listed after them.

**When a build fails,** its own report gives each finding with its kind (a hole; a contradiction; an unexpected key; a
value that is not valid; evidence that is missing or unclear), the variant and the draws it touches, the file and
where in it, what was expected and what was found, and what to do. It repairs nothing.

### 7.4 When a database is out of date: the five comparisons at opening

Building is by the owner's explicit command. On opening, a supplied tool compares the `build` row with the tree as it
is now, marker by marker:

1. the accepted results (version and digest);
2. the science identity (digest);
3. the report inventory (digest);
4. the reporting part (fingerprint), **even where no CSV is loaded,** since its code made the stored CALC values;
5. the database software (the project's own part: its fingerprint).

- **Each gets one of four words, from the evidence actually compared:** matches; differs; not loaded (the database
  never held it, as with no inventory); not checked (the tree is busy, or the evidence is missing or unreadable).
  Missing evidence is never called a match.
- **It first says which file this is and which build made it,** as two things: the file's name, and the `build` row's
  own stamp, tree and draw. A copy saved under a new name keeps its build's stamp.
- **What the words do not claim.** "Differs" does not say why. No statement is made about which operations move a
  marker: each is compared afresh. A delivery of the owner's own files touches none of the five. Nothing is said about
  changes the owner has made in the file, or about the file's soundness now: the mark and the `build` row identify a
  database; they do not certify it unchanged.
- It warns; it does not refuse. An old database stays usable on its own. A reviewed study needs a database as built,
  or verified (section 8).

## 8. The owner's own work: in the game's database (his direction, entry 1381)

**His words:** "I prefer a single db per game with everything in it and I save my research within the data DB that the
research was created from. If I cannot manage that DB and not lose it then I deserve what I get."

**The arrangement.** He opens a built database and works in it: his tables, indexes, views and triggers sit beside the
supplied ones in the one file.

- **Everything SQLite offers works,** because it is one file: foreign keys from his tables to the supplied ones are
  enforced, and his stored views can use any table.
- **In memory,** one database is loaded, worked in, and saved back (paper B, section 4). Stage 5 measures it in DEV
  against 75% of physical RAM.
- **What is his:** every object the build did not make. Each database carries a table, `supplied_object`, naming every
  object that build made; everything else in that file is his, whatever the file's age or name. No naming rule, no
  registration. SQLite's own objects (`sqlite_stat1`, `sqlite_sequence`) are never taken for his. Shown on planted
  objects, a trigger and an index among them.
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
- **The contract of that file, to be proved at stage 4:** his tables, then their rows, then his indexes, views and
  triggers; names quoted; NULL, empty text, quotes, line ends, blobs, large whole numbers, decimals and infinite
  values each written so that they read back the same. Where an object cannot be carried faithfully, the tool says so
  and offers ALL instead. A trigger is carried as written and is not exercised.
- **Loading is all or nothing for the database, and what that means is defined** (paper B, section 4): one transaction
  that the tool itself begins and ends; a file that tries to begin, end or roll back a transaction of its own, or to
  do something SQLite cannot do inside one, is refused before anything changes; before the commit no foreign key may
  be broken, and each view **that the file itself made** is tried. **It stops on what SQLite can see:** a name that
  already exists; a table or field that a carried view names and the new build lacks; a row whose reference has no
  parent, such as a variant since retired. The database is then exactly as it was. **What it cannot see:** a supplied
  table whose names are unchanged and whose meaning has changed. A view over it still resolves and a foreign key still
  holds. The definition's version, and the archive of earlier definitions, are how he sees such a change. Views of his
  that the file did not make are not tried: an unfinished experiment elsewhere in the database stops nothing.
- **A carried table is history; a carried view reads the new data.** The tool says which is which as it writes. A
  carried research table can be older than the database it now sits in.
- **What that file does not carry,** said by the tool when it writes it: rows he added or changed in supplied tables,
  and any change he made to a supplied table's own definition.
- **Research is not brought up to date by carrying it.** A table he made from draws through 1596 holds what it held.
- **If a later definition makes a name he already uses,** loading his file stops at that object with SQLite's own
  message. He renames his and loads again.

**Four consequences, stated plainly:**

1. **He can change the project's data too, and a command can land on a database he did not mean.** In one file nothing
   stops a mistaken `UPDATE` or `DELETE` on a supplied table. And with no file named, a command works on the latest
   database of the game (paper B, section 4): after his work has been carried to a newer build both databases hold his
   tables, so a `DELETE FROM my_notes` meant for one can succeed on the other, and `MINE` cannot bring deleted rows
   back. The tool names the file first; for work that changes or removes things, or that must be repeatable, he names
   the file himself. The build's checks and its validation report speak for the file **as built**. The remedy for a
   spoiled database is to build again and load his saved work.
2. **A reviewed study that relies on checked data** uses a database as built, or checks what it reads against the tree
   itself. That is the study's own business when there is such a study; nothing polices his exploration.
3. **Every database he keeps is a whole copy of the game's data.** They add to disk and to every backup of the tree
   (paper B). Stage 5 measures one; the housekeeping is his.
4. **A backup of the tree copies files as they are** (paper B, section 9). A database being written at that moment can
   be copied half-changed. For work that matters, `DB_SAVE ... ALL` makes a consistent copy by SQLite's own means at
   any time.

**This changes the position's A-4** ("no supplied tool writes to a checked database after it has passed"): the
supplied tools now write his work into the database he names, at his command. **No supplied tool issues a statement of
its own against a supplied table after the build; SQL he runs through them can** (consequence 1; v0.3 said the tools
"never change a supplied table", which claimed more than is so). No build touches an existing file.

**Keeping an answer** (R17; the reviewer's C5): the `.sql` file beside its output, with the lines the tool prints at
the top of every run (the tree, the game, the file, the build that made it and through which draw). Say in the SQL
what was left out and why. No query log, and nothing is saved for him.

## 9. The owner's draft data model, point by point (both AIs are asked for this)

| # | His point | Recommendation |
|---|---|---|
| 1 | Separate databases for the two games | Done (his decision) |
| 2 | The draw number is a major key | Yes |
| 3 | A draw record must exist, for results and predictions to link to | Yes |
| 4 | `has_drawn_results` in the draw record | Done (his requirement) |
| 5 | The draw record also holds the numbers, empty until drawn | Rows, flags, and his one-line view (D3) |
| 6 | A table of official results keyed by draw number | Yes, as `drawn_number` |
| 7 | Every variant has a unique ID key | Yes: its text identity, slash kept (D1, his lean) |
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
2. `drw_number` is the key of `draw` and part of every key that has a draw (not always its first part: `ov1_line`'s
   begins with the series). It is the only scientific time axis.
3. One row for each draw from the first through N + 1, so the pending draw's forecasts have a parent. Foreign keys
   enforce it.
4. Stored, never empty, 0 or 1. Section 7.2 checks it.
5. Rows leave no empty columns at the pending draw, and numbers then join directly to forecasts and tickets.
   `v_draw_wide` shows the draw on one line, in his field names, for each game.
6. Keyed by draw, role and drawn order: one fact a row.
7. Stable across builds and readable in every result. A number would be neither.
8. `var_title` and `var_description`, from the variant's own declaration.
9. `ticket_result` has exactly his key. `ticket_number` adds the barrel and the position, because a ticket has several
   numbers.
10. The pending draw has forecasts and no scoring. A variant that makes no prediction has a NO_FORECAST row with its
    reason. `v_target_coverage` shows each case.
11. Every field of the missing side reads NULL. Because a stored NULL can also mean "undefined", the dictionary says
    for each field which it can be, and the views give a plain word (`pending`, `HOLE`) where it matters.
12. Shown on planted holes and contradictions (section 11), and supplied as an example for his own use. The build
    names each missing and each unexpected key; a total that agrees is not enough.
13. A hole stops the build. The validation report names the variant and draw, and the command that mends it. A
    database that loaded therefore has no hole.
14. Measured at stage 5 in DEV; on the i5 at stage 6, when it is installed there as any PROD (his lean, E7).
15. Ceilings by arithmetic until then. The source CSVs' bytes do not predict memory; the projection must count growth
    in draws and in variants, each whole database he keeps, and the backups' growth.

## 10. Size (ceilings by arithmetic, not measurements)

From `size_ceilings_output_20261222.txt`, for 106 variants at today's draws:

| Rows | Powerball | Oz Lotto |
|---|---|---|
| `forecast` | 48,124 | 25,546 |
| `forecast_number` | 2,646,820 | 1,200,662 |
| `ticket_result` (two a scoring) | 96,036 | 50,880 |
| `track_result` | 96,036 | 50,880 |
| `hit_rate` | 1,344,504 | 559,680 |

- **The source files today:** about 1.5 GB in DEV for both games together (the count, entry 1377), nearly all of it
  the ranking CSVs' text. Numbers stored as numbers usually take less room than as text, and the keys repeat on every
  row and take more. No size is promised: stage 5 measures it.
- **Five more years** (about 260 draws for each game) take the held draws from 452 to about 710 for Powerball and from
  240 to about 500 for Oz Lotto: about 1.6 times and 2.1 times today's rows at 106 variants. Every added variant adds
  its share.
- **Memory:** nothing here suggests a database near the earlier 24 GB ceiling. Whether a whole game fits in 75% of
  physical RAM is exactly what the trial measures; no claim is made before then.
- **The dictionary** is well under one megabyte by arithmetic (5.4).
- **The 3900X PROD: the sequence.** At entry 1378 it held ranking reports for the latest draws only (Powerball 1595
  and 1596; Oz Lotto 1712 to 1714). The owner has since run `Run_Reports.bat ALL` there and counted again: Powerball
  through 1596 with all three CSVs present and not empty at 452 of 452 held endpoints, Oz Lotto through 1714 at 240 of
  240, `complete` true, nothing pending. **As relayed by the reviewer (entry 1387): that output is not in the
  repository.** Presence shows neither soundness nor currency. QA and the i5's PROD were not counted.
- **A sparse history stays a case the design must serve and the tests must plant:** a tree is never assumed to have
  run `ALL`. `report_coverage` then says, draw by draw, that no report was kept.
- **Each database kept is a whole copy** (section 8): the projection for disk and backups multiplies by how many he
  keeps.

## 11. What was executed, and what was not

- **For v0.6 nothing new was executed.** Read again for it: `report_job.RankingPlan` (a kind of report is made again
  when any of its files is missing from disk), and `reporting/method_reports.py` and `reporting/hit_rates.py` for the
  columns check 7 names. **N3's sequence has been traced in the code by both AIs and run by neither;** it is a stage 4
  test.
- **Executed for v0.5 (both for paper B's part):** `check_save_indicators.py` and `check_gitignore_v0_5.py`, each with
  its output; paper B's section 14 has them. Nothing in the model's SQL changed, so the model's check was not run
  again.
- **Executed for v0.4, on invented rows, on Linux with SQLite 3.53.1 and Python 3.13:**
  - `check_model_sketch_v0_3.py` on the sketch v0.3 in both games' forms: 38 STRICT tables, 17 views, 38 enforced
    references, 487 fields. Every line yes (70 lines): names and acronyms; the two games' databases differing in the
    one view only; every `_FRACTION` with its number; the dictionary seed complete both ways, with a stated type for
    every view field; **the valid rows v0.2 would have refused, accepted** (an unscored hit-rate row; "not
    attainable"; an inventory naming a foreign draw; inventory facts not known); all seventeen views on planted rows,
    each view's key unique and its sources as stated; a later division win absent from an earlier draw's running
    count; 28 statements refused, each for its expected cause; the dictionary as a query; his four planted objects
    told apart; and the loading settings shown to end with the loading connection.
  - **One line of that check first said no, and the check was at fault:** it looked for a view's sources among the
    words of the view's comment as well as its SQL. Corrected to read the SQL alone.
  - `map_report_headings_v0_3.py`: every heading of the six CSVs with its disposition, from the reporting part's own
    column lists, imported and not run on any data; held against the sketch. Every line yes.
  - `check_sql_practices.py` on the sketch v0.3: every line yes (no name a keyword; no `SELECT *`; no double-quoted
    text).
  - `make_dmd_v0_3.py` and `make_field_report_v0_3.py`: the two generated documents.
- **Executed earlier, and still standing:** `check_single_database.py` (v0.2; his work inside the data database,
  written out and carried to a newer build; nine checks); `check_model_sketch.py` (v0.1; a table of 616 fields and a
  view of 38 parts work).
- **What these do not show** (the reviewer's N2, accepted): the planted rows show shapes, not real mappings or
  timings; the view checks show each view's logic on a handful of rows, not its speed on millions; the one-file
  examples support the choice and guarantee nothing about arbitrary exports.
- **Read, not executed:** every statement about the reporting part's code (the hit-rate writer's two branches;
  `scored_draws`; `staleness`; the order in which `make_rankings` writes the inventory; `tests_in_scope`; the parts of
  a measure; `counts_at_two`) and about `IN_PLACE_SINCE` and the `rerun` key. **For v0.5:** `report_settings` and
  `report_job.expected_files` (a format switched off leaves a draw with no file asked for); the plan's removals and
  what it marks pending; `inventory.made_from_now` (the format switches are no part of what the inventory compares);
  and `track_table`'s running counts (check 7). Each is tied above to the function it was read in.
- **What the reviewer rightly says these still do not show:** the view-type check saw a value for 114 of 138 fields;
  the heading mapping checks the sketch's shown fields against the CSVs, not every generated field back again; the
  query probe tries separate statements, not the finished tool. Each is a stage 4 test on the definitions as built.
- **Not executed:** anything on Windows or on a real tree; any load of a real file; any timing or size. The sketch's
  two wide tables and tall views show one measure only. The diagrams were not drawn by me.

## 12. For paper B, and for stage 4

- **Paper B:** the `DB` folder; the two lists that say what is installed; the approval of `DB`'s own; the
  commands; the installed record; copies and backups; the file-form, Git and rulebook lines; the trial and the
  release.
- **Tests at stage 4, on invented data:** each check of 7.2 with a planted fault; the owner's rule (a folder with no
  software and a retired variant left out and named; an unreadable retirement file a fault); C7's isolation (no
  forecast changes whether the `DB` folder is absent or full); agreement of the method figures with the workbook's own
  row producers; a failed build leaving no database and every existing one byte for byte the same; his work written
  out and loaded into a newer build; a job entry that records only that the reports were not made (choice 7): the
  science loads and the note is shown.
- **Added by the first review:** each rule of 7.2A with a planted fault, a CSV with a whole track missing above all; a
  sparse report history; BOTH with one game failing; a header-only OV-1 file; WORST's order; the awkward values of
  section 8 through MINE and back; a load that fails part way leaving the database as it was.
- **Added by the second review (its "minimum evidence"), each with rows made by the reporting part's own writer on
  invented records, not typed by hand:** an unscored track and an unattainable 3 sigma in a hit-rate CSV; a
  results-not-current marker; a scored draw missing in the middle; a wrong column in one kind of CSV only; a CSV whose
  columns stand in another order, which loads the same; a reporting run stopped part way (N2's sequence); ties; a
  measure with several sorts; the report's original denominator and rank gaps after the owner's rule is applied; both
  games; a pending draw; a question at draw D that would change if later wins leaked in; the generated diagrams and
  field mappings regenerated against the definitions as built.
- **Added by the focused check:** the reviewer's sequence of N3 planted (a format switched off, the run stopped after
  the inventory is written, the format switched on again) beside N2's pair; a CSV whose counts disagree with the
  science, refused by check 7; the wide tables and tall views checked both ways on the full definitions of both games;
  a type observed for every field of every view; the reporting part's real writer formats on invented rows; a
  results-not-current marker in the past.
- **Added by the final confirmation (`e8b32e89`):** check 7 on the columns each file really has, a file with no scored
  track among them (hit totals nought, first and last empty), the methods file checked when the tracks file is absent,
  and the stored rows walked once; N3's sequence planted with all three CSVs of a draw left, and with one of the three
  gone (made again by an ordinary run).

## 13. Differences from what the owner decided or was shown before (one line each)

**New in v0.8, the ratified text (one phrase):**
- N3: "ordinary runs can leave them while all three remain and nothing else makes them again"; v0.7 said every later
  run would leave them.

**New in v0.7 (two sentences):**
- "All three" is said of surviving a later reporting run; a build made before that run can meet even one old file.
  v0.6 said "all three" of both.

**New in v0.6 (wording only):**
- "Current" is said to be current by the inventory and the settings, not proof of where a file came from; v0.5 said
  "current" alone.
- A left-behind CSV "can survive", and only where all three of a draw's CSVs were left; v0.5 said it survives.
- Check 7 "catches differences in the checked counts"; v0.5 said it catches a file made from other science. It is now
  set out for each of the three files.
- The cure for N3 ends with building the database again; v0.5 stopped at the reports.
- (Paper B v0.6 carries the owner's directions of 23 December on installing, releasing and copying; nothing of them
  changes this paper.)

**New in v0.5:**
- **N3:** what "current" cannot see is stated, with the owner's choice; v0.4 implied the inventory's word was enough.
- A CSV is not loaded while the CSV format is switched off now; v0.4 said the switch was context and "never a reason
  by itself". (The coverage list names "switched off now" as one of the states of the account of coverage.)
- A seventh check of each loaded file: its counts against the database's own rows.
- The build's two reports end `.build_report.txt`; v0.4 named them as the database with `.txt`. (His lean on E9 was
  for the names as recommended, as a starting point; this changes two of them.)
- "All or nothing" is said of the database only; a carried view is tried only if the file made it; the warning about a
  changing command with no file named.
- N2 is now agreed between the two AIs; it stays a point for him.

**New in v0.4:**
- A draw's numbers gain a drawn-order field (renamed from "position") and two flags, and the one-line view takes his
  field names, one form a game (his lean, D3).
- Exact fractions are named with `_FRACTION`, the number first (his lean, D5); v0.3 had `_exact`, the text first.
- The dictionary is one source text, a table in the database and a readable report, with tables and views described
  (his lean, D9); v0.3 had the table alone.
- **N1:** a difference between the reporting part's columns and the definition's stops the build; one file with wrong
  headings is left out. v0.3 stopped the build on any unknown heading in any file.
- **N2:** no CSV of a pending draw is loaded. v0.3 said a pending workbook alone disqualifies no CSV; the reviewer
  asked to keep that; the evidence cannot support it.
- `report_endpoint` has a row for every draw of the database, with whether a report can run to it; v0.3 had the range
  from the first scored draw through N.
- What an unreadable inventory cannot say is stored as not known; v0.3 stored "no".
- `v_track_division_running` (wins so far, by draw) replaces `v_track_division_wins` (whole history).
- All seventeen views are written; v0.3 wrote eight and named nine.
- `retired_from` and `retired_reason` of the report CSVs are validated and not stored.
- `fct_rerun_name` is kept and is a field beyond coverage v0.5; its source is the envelope's `rerun` key.
- E is held for this game only; coverage 2.3 said "for each game".
- One new field the loader works out, `hit_k_3_is_attainable`, and `bld_report_inventory_state`.
- The build's own list of what it made is written before the final checks, and the closed file is checked once more
  before it is named.
- A TARGET line's stored digest is checked against one worked out afresh.
- The second PC is tried at stage 6, installed as any PROD (his lean, E7); v0.3 tried it at stage 5 with a scratch
  copy. This changes a line of the jointly agreed roadmap (paper B, section 12).

**Found by the reconciliation, and put right here:**
- "As at D" guidance (R10 to R12) had shrunk to one bullet about one view; section 6 restores it.
- "Keeping an answer" (R17) was not said in either paper; section 8 says it.
- The opening statement of purpose had gone from both papers; section 1 restores it.
- **M-1b,** the owner's own thought on choice 6, was left "open" at stage 1 and v0.3 said nothing of it; 5.2 now says
  it is not built and what serves in its place.
- What stage 1 deferred was no longer listed as deferred; 5.2 lists it, so that a deferral is not read as a rejection.
- The notes' section 3A asks that a SHA-256 be lower-case hexadecimal as well as 64 long; the loader checks it (4.5).
- A test for choice 7 itself was missing from the list; section 12 has it.
- (Paper B has the others: the check file beside the create file; an example row of each table; the diagrams among the
  delivered files.)

**Carried from v0.3 (unchanged):**
- A score line's copy of the drawn numbers is checked and stored once; the coverage list had it stored (D8).
- The retirement draw and reason are used to decide inclusion and are not fields, as included variants have none.
- The build's stamp is stored as an identifier, and no other date or time (D6).
- His research lives in the game's database (his direction); the position's A-4 had no supplied tool writing to a
  checked database.
- Each build makes a new file and never overwrites one (his "yes").
- A ranking CSV that is absent, stale or faulty is left out with its reason and the rest is loaded (F1, his lean).
- The diagrams and field report are generated documents beside the paper.
- Field meanings give unit, emptiness and domain where they are not plain, not as seven columns for every field.
- The file's name carries the stamp with milliseconds (his request); the project's backups and releases keep theirs.
- A variant's key is its text identity (D1). The report's population counts are held once for each draw.
- The ranking pattern is applied as acronym, `_RANKING_`, full sort; a tags field is added beside each (D4).
- Two more tables than the coverage list named outright: `measure` and `sort`, from the reports' own registry.

## 14. How the process went (Claude's note)

Writing the model as SQL and running it, before writing about it, caught two things a paper alone would not have: a
ticket's numbers need the barrel and position in their key, and the report's file-level facts had to leave the wide
row.

For v0.2: the owner's question about one phrase in the summary ("what means ...") led in ten minutes to a simpler
design than the one recommended.

For v0.3: the review's most useful finding was that a check comparing a file with itself proves nothing. Running the
check with each refusal's cause named found two faults that "it was refused" had hidden.

For v0.4: the second review's model findings were all of one kind, and all right: the sketch was stricter than the
files it is to hold. A CHECK that refuses a valid row is as much a fault as one that admits a bad one, and the planted
rows had only ever tested the second. The check now plants the valid awkward rows first. On one point this paper does
not follow the reviewer (N2), and says why with the sequence that decides it; that is for the reviewer to test and the
owner to weigh. Writing all seventeen views instead of promising nine found nothing wrong, and turned nine contracts
from prose into SQL that is run.

For v0.5: on N2 the reviewer traced the sequence in the code and withdrew its exception, and then found a neighbouring
case that Claude's own rule had missed: a file the inventory no longer accounts for, with the format switched off.
Checking it in the code showed it is real, and that it reaches further than the reviewer said: switching the format on
again hides it from the reporting part itself. That is the right way round for two reviewers: each found the hole in
the other's rule. The honest answer here is not another condition but a stated limit and a choice for the owner. The
new ending for the build's reports came from the reviewer reading an ignore pattern that Claude had proposed without
running it; it is run now.

For v0.6: the reviewer's final confirmation passed the design and asked for four sentences to claim less; each was
right, and one of them ("tested" for "traced") was a claim about the reviewer's own work that Claude had written for
it. The owner's questions the same night changed paper B, not this one.

For v0.7: the reviewer passed this paper and tightened one qualification that Claude had itself added at its request.

END.
