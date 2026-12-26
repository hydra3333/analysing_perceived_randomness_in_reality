# R-052: a relational database of the results "as at" a draw (living notes)

**What this is.** The one evolving place for R-052 (`exchange/OWNER_REMINDERS.md`): the owner's idea of a relational
database built from the trees' results, to query by hand and to help a joint view on choosing the current "best" 3
methods. Updated in place by the Claude web chat as the idea develops; Git keeps the history. **Status: RESUMED on
22 December 2026, 19:22 (entry 1362), after its pause at an agreed conceptual position (entry 1358) and R-051's
closure (entry 1361); since 26 December 2026 BUILT, RELEASED AND IN ALL FOUR TREES (entry 1472): stages 1 to 6 of 7
are done and stage 7, the first investigations, waits for his word. Section 0.9 is the roadmap, jointly agreed by
the two AIs for the owner (entry 1367), and the one coverage list is
`exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md` (entry 1370). Section 0.11 is the owner's rule of
inclusion; 0.12 his draft data model, for stage 3.**
**R-052's statement is the reviewer's
position paper v0.4,** `exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_4_20261222.md` (`01c5993d`),
agreed in concept by the owner; section 0.8 below says what that covers and what comes next. Sections 0 to 0.7 and 1
to 4A are its history and the owner's own words. These notes are not part of the living system; the database software
is (`a_p_r_i_r_DEV/DB/`).

## 0. Objectives and what must be in place (21 and 22 December 2026; 0.8 the position, 0.9 the roadmap)

**The owner's objectives (23:30, his words):** "have a fully-filled-in consistent relational db "as at" a draw
number which can be used for data mining and answering questions like
- (a) 'choosing the current "best" 3 methods'
- (b) informing method/variant development by having a db handy, without having to parse a large set of disk files,
  to make queried data susceptible to pre-development development analysis
- (c) make holes and inconsistencies visible so these can be rectified
- (d) make it queryable not only via python by also by user specified sql queries
- (e) making the available data understandable by having an up to date data model with a data model diagram and
  related brief documentation
- (f) potentially make queries very fast by having a cloned in-memory db
- (g) (eventually) having a spec for the db loader which maps records and fields to existing data files"

**Also the owner's (23:30):**
- (a) is "only a current focus, we may find other uses for the db".
- **Mode H is excluded: "dead to me never to arise again, not in the DB".** The sealed Mode H records are not loaded
  and not modelled.
- **Its lifetime (revised from "throw-away"):** "once safely built for a draw and confirmed safe, it can stay for
  late querying for that draw and prior, the next draw it all gets rebuilt". It is always rebuilt from nothing (the
  schema files of section 3), never altered in place.

### 0.1 The reviewer's framing (proposed 22 December 2026, `61d54577`; for the owner's decision)

The reviewer's paper `exchange/ChatGPT_R052_Aims_And_Evidence_20261221.md` keeps every one of the owner's words above
and places them at their level. **Claude supports it** (section 0.5).
- **Aim:** let the owner investigate how forecasting methods behave, individually and together, and use the
  evidence to decide what to investigate, develop or use next, including questions not anticipated, without first
  assembling and reconciling the files himself.
- **Research objectives:**
  - O1, compare methods fairly: which variants did well or badly, on which measures, over which draws, and with how
    much evidence, like with like, with differences in coverage exposed;
  - O2, discover relationships that could inform development: where methods agree, disagree, duplicate or
    complement one another, or fail together;
  - O3, test whether a pattern helps on later draws: keep the evidence used to form a choice apart from the outcomes
    used to assess it, allowing for inverse effects and for no useful difference.
- **Data-quality objective, O4:** know what evidence exists, what is missing or contradictory and why, and trace a
  surprising answer back to its draws, forecasts, outcomes and definitions.
- **The first use case:** which three variants, if any, merit consideration for the next draw of a game, and why.
  Three individual leaders and a useful group of three are different questions (three variants issuing the same
  TOP ticket add no coverage together); both stay possible. No selection formula yet.

**The objectives as rows, with everything fitted to them (the owner's layout, 22 December, 10:39).** Items marked *
differ from what the owner wrote or was shown before (listed below); items marked (proposed) await his choice in the
field inventory paper (`exchange/Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md`, section 6).

Table 1: the objectives (O1 to O4 as defined just above), with the owner's words and Claude's fitting of the
rest.

| Objective | The owner's words | Claude's fitting, with the differences |
|---|---|---|
| **O1** compare fairly | (a) the current "best" 3 | "Three": three leaders or a group, both kept open* |
| | | Like with like; every figure shows its draws and coverage |
| | | Rankings at every draw the reports hold (H1, proposed) |
| **O2** relationships | (b) informing development | Every number's score and rank kept, not only TOP and WORST* |
| | | Shared and unique picks between variants, at number level |
| **O3** later draws | (a) the "best" 3, judged later | "As at" means today's versions looking back (decided)* |
| | | A choice for draw D+1 uses only the draws through D |
| | | A rule devised after seeing the history stays exploratory |
| **O4** quality, tracing | (c) holes, inconsistencies | Holes found by expected-versus-actual keys, not join counts* |
| | (g) a loader specification | A game loaded only if its job ended clean and its science checks* |
| | | Read from one backup ZIP, never a live tree; each build names it* |
| | | The load report names each finding's kind and where it is |

Table 2: everything else, at its level.

| Item | Place in the discussion |
|---|---|
| "fully-filled-in consistent ... "as at" a draw number" (the owner) | The standard for trusting the evidence |
| (d) queryable by Python and by his own SQL (the owner) | Both ways of asking, with the same meanings |
| (e) data model, diagram and brief documentation (the owner) | Usability: a diagram; the column guides as dictionary |
| (f) very fast queries from an in-memory copy (the owner) | A desired quality, settled by measuring* |
| Mode H "not in the DB" (the owner) | His decision |
| Kept for that draw and earlier; rebuilt at the next draw (the owner) | His decision |
| Relational; rebuilt from versioned SQL files, old ones archived (the owner) | His approach (section 3) |
| SQLite, the official shell, DB Browser for SQLite (the owner) | His preference (section 2) |
| Separate databases for Powerball and Oz Lotto (the owner's draft) | A draft rule, not yet decided* |
| Foreign keys, recursive triggers, STRICT, fast loading, `-init` (the owner) | His preferences for the build (3A) |
| Dates and line write-times left out (Claude) | The draw number stays the only time axis (proposed)* |
| Lists with no installed software left out (Claude) | Outside the first scope; counted and named (proposed)* |
| Appendix B and the specifications pointed to, not loaded (Claude) | The dictionary points to them (proposed)* |

**Differences from what the owner wrote or was shown before (one line each):**
- His (a) to (g) are kept word for word, but grouped under an aim and four objectives that the reviewer wrote.
- (a) now spans two objectives, O1 (compare) and O3 (judged on later draws), and "three" may mean leaders or a group.
- (f) becomes a desired quality settled by measuring, not a commitment to a memory copy.
- (g) is placed as traceability (O4), with the loader specification as its later deliverable.
- "As at" is read as the present method versions' history (0.2), not as what was known at each earlier draw.
- "Fully filled in" is judged by an expected-key test (0.3, C), not by comparing inner and outer join counts as his
  draft suggested.
- Separate databases a game stays a draft rule, not yet decided.
- From the field inventory (proposed, for his choice): every number's score and rank kept; a game accepted by its
  job-log ending and its science identity; one backup ZIP as the source; dates and write-times, lists with no
  installed software, and Appendix B with the specifications left out (the paper's own section 7 lists them).

- **A test for the documentation:** can the owner tell what one row means, what it joins to, what a blank signifies,
  which way is favourable, and how many distinct draws lie under a figure?

### 0.2 What "as at" a draw promises (proposed)

- For one game, N is the last accepted result in the named source. The database holds the history through N as
  that source holds it, with the next target N+1 where due.
- A question about an earlier draw D uses that history through D. **It is the present method versions' history,
  not necessarily what was held or chosen at D.** Rebuilds, corrected results, reinstatement and changed versions can
  rewrite what survives.
- So three questions are kept apart:
  - what the present version shows, looking back, through D;
  - what was actually available or chosen then, which needs surviving evidence from that time;
  - how a stated rule performed on later draws. A walk forward over history stays exploratory if the rule was
    devised after seeing that history.
- To study a choice made after 1590 for 1591: use outcomes and measures through 1590 only. A ranking through 1596,
  filtered to the variants that existed at 1590, still holds six later results.
- No archive or persistent log of choices is added. Two builds at the same N can differ after a correction, so each
  build names its source.

### 0.3 What must be in place (A to G, Claude's checklist corrected after the reviewer)

- **The source (A):**
  - one completed after-job backup of one named PROD; the 3900X PROD is proposed as the normal reference, so that
    the source never switches silently between PCs;
  - two trees are never mixed to fill a gap;
  - a ZIP's name and time do not certify what it holds.
- **Processing, and its evidence (B):**
  - the job log (`records/JOB_LOG.jsonl`) shows which games the job covered and how each ended. An after-job backup
    is also made after a stopped or incomplete job, and a one-game job says nothing new about the other game.
  - Zero lines written is neither required nor enough.
  - The science and each report are complete or not separately. The studies run after the backup, so E_68 is
    outside the first promise.
- **A hole is an absent fact that was due (C):** the expected population is worked out on its own, not from the rows
  that exist. For each installed variant, F is the game's first draw plus its minimum earlier draws, and R is its
  retirement draw, which is excluded.
  - accepted draws: one result each from the game's first draw through N, none for N+1;
  - for each target T from F through N+1, and before R if retired: exactly one TARGET record, which may be
    NO_FORECAST;
  - a FORECAST at T up to N has one matching SCORE (its forecast digest checked);
  - a FORECAST at N+1 has no result and no score;
  - **NO_FORECAST is present but never scored:** its reason is kept (INSUFFICIENT_HISTORY and METHOD_FAILED
    differ, and the second deserves attention);
  - `IN_PLACE_SINCE` governs prevailing OV-1, not where a variant's history begins. Reinstatement can fill gaps.
  - **Join counts cannot prove completeness.** Equal inner and outer counts miss a variant missing from both sides,
    duplicates and wrong pairings. The test compares the expected keys with the actual keys both ways, checks
    uniqueness and the score-to-forecast digests, and reconciles the outcomes with the accepted draws. Example:
    entry 1339's 804 targets and 802 scores were exactly right.
  - The owner is told which kind each finding is: expected absence, recorded inability, missing required data,
    contradiction, or optional material unavailable. A missing fact is never filled with nought, no tree is
    repaired, and an incomplete answer is never shown as complete.
- **Descriptions and records (D, E):** the reviewer's source map (its section 4, D and E) is the starting point for
  the field inventory, which will cover the game definitions and the results master with its ledger, each
  `VARIANT.json` and its fingerprint, the forecast and score lines, the OV-1 series, and the report files and their
  guides. Three cautions:
  - **forecast probability vectors are not stored;**
  - "At a glance" adds two shading counts (`tests_at_plus_2`, `tests_at_minus_2`) to the Rankings columns, and track
    rows and whole-method rows must not be joined naively;
  - **report retention varies:** a missing old workbook need not be a hole, and today's cumulative values are never
    substituted for an earlier endpoint's.
- **Sizing (F), feasibility work and not an objective:**
  - The reviewer's arithmetic ceilings: 106 x 454 Powerball target slots and 106 x 241 Oz Lotto slots, times 55 and
    47 candidate numbers for every number's score (TOP and WORST share one ranking: no factor of two). 260 more draws
    add at most about 1.52 million and 1.30 million candidate entries.
  - Measure representative questions on disk first (load time, query time, peak memory, index cost) before deciding
    about memory. 24 GB is a ceiling, not a goal.
  - A memory copy never replaces the checked snapshot on disk.
- **Practicalities (G):**
  - The SQL files define the structure, the source records supply the evidence, and the loader's mapping connects
    them. A reader of its own is an option, but no forecasting, scoring or report engine is reimplemented.
  - A failed rebuild is never mistaken for a checked database, and the last good one stays identifiable by its
    endpoint.
  - No write-back, no pooling or alignment of the games, no calendar time axis, no Mode H.

### 0.4 Questions for the owner (with the recommendations), and his answers (22 December, 10:01)

**His answers:** "1. yes 2. yes 3. yes although historical scores and rankings would be handy; we should
list what is in and what is excluded as an informed choice before design. 4. yes." And on 0.1: "table 1 I
prefer claude's set of objectives with whatever we had (with your diifferences) classified into those and
the other table" (Claude's reading: 0.1's two tables stand as made; entry 1347).

1. **Accept the framing of 0.1** (the aim, O1 to O4, the first use case, your words in its two tables) with its list
   of differences, as the statement R-052 works to? **Yes (recommended).** You like the aim and objectives so far
   (22 December, 09:55) and asked for the two tables, which are now in 0.1.
2. **"As at":** the present versions' history through an earlier draw D, with surviving evidence from that time
   labelled where it exists? **Yes (recommended).** Rebuilding every earlier state exactly is another objective and
   cannot be promised from one current backup.
3. **Coverage:** complete draw-level evidence plus the report figures currently available, with an explicit coverage
   statement, rather than every reported measure at every earlier endpoint? **Yes (recommended);** any historical
   measure a first study truly needs is named then.
4. **"Three":** three individual leaders or a group judged together? **Keep both possible (recommended)**, and decide
   in the selection discussion.

### 0.5 Claude's reading of the reviewer's paper (22 December 2026)

- **Right throughout, and it sharpens the aims.** Three of the corrections are to Claude's own checklist: the
  after-job backup is no proof of a clean job; NO_FORECAST is never scored; join counts prove nothing about
  completeness.
- **The "as at" distinction (0.2) is the most important point.** Without it, a later question could quietly mix
  later results into an earlier choice.
- **One caution against more than is needed in B.** The engine already accepts or remakes each list against the
  installed software, so for the first scope the loader checks the job log's ending for each game and its own
  expected-key test (C). It does not re-run the engine's identity reconciliations, which would duplicate the
  engine's own checks. To be confirmed in the data model's discussion.

### 0.6 Aims, objectives and requirements: the owner's structure, completed (proposed, 22 December 2026)

**The owner's proposal (11:12, his words; only wrapped, and a tab shown as a space):**

> Aims:
> To enable the owner to investigate the behaviour and performance of forecasting methods, individually and
> collectively, and use the resulting evidence to inform decisions about their development, evaluation and use.
> Importantly, you should be able to investigate questions neither AI nor you have yet thought of, without repeatedly
> assembling and reconciling hundreds of files.
>
> Objective - Purpose
> O1. Data Mining Tool - design and implement an easily understandable and usable relational database and toolset to
> facilitate answering existing/new/novel questions from the Owner and from AI
> Requirements and within those actions/tasks/etc
> R1 design database to be easily understandable and queryable
> A1 implement agreed pragma and other "settings"
> A2 human understandable names indicating content, for tables, views, fields, computed fields, using standard naming
> conventions (fields start with an acronym_ denoting which table it belongs to)
> A3 where reasonable, fields contain CONSTRAINT denoting range limits and NOT NULL if appropriate
> A4 etc
> R2 provide a toolset for queries the Owner and from AI and how to keep it up to date (eg cmd sql tool)
> R3 provide examples of data mining and toolset use and queries for the owner and AI
> R4 provide very brief documentation clarifying the database design
> A1 list of tables and views with brief explanation of each meaning and example
> A2 clarify on when NULL values ay exist (eg in views) and how to regard/treat them in queries
> R5 provide, with agreed specs, a robust data validation and loader tool which identifies issues during loading and
> acrts accordingly (eg aborts noisily upon agreed conditions with advice on how to fix the issues arising)
> O2. Discovery - Help identify relationships, patterns, complementary behaviours, duplication, weaknesses and
> opportunities for developing new methods or approaches or studies
> Requirements/tasks/etc
> O3. Predictive usefulness - Investigate whether historically observed behaviours provide useful information about
> subsequent draws.
> Requirements/tasks/etc
> O4. Comparative performance - Establish which methods perform well or poorly, under what circumstances, over which
> draws and with how much supporting evidence.
> Requirements/tasks/etc
> O5. Data quality and traceability - Establish what evidence exists, identify omissions and inconsistencies, and
> trace findings back to their underlying records.
> Requirements/tasks/etc

He also classified his earlier items: (a) initial research application; (d) functional requirement; (e) deliverables;
(f) fast queries a performance requirement, the in-memory clone a possible implementation technique; (g) a design
deliverable; "fully filled-in and consistent" acceptance criteria; SQLite, STRICT tables and PRAGMAs technical choices;
counting files and measuring sizes investigation tasks.

**The working structure (Claude's completion; "+" marks Claude's additions, all for the reviewer and the owner).**

**Aim.** As the owner wrote it: to let the owner investigate the behaviour and performance of forecasting methods,
individually and collectively, and use the evidence to inform their development, evaluation and use, including
questions not yet thought of, without repeatedly assembling and reconciling hundreds of files.

**The first application ((a), an initial research application).** Which three variants, if any, merit consideration
for the next draw of a game, and why. Three leaders or a group of three, both kept open (decided). It draws on O4 and
O3, and on O2 for a group.

**O1. Data mining tool.** Design and implement an easily understood, usable relational database and toolset that
answer existing, new and novel questions from the owner and from AI.
- **R1. A design that is easy to understand and to query.**
  - A1 the agreed PRAGMAs and other settings (technical choices): foreign keys and recursive triggers on, STRICT
    tables, the fast settings while loading only (3A).
  - A2 human-understandable names for tables, views, fields and computed fields, by one naming convention: each field
    begins with its table's short prefix (for example `drw_`).
  - A3 constraints where reasonable: CHECK for ranges, NOT NULL where a value must exist, + a foreign key for every
    reference.
  - +A4 data types chosen with care: signed 64-bit integers, 8-byte doubles, text where an exact printed form must
    survive (3A).
  - +A5 one database a game (his draft rule; decided by him since, entry 1369).
- **R2. Query tools for the owner and for AI, and how they are kept current ((d), a functional requirement).**
  - +A1 the official `sqlite3` shell started by a launcher beside the database with its `-init` file; DB Browser for
    SQLite; Python's `sqlite3`. All three give the same meanings.
  - +A2 a route for AI's questions. Neither AI can reach a database on the owner's PC, and the local runner's rulebook
    forbids it reading results. So AI writes a query file, the owner runs it with the launcher, and he pastes or
    attaches the output.
- **R3. Examples of mining and of the tools,** for the owner and AI: + including the first application and an "as at"
  question (a choice for draw D+1 from the draws through D only).
- **R4. Very brief documentation of the design ((e), deliverables).**
  - A1 every table and view: what one row means, and an example.
  - A2 when NULL can appear (outer joins, views, undefined report values) and how to treat it.
  - +A3 the data model diagram, kept current with the SQL files.
  - +A4 the dictionary of report columns, from the reports' own column guides.
  - + Its acceptance test: the owner can tell what a row means, what it joins to, what a blank signifies, which way is
    favourable, and how many distinct draws lie under a figure.
- **R5. A robust validating loader, to agreed specifications.**
  - +A1 the loader specification ((g), a design deliverable): each table's rows and fields mapped to the source files.
  - +A2 a game is accepted for loading only if its job ended clean (the job log) and its science identity exists and
    agrees with the files (the reporting part's own comparison, reused).
  - +A3 the expected-key test in both directions, uniqueness, every score's forecast digest, and every outcome against
    the accepted draw.
  - +A4 a load report that names each finding's kind (expected absence, recorded inability, missing required data,
    contradiction, optional material unavailable) and where it is, and stops noisily on the agreed conditions with
    advice on the fix.
  - + Acceptance criteria, "fully filled-in and consistent": A2 and A3 pass, with no contradiction and no missing
    required data.
- **+R6. Build and lifetime (the owner's decisions).** Built from nothing, from versioned SQL files (old versions
  archived) and one source backup ZIP. Kept for querying that draw and earlier; rebuilt at the next draw. A failed
  build is never mistaken for a good one; the last good one is known by its endpoint.
- **+R7. Speed ((f), a performance requirement).** Typical questions answer fast enough to explore interactively.
  Measured on disk first; an in-memory copy is a possible technique, chosen by measurement.
  - A1 the counting script (an investigation task): counts and file sizes from one backup ZIP.
  - A2 a trial load measuring load time, size and query times (an investigation task, after the model).

**O2. Discovery.** Help identify relationships, patterns, complementary behaviour, duplication, weaknesses and
opportunities for new methods, approaches or studies.
- +R8 every number's score and rank at every target, with TOP and WORST in their recorded order, so that variants'
  picks can be compared number by number (shared and unique picks).
- +R9 every variant's identity, description, version (fingerprint), games, minimum earlier draws and view.

**O3. Predictive usefulness.** Investigate whether historically observed behaviour gives useful information about
later draws.
- +R10 "as at" (decided): every fact carries its draw number, and a question through draw D uses only facts through D:
  the present versions' history looking back.
- +R11 each forecast says whether its target's result was already on file when it was made.
- +R12 the examples and guidance keep the evidence that forms a choice apart from the outcomes that judge it. A rule
  devised after seeing the history stays exploratory; inverse effects and no difference are allowed for.

**O4. Comparative performance.** Establish which methods perform well or poorly, under what circumstances, over which
draws and with how much supporting evidence.
- +R13 every outcome score of every scored forecast (matches and prize divisions).
- +R14 the reviewed ranking figures at the draws the reports hold, with the reports' own coverage (H1, proposed).
- +R15 every comparison can show its common draws, the draws left out, and why.

**O5. Data quality and traceability.** Establish what evidence exists, identify omissions and inconsistencies, and trace
findings back to their underlying records.
- +R16 the build's identity: the source ZIP and its SHA-256, the tree and PC, each game's last draw N with its results
  version, the job log's ending and the release.
- +R17 every fact traceable to its file and line, by its keys and digests, with its provenance (results version, where
  computed).
- R5's checks serve O5 as well.

**+Constraints (decided rules the design must keep).**
- C1 Mode H is not in the database.
- C2 The games are never pooled or aligned.
- C3 The draw number is the only time axis: dates and write-times are left out (proposed).
- C4 Read-only: nothing is ever written into a tree, and nothing flows back from the database.
- C5 One source a build: never two trees mixed, never a live tree.
- C6 The reviewed programs' figures remain the project's results. Anything worked out by a query is exploratory,
  "suggestive", until a reviewed program produces it.

**+Scope.** What is loaded and what is left out: the field inventory's list
(`exchange/Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md`, section 2), once the owner chooses.

**Where the owner's classified items sit:**

| Item | His classification | Where in the structure |
|---|---|---|
| (a) choosing the best three methods | Initial research application | The first application (O4, O3, O2) |
| (d) SQL and Python access | Functional requirement | O1 R2 |
| (e) diagram and documentation | Deliverables | O1 R4 |
| (f) fast queries | Performance requirement | O1 R7 |
| (f) in-memory clone | Possible implementation technique | O1 R7, chosen by measurement |
| (g) loader specification | Design deliverable | O1 R5 A1 |
| Fully filled-in and consistent | Acceptance criteria | O1 R5 (acceptance); serves O5 |
| SQLite, STRICT tables, PRAGMAs | Technical choices | O1 R1 A1 |
| Counting files, measuring sizes | Investigation tasks | O1 R7 A1 and A2 |

**Differences from what the owner decided or was shown before (one line each):**
- The objectives are renumbered: the reviewer's O1 to O4 become O4, O2, O3 and O5, and the owner's new O1 is the tool.
- The field inventory's options R1, R2 and R3 for historical rankings become H1, H2 and H3, so that R stays for
  requirements.
- The naming convention, with each field prefixed by its table's acronym, is the owner's new requirement.
- Claude's additions: R6 and R7 restate the owner's own decisions and (f); R2 A2 (the route for AI's questions) is
  new; the constraints restate decided rules, with C6 from the project's standing rule on "suggestive" findings.
- When agreed, this section replaces 0.1's tables, which use the old numbering.

### 0.7 Where the structure stands (22 December 2026, 15:40; entry 1351)

- **The base text is now the reviewer's consolidated draft,**
  `exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_1_20261222.md` (`98e7dabf`): the owner's aim and
  his objectives O1 to O5, requirements R1 to R17 written out, **R18** (unavailable history made visible, under O5)
  and **R19** (portable, in every tree, no forecast recalculation, under O1). It is proposed as the replacement for
  0.6's working structure once agreed. 0.6 keeps the owner's own words and stays as history.
- **The owner's directions since 0.6** (from his discussion with the reviewer, as its paper and relay record them;
  he told Claude they are "a few decisions on things I think I am clear on which you are still free to challenge"):
  - the facility works in the prevailing tree (3900X DEV, QA and PROD, and the i5's PROD), on that tree's own
    research evidence, read-only; the nominated backup ZIP is no longer the routine source;
  - the databases and working files live in a designated area inside each tree; ordinary backups may carry them;
  - portability is firm: "I install nothing ... everything must be portable";
  - a change confined to the database facility must never make the forecasting methods recalculate;
  - dates and write-times may be left out; any later administrative date is sortable fixed-width text;
  - unavailable history may be found by the loader's validation, with SQL queries after loading.
- **The reviewer's findings F01 to F13** (`exchange/ChatGPT_R052_Structure_And_Inventory_Review_20261222.md`,
  `bdf5e9cf`) are accepted in full; five correct errors of Claude's.
- **Claude's response:** `exchange/Claude_R052_Turn_3_Response_To_Consolidated_Draft_20261222.md`: the draft accepted
  with eleven amendments (CA-01 to CA-11) and an assessment of R19 against the code. The main points:
  - a new constraint as the owner revised it (15:58): no forecasting method, and nothing the engine hands a
    method, ever reads the database; studies and saved analyses may (CA-01, the paper's section 8);
  - a free work area for the owner (no rules, no checks, nothing of the system touches it), and installed
    things (SQL, Python, Markdown and the like) carried by a release as all software is; no promotion
    procedure, register or control (CA-12, his words of 16:03);
  - the loader reads the tree under the tree's own lock, so the ZIP proposal is withdrawn;
  - a "current or stale" message at query time, without a new identity system (CA-08);
  - a part of its own under `src` with its own fingerprint, as the updater and reporting have, is Claude's lean:
    it costs one full rebuild in each tree at the first release, which the owner is "unfussed" about
    (15:58); afterwards a change to the facility alone recalculates nothing.
- **The sequence (the owner, 16:31; entry 1355):** both AIs bring R-052 to a known state agreed with him, without
  detailed design except its infrastructure needs and its overlap with R-051; R-052 then pauses; R-051 is
  reconsidered with that overlap in hand. The needs I1 to I9 and where each meets R-051 are in section 9 of
  Claude's turn-3 paper. R-051 is asked to settle, reusably: how a root command is added; how a new part is
  carried into a tree, verified and named; which edits of engine files share its release.
- **The near-final position (17:10; entry 1356):** the reviewer's
  `exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_2_20261222.md` (`1b8f91ea`) reconciles every
  paper in three parts (requirements; infrastructure needs and the hand-off to R-051; what is open, with one
  list of differences). Claude concurs, with five precise edits
  (`exchange/Claude_R052_Turn_5_Concurrence_With_Position_v0_2_20261222.md`). The owner's thought of 16:58, a
  separate category "DB" beside INFRA that the installer recognises, is the same route (P1) in his terms.
  Awaiting the reviewer's v0.3 and the owner's acceptance.
- **The owner (17:13; entry 1357):** he leans to keeping R-051 and R-052 completely separate as the safer way
  (Claude recommends it: edit E6), and sets the ceiling for trialling an in-memory copy at 75% of physical
  RAM on every machine (E7).
- **Not decided:** the detailed in and out list (inventory v0.2 to come), one database a game, where the area lies,
  the component's route, when a database is built, and everything of the data model.

### 0.8 PAUSED: the agreed position, and where R-052 resumes (22 December 2026, 18:30; entry 1358)

- **The statement:** the reviewer's position v0.4 (`01c5993d`), after its v0.3 (`1e4a0ca2`) took in Claude's edits E1
  to E7 and closed its three questions. Three parts: the aim, objectives O1 to O5, requirements R1 to R19 and
  constraints C1 to C7; the infrastructure information; what is open, with one list of differences.
- **The owner's words** (as the reviewer's turn 6 records them, `964fe477`): "yes to do their
  designs/implementations separately" (R-051 and R-052), and "yes in concept like that" to this working arrangement:
  - a largely self-contained `DB` folder immediately beneath the prevailing tree's root; he types `cd DB` once and
    works there;
  - `DB` itself is his everyday free work area, for his own `.py`, `.bat` and `.sql` files; no compulsory personal
    subfolder; an optional `archived` subfolder is entirely his;
  - supplied BAT, Python and SQL files directly in `DB` carry the prefix `DB_` by convention; managed `system` and
    `examples` subfolders use ordinary names;
  - "installed" means supplied and kept up only by the project's own installer; everything stays portable;
  - the installer manages explicitly named supplied files; it never replaces `DB` wholesale, never takes `DB_*` as
    proof of ownership, and never overwrites his unrelated work;
  - no administrative controls, automatic housekeeping or registration of his analyses. KISS.
- **It is agreement in concept.** No layout, name, route or schema is frozen, and nothing is authorised to be built.
- **Claude's reading of v0.4:** sound, and nothing in it is disputed. The `DB` folder makes route P3 (the facility
  outside `src`) a natural candidate beside P1, and it could avoid new root BATs and any new word in
  `research_command.py`. Three things for the design to remember:
  - today's copy of software carries `src` and the named root files only, so it would not carry `DB`'s supplied files;
  - Git in DEV must hold the supplied files in `DB` and ignore everything else there;
  - C7's test still applies: forecasts byte for byte the same with `DB` absent or holding arbitrary files.
- **When R-052 resumes, in this order:** the field inventory v0.2 (v0.1 with F09 to F13 applied) as the single in and
  out list; the owner's coverage choice; the counting script, on his go; then the design, on Fable, looking first at
  what R-051 actually delivered.

### 0.9 Draft roadmap, in larger steps (revision 2, 22 December 2026, 20:30; entry 1363; jointly agreed, entry 1367)

The owner (19:22): "I'd like to see a jointly agreed draft roadmap for r052 as well (larger steps rather than
smaller)." **This revision** takes in the reviewer's amendments (`861852fa` and its relay) and the owner's direction
of the same evening: "Step 5 must include the in-memory clone with a possibility of re-cloning back to disk DB if we
create some research tables and/or populate them whilst using the in-memory DB." Revision 1 (entry 1362) is in
Git. The stages are not seven new permission ceremonies: his ordinary decisions and GOs apply where shown, and
nothing is authorised by being listed. The model column is Claude's planning note.

| Stage | Work | Outcome | Model |
|---|---|---|---|
| 1. Coverage: DONE | Both AIs reconcile the one list (v0.5); he inspects it | His coverage choices | Either |
| 2. Count: DONE | One small read-only count in a named tree or scratch copy | H1 confirmed, or its trade-off | Opus |
| 3. Design: DONE | Two linked papers, the model and loader leading | His ratification | Fable |
| 4. Build and review: DONE | On GO: the facility, any installer change, manual, examples, tests | The code review | Opus |
| 5. DEV trial: DONE | On GO: real evidence; the in-memory clone; research tables kept | His judgment: usable | Opus |
| 6. Release: DONE | On GO: QA first, then each PROD; shown working on both PCs | It is in every tree | Opus |
| 7. First investigations: BEGUN | Choosing three, and whatever else he asks | His reading of each | Fable |

**What each stage holds.**
- **1. Coverage (now).** `exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md`
  (v0.4 before it; choice 3 since decided, six remain): what he would have,
  what he would not and why, what can be derived, and seven choices, each with a recommendation.
- **2. Count.** Actual statuses, files and sizes, and above all the report endpoints held, by kind of file, with the
  gaps shown; what that means for memory. A count describes one tree, is not a second loader, and predicts neither
  final size nor speed. By the owner in a tree, or by an expressly authorised scratch task of the local runner
  within its rulebook (it cannot read a real tree's settings or records). If the count shows gaps in the ranking
  history, the owner may choose to run `Run_Reports.bat ALL` in that tree (the list's section 5, option C-1).
- **3. Design.** One stage, two papers, each with its list of differences, reviewed, then ratified together:
  - the questions to be answered, the data model, the mapping of every field to its source, the loader and its
    checks, the views, the coverage information, and how his research tables are kept (K-1, K-2);
  - the `DB` folder's supplied files and their delivery (routes P1 and P3), the commands, the installed record's
    transition, the file-form and rulebook lines, backups, Git in DEV.
  Each game has its own database (the owner, entry 1369). A scratch experiment, if a question cannot be settled on
  paper, needs its own authority.
  **The model paper meets R-052-DMD (section 0.10):** a predominantly 3NF model, its Crow's Foot diagram and its
  compact field report, presented together with the source mapping.
- **4. Build and review in DEV.** The facility with his versioned SQL, settings, prefixes, NULL conventions, and
  the diagram and field report of R-052-DMD reconciled with the SQL as built;
  any installer and delivery change; the manual; the examples; tests on invented
  data (the questions behind O2 to O5; C7's isolation; a failed build leaving the last good one; report-only
  changes; old records and backups; his personal files surviving an upgrade). The reviewer reviews the whole
  change before any trial or release. Nothing checks or monitors his own analyses.
- **5. DEV trial.** The first database from DEV's real evidence: answers with the draws behind them, omissions,
  per-variant statistics in use, times, storage, the effect on backups. **And the in-memory clone, on each machine
  within 75% of its physical RAM:** clone in; show the copy is faithful; the same queries on both; research tables
  created and filled in memory; saved back to disk; reopened and found; what a rebuild does to them. If a clone
  does not fit, that is reported with alternatives. Whether memory becomes the routine way of working is decided
  after the trial. Defects go back through stage 4.
- **6. Release.** QA first, then each PROD on the normal authority. Portability, the evidence checks and the
  preservation of his files are shown on both PCs. No installer code that stage 4 did not review.
- **7. First investigations.** Choosing three is the first, not a condition of delivery and not a limit: the
  yardstick and the rule are set before later outcomes are looked at; both meanings of three stay open, and "none"
  is a possible answer. Research on the measures and rankings themselves, the supplementary numbers (if he so
  decides; HISTORICAL: he decided yes, RAT-192, choice 4), and anything else he asks stand beside it. A study that is to count is specified and reviewed as a
  study. Deciding what the database holds commissions no study.
  **At its start (the reviewer, 26 December 2026; entry 1468):** ask the owner, once, whether any one-line description
  of a table or view is to be put in plainer words now that he uses them. None is known to be wrong.
  **(Asked on 26 December 2026, entry 1473; stage 7 began that day with a first look at his own question, which
  ranking's leaders do best at the next draw.)**

**Agreed between the AIs:** the count stays a separate small stage; the two design papers go together with the model
leading.

**Jointly agreed as the draft roadmap to put to the owner (22 December 2026; the reviewer's concurrence,
`exchange/ChatGPT_R052_Focused_Review_And_Position_Amendments_20261222.md`, `9dc2ea3a`; entry 1367).** No eighth
stage. One line is added to stage 3 at the reviewer's request: the design says how the second PC takes part in
the stage 5 trial without an early PROD installation. Stage 1 is still under way.

**(Marked on 23 December 2026, entry 1400.)** "Stage 1 is still under way" is HISTORICAL: stages 1 and 2 are done
(section 5). The line about the second PC, and stage 5's "on each machine", are proposed to change with the owner's
lean E7 (entry 1390): the i5 is installed as any PROD at stage 6 and measured there (paper B v0.4, section 12).
Not changed until the reviewer agrees and he ratifies.

**(Ratified on 24 December 2026, RAT-193, entry 1411.)** Both changes stand: stage 5's trial is in DEV on the 3900X,
the in-memory work included, and the i5 is measured at stage 6, at its ordinary install as another PROD. The line
added to stage 3 about the second PC is superseded. **Stage 3 is done:** the ratified design is
`doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md` and
`doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md`. Stage 4, the build, waits for his GO.

**(Marked on 26 December 2026, entry 1472.)** That last sentence is HISTORICAL. Stage 4 closed at entry 1444, stage 5 at
entry 1458 and stage 6 at entry 1472: the results database is in DEV, QA and both PRODs, built, whole and checked, and
the i5 is measured (entry 1471). **Stage 7 is next, on the owner's word.** How to use the database is
`a_p_r_i_r_DEV/DB/DB_README.md`, which is also in each tree's `DB` folder.

### 0.10 R-052-DMD: a predominantly 3NF model, a Crow's Foot diagram and a compact field report (entry 1364)

The owner's design requirement, worked out with the reviewer on 22 December 2026 and recorded in
`exchange/ChatGPT_R052_DMD_Design_Requirement_20261222.md` (`0554e627`). It elaborates R1, R4 and R5 of the position,
belongs to stage 3's model and loader paper, and adds no stage or approval. The name is a reference within R-052.
The owner knows relational modelling, ERDs and DMD field reports of the 1980s and 1990s.

- **The model:** predominantly third normal form. What one row means and its candidate keys are stated. Selective
  denormalisation is allowed where it is justified; each deliberate departure says briefly what is repeated or
  combined, why it helps, which value is the authority and how the load keeps the two consistent. No register of
  exceptions.
- **The diagram (ERD or DMD), in Crow's Foot notation with a small legend:**
  - tables with their primary keys, foreign keys, every part of a composite key in order, and relevant alternate
    keys;
  - the minimum and maximum at both ends of every relationship;
  - the joining fields named at both ends, with the pairings of a composite link made explicit, and several links
    to one table told apart by their roles;
  - identifying and non-identifying relationships told apart;
  - supplied views shown apart from tables, with their sources; logical joins told apart from enforced foreign
    keys;
  - kept uncluttered: field lists go in the report; an overview and detail diagrams if the model needs them.
- **The compact field report,** for every supplied table, view, field and computed field:
  - close vertical spacing; about one short row for a plain field; more words where a field is esoteric,
    ambiguous or deceptively familiar (a forecast score against an outcome score; a frozen place against a tied
    mid-rank; division zero against an unscored ticket);
  - for a table or view: name, prefix, purpose, what one row means, keys, relationships, and for a view its
    sources, joins, selection and aggregation, and where a join can multiply counts;
  - for a field: exact name, type, key role, what it refers to, whether it can be NULL; domain, range, units,
    constraints, and what zero, NULL or a source's placeholder means; its meaning in plain words; its source or
    derivation;
  - for measures and rankings: the population compared, the denominator, which direction is better, the window in
    draws, ties and bounds.
- **Consistency:** the model, diagrams, report, source mapping and SQL are presented together at stage 3 and
  reconciled with the SQL as built at stage 4. Generating them from the SQL or from shared metadata is an option to
  examine; no tool is mandated.
- **The test:** the owner can follow a composite join from either end, tell how many rows can match, read a measure
  and its missing values, and trace it to its source, without reverse-engineering the Python or SQL.
- **Scope:** the supplied structures only. The owner's own research tables and free work area are unrestricted.

**Claude's notes for the design (turn 7, section 10.2; none a commitment):** GitHub can draw a Crow's Foot
diagram from text kept beside the SQL; the field report could be the output of a query on a small dictionary
table inside the database.

**The ranking values: a worked example only (entries 1365 and 1366;
`exchange/Claude_R052_DMD_Companion_Keys_And_Tall_View_20261222.md`).** Names, keys, tables and views all stay open for
stage 3 and the owner's agreement. Claude's recommendations to it:
- one row for each game + draw + method + type (TOP or WORST), the measures and rankings as columns;
- a supplied **tall view** of the same values, one row for each measure, for questions across measures (the owner,
  on seeing the example: "that is good !");
- the values of one draw alone and the running result as at a draw in separate tables.

**Ranking names, not settled:** the owner has in mind the table's acronym, then `_RANKING_`, then the thing (21:08).
The reviewer (`9dc2ea3a`): only the acronym at the front was agreed before; it favours
`<acronym>_RANKING_<full sort identifier>`. Open, for the owner at stage 3.

### 0.11 The owner's rule of inclusion (22 December 2026, 21:21 and 21:25; entry 1367)

- **His words:** "only data/reports with prevailing active methods/variants should be included everything else
  omitted." "confirming for research confirming we are only interested in active and unretired since we
  retire/remove things for a reason." "One consequence to address in the design is that historical report rankings
  may include subsequently retired variants. We should preserve the meaning of the original reported rankings and
  distinguish them from any rankings calculated over the active population alone."
- **The reviewer (relayed, 21:26):** "Agreed. I'll treat that as your settled R-052 coverage direction and apply it in
  subsequent reviews."
- **So:** a variant is loaded for a game when its software is in the tree, it supports that game, and it is not
  retired. **Retirement is of the method, in both games (corrected, entry 1370):** REQ-13 keeps one status for a
  method; only the starting draw differs by game. Claude's example of a method retired in Powerball only was wrong.
  A variant with a valid retirement file is omitted from both databases.
  Stored results with no method software, and a retired variant's records and report rows, are omitted entirely
  and are named and counted in the loader's validation report only. No table or register for them.
- **Reported rankings keep their meaning:** a reported rank, count or yardstick is held as reported, over the
  report's own population. **Gaps are accepted (21:37): "no renumbering, gaps in sequence are ok".** No renumbered
  or active-only ranking is supplied.
- **A separate database for each game (21:40):** "separate databases per game so if it an active one for a game we
  import it." So each database holds that game's active variants, and the game need not be part of a key. The games
  are never pooled; the two databases can still be opened together to look at a method in both.
- **Both OV-1 series stay whole as stored (21:40: "OK"),** though an old line can name a retired member.
- **Both AIs had recommended keeping retired variants in, marked.** He decided otherwise. The coverage list v0.5,
  section 2.0, states what is forgone and one caution (figures over the active variants alone are figures over
  survivors).

### 0.12 The owner's draft data model: for both AIs to examine at stage 3 (entry 1370)

`doc/draft_data_model_thoughts` is his discussion starter, "in no way intended to be an actual database structure".
**He asks both AIs to examine its remaining proposals at design time and to give recommendations with brief
reasons.** Two are decided since: **separate databases** for the two games, and **`has_drawn_results`** as a stored
Boolean in the draw record, set by the loader at import, never NULL and never from a view (the coverage list v0.5,
section 2.2). The rest, none settled by being listed here:
- the draw number as a major key;
- a draw record for every official result and every prediction to link to, whether drawn or yet to be drawn;
- a draw's results in drawn order in the draw record as well (empty until drawn), beside a table of official results;
- a unique ID for each method variant, with a one-line description, a longer one and other relevant facts;
- predictions keyed by draw, variant and type (TOP, WORST); they can exist before the result, and some variants make
  none for a draw. (The reviewer adds: barrel and number where they apply.)
- what an outer join gives for a missing record (NULLs), and many outer joins expected;
- checking consistency by comparing counts of inner joins with the same as outer joins;
- holes: detect, report, say how to fix, abort;
- a database kept on disk, cloned to memory and back;
- size estimates over five years of data, or tests and then estimates.

## 1. The owner's idea, in his words

- 21:30: "querying (potentially throw-away perhaps all data reloaded after every run_research) a relational db and
  asking for your joint thoughts on uses of that eg in regard to *somehow* analysing all of the rankings results (eg
  columns in the latest workbook for at-a-glance tab and/or others of better) to *somehow* recommend the current
  "best" top 3 methods."
- 21:35, on SQLite's limited ALTER TABLE: "we keep a file of table/view/constraint/etc and other sql commands we use
  to recreate the db and check it for integrity and if we need to fix anything we update and use that (versioned
  perhaps internally and move the predecessors to an archive subfolder with the old version number in the
  filename)".

## 2. The database engines (Claude's notes of 20 December; from the chat)

- **SQLite, first.** Part of Python (`import sqlite3`), so nothing is installed. One file, no server, public domain.
  - Views: yes (read-only, which the owner accepts).
  - Constraints: primary keys, UNIQUE, NOT NULL, CHECK and foreign keys. Foreign keys are enforced only after
    `PRAGMA foreign_keys = ON` on each connection; `PRAGMA foreign_key_check` lists violations already in the data.
  - ALTER TABLE: rename a table, rename, add or drop a column. A column's type or constraints cannot be changed;
    the table is rebuilt instead (section 3 makes that the normal way).
  - Speed: about a million rows is comfortable (indexed lookups in microseconds; a full scan or GROUP BY well
    under a second to about a second). One writer at a time, one core a query.
- **DuckDB, second.** `pip install duckdb` (a new dependency). Analytical, one file, can query the CSVs in place.
- **chDB, a distant third.** Large and newer; nothing DuckDB does not cover at this size.
- **Tools the owner likes:** the official `sqlite3.exe` shell (one download from sqlite.org, no install; `.tables`,
  `.schema`, `.mode box`, `.import`), and the portable "DB Browser for SQLite" (no install). Also
  `python -m sqlite3` (Python 3.12 on).

## 3. The schema kept as files, the database rebuilt from them (the owner's approach, 21:35)

**Claude's comment: agreed; it is the right shape, and the database's throw-away nature makes it simpler still.**
- **The SQL files are the source of truth; the database is only derived from them.**
  - One file creates everything: tables, constraints, indexes and views.
  - One file checks the result.
  - A small loader reads the tree's reports into the new database.
- **No changes are ever made to a database in place.** To fix or extend anything, edit the files and rebuild from
  nothing. SQLite's limited ALTER TABLE then never matters, and no migration scripts are needed.
- **A version number inside each file** (a comment at the top), written into the database by the create file as
  `PRAGMA user_version = <n>`, so that `PRAGMA user_version;` tells which version built any database.
- **The check file:**
  - `PRAGMA integrity_check;` (the file itself is sound);
  - `PRAGMA foreign_key_check;` (no row without its parent key);
  - a few count queries the loader compares with the source reports (every row loaded, none twice).
  - It prints PASS or the first failure, in the project's usual way.
- **Predecessors to an archive subfolder with the old version in the name, as the owner suggests:** fine and cheap.
  Git keeps every version anyway, so the archive is for seeing old versions without Git; the precedent is
  `exchange/CONTINUITY_HISTORY/`.
- **Where things would live:** to be decided when it is taken up.
  - The SQL files and the loader would be text in Git, beside the trees, not in a release.
  - The database itself would be scratch, rebuilt after each Run_Research, so under `D:\DELETE_ME` by the owner's
    standing direction.
- **Two alternatives considered:**
  - Migration scripts applied in order to a database kept from run to run. This is more complex, and needed only if
    the data could not be reloaded; here it always can.
  - No schema files, with tables made on the fly by the loader. This loses the constraints and the record of what
    the database promises.
  - Neither is recommended.

## 3A. Settings the owner wants (21:40; his preferences for when this is taken up, not a build decision)

- **In the create file:** `PRAGMA foreign_keys = ON;`, `PRAGMA recursive_triggers = ON;`, and **`STRICT` on every
  table**, for enforcement.
- **While loading:** `PRAGMA journal_mode = OFF;` and `PRAGMA synchronous = OFF;`. The owner: "our db is single
  access". It is safe here because a failed load is rebuilt from nothing. Then `PRAGMA optimize;` at the end of the
  load.
- **Not used:** WAL mode, and changes to the cache or memory settings. The database is loaded once and then only
  read, by one user.
- **One thing to keep in mind.** `foreign_keys` and `recursive_triggers` last only for the connection that sets
  them; `STRICT`, `user_version` and the journal mode are stored in the file.
  - So the loader, the check file and every session by hand (`sqlite3.exe`; DB Browser does it itself, as far as is
    known) each start with `PRAGMA foreign_keys = ON;`.
  - The create file's own setting covers only its own run.
- **Data types are to be agreed and chosen with care** (the owner). STRICT tables allow only INTEGER, REAL, TEXT,
  BLOB and ANY. Claude's first notes, to be agreed:
  - draw numbers and counts: INTEGER, with CHECK (> 0) or (>= 0);
  - game, method, variant and barrel names: TEXT, with CHECK against their known values or a foreign key to a small
    table of them;
  - SHA-256 values: TEXT, with CHECK (length 64, lower-case hex);
  - yes/no values: INTEGER, with CHECK (IN (0, 1));
  - figures the reports print as decimals: REAL, or TEXT where the exact printed form must survive (decided column by
    column against the reports);
  - no date columns that anything is ordered by: the draw number is the only time axis.
  - exact fractions (if a column must keep one): two INTEGER columns, numerator and denominator, or TEXT "p/q".
- **SQLite's types are not as narrow as they look** (21:45, the owner's question).
  - INTEGER is a signed 64-bit integer, stored in 0 to 8 bytes as the value needs. Small values take one byte or
    none.
  - REAL is an 8-byte IEEE double.
  - So "double INT" and "double float" are what you get anyway. An unsigned byte is INTEGER with
    CHECK (x BETWEEN 0 AND 255), and it takes one byte or less.
  - What is truly missing: unsigned 64-bit integers, an exact DECIMAL type (NUMERIC is not allowed in STRICT
    tables), and a native date type. None of them is needed here.
- **Start-up settings for sessions by hand** (the owner, 21:45: a `.sqliterc` beside the database, copied from a
  master kept with the SQL definition files).
  - `sqlite3.exe` reads `.sqliterc` only from the user's home folder (`%USERPROFILE%` on Windows), not from the
    database's folder.
  - So the master is used through the shell's `-init` option. A two-line launcher `.bat` beside the database would
    run `sqlite3.exe -init "%~dp0project.sqliterc" "%~dp0results.db"` from that folder.
  - That gives what the owner wants: the same start-up commands (`PRAGMA foreign_keys = ON;`, `.mode box`, and so
    on) and the database's folder as the starting folder.
  - DB Browser does not read `.sqliterc`. It has its own preferences: foreign keys on, and, as far as is known, a
    box for SQL to run after opening a database.

## 4. Choosing the current "best" 3 methods: first notes to weigh (Claude's; not decisions)

- **A selection from many has a winner's curse.** Picking the best 3 of 104 from the same results flatters them.
  Any such list needs the project's own guards:
  - the game yardstick;
  - TOP and WORST from one ranking;
  - games never pooled;
  - the draw number as the only time axis;
  - the sealed Mode H records untouched.
- **It is best checked forward,** on draws after the choice, as E_68's forward test is.
- **The database would be a tool for asking questions,** not the judge. What would count as "best" (which columns of
  the workbook's at-a-glance tab, or others), and how a choice would be tested, is for the joint discussion.
- **Changes to the shared code need the joint assessment** and the owner's decision (his rule of 14 December). That
  covers any change to the reports, or a new dependency in a tree.

## 4A. The owner's draft data model (21 December 2026)

`doc/draft_data_model_thoughts` (`b1eb20e3`): his discussion starter, "not actual rules or determinations":
separate databases for Powerball and Oz Lotto; the draw number as the major key; a draw table (drawn or not,
the numbers in the order drawn), a table of method variants, and a table of their TOP and WORST predictions
(draw number, variant, type); outer joins and holes; an in-memory clone; estimates for five years of data. For
the joint discussion when R-052 is taken up.

## 5. Next

**(26 December 2026, entry 1472.) What follows is the history of stages 1 to 3. Stages 1 to 6 are done; next, on the
owner's word, stage 7, the first investigations (section 0.9).**

**Stages 1 and 2 of the roadmap (section 0.9) are DONE.** Stage 1: the coverage decided (entry 1373, RAT-192), choice 6
on the basis that its figures are stored in the database. Stage 2: the owner's count in DEV on 23 December (entry
1377): all three ranking CSVs present for every draw held, Powerball 1145 to 1596 (452) and Oz Lotto 1475 to 1714
(240), about 1.5 GB of source files in all; no gaps, so nothing to fill. Presence only: the loader checks the rest.
**The 3900X PROD differs (entry 1378):** its lists are complete, but it holds ranking CSVs for the latest draws only
(Powerball 1595 and 1596; Oz Lotto 1712 to 1714). The design must serve both and say what a tree lacks. Filling PROD's
history with `Run_Reports.bat ALL` is the owner's later decision; Claude suggests leaving it until stage 6.

**Stage 3, the design, is IN PROGRESS** (the owner's "go", 23 December, on Fable). **Paper A, the data model and the
loader, is written for review (entry 1379):** `exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_1_20261223.md`,
with its field report, and the model as SQL run in SQLite on invented rows (`exchange/CLAUDE_WEB_TOOLS/r052/`:
`model_sketch_v0_1.sql`, `check_model_sketch.py` and its output). Nine questions for the owner, D1 to D9, each with a
recommendation; no name is settled. **Paper B, delivery into each tree and how the owner works in `DB`, is written
too (entry 1380):** `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_1_20261223.md`: route B recommended
(a part of its own in `DB`, the installer changed and the engine not), his research database as the main one with
the checked one attached read-only, and nine questions, E1 to E9. **The owner's direction since (entry 1381):
one database for each game with everything in it, his research saved within it; the two-file arrangement is not
wanted. His "yes" (entry 1382): each build makes a new file, never overwriting one, named
`DB_<GAME>_d<last draw>_<yyyymmdd>_<hhmmssmmm>.sqlite`. Both papers are revised to v0.2 (same names, `v0_2`); the v0.1
files are superseded. Next: the reviewer's review of both v0.2 papers;** then
the owner's ratification of the two together, with his formal decision on the installer change.

**Since then (entries 1386 to 1400):** v0.3 answered the reviewer's first review; the owner gave his leans on every
open question (entries 1390 to 1398; his words in `exchange/Owner_R052_Stage_3_Leans_20261223.md` and
`..._Leans_Second_Part_20261223.md`) and found two things v0.3 had lost (the approval of `DB`'s own; the archive of
earlier definitions); the reviewer's second review (`ae0a1842`) and its addendum came in. **Both papers are now at
v0.4 (entry 1400),** same names with `v0_4`, with Claude's answers to the second review and its reconciliation
against his earlier decisions. Seven points were put to him (N1, N2, P1 to P5). The reviewer's focused check
followed (the next paragraph).

**The focused check and v0.5 (entry 1402).** The reviewer's focused check of v0.4 (`6f7f44dd`) was a CONDITIONAL
PASS with four findings; each held when Claude checked it in the code or by execution. Both papers are at v0.5,
the same names with `v0_5`, with `exchange/Claude_R052_Stage_3_Response_To_Focused_Check_20261223.md`. Nine points
are now put to him (N1 to N3, P1 to P6), each with an example. **A finding about the reporting part, recorded and
not acted on:** `report_job.make_rankings` writes the report inventory, with the inputs as they now are, before it
removes the files it no longer wants. A run that ends in between while a report format is switched off leaves old
files that the inventory no longer accounts for; with the format switched on again the reports themselves take
them for current, until `Run_Reports.bat ALL`. It is shared code: any change is a separate joint assessment and
the owner's formal decision (left for now, R-053, entry 1403). **The reviewer's final confirmation of v0.5: PASS
(`e8b32e89`, entry 1404).**

**The owner's directions of 23 December, and v0.6 (entry 1406).** Put the ratification, he asked about P6 and about
the cases in which his listed files were held back, and gave four directions (his words:
`exchange/Owner_R052_Stage_3_Install_Release_And_Copy_Directions_20261223.md`): a file that a list names replaces
whatever is at its path in the other tree, the project's files as his own ("the user knows that the installer
replaces whatever may be there"); a list at fault stops the release ("I prefer a good known release without
potential issues in it"); a file of his over an installed project file overwrites it; a copy of software from a
backup is expected to make a clone, with "a big bold message" where it cannot. P6 is withdrawn. Both papers are
at v0.6, the same names with `v0_6_20261223`; `exchange/Claude_R052_Stage_3_Owner_Directions_And_v0_6_20261223.md`
lists everything, with the eight points now put to him (N1 to N3, P1 to P5). The reviewer's check of v0.6 followed (the next paragraph).

**The check of v0.6, and v0.7 (entries 1408, 1409).** The reviewer supported all four directions and found two
places where the new rules met (`exchange/ChatGPT_R052_Stage_3_v0_6_Change_Check_20261224.md`): a file of his that
takes over a project path with no project set in the release leaves that tree without the approved set; and in a
copy a skipped file could also be one the project no longer supplies. Both held. The owner's word: "whatever is in
the release (if "safe: to do) goes into the target and whatever admin needs to happen does happen". Both papers
are at v0.7, the same names with `v0_7_20261224`, with
`exchange/Claude_R052_Stage_3_Response_To_v0_6_Check_20261224.md`. **The reviewer's PASS on both v0.7 papers (`ff1cb2f5`, entry 1410),** with
two wording points for the ratified text. **RATIFIED: RAT-193 (entry 1411), his "yes to all", with his formal
decision on the installer change. The ratified text is v0.8 in `doc/`. Next: stage 4, the build, on his separate
GO.**

**A standing direction of the owner's for both AIs (22 December 2026, entry 1363): guard against unintended
narrowing.** Do not narrow the aims, lose information when one paper replaces another, treat an example as the
whole, a preference as a decision or a deferral as a rejection, leave something out because no use is known today,
or let a rule made for forecasting inputs decide what research may look at. Where narrowing is worthwhile, say
why, what follows and what is forgone. It is a matter of judgment, with KISS kept: no registers or machinery.

## Change log

- 20 December 2026: written (entry 1330), from the chat of 21:10 to 21:35 and R-052 (entry 1329).
- 20 December 2026: section 3A added, the owner's settings of 21:40 (entry 1331).
- 20 December 2026: section 3A extended: data types and the start-up file (entry 1332).
- 21 December 2026: section 4A, the owner's draft data model (entry 1341).
- 21 December 2026: R-052 started; section 0, the owner's objectives and the prerequisites; Mode H excluded; the
  lifetime revised; the title and section 5 updated (entry 1344).
- 22 December 2026: sections 0.1 to 0.5 from the reviewer's paper `61d54577` (the framing, "as at", the
  checklist corrected, the owner's questions, Claude's reading); section 5 updated (entry 1345).
- 22 December 2026, 10:00: 0.1's mapping split into two tables (objectives, and the owner's other words,
  decisions and preferences) at his suggestion, with its list of differences (entry 1346).
- 22 December 2026, 10:01: the owner's answers to 0.4 recorded; section 5 updated (entry 1347).
- 22 December 2026: the field inventory and coverage v0.1 written; section 5 updated (entry 1348).
- 22 December 2026, 10:45: 0.1's tables recast with the objectives as rows and everything fitted to them,
  the owner's layout (entry 1349).
- 22 December 2026, 11:15: 0.6 added, the owner's structure of aims, objectives, requirements and tasks with
  Claude's completion, for the reviewer; the inventory's options renamed H1 to H3 (entry 1350).
- 22 December 2026, 15:40: 0.7 added (the reviewer's consolidated draft as the base text, the owner's
  directions since 0.6, Claude's turn 3); section 5 rewritten (entry 1351).
- 22 December 2026, 16:05: 0.7 amended for the owner's replies on CA-01 and the rebuild (entry 1352).
- 22 December 2026, 16:10: CA-12 cut down to a free work area and installed things (entry 1353).
- 22 December 2026, 16:15: 0.7 notes the overlap with R-051 (entry 1354).
- 22 December 2026, 16:40: the owner's sequence (known state, pause, R-051 reconsidered) in 0.7 and section 5
  (entry 1355).
- 22 December 2026, 17:10: 0.7 points to the reviewer's position v0.2 and Claude's concurrence (entry 1356).
- 22 December 2026, 17:20: R-051 and R-052 kept separate; 75% of physical RAM (entry 1357).
- 22 December 2026, 18:30: PAUSED at the reviewer's position v0.4; 0.8 added; the status and section 5
  rewritten (entry 1358).
- 22 December 2026, 19:50: RESUMED; the inventory v0.2; the draft roadmap in 0.9; section 5 (entry 1362).
- 22 December 2026, 20:30: the coverage list v0.3; the roadmap's revision 2 (0.9); the standing direction
  against unintended narrowing (section 5) (entry 1363).
- 22 December 2026, 20:50: R-052-DMD in section 0.10 and in the roadmap's stages 3 and 4 (entry 1364).
- 22 December 2026, 21:03: 0.10: the ranking values' key, the ranking names and the tall view (entry 1365).
- 22 December 2026, 21:10: 0.10: the example settles nothing; the ranking pattern corrected, open (entry 1366).
- 22 December 2026, 21:29: the roadmap jointly agreed (0.9); the owner's rule of inclusion (0.11); the coverage
  list v0.4 and the turn 8 response; section 5 (entry 1367).
- 22 December 2026, 21:38: 0.11: gaps in reported ranks accepted, nothing renumbered (entry 1368).
- 22 December 2026, 21:40: 0.11 and 0.9: a separate database for each game; the OV-1 series whole (entry 1369).
- 22 December 2026, 22:04: the coverage list v0.5; 0.11 corrected (retirement is of the method in both games); 0.12,
  his draft data model kept for stage 3, with `has_drawn_results` decided (entry 1370).
- 22 December 2026, 22:18: the reviewer's PASS on v0.5; section 5 (entry 1371).
- 22 December 2026, 22:30: stage 1 done: the owner's yes to the coverage list v0.5 (entry 1373, RAT-192).
- 22 December 2026, 22:36: the count script written; section 5 (entry 1374).
- 22 December 2026, 22:58: the count script corrected after review; section 5 (entry 1375).
- 23 December 2026, 00:12: stage 2 done, the owner's count in DEV; section 5 (entry 1377).
- 23 December 2026, 00:13: the count in the 3900X PROD; section 5 (entry 1378).
- 23 December 2026, 00:29: stage 3, paper A (the model and the loader) written for review; section 5 (entry 1379).
- 23 December 2026, 00:39: stage 3, paper B (delivery, and working in `DB`) written for review; section 5 (entry 1380).
- 23 December 2026, 02:50: the owner's direction: one database for each game, his research in it (entry 1381).
- 23 December 2026, 03:00: a new file for each build (his "yes"); both stage 3 papers to v0.2 (entry 1382).
- 23 December 2026, 03:07: tabled by the owner until after the trial, not rejected: an in-memory route for the
  SQLite shell. Open: a 75% of RAM check before loading into memory (entry 1383).
- 23 December 2026, 03:08: the owner's yes to a check of 75% of physical RAM before loading into memory; for
  paper B's next revision (entry 1384).
- 23 December 2026, 03:11: H-1 v126 written; the paste for the reviewer on both v0.2 papers given (entry 1385).
- 23 December 2026, 03:27: the owner's yes to a header block in every `.sql` file; common SQL practice read
  against the sketch; four recommendations open; the reviewer's stage 3 review arrived (entry 1386).
- 23 December 2026, 03:28: the reviewer's CONDITIONAL PASS on both v0.2 papers relayed (B1 to B8); H-2 v134;
  the 3900X PROD's reports complete, as relayed (entry 1387).
- 23 December 2026, 03:33: the owner's yes to the four SQL practices; for paper B's revision (entry 1388).
- 23 December 2026, 03:55: the response to the joint review and both papers v0.3; the sketch v0.2, with its
  generated diagrams and field report (entry 1389). The current papers are the `v0_3` files.
- 23 December 2026, 10:32: the owner's leans on D, E and F recorded in his words; not ratification (entry 1390).
- 23 December 2026, 10:47: the owner's challenge on DB against INFRA upheld; E2 changed to an approval of DB's
  own; the reviewer asked (entry 1391).
- 23 December 2026, 10:55: the reviewer withdrew its E2 answer; jointly recommended, an approval of DB's own;
  a wider reconciliation before ratification agreed (entry 1392).
- 23 December 2026, 17:26: the owner's further leans recorded; the archive of predecessor definitions found
  missing from the v0.3 papers; Claude's assessment of releases and what is installable (entry 1393).
- 23 December 2026, 17:59: E3 and E8 as recommended; the owner's editable list of what is installable from `DB`,
  with Claude's assessment (entry 1394).
- 23 December 2026, 18:03: all the owner's leans gathered (entry 1395); the paste for the reviewer given;
  both papers go to v0.4 once its reply is in.
- 23 December 2026, 19:16: the reviewer's combined reply (`ae0a1842`) and its addendum recorded; H-2 v135
  (entry 1397). Next: H-1, then both papers to v0.4.
- 23 December 2026, 19:20: a nominated owner file is always replaced (entry 1398); H-1 v127 written (entry 1399).
- 23 December 2026, 20:25: both papers at v0.4, with the response and the reconciliation (entry 1400).
- 23 December 2026, 20:35: at ratification each of the seven points is to have an example (entry 1401).
- 23 December 2026, 21:50: the focused check's four findings checked and upheld; both papers at v0.5; nine points
  for the owner; a finding on the reporting part recorded, no change proposed (entry 1402).
- 23 December 2026, 22:18: the reports' left-behind file left for now, as R-053 (entry 1403).
- 23 December 2026, 22:22: the reviewer's PASS on both v0.5 papers (entry 1404); H-1 v128 written (entry 1405).
- 23 December 2026, 23:57: the owner's directions on installing, releasing and copying; P6 withdrawn; both papers
  at v0.6 (entry 1406).
- 24 December 2026, 00:31: the reviewer's check of v0.6, CONDITIONAL PASS, two interactions in paper B (entry 1408).
- 24 December 2026, 00:35: the owner's word on a takeover; both papers at v0.7 (entry 1409).
- 24 December 2026, 00:41: the reviewer's PASS on both v0.7 papers; the ratification put to the owner (entry 1410).
- 24 December 2026, 00:45: RAT-193: the design ratified, both papers together, v0.8 in `doc/`; stage 3 done
  (entry 1411).
- 24 December 2026, 00:46: H-1 v129 written (entry 1412).
- 24 to 26 December 2026: stage 4, the build (entries 1413 to 1444), stage 5, the trial (1444 to 1458) and stage 6,
  the release (1459 to 1472), are told in the decision log, not here.
- 26 December 2026: stages 1 to 6 marked done here; stage 7 next, on the owner's word (entry 1472).
