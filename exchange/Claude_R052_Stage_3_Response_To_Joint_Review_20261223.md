# R-052 stage 3: Claude's response to the reviewer's joint review, finding by finding

The Claude web chat, 23 December 2026, 03:55. Written on Fable 5.2, on the owner's "go" (03:33).
Answers `exchange/ChatGPT_R052_Stage_3_Joint_Design_Review_20261223.md` (`d5dec404`; CONDITIONAL PASS), for the
reviewer's focused recheck, then the owner. Nothing is built, installed or run in any tree.

**What comes with it** (all v0.3 or v0.2 as named; the earlier files stay, superseded):

- paper A v0.3: `exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_3_20261223.md`;
- paper B v0.3: `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_3_20261223.md`;
- the diagrams and keys, generated: `exchange/Claude_R052_Stage_3_DMD_v0_2_20261223.md`;
- the field report, generated: `exchange/Claude_R052_Stage_3_Field_Report_v0_2_20261223.md`;
- under `exchange/CLAUDE_WEB_TOOLS/r052/`: `model_sketch_v0_2.sql`, `dictionary_seed_v0_2.py`,
  `sketch_reader_v0_2.py`, `make_dmd.py`, `make_field_report_v0_2.py`, and `check_model_sketch_v0_2.py` and
  `list_report_headings.py`, each with its output (committed first, at `205d5b1f`).

**How to read the answers.** ACCEPTED: done as asked. ACCEPTED IN PART: what was done and what was not, with the
reason. NOT ADOPTED: why. Each says where it is now settled (A is paper A v0.3, B is paper B v0.3). The reviewer
asked that its own recommendations be weighed for over-engineering and narrowing; section 4 says where that
weighing changed an answer.

## 1. In one page

- **All of B1 to B8 are answered; nearly all accepted.** No finding changes the architecture, and none reopens an
  owner decision.
- **Three were plain errors of Claude's,** found at once on reading:
  - "inspection only" for Oz Lotto's supplementary numbers (B1), the same narrowing corrected once before;
  - a row check that a CSV with a whole track missing would pass (B2);
  - "TOP the first places and WORST the last" without the order: WORST is taken from the back in reverse (B3).
- **Two statements about code were wrong or loose and are corrected:** `enter_tree` does not check the Python
  running (the command program does, and the database's programs will make the same check themselves); and
  `records\INSTALLED.json` keeps its form and reader, not its content (a release's name changes it).
- **The diagrams and the field report are now generated from the SQL,** so a key, a second reference or a
  cardinality cannot be dropped by hand again (B4). Every field of every table and view has a stated meaning,
  origin and source; the wide tables' real headings are listed exactly, from the reporting code itself.
- **Three small choices are added for the owner** (section 5), each with a recommendation.
- **Not adopted, in two places** (section 4): nothing that removes what the reviewer asked for; in each the same
  end is reached with less.

## 2. B1 to B8

### B1. The full research scope

1. **"Inspection only" for the supplementary numbers. ACCEPTED; Claude's error.** A 6 now says what RAT-192 says:
   for inspection, checking prizes, and exploratory research into patterns and relationships; never in forecasting
   inputs, method views, fits, seeds, permitted-view digests, tie decisions or readouts.
2. **Recorded order, kept apart from the mains; the label of the mains' order. ACCEPTED.** `drawn_number` already
   keeps role and position. The dictionary now carries coverage 2.2's label: the published order, taken as the
   operator's drawn order by the owner's decision, not verified as physical order.
3. **Wins by division for each track. ACCEPTED.** View `v_track_division_wins` (sketch).
4. **Which forecast numbers matched which supplementary, for every label and not only the ticket's picks; never
   picked numbers included; pending unknown; a supplementary is not a main hit; Powerball joined by barrel.
   ACCEPTED.** View `v_forecast_number_hit`: one row for every number of every FORECAST, with whether it was
   drawn in its own barrel, and for Oz Lotto which supplementary position it matched. At the pending draw each
   is NULL, meaning unknown. `v_ticket_number_hit` is the same for a ticket's numbers.
5. **`v_draw_wide` complete for both games, pending draws included. ACCEPTED.** Seven mains, the Powerball, three
   supplementaries, every field prefixed; NULL where the game has none or the draw is pending (the dictionary
   says which).
6. **A coverage-to-field crosswalk. ACCEPTED.** A 5.2, by coverage section, for both games. The gaps named are
   closed in the sketch:
   - the forecast's seed: `fct_seed`, NULL today;
   - the games a variant declares and each minimum: table `variant_game`;
   - `IN_PLACE_SINCE`'s fingerprint: `var_in_place_fingerprint`; the establishment draw was there;
   - counted-from against first target: `var_counted_from_drw_number` beside `var_first_target_drw_number`;
   - header formats and identities, the fingerprint in both headers and in the science identity, the first
     target in the header, the identity and the declaration: **validated equal and stored once**
     (`var_list_format`, `var_fingerprint`, `var_first_target_drw_number`); the crosswalk says so line by line;
   - the lists' identities (size and SHA-256) in the science identity: validated against `source_file`;
   - the prevailing block: checked directly at acceptance and stops the build, so it is no field; the crosswalk
     says so;
   - ledger links: version and digest together, with `v_results_version_unmatched`.
7. **No omitted identity in a path, a job's free text or an inventory projection. ACCEPTED.** `source_file` lists
   no file of an omitted variant; the job's free text is not stored (only its ending and the report-only note,
   which the loader writes in its own words); the inventory is held by digest, with the included variants'
   entries only.
8. **A 7.3's "only place" needs the OV-1 exception. ACCEPTED.** Said in A 7.3 and A 4.1.
9. **The whole OV-1 series, with child counts checked. ACCEPTED.** A 7.2: every line of both files; six log
   entries on every line, factor-one lines too; one weight for each main number; the cohort and audit as
   stored; a header alone is legitimate and gives a series row with no lines.

### B2. When a ranking CSV is usable

1. **A rule by draw and by kind, with held, pending, present, current, valid and loaded kept apart, "unknown"
   included, and a reason for every exclusion. ACCEPTED.** `report_coverage` is rebuilt: one row for every draw
   from the first that could have a report through N, and each kind, whether or not anything was ever kept.
   Current and valid are 1, 0 or NULL (not known, or not examined), never guessed. A 7.2A states the rule.
2. **The inventory's facts. ACCEPTED.** Table `report_inventory`: reported-to, complete, where and by what the
   reports were made; per draw, held, pending and workbook-asked in `report_endpoint`; the report settings in
   force now as context, labelled as now; each report's status from `made_times.csv`, without its times.
3. **Currency by the reviewed staleness rule. ACCEPTED.** The loader calls `reporting/inventory.staleness` with
   the inputs it has itself checked, and uses its tables limit. A pending workbook disqualifies no CSV.
4. **Never from the count's span. ACCEPTED.** The count is evidence of presence on one day, nothing more.
5. **Each column guide where the tree has it. ACCEPTED, and more surely.** The guides are written by the reporting
   part's own reviewed functions (`ranking_reports.csv_columns_text`, `method_reports.columns_text`,
   `hit_rates.columns_text`). The build takes each heading's words from those into `dic_report_words`, so the
   database has them whether or not the tree kept the guide files.
6. **Expected keys derived independently, both ways, before and after the owner's rule. ACCEPTED; Claude's
   error.** A 7.2A: the loader works out, from its own roster and each variant's first target, which tracks the
   writer puts in a table through D ("only if it has a target at or before D", `reporting/track_table.py`), and
   for hit rates every such track with every event of the game. The file's keys must equal those, with no
   duplicate, no row of another game or endpoint, and the file's own repeated facts the same on every row and
   equal to its row count. Only then is the owner's rule applied, and the retained keys checked again both ways.
7. **Rank bounds against the original population; ties and gaps allowed; never rerank. ACCEPTED.**
8. **All three kinds mapped by heading, duplicates refused, every column reconciled. ACCEPTED.**
   `list_report_headings.py` prints the exact headings of all three kinds for both games from the reporting
   code, the field each becomes, and shows no two collide, compared without regard to case (its output).
9. **Outcomes. ACCEPTED, and put to the owner as F1** (section 5), since it sets a boundary he should agree:
   - a ranking CSV that is absent, stale, or fails its own checks is left out, with its reason, and everything
     else is loaded (recommended; it is his choice 7 applied to one file);
   - a heading the definition does not know, or a definition that does not fit the reporting part, stops the
     build: columns are never lost silently;
   - a failure of the science, of acceptance, or of a required CALC value always stops the build.
10. **No reliance on rollback while journalling is off. ACCEPTED.** Each file is read and checked whole before
    any row of it is inserted. A refusal by SQLite during insertion is a failure of the build, and the working
    file is discarded.

### B3. The loader's contract

1. **Coverage section 6, kept whole. ACCEPTED.** A 7.1 step 2 now cites it as the authority and lists its five
   conditions and three exceptions in its words, not a paraphrase.
2. **The roster reconciled independently, first. ACCEPTED.** A 7.1 step 3: before any reviewed reader is used,
   the loader makes its own roster from the declarations, the flag files, the installed record (QA and PROD)
   and the lists found. `load_game` discards discovery's refusals and passes over a method whose flag files
   are at fault (read again: `variants, _ = find_variants(...)`; `except FlagFault: continue`); either is a
   failure here.
3. **Invalid retirement evidence fails; valid retirements, no software and unsupported variants are omitted;
   original report populations and ranks kept. ACCEPTED** (as before; now in one list).
4. **The prevailing block checked directly. ACCEPTED** (B1.6).
5. **BOTH with mixed outcomes. ACCEPTED.** Each game has its own outcome and reason; the good game's new
   database is kept and usable; the command's exit is nonzero if either failed.
6. **F from the forecast header, checked independently. ACCEPTED.** Against the game's first draw plus the
   declared minimum, and against the science identity.
7. **`v_target_coverage`: not yet due, and contradictions. ACCEPTED; a real fault in the view.** It now has a row
   for every included variant and every draw, with seven states, and is run on planted rows (the check's
   output): not yet due; scored; NO_FORECAST; pending; a hole (no line); a hole (a FORECAST not scored);
   a contradiction (a score where none can be).
8. **A failed build leaves its diagnostics. ACCEPTED.** A new, stamped failure report each time (B7.6).
9. **Child rules. ACCEPTED.** A 7.2: no number, ticket or score under a NO_FORECAST; every number of every
   barrel, and both tickets whole, under a FORECAST; no score at N + 1; exactly two results for a score; the
   Powerball field in Powerball only and the supplementary field in Oz Lotto only; divisions within the game's
   own count; draw roles, positions, counts and ranges.
10. **D8 by sorted mains. ACCEPTED.** A score line holds the mains sorted (`research/scoring.py`); the results
    hold the recorded order. They are compared as sorted lists; the recorded order is what is stored.
    `v_draw_sorted` gives the sorted form, so nothing a score line said is lost.
11. **WORST from the back, in reverse. ACCEPTED; Claude's error.** `research/readout.py`: TOP is the ranking's
    first k; WORST is the reversed ranking's first k. So a WORST ticket's first number is the last place. A 7.2
    checks exactly that, from the stored order, breaking no tie again.
12. **The method figures and all three variances stored for each score and barrel; means by the producer's
    conversion; the variance named as the total's. ACCEPTED.**

### B4. The diagrams and the field report

1. **Keys of all entities, ordered, with alternate keys; both ends of every join; `tkn_number`; the event's
   measure required; a header with no included rows; SQL constraints apart from the loader's cardinalities;
   the views' dependencies and logical keys. ACCEPTED, by generating them.** `make_dmd.py` reads the sketch back
   from SQLite and writes `exchange/Claude_R052_Stage_3_DMD_v0_2_20261223.md`:
   - a Mermaid diagram for each group, every entity present, every key field marked PK, FK or UK in order;
   - a relationship table: each enforced reference by number, both ends field by field in sequence, the
     minimum and maximum at each end as SQL enforces them, whether identifying, and, in its own column, the
     cardinality the loader checks (exactly two, exactly six, one for each barrel);
   - every unique key of every table, fields in order;
   - the joins that are real and not enforced; the views, their logical keys and what each reads.
   The line labels in the diagrams are the relationship's number, because both ends written in full do not fit
   a line; the table beside them has both ends exactly. **No rendering claim is made.**
2. **`make_field_report.py` lost a second reference on one field (`ovg_ovs_id`). ACCEPTED; a real defect.** Its
   successor lists every reference a table makes, by number (R32 and R33 for `ov1_log`), and each table's keys as
   ordered groups. A lone U is gone.
3. **Logical type, nullability, units, domains, examples and meanings, not SQLite's metadata. ACCEPTED.**
   `dictionary_seed_v0_2.py` holds, for every one of the 378 fields of the tables and views, its origin, source
   and meaning,
   and where they are not plain its unit and what NULL means; domains are the CHECKs, printed beside them. A
   view's nullability is stated by its contract (`vtc_state` is never NULL). The check fails if any field of the
   sketch has no entry, or an entry has no field. As the reviewer says, that proves presence, not that a
   meaning is right: review does that.
4. **`v_draw_wide`'s first two columns prefixed. ACCEPTED.** The check now covers views as well as tables.
5. **Design-time mappings and view contracts now; grouped repeated fields with an exact heading list.
   ACCEPTED.** The measure parts are defined once each (A 5.3) and the exact headings are in
   `list_report_headings_output.txt`. The remaining SQL (the two wide tables in full, the tall views' many
   parts) is generated at stage 4, as agreed.
6. **Zero, NULL, dash and infinity; denominators, population, direction, ties. ACCEPTED** (A 5.3, by measure part).
7. **The field report's pointer to section 4.4. ACCEPTED.**

### B5. The opening, and a safe way to ask a question

1. **Five comparisons, the reporting part's among them even with no CSV loaded. ACCEPTED; an inconsistency
   between the papers.** B 4 now has the five of A 7.4: accepted results; science identity; report inventory;
   reporting part; database software.
2. **What the build row keeps. ACCEPTED.** The stamp; the definition and loader versions; the SQLite version;
   the fingerprint of the database software actually run; the release that software came from, apart from the
   tree's last release (each NULL in DEV, which has neither record); the source digests.
3. **What the words may claim. ACCEPTED.** Four words for each marker. "Differs" does not say why. A copy or an
   installer-only change moves no marker. Busy or missing evidence is "not checked", never a match. Nothing is
   said about the owner's own changes or the database's present soundness.
4. **A read-only route for SQL he has only inspected. ACCEPTED.** `DB_QUERY.bat ... --readonly`: the database is
   opened read-only by SQLite itself, so no statement can change it. Which is the default is put to him as F2.
5. **No accidental creation. ACCEPTED; a real gap.** SQLite makes an empty file for a name that does not exist.
   Every supplied tool opens a database so that a mistyped name is an error.
6. **The mark and the build row identify a file; they do not say it is unchanged. ACCEPTED.** A 8 and B 4.
7. **No register, no policing; a study needs fresh or verified data. ACCEPTED** (unchanged).

### B6. His work in the one file

1. **A tree backup copies files and cannot promise a sound copy of a database being written. ACCEPTED.** B 9: the
   backup keeps including `DB` (no engine change). The guide says it plainly: a backup taken while a session is
   writing may hold an unusable copy of that one database; the next backup is sound again; for work that
   matters, `DB_SAVE.bat ... ALL` makes a consistent copy by SQLite's own means, at any time. Scheduled jobs
   back up after they run, so that is the time not to be mid-write. Stage 5 restores a closed database from a
   real backup ZIP and opens it.
2. **MINE against the build's own supplied names. ACCEPTED.** Each database carries a table `supplied_object`,
   written last by the build: every object the build made, by type and name. "His" is everything else, in that
   file, whatever its age or name. SQLite's own objects (`sqlite_stat1`, `sqlite_sequence`) are never his.
3. **Triggers, quoting, NULL, empty text, blobs. ACCEPTED as the contract; proved at stage 4.** The reviewer is
   right that the sample's loop proves little. A 8 states the contract and the stage 4 tests name the awkward
   values. Where an object cannot be carried faithfully the tool says so and offers ALL.
4. **Loading in one transaction, keys enforced, nothing partial. ACCEPTED.** A file of SQL run by `DB_QUERY.bat` is
   one transaction, with foreign keys checked at its end: a name that exists, a changed definition, or a row
   that refers to a variant since retired stops it, and the database is as it was. This holds for every run
   of the command, not only for loading saved work.
5. **A carried table is history; a view reads the new data. ACCEPTED** (A 8).
6. **CSV: NULL against empty text; several statements. ACCEPTED.** Text is quoted, numbers are not, NULL is an
   empty field. `--csv` takes the result of exactly one statement that returns rows, and refuses otherwise.
7. **Saving back from memory. ACCEPTED.** Only on `--save` or `--save-as <new file>`; only after every statement
   has succeeded and been committed; never after an error. `--save` first checks that the file on disk is as
   it was when loaded (size and modified time); if not, it does not write over it and says to use `--save-as`.
   Working on the file without memory stays the ordinary way.
8. **Tests beyond row counts. ACCEPTED** (B 13).

### B7. Ownership and collisions

1. **The shell's place. ACCEPTED.** If he obtains `sqlite3.exe` it goes directly in `DB`, where Git ignores it and
   no release names it; never in `system`. `DB_OPEN.bat` looks there only, not along the PATH.
2. **E3 is its own explicit choice, and shipping the shell stays open. ACCEPTED.** B 2 says that E3 changes the
   position's recommendation of a supplied shell, and that only the shell's in-memory route was tabled.
3. **One supplied set; unowned files protected even in the managed folders. ACCEPTED.** `DB\system\SUPPLIED.txt`
   names every supplied file, those in `system` and `examples` too. The release, DEV's approval, the installer
   and the file-form check all read that one list. "Managed" now means "named", everywhere.
4. **Unsafe names, redirects, case collisions. ACCEPTED.** The list is refused if a name is absolute, climbs out
   of `DB`, passes through a link, or equals another apart from case.
5. **A missing or damaged previous record. ACCEPTED.** It confers nothing. A file already at a supplied name is
   kept if its bytes are the release's, and is otherwise a collision: the install refuses, names it, and says
   how to recover (move the file aside, or restore `records\INSTALLED_DB.json` from a backup).
6. **Fresh failure reports; names reserved without overwriting. ACCEPTED.** `DB_<GAME>_FAILED_<stamp>.txt`. Every
   file a build makes is created so that an existing name is an error; the build then takes a new stamp. Only
   this attempt's working file is ever removed.
7. **Never `DB_*` as ownership. ACCEPTED** (unchanged).

### B8. After a copy of software

**ACCEPTED.** B 9: two records that each match do not show the loader fits the reporting part. Before loading, the
build checks what it depends on: the list and inventory formats it reads; the reporting functions it calls,
by a small declared contract; and that the reports' columns are the definition's. On a mismatch it loads
nothing and names the remedy: the release's installer, which brings both together. A tree made by an older
copy has no database tools at all: the same remedy. None of this stands between him and an old database:
`DB_QUERY`, `DB_SAVE` and `DB_OPEN` do not depend on the reporting part.

## 3. The reviewer's side of the installer assessment (its section 2)

Its reading and Claude's now agree. Each of its five points is taken into B 6 and B 13:

1. `layout.PARTS` (with the installer) and `installed_record.PARTS` (four, with the launchers) are different
   sets; the second is kept. **Claude's "not changed, in form or content" was wrong:** the form and the reader
   are unchanged; the content changes with every release's name. `check_older` and old backups stay readable.
2. Every explicit list is extended: `part_files`, `approval_fingerprints`, `members_and_document`, `check_parts`
   with its file loop and recomputed hashes, and `tree_parts.infrastructure_paths` with its callers. The
   file-form check is given the supplied list; adding `.sql` to the checker selects nothing by itself.
3. The plan: database-only changes count in `Plan.anything`, are shown, are applied, are compared again under
   the lock with the database record, decide the backup, and are verified before the record is written.
4. Copies: tests with backups from before and after the facility; the staging space measured.
5. The start: the E_68 study is the launching precedent; `enter_tree` reads the settings and checks folders
   only. The database's programs make the Python check that `research_command.start` makes.

**What stage 4 must prove** is B 13, taken from the reviewer's list: the old approval fails until `INFRA` is
given again; a changed SQL file fails verification; no personal file enters a release; the four kinds of
fingerprint equal before and after; C7 byte for byte; `--show`, a fresh tree paused and resumed, an established
tree, a repeat, an older release, a repair, a removal, a collision, a plan that changed, a failed backup.

**No promise of nothing to do:** the job that follows an install still deals with whatever was owed. A change to
the database software alone adds nothing to what is owed.

## 4. Where the reviewer's recommendations were weighed and changed

1. **B4, "logical type, nullability, units, domains, defaults, examples" for every field. ACCEPTED IN PART.**
   Meaning, origin and source are given for every field. Unit, what NULL means and an example are given where
   they are not plain from the type, the CHECK and the name; a default is given nowhere, because no field has
   one (the loader writes every value). Filling seven columns for each of several hundred fields would be a
   large paper that is mostly "not applicable". Nothing the owner could need is left out by this.
2. **B6.7, "single access throughout" for a session in memory. ACCEPTED IN PART.** The tool cannot hold others out
   for the length of a session without a lock of its own, which would be new machinery on his own analyses.
   It checks, at the moment of saving, that the file was not changed meanwhile, and refuses to write over it
   if it was. That prevents the loss the reviewer has in mind.
3. **Section 3, the RAM check.** Taken as written (installed RAM; four times the file against three times the
   RAM; equality passes), with one addition: if Windows cannot give the installed RAM, the tool uses the RAM
   Windows reports as usable, and declines memory mode only if that fails too. Otherwise a PC whose firmware
   does not report its RAM could never use memory mode.
4. **N1.** The dependencies are documented (A 4.3) and one alternate key was already enforced. No table is split
   further: the reviewer says the same.

Nothing in the review was read as reopening an owner decision, and no option of his was found narrowed by it.

## 5. For the owner: three small choices this round adds (each with a recommendation)

| # | The question | Recommended |
|---|---|---|
| F1 | One ranking CSV is absent, stale or faulty | Leave that one out, say why, load the rest |
| F2 | May `DB_QUERY.bat` change the database unless told otherwise? | Yes; `--readonly` for SQL he did not write |
| F3 | The check before saving back from memory finds the file changed | Do not overwrite; he saves as a new file |

1. **F1. The alternative:** stop the whole build for one bad report. He already chose (choice 7) that a
   report-only failure does not stop a game's science; this is the same choice for a single file. An unknown
   heading is different, and always stops the build.
2. **F2. The alternative:** read-only unless he adds `--write`. Safer against a slip, but every step of his own
   research would need the extra word, and he has said the care of the file is his.
3. **F3. The alternative:** write over it anyway. That could lose work done in another window.

**Also still his, unchanged:** D1 to D6, D8, D9 and E1 to E9, on all of which the reviewer agrees with the
recommendation; and the formal decision on the installer change.

## 6. The other findings (N1 to N4) and the owner's starter

- **N1. ACCEPTED.** A 4.3: the identity and (family, name) are both keys; the frozen place is part of an alternate
  key and does not follow from the score; a Z does not follow from the logarithms for an approximate measure;
  `hit_scored` repeats across a track's events; a drawn number's barrel follows from its role.
- **N2. ACCEPTED.** The check now tests each refusal for its expected cause, covers views in the prefix test,
  and A 11 says again what the demonstrations do not show. The transformed-name claim of A 3 now has its
  script and output.
- **N3. ACCEPTED.** A 10 and the log (entry 1387) give the sequence: the 3900X PROD held the latest reports only
  (entry 1378); the owner then ran `Run_Reports.bat ALL` there and counted 452 and 240 endpoints complete. Those
  figures are as relayed: the output is not in the repository. A sparse history stays a test case.
- **N4. ACCEPTED.** B 3 lists the worked examples: missing history; draws in common; unique picks; a ranking as
  it stood at a past draw; leaders against a complementary group; a selection made through a draw D, read on
  later draws only. Each is labelled exploration; Mode H stays out; no study or approval is automatic.
- **The owner's starter (the review's section 4).** A 9 is brought into line. One statement of Claude's was wrong:
  the draw does not lead every key (`ov1_line`'s begins with the series). A 9 point 2 now says it is the key of
  the draw record and part of every key that has a draw.

## 7. What was executed for this round, and what was not

- **Executed, on invented rows on Linux (SQLite 3.53.1, Python 3.13), scripts and outputs committed:**
  `check_model_sketch_v0_2.py` on the sketch v0.2 (38 tables, 8 views, 378 fields, 38 references; the seven
  states of the coverage view on planted rows; fifteen refusals, each for its expected cause; the dictionary
  complete both ways; his planted objects told from the supplied ones). Every line yes. **Its first runs said
  no three times, and two were real faults of the sketch:** a CHECK that a loaded report is current and valid
  passed when either was unknown, because SQL does not treat an unknown as false; and a table keyed by one
  whole number took an empty key and gave it a number. Both are corrected (the third was the check expecting
  the wrong words). Testing a refusal for its cause, as the reviewer's N2 asked, is what found them;
  `list_report_headings.py` (the reporting code imported, no result read: every heading of the three kinds for
  both games, and no collision); `make_dmd.py` and `make_field_report_v0_2.py` (the two generated documents).
- **Read again in the code for this round:** `research/readout.py`, `research/scoring.py`,
  `research/variant_lists.py`, `research/science_identity.py`, `reporting/inventory.py`,
  `reporting/report_inputs.py`, `reporting/track_table.py`, `reporting/ranking_reports.py` (`table_values`),
  `research_command.py` (`start`), `deploy/tree_parts.py`.
- **Not executed:** anything on Windows or in a tree; the Mermaid text was not rendered; no load of a real
  file; no timing, size or memory.

## 8. How the process went (Claude's note)

The review found the same kind of fault as the coverage rounds: a statement made from part of the code, or a
decision of the owner's narrowed in passing. Two habits answer it this time, not a promise: the diagrams and
field report are generated from what SQLite itself holds, and the supplementary wording is now quoted from
RAT-192, not rephrased. The reviewer's B2 was the most valuable finding: a check that compares a file with
itself proves nothing.

END.
