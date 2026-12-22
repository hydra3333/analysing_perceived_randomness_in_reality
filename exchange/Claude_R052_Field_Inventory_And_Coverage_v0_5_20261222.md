# R-052 coverage v0.5: what the database would hold, what it would not, and what can be derived

The Claude web chat, 22 December 2026, 22:04. On Opus 5.6 (v0.4 was on Fable 5.2). **Confirmed by the reviewer: PASS**
(`f26de7b3`; small wording changes since, entry 1371). For the project owner's inspection and
choices before any design (his decision 3 of entry 1347). **Everything here is
provisional until he chooses,** except what section 7 lists as decided. Not a data model. Nothing is built, counted,
installed or run.

**DECIDED BY THE OWNER, 22 December 2026, 22:29 (entry 1373, RAT-192): yes to every recommendation of section 7.** His
clarification on choice 6: yes on the basis that the data itself gets into the database. So the figures of choice 6
are stored values, loaded at the build; they are not left in the workbook, nor offered only as a view. The words
"provisional", "proposed" and "if no" below are kept as the record of what was put to him.

**This is the one list.** It replaces v0.4, which stays as history; every item of v0.4 is carried here. It is corrected
for the reviewer's focused recheck (`exchange/ChatGPT_R052_Coverage_v0_4_Focused_Recheck_20261222.md`, `ebf957e3`:
corrections B1 and B2, and its refinements), for what retirement means (2.0), and for the owner's requirement of a
stored `has_drawn_results` (2.2). Section 10 says where. Claude's answers are in
`exchange/Claude_R052_Turn_9_Response_To_Focused_Recheck_20261222.md`.

**The owner's rule of inclusion, in his words:** 21:21, "only data/reports with prevailing active methods/variants
should be included everything else omitted"; 21:25, "confirming for research confirming we are only interested in
active and unretired since we retire/remove things for a reason", and "we should preserve the meaning of the original
reported rankings"; 21:37, "no renumbering, gaps in sequence are ok"; 21:40, "separate databases per game".

**Basis.** A static reading of `a_p_r_i_r_DEV` at `d59029c4` (its software is unchanged since v0.3; each fact names its
file), the ratified RAT-80 paper, and the committed scripts in `exchange/CLAUDE_WEB_TOOLS/r052/`. No data file was
read. Nothing was executed for this version.

## 0. How to read this list

Every item has one of the origins below, or is a decision. One field, `has_drawn_results` (2.2), is set by the loader
itself at import and stored, at the owner's requirement.

- **IN:** copied from the tree's own records, exactly as stored.
- **CALC:** worked out at the build by the project's own reviewed code (the reporting part or the engine), which is
  called read-only and never copied. A CALC value has inputs and a code identity, and is labelled so. It is not an
  imported report cell, even where a file happens to hold the same figure, and it exists whether or not a report or
  a workbook was ever made.
- **VIEW:** worked out from what is IN or CALC by a short, named calculation supplied with the facility. A view's
  figures are labelled as derived, never as the reports' own.
- **CHOICE:** the owner's to decide. Section 7 has all seven, numbered 1 to 7, with both AIs' recommendations.
- **OUT:** not loaded. Each says why, what is forgone, and whether it is **deferred** (it can be added later),
  barred by a standing rule, or omitted by the owner's decision. Nothing is left out merely because no use for it
  is known today.

## 1. In one page: what the owner would have

- **Every accepted draw** of each game, by draw number: the main numbers in their published order, Powerball's
  Powerball, and (choice 4) Oz Lotto's three supplementary numbers.
- **Every active variant in the tree (2.0):** what it is, its version, where its history begins and ends in each game.
- **Every retained forecast record of the present versions:** every number's score and place in the ranking, both
  tickets (TOP and WORST), whether it was made before its result was on file, and where it was computed.
- **Every outcome:** each ticket's matches in each barrel and its prize division, draw by draw.
- **Every reviewed statistic of the ranking reports, for every track and every method, at every draw for which the
  tree holds a valid, current CSV:** hits against luck, each measure's observed and expected values, tail
  probabilities with their bounds, Z bounds, ranks, tags, hit rates, division wins, coverage and missing draws.
  Section 4 maps this in full; section 5 says how much history that is.
- **The game's fair reference:** what fair draws give, from the rules alone (2.1).
- **Both OV-1 series,** whole and exact.
- **A truthful account of coverage:** what exists, what is absent and why, and which evidence a database was
  built from.

**The chain he can follow:** from a ranking at draw D, to the track's draws, to a ticket, to every number of the
forecast including numbers never picked, to the draw's numbers; and back.

## 2. The list, by source

### 2.0 Whose data is included: the owner's rule (new in v0.4; decided by him, 22 December, 21:21 and 21:25)

**The owner:** "only data/reports with prevailing active methods/variants should be included everything else
omitted." "... we are only interested in active and unretired since we retire/remove things for a reason."

- **Included, in each game's own database:** the records and report rows of each variant whose software is in the tree
  now, which supports that game, and which is not retired.
- **Retired means retired in both games (corrected in v0.5).** The project retires a method, not a method in one game:
  REQ-13, "Status is kept per method (family and variant)", starting "at that tree's own next draw, for both games".
  Only the starting draw is recorded for each game apart, since the games number their draws separately. So **a
  variant with a valid retirement file (`I_AM_RETIRED`) is omitted from both databases, whatever draws the file
  names.** v0.4 spoke of a variant retired in one game and active in the other; the commands make no such state.
  A variant could be in one database only because its declaration supports one game only; today all 106 support both.
- **Omitted entirely, by his decision:**
  - stored results with no corresponding method software in the tree;
  - the forecasts, scores and report rows of a retired variant, though its software remains.
  No table holds them, and nothing special is built for them. The loader's validation report names and counts what
  it left out, and why. The files stay on disk, untouched. In DEV's software as committed, none of the 106 variants
  is retired, so today the second kind is empty.
- **Never mistaken for those:** an active variant whose declaration or flag files cannot be read, whose results
  are missing, or whose place is taken by another version's list. Each is a validation failure, never a quiet
  omission.
- **The reports' own population is wider, and its meaning is kept (his direction).** A valid, current ranking CSV
  holds rows for the tree's variants, the retired among them, and ranks them all together. So:
  - **a reported rank, count or yardstick is IN exactly as reported.** It is never renumbered, and it is labelled
    as reported over the report's own population at that endpoint, which can include variants since retired;
  - **gaps in the reported ranks are accepted (the owner, 21:37: "no renumbering, gaps in sequence are ok").** No
    renumbered or active-only ranking is supplied. A gap can also come from a tie (1, 1, 3). Nothing need be built
    to explain gaps: the report's own counts are IN. `tracks` and `methods` count its rows, and
    `tracks_with_scores` and `methods_with_scores` those with a score; neither counts one sort's defined ranks;
  - if the owner ever ranks the active variants alone in a query of his own, that is a different thing from the
    reported ranking.
- **Both OV-1 series are kept whole, as stored (the owner, 21:40: "OK").** A line belongs to a draw and its cohort,
  not to a variant, and cannot be remade without a member. An old cohort can then name a retired member that has
  no records of its own here.
- **Names of omitted methods stay out of the database (corrected in v0.5, B1).** The track CSV's column
  `foreign_lists_ignored` is not a count: it names each omitted method, in words, on every row. It is read for
  validation only and its contents are not imported (2.7). The science identity's and the report inventory's lists
  of methods not installed, held or retired are likewise reconciled as inputs. The database keeps those files'
  digests and the included variants' entries, never the omitted names. OV-1 is his express exception.
- **A report made from another state of the software** is stale and is not loaded (2.7).
- **What is forgone, and one caution.** Forgone: the history of retired variants, and any study of what a
  retirement followed. The caution: the active variants are the survivors of his retirements. A figure worked out
  over them alone can look better than the whole field did, the more so if variants are retired for doing badly.
  The reported yardsticks describe the report's whole population; they are the scale the figures were reported on,
  and they do not correct for that selection. This is a point for reading results, not a reason to load what he
  has decided to omit.
- **Both AIs had recommended keeping retired variants in,** marked. He decided otherwise, for the reason he gives.

### 2.1 The game, and its fair reference

**From `src/methods/_common/GAME_DEFINITIONS.json`:**

- **IN:** game; profile version (an identifier only, whatever its historic name); era; first draw (Powerball 1144,
  Oz Lotto 1474); each barrel's id, lowest and highest number and how many are drawn; **the configured count of
  supplementary numbers (Powerball 0, Oz Lotto 3)**. The two Powerball barrels stay separate.
- **OUT, barred by the standing rule that the draw number is the only time axis:** the first date, the nominal
  draw time, the time zone, the closing time. Forgone: looking up a draw's calendar date in the database. The
  results file still has it.
- **OUT by the owner's decision:** the old holdout configuration and everything of Mode H. Ordinary draws of the
  present system that lie in the old holdout range are IN.
- **OUT:** the results website's page details (the updater's own; no research content).

**The fair reference (corrected in v0.4, F01): what fair draws give, from the game's rules alone.** The workbook's
Fair reference sheet shows more than the CSVs hold (`reporting/workbook.py`, `write_fair_reference`). Each value is
mapped once:

- **CALC, from the reviewed laws** (`reporting/fair_laws.py`, `laws_of_game`, which takes the chances from
  `evaluation/divisions.py`; `reporting/method_reports.py`, `expected_of` and `pair_chances_of`;
  `reporting/measures.py`, `binomial_chance`). They are the same for every ticket and fitted to no result. The chances
  are exact fractions; the bits are floating-point numbers made from them. How each is stored is for stage 3:
  - the chance of each count of main hits for one ticket at one draw, and luck's main hits a draw;
  - the chance of the Powerball being picked (Powerball only);
  - each division's chance a draw, and its bits of surprise; the chance of any prize; the bits expected a draw
    (MR1);
  - each MR16 event's fair chance a draw, with the measure whose test it is (`same_test_as`);
  - luck's figure a draw for the whole-method measures where it is the same for every method (MR5 and MR5.FROZEN:
    (S + 1) / 2, where S is how many numbers the barrel holds; MR11: nought);
  - **MR11, for each barrel: the fair chances at one draw that TOP has more hits, that WORST has more, and of a
    tie.** These are luck's; the observed wins and ties are different things, and are IN (the methods CSV).
- **VIEW, labelled derived:** the "one in" odds (the reciprocal of a chance).
- **Not constants, so not here:** MR10's and MR10.BOTTOM's luck depends on each method's own ties at each draw
  (choice 6); MR8's depends on a track's own stretches of scored draws, and is IN with the track CSV.
- **Available without any report.** The fair reference needs no CSV and no workbook. Where a CSV is held, its own
  columns (`fair_rate`, each `expected`) are IN as well, and the build checks that corresponding figures agree, in
  the same units and form. A chance at one draw is not a cumulative expectation.
- **Pointed to, not loaded (words):** the division rules in words, and what the tails and Z mean. Section 3 covers
  the sheet's yardsticks and the lines under the tables.

### 2.2 The accepted results (`source_data/{GAME}_results_master.csv` and its ledger)

- **IN:** the draw number; the seven main numbers in their published order, labelled as the operator's drawn order
  assumed by the owner's decision (recorded order is not verified physical order); Powerball's Powerball number.
- **STORED, SET BY THE LOADER: `has_drawn_results` (the owner's requirement, new in v0.5).** His words, relayed by the
  reviewer: "`has_drawn_results` Boolean should be calculated at import time and be a proper value containing field
  not from a view etc." So:
  - a physically stored Boolean in the draw record, never NULL, limited to valid Boolean values, and never derived
    by a view. Its exact prefixed name follows the naming convention;
  - the draw records run from the game's first draw through N, the last accepted draw, and N+1;
  - true for each draw through N; false for N+1, which is pending and can have forecasts and no result;
  - checked at the build against N and against the official results actually there. Through N, each draw has exactly
    one valid result; one that is missing, duplicated or invalid is a fault and fails the build, never a false;
  - N comes from the accepted results, never from a forecast or a report, and says what this tree holds, not what
    has been drawn in the world;
  - a NO_FORECAST concerns one variant and says nothing about whether the draw has happened.
  It is a deliberate, useful redundancy within the mostly 3NF model, and cannot drift: the database is rebuilt whole.
- **CHOICE 4: Oz Lotto's three supplementary numbers, in recorded order, kept apart from the seven mains.**
  **Recommended by both AIs: IN, by the owner's express decision** (section 7 has the wording, corrected for F04).
  The facts:
  - the accepted results file already holds them (R2 section 2.5);
  - the evaluator uses them to count matches and settle the division (MRD-03);
  - the ratified workbook already shows all three, in recorded order, with matches highlighted (RAT-80, entry 438;
    `reporting/workbook.py`, `actual_numbers`);
  - none of those by itself authorises studying them for patterns in a database. That is the extension asked for.
  **If OUT, forgone:** which number matched a supplementary; any study of the supplementary numbers themselves; a
  fresh check of any ticket's division. The recorded match counts and divisions would still be IN (2.5).
  **Unchanged either way:** the forecasting boundary. No forecasting input, method view, fit, seed, permitted-view
  digest, tie decision or readout ever sees a supplementary number, and nothing found by studying them feeds back
  into a forecast (C7). Until he decides, the old boundary and RAT-80's display stand.
- **IN:** the identity of the results a build used: the ledger's last line (version, action, master SHA-256, first
  and last draw, count). This line is the one the shared acceptance check certifies against the results file.
- **IN, as retained history (clarified in v0.4, F06): the same fields of every earlier ledger line,** and every
  line's (the last one's too) `added_count`, `added_first` and `added_last`, as the context of what that version
  added. To be read rightly:
  - only the last line is checked against the results file (`research/reader.py`, `accepted_last_line`: "Earlier
    lines are not examined"). Earlier lines are evidence as found, not certified;
  - a repair can replace a ledger, so its history may be shorter than the results' own;
  - a forecast or score is linked to a ledger line by game, version **and** digest together. One that matches no
    line, or matches the version with another digest, is shown as such. No history is made up from a version
    number alone;
  - a missing link to an old version is a different thing from a bad current results file.
- **OUT, barred as above:** the Date column, and the ledger's time column (`utc`).
- **OUT, deferred (operational context):** the ledger's fetched-file and backup-file names and digests, the tool's
  version and digest, and its note.

### 2.3 The variants

- **IN, from each `VARIANT.json`:** family, variant, title, description, games, minimum earlier draws for each game,
  observation view. Which games a variant supports comes from this declaration.
- **IN, from the lists' headers:** each header's format and identity (for validation); the variant's actual
  fingerprint (both headers); the first target (the forecast header alone).
- **IN, from each game's `SCIENCE_IDENTITY.json`:** for each variant its first target, the draw it is counted from,
  its last target and last scored draw, and the files' identities; and whether the prevailing OV-1 series is
  blocked, with the reason (2.6).
- **IN, from the small files beside a method:** `IN_PLACE_SINCE` (**the fingerprint it was written for**, and for
  each game the establishment draw).
- **Read for reconciling, and shown in the validation report:** `I_AM_RETIRED` and the identity's retirement draw
  and reason. They decide which variants are omitted (2.0). A retired variant has no rows of its own. A retirement
  file that cannot be read is a fault, never an omission.
- **Four different draws, kept apart:**
  - E, the establishment draw (`IN_PLACE_SINCE`): the last draw the tree held when this version was first used;
  - E+1, the draw from which the variant counts in the prevailing OV-1 series;
  - F, the first due target: the game's first draw plus the variant's minimum earlier draws;
  - R, the retirement draw, one for each game: no forecast is due for R or any later draw. A retired variant is
    omitted (2.0), so R serves the roster check and the validation report.
- **IN, for reconciling: the roster that applies in the tree.**
  - In a QA or a PROD: the installed record (what the tree is authorised to hold) and the software found.
  - In DEV: the declarations and the software found. DEV has no installed record to answer to
    (`src/research_command.py`, `installed_refusal`), and none is required to build there.
  - Told apart, never silently skipped: a declaration that cannot be read or is refused; a method whose flag files
    are at fault; a list whose software is absent; a list that is foreign to the tree. The loader checks the roster
    for itself: the reporting part's reader passes over a method whose flag files are at fault and takes no notice
    of declarations refused at discovery (`reporting/report_inputs.py`, `load_game`), so its acceptance alone is
    not enough (F05).
- **IN, once, as context:** the release last applied, where the tree records one. It does not identify a variant's
  software: a tree can hold versions held back from a release, so the actual fingerprints do.
- **OUT (no such thing is stored):** a "status" of supported or held.
- **OUT, deferred:** packaging files (`I_AM_INSTALLABLE`, the file and helper lists).
- **OUT, pointed to:** the manual's Appendix B and the method specifications (documents, not records).
- **OUT by the owner's decision (2.0):** stored results with no method software in the tree, and the records of a
  retired variant.

### 2.4 Forecasts (`results/research/{GAME}/variants/{family}/{variant}/forecasts.jsonl`)

One header, then one TARGET line for each target due.

- **IN, from each TARGET line:** target; status (FORECAST or NO_FORECAST) and reason (INSUFFICIENT_HISTORY or
  METHOD_FAILED); the permitted-view digest; the variant's fingerprint; the content digest (beside the content; a
  score names it); the seed (empty today); and for each barrel of a FORECAST: the number range, the count selected,
  **every number's score in label order, the ranking as an ordered list of every label (each number's frozen place
  follows from it), and TOP and WORST in their recorded order**.
- **IN, from the envelope:** the results version and digest it was made from; where it was computed (role, tree
  folder, and the PC where recorded: older lines can lack it, and "unknown" is kept distinct); whether the target's
  result was already on file (local bookkeeping; it proves neither foreknowledge nor ignorance); the failure's text
  for METHOD_FAILED.
- **VIEW:** a number's mid-rank among tied scores. It is a different quantity from its frozen place, and the two
  are never merged (F02).
- **To be read rightly:** these are the retained records of the present versions, not every forecast ever made. A
  recorded NO_FORECAST with its reason is a fact. A calculation that failed and wrote no line is a hole (section 6).
- **OUT, barred as above:** the time a line was written.
- **Not stored anywhere, so never in:** a probability vector. Nothing is made up in its place.

### 2.5 Scores (the sibling `scores.jsonl`)

One header, then one SCORE line for each scored FORECAST. A NO_FORECAST is never scored.

- **IN:** target; the forecast's content digest; the numbers drawn in each barrel as scoring recorded them (main
  numbers sorted); matches for each barrel, for TOP and for WORST; each ticket's prize division; for Oz Lotto each
  ticket's supplementary match count; the envelope's results version and digest and where it was computed.
- **VIEW:** wins by division for each track; and, if choice 4 is yes, exactly which forecast numbers matched which
  supplementary numbers. D, a method's TOP hits less its WORST hits in each barrel at a draw, is CALC under choice 6,
  and a VIEW if that is declined.
- **To be read rightly:** division 0 means "no prize" only for a ticket that was scored. A forecast with no score
  is pending (target N+1) or a fault, never a loss.
- **OUT, barred as above:** the time a line was written.

### 2.6 The two OV-1 series (`.../{GAME}/ov1/exploratory.jsonl` and `prevailing.jsonl`)

- **IN, whole, exactly as supplied** (`research/ov1_ledger.py`, `draw_line`):
  - both headers;
  - for each draw: the cohort, each member's state, and its reason where it has one;
  - **one weight for each number of the main barrel, and one X for the draw in that series**;
  - whether the factor is one; the six log-factors and the six running sums; the exact variance pair;
  - Z as supplied, which can be undefined; the lower bound; whether it crossed;
  - the audit: forecasts counted before and after their result, and where they were computed.
- **Kept exact:** the large whole numbers, Z and the bound are stored as the text supplied, never turned into
  ordinary floating-point numbers. A view may offer a numeric reading beside the text.
- **IN:** whether the prevailing series is blocked, and the reason, from `SCIENCE_IDENTITY.json`. A block means that
  a method which counts at a draw has no line for it, an unscored forecast, or another version's list in its place
  (`research/ov1_ledger.py`, `Blocked`). **A recorded block stops the load, and is checked directly:** the science
  identity's own comparison leaves this field out. So in a loaded game it is empty, and for a game that is refused
  the reason appears in the validation report, even where the member named would itself have been omitted.
- **To be read rightly:** the exploratory series covers the draws with a scored pair; the prevailing series has its
  own start. A file with a header alone can be legitimate; that differs from an incomplete series. A block is a
  finding, never a series completed through N. Neither series is any one variant's performance.

### 2.7 The ranking reports (`.../{GAME}/reports/`)

- **IN (option H1, subject to the count): every column of every valid, current ranking CSV that the tree holds,
  for the rows of the active variants (2.0), with one exception.** The values of those rows are as reported, their
  ranks included. **The exception (B1):** `foreign_lists_ignored`, which names omitted methods, is read for
  validation only and its contents are not imported. Its heading and what is done with it stay in the field mapping.
  Every statistical column, rank, count, tag and yardstick is kept. At a draw D there can be three:

  | CSV | One row | Powerball columns | Oz Lotto columns |
  |---|---|---|---|
  | `rank_{GAME}_dNNNNN.csv` | a track (one method's TOP or WORST) | 615 | 466 |
  | `rank_{GAME}_dNNNNN_methods.csv` | a method (its whole ranking) | 216 | 122 |
  | `rank_{GAME}_dNNNNN_hit_rates.csv` | a track and an event (14 or 11 events) | 32 | 32 |

  Each is the report through draw D: its figures use the scored draws through D and nothing later. Section 4 says
  what the columns are. Section 5 says how much history that gives.
- **Three separate facts for each endpoint and each kind of CSV (corrected in v0.4, F03):** the endpoint is held in
  the inventory; the CSV file is there; the CSV is usable and current. None of them follows from another. An
  endpoint that is held need not have all three CSVs, and a pending workbook does not show that a CSV failed.
- **No later endpoint ever stands in for an earlier one,** and a workbook alone never supplies CSV rows (choice 5).
- **How they are read:** by their actual headings, never by position (the track CSV's physical order differs from
  the logical order, first at Powerball column 38 and Oz Lotto column 34); a "-" by its own column's meaning;
  signs, undefined values, infinite ends and leading zeros (as in `last_ten`) kept as written; numbers compared as
  numbers, not as text; track rows and whole-method rows never joined naively; a track with no scores can still
  have hit-rate rows.
- **Undefined values keep their reasons (F02).** A cell that is empty by design is not a hole: for example the
  probability cells of an approximate measure (section 4), an unknown end of a bound, a Z that is undefined with
  its `Z_note`, a sort a measure does not have. Each is told apart from a missing observation and a missing file.
- **IN, as the account of coverage,** by endpoint and by kind of file: held and current; pending; stale; missing;
  switched off now; not applicable; or uncertain where the evidence cannot say. From `REPORT_INVENTORY.json`
  (`held`, `pending`, `reported_to`, `complete`, `workbooks_asked`, and what the reports were made from), from the
  files actually there, and from each report's currency status in `made_times.csv` (the status only; it
  corroborates and does not certify).
- **IN, as context only:** the report settings in force now (which formats are switched on). The inventory holds no
  such field; they come from the tree's effective report settings. Settings now are not evidence of what was made
  earlier, and no earlier settings are invented.
- **IN, as the dictionary:** each CSV's column guide, where the tree has it, with every column's meaning.
- **Two kinds of "missing", both kept:** a report's own count of missing draws (from the first due draw, with
  retirement counted) and a hole in storage are different things.
- **OUT, as files (their content is covered in section 3):** the workbooks and the text reports.
- **OUT, as renderings of facts that are IN:** `next/` (the TARGET lines hold every forecast, the historical ones
  made before their results included) and the `ov1/` print-outs.
- **OUT, barred as above:** `made_times.csv`'s times.
- **OUT, deferred: the studies' reports (E_68).** v0.1 left them out because they were written after the backup it
  read from. That reason has gone: a build now reads the tree itself. They stay out of the first build only because
  a study's output has its own layout and needs its own mapping. They can be added when wanted.

### 2.8 The records, and what a build says of itself (requirements R16 to R18)

- **IN, as the build's identity:** the tree and PC; the game and its last accepted draw N; **the markers the
  opening message compares** (the accepted results' version and digest; the science identity; the report inventory;
  the facility's own definition and loader versions; and, once CALC values are held, the identity of the reporting
  part that produced them, whether or not a report inventory exists, F08); the engine's identity and each variant's
  fingerprint; the latest job that covered the game, its ending and any problem it recorded for that game; the
  release last applied, as context. The science identity and the inventory are held by digest (2.0).
- **IN, as queryable coverage (R18):** for every variant and target, what was expected and what was found, with the
  kind of each exception (not yet due; a recorded NO_FORECAST and its reason; pending at N+1; a hole; a
  contradiction), and the report coverage of 2.7. "Not loaded" and "not checked" are different words.
- **IN, for tracing (R17):** every loaded fact can be traced to its source file and record by its keys (game,
  family, variant, target, and the digests where there are any). Line numbers are given for faults.
- **In the validation report, not in the database:** what was left out under the owner's rule (2.0): the folders
  with no method software, and the retired variants.
- **Optional administration, not decided:** the time of the build, as sortable text if kept.
- **OUT, deferred:** the job log's other content (each method's run times, what was rebuilt and why, warnings).
  Forgone: a history of how long each method takes. It is operational, not research; it can be added if wanted.
- **OUT, deferred:** the rest of `records/INSTALLED.json` (install bookkeeping).

## 3. The workbook, sheet by sheet: what not reading the spreadsheet costs, and where

The workbook is not read (choice 5). Each part of each sheet is IN, CALC, VIEW, unavailable, or presentation.

- **Rankings, Methods, Hit rates:** IN, **where a valid, current CSV of that kind is held for that endpoint.** They
  are the three CSVs. Where the CSV is absent, that sheet's figures for that endpoint are unavailable, and the
  coverage account says so.
- **At a glance:** its columns are the track CSV's, IN on the same condition. Its two counts (tested measures
  standing 2 or more above luck, and below) are a VIEW: each tested measure counted once by its conservative Z
  bound (lower bound at least 2; upper bound at most -2; `reporting/shading.py`, `counts_at_two`). 28 tested
  measures for Powerball, 21 for Oz Lotto.
- **Draw detail (tracks), one row for each scored draw of each track** (`reporting/draw_detail.py`, `track_values`).
  Needs no CSV.
  - draw, track, made before or after, main hits, Powerball hit or supplementary matches, division: IN, from the
    forecast and score lines;
  - main hits above luck so far, and Powerball hits above luck so far: VIEW (the running hits, less the count of
    draws times luck's hits a draw from the fair reference);
  - the block of 50 draws, anchored at multiples of 50 (for example 1550 to 1599): VIEW;
  - its draws are the track's scored draws as the reports count them: at or after its first target, before any
    retirement, with a forecast made and scored (`counted_draws`).
- **Draw detail (methods), one row for each scored draw of each method** (`draw_detail.py`, `method_values`). Needs
  no CSV. Each figure is for one barrel, so Powerball has two of each:
  - the mean mid-rank of the numbers drawn, and their mean frozen place (two different quantities);
  - **MR10's gain and luck's expectation of it "from the method's own ties", and the same for MR10.BOTTOM;**
  - D, TOP's hits less WORST's.
  **All of these are CALC under choice 6:** the reviewed reporting code works them out from the stored forecasts
  and scores (`reporting/method_table.py`, `MethodHistory`, `barrel_draw`), and only the workbook writes them out
  draw by draw (RAT-92 decided "no CSV of them"). **If choice 6 is declined,** D and the two mean places are views,
  and MR10's figures draw by draw are not held. The reported summaries through each endpoint are IN wherever the
  methods CSV is held (section 4 says exactly what that CSV holds).
- **The Numbers sheet (RAT-80):**
  - the actual numbers: IN (the three supplementary numbers on choice 4);
  - each method's two tickets, and its forecast for the next draw: IN, from the TARGET lines;
  - the division: IN; which numbers matched: VIEW;
  - the statuses ("made before the result was on file", "first target is draw", "not yet made", "not scored"):
    VIEW, from stored facts only. A retired variant has no rows here (2.0);
  - **a method first due at D+1 has rows on this sheet at D, though it is not in Rankings at D**
    (`reporting/workbook.py`, `number_rows`). The database keeps both facts: its first target, and its absence from
    the ranking at D. Nothing of D+1's outcome belongs to anything described as "at D";
  - if choice 4 is no, the three supplementary numbers and which number matched one are unavailable.
- **Fair reference:**
  - the rules' chances, expectations, bits, MR16 fair rates and MR11's fair chances: CALC (2.1), with no CSV needed;
  - "one in" odds: VIEW;
  - the yardsticks and the counts of tracks, methods and tests they are shared over: IN, in the CSVs' own columns
    for each endpoint, so only where the CSV is held;
  - the words: pointed to.
- **The lines under the shaded tables** (`reporting/shading.py`, `summary_lines`): how many figures are shaded at 2,
  2.5 and 3, how many are beyond the game's yardstick, the counts expected for scale, and the strongest named.
  **Derived, and deferred.** They cover the report's whole population. Once a retired variant's rows are omitted (2.0)
  they cannot always be rebuilt from the database, and a query over the rows present gives a different summary.
  Forgone: those summaries as reported; the workbook still has them. At a glance's two counts are each track's own
  and are not affected.
- **Legends:** every column's meaning is IN, in the column guides. The division rules, the note on approximate
  tests and the guidance on reading the reports are pointed to (the manual, section 3).
- **Colours, shading, frozen panes, filters:** presentation.

A view is a named definition that is supplied and checked against the workbook's own figures when it is built. It
is not a promise that every conceivable figure has a ready query.

## 4. Per-variant statistics, measures and rankings: where each comes from

The owner: "the per-variant stats stuff including measures and rankings etc is important to me for future research
avenues." The database is to serve research on the methods **and** on the measures and rankings that judge them
(for example: which measures, if any, pick out methods that later do better or worse; whether rankings persist,
reverse or wander; whether agreement between measures tells more). These are examples, not limits.

**Kinds of figure:** REPORT, a reviewed report value through an endpoint D, IN from a CSV; FACT, a stored fact for
one draw, IN from the lists; CALC and VIEW as in section 0; NEW, a new calculation, which this list does not supply.

| What he may want | Where it comes from | Kind |
|---|---|---|
| A variant's TOP and WORST performance, apart | The track CSV: one row for each | REPORT |
| Whole-ranking (method) statistics | The methods CSV: MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11 | REPORT |
| Performance draw by draw | Score lines: matches and division for each ticket | FACT |
| Cumulative performance at an endpoint | The CSVs, at each endpoint with a valid CSV (section 5) | REPORT |
| Rankings, and how they change | Each sort's `rank` and `tags`, at each such endpoint | REPORT |
| Every measure and its parts | 28 tested measures a track (Powerball), 21 (Oz Lotto): parts below | REPORT |
| Observed and expected values | Each measure's `observed` and `expected` | REPORT |
| Counts, rates, denominators, sample sizes | `scored`, `expected_targets`, hits, rates a draw, `low_n` | REPORT |
| Probabilities, log-probabilities, bounds | `P_up` and `P_lo`, low and high, and their logs | REPORT |
| Z values and their bounds | `Z_low`, `Z_high`; excess and deficit sigma bounds | REPORT |
| Direction, tags, interpretation | Each tail apart; signed Z; `tags`, `grid_tag`; the column guides | REPORT |
| Hit rates and their statistics | The hit-rates CSV: successes, rate, fair rate, interval, Z, power | REPORT |
| Division results and cumulative wins | `divisions`, `prizes`, `prize_luck`, MR0's wins by division | REPORT, FACT |
| Main, Powerball and supplementary matches | Score lines; with choice 4, which numbers matched | FACT, VIEW |
| Before-result and after-result | The flag on each forecast; `made_before`, `made_after` | FACT, REPORT |
| Coverage, missingness, retirement | `scored` range, `missing`, `missing_reasons`, `retired_from` | REPORT |
| Comparability across variants | Common scored draws of the variants compared | VIEW |
| Fair-reference values | The fair reference (2.1); each CSV's own `expected`, `fair_rate` | CALC, REPORT |
| Number-level evidence | Every number's score and frozen place at every target | FACT |
| How number, track and method levels relate | The chain of section 1, by shared keys | VIEW |
| A measure at a draw with no valid CSV | Section 5's options | REPORT, once made |
| Method figures draw by draw (MR5, MR10, D) | Choice 6 (if declined: section 3) | CALC, or part VIEW |
| A new measure of his own | His own query or study | NEW |

**The parts of a measure in the track CSV** (from the committed column list): observed; expected; how its tails
are known (`kind`: exact, or a bracket or bound); the upper tail probability with its low and high bounds and their
logarithms; the same for the lower tail; excess and deficit sigma bounds; the Z bounds; and for each sort the
measure has (raw, rate or Z) its rank and tags. MR1 adds bits; MR8 adds its run's first and last draws; MR17.EQ its
two parts. Some columns belong to no tested measure (MR0's wins by division, for example), and all are kept.

**What the methods CSV holds, exactly (corrected in v0.4, F02;** `reporting/method_reports.py`, `FIGURE_PARTS`,
`figure_cells`; `reporting/method_table.py`, `figures_of`**):**
- for every method measure: the figure a draw, luck's figure a draw, the total excess, the kind, `Z_low`, `Z_high`,
  and `Z_note`, which says why Z is undefined where it is;
- **MR5.FROZEN and MR11 are exact:** their tail probabilities and logarithms are filled where a method has scores,
  though one end of a bound can be unknown. MR11 adds how often TOP won, WORST won and they tied;
- **MR5 (the mid-rank form), MR10 and MR10.BOTTOM are approximate:** a normal figure, not calibrated. Their eight
  probability and logarithm cells are **empty by design**, and their Z is the same in both columns. v0.3 was wrong
  to promise probabilities for MR10. Raw totals and calibrated tails for them are not held and are not promised.

**To be read rightly (F07):**
- every statistical column is kept (the one exception is in 2.7), the unranked measures,
  rank tags, bounds, denominators and the power columns' stated
  assumptions included;
- a count of tests is not a count of sorts, and some events are the same test as a track measure
  (`same_test_as`): 28 and 21 are tests a track, 10 and 5 tests a method;
- **a rank belongs to its population at its endpoint.** It depends on the competitors and the tie rules, cannot be
  recalculated from one row, and is never carried over to a subset. A comparison on common draws, or within a
  chosen group, is a new, labelled analysis with its own sample;
- **the reported population can include variants since retired, whose rows are not loaded (2.0).** The reported
  ranks keep their original meaning, gaps included. No active-only ranking is supplied;
- OV-1's exact text, the roster, retirement, the unknown PC, the before and after flag and unavailable history
  keep the distinctions of section 2.

**So nothing of the per-variant statistics that the reports hold for an active variant is left out.** How far back
they reach depends on section 5.

## 5. How much ranking history: three populations, and what completing it takes

1. **What the tree holds now.** Valid, current CSVs for some endpoints. The count (stage 2) will say which, for each
   of the three kinds of CSV apart.
2. **What the reviewed reporting software can make.** A ranking report for every scored draw. `Run_Reports.bat ALL`
   asks for every eligible scored endpoint, from the stored forecasts and scores; it calculates no forecast or
   score. The inventory then carries that request forward (`complete`), so later runs keep asking for every
   endpoint (`reporting/report_job.py`).
3. **What the owner may wish to study.** For research on the measures themselves, the natural wish is every measure
   at every draw: population 2.

**ALL settles which endpoints are asked for. It does not by itself give a CSV for each (corrected in v0.4, F03):**
- which formats are written follows the report settings, so the CSV format must be switched on;
- a draw whose making fails stays pending;
- a run removes ranking files that the settings no longer ask for;
- not every draw need have scores, and not every variant a row at every endpoint.

**What the count reports, for each game and each kind of CSV, within the source it is authorised to read:** the
eligible endpoints, those held, the files actually there, the gaps and the sizes. A check that a scratch task
cannot make is marked as not made. Uncertain is a permitted answer.

**If the count shows gaps, the options are:**
- **C-1: the owner runs `Run_Reports.bat ALL` in that tree,** with the CSV format switched on, as an ordinary command
  on his own separate GO. It counts as done only when the CSVs are there and valid. It costs time and disk (a full
  rebuild in DEV wrote about 13,000 Powerball report files of all kinds and 5,200 for Oz Lotto, entry 888). No new
  software.
- **C-2: the build asks the reviewed reporting code for the missing endpoints,** without files on disk. Those would
  be CALC values, newly produced, outside H1's ordinary import. A design option for stage 3; it ties the loader to
  the reporting part's inner functions.
- **C-3: accept the gaps,** shown as unavailable.

Which of these, if any, is his to consider after the count. The loader itself never runs the reports and never
fills a gap from a later ranking. Nothing here authorises a run.

## 6. Where a build reads from, and when a game is accepted

- **The prevailing tree** (DEV, QA or either PROD), read-only, under the tree's existing lock for the whole load.
- **A game's science is accepted when all of these hold (point 3 corrected in v0.5, B2):**
  1. its accepted results agree with the last line of its ledger (the check the engine and the updater share), and
     every draw's values are valid;
  2. its `SCIENCE_IDENTITY.json` exists, agrees with the files and the software in the tree, and records no block of
     the prevailing series; and the loader's own check of the roster passes (2.3);
  3. **the latest local research job entry covering this game** shows its own clear finished ending at the accepted
     last draw N. An earlier success never excuses a later attempt. Ambiguous evidence is refused;
  4. that entry records no failure that bears on this game, except as choice 7 allows;
  5. the checks during and after loading pass (expected keys both ways, duplicates, retirement, pending N+1,
     digests).
- **A finished game can still hold failures** (`research/research_job.py`: "finished with n methods failed"). Each
  entry that bears on the game is read. A method's calculation that failed and wrote no line, a method passed over,
  an OV-1 series that stopped early, an updater fault and anything unclear all stop the load, and the validation
  report shows the entry's own words. **A refusal at discovery names no game, so it stops both.** Another game's fault
  alone stops nothing here. A recorded NO_FORECAST with its reason is not a failure: it is a fact (2.4).
- **A failed backup after the job is not a failure of a game.** The job writes it as a separate line that names no
  games and no endings. It is not taken for an entry covering a game, does not stop a load, and is shown in the
  validation report.
- **CHOICE 7: only a report-production failure, clearly isolated, may be set aside.** A research job can finish a
  game's science, write its identity, and then record "the reports were not made" (`start_the_reporting_part`).
  `Run_Reports.bat` later repairs the reports but writes nothing to the job log, so under the position's first
  wording that game would stay unloadable until another research job ran. **Proposed:** an entry that says only
  that the reports were not made does not stop the science being loaded. It is shown in the validation report, and
  the reports are judged by themselves (2.7). It certifies no missing report, and excuses no failed science and no
  missing value that the coverage requires.
- **After a copy of data from another tree or a backup,** the receiving tree's normal follow-up job finishes before
  a load. The copy already starts that job itself, and holds the tree's lock from its first change until the job
  has ended (`installer/receiver.py`, `job_after_change`). The loader takes the same lock. **What is not claimed:**
  the receiving tree keeps its old job log, and a job entry does not name the science it covered, so a matching
  draw number alone cannot prove that the job came after the copy. The checks of point 2 stand on their own.
- **A build that fails never replaces the last good one.** A build with less than the mandatory coverage does not
  quietly replace a fuller checked one. If the reviewed code cannot give a CALC value that the coverage requires,
  that is a failure of the build, choice 7 notwithstanding. Any partial coverage that is permitted is named as
  such in the database's own account of coverage.

## 7. The owner's choices: seven, with both AIs' recommendations

**Already decided, and not asked again:** the prevailing tree as the source; dates and write-times out; "as at" a
draw means the present versions' history (entry 1347); Mode H out; **choice 3, his rule of inclusion (22 December,
21:21 and 21:25): active, unretired variants only**; reported ranks kept with their gaps (21:37); both OV-1 series
whole and **a separate database for each game (21:40)**; **`has_drawn_results` a stored field (2.2)**. **Not decided by
anything here:** the layout of the `DB` folder, how a database is built, and every name.

| # | The choice | Claude | The reviewer |
|---|---|---|---|
| 1 | The list of section 2, with section 3's classes, as the coverage to design for | Yes | Yes |
| 2 | Ranking history H1: all columns (one exception, 2.7) of all three valid CSVs, wherever held | Yes | Yes |
| 3 | **DECIDED by the owner:** only active, unretired variants; the rest omitted | Decided | Decided |
| 4 | Oz Lotto's three supplementary numbers IN, with their use extended | Yes | Yes |
| 5 | The workbook is not read; other sources and supplied calculations take its place | Yes | Yes |
| 6 | The method figures draw by draw as reviewed values (CALC) | Yes, by M-1 | Yes; M-1b open |
| 7 | A report-only failure does not stop a game's validated science being loaded | Yes | Yes |

The six that remain open are recommended **yes** by both AIs. The reviewer's "yes" to choices 1, 2 and 7 is with its
corrections B1 and B2 applied, which this version does. For choice 6 it prefers M-1 and includes the fair variances.

1. **The list as the coverage to design for.** If no: he says what to add or remove, and the list is corrected.
2. **Ranking history: H1.** Subject to the count. C-1, C-2 and C-3 are considered separately, after the count
   (section 5): no automatic run, and no reduction. The one column that names omitted methods is not imported (2.7).
   H2 would keep only the latest endpoint, and lose the history. H3 would keep chosen columns, and limit which
   comparisons can be made.
3. **Decided: his rule of inclusion (2.0).** Kept in the numbering so that the seven stay seven. What remains is a
   matter for the design, at his direction: the reported rankings keep their original meaning. Gaps are accepted and
   nothing is renumbered (21:37).
4. **The supplementary numbers.** The proposed wording of his decision (the reviewer's, which corrects v0.3's, F04):
   *Keep the games separate, without pooling or aligning draw numbers. Keep Oz Lotto's three supplementary numbers
   in recorded order, apart from the seven mains, for inspection, checking prizes, and exploratory research into
   patterns and relationships with recorded outcomes. Keep them out of forecasting inputs, method views, fits,
   seeds, permitted-view digests, tie decisions and readouts. No database or study feedback into forecasts. Source
   integrity digests, evaluation and research queries remain available. Any change to forecasting use requires a
   separate scientific decision.* v0.3's wording said "view" and "digest" without qualification, which would have
   barred the database's own SQL views and the results file's own digest. This extends MRD-03's evaluator-only use
   and is recorded as a new decision. Lesser alternatives: looking and ticket checking only; or match counts and
   divisions only (v0.2's position).
5. **The workbook is not read.** Section 3 says what takes each sheet's place, and what is unavailable where a CSV
   is absent. If no: a spreadsheet reader would have to be added to the trees.
6. **The method figures, draw by draw.** For each scored draw of each method, and each barrel: the mean mid-rank,
   the mean frozen place, MR10's gain and its luck, MR10.BOTTOM's gain and its luck, and D. They are per barrel,
   so eight MR10 values a draw for Powerball and four for Oz Lotto.
   - **M-1 (preferred by both AIs for assessment at design): the loader calls the reporting part's own reviewed
     code** and puts the values straight into the database. Used, not copied, so the calculation exists once. The
     design takes the smallest read-only path for each result, reruns no ranking job, and tests agreement with the
     workbook's own row producers on invented ties, flat scores, missing draws and both games. v0.3 wrongly said
     one existing call returns both Draw detail sheets, and that the figures are worked out at every report run:
     the two sheets come by different functions, and the method history is built only when a run has ranking
     reports to make (`report_job.py`). The tracks' sheet needs no such call (section 3).
   - **M-1b, kept open:** the same call written first to a disposable CSV in the database's area and loaded from
     there (the owner's thought). It gives a file to look at before loading, adds a round trip of precision and
     empty values, and has the same dependency on the code.
   - M-2, read the workbook's sheets: needs a spreadsheet reader, and a workbook present and current.
   - M-3, have the reports write those sheets as CSVs too: changes the reporting part and reopens RAT-92. Justified
     only if a regular export is wanted for its own sake.
   - M-4, work the figures out afresh in the loader or in SQL: the calculation would exist twice. Not recommended.
   - **The fair variances, included (both AIs recommend it):** the same reviewed code works out three fair variances
     for each scored draw of each variant, in each barrel, which no file holds: of the mid-rank **total** (MR5; not
     of the mean; an exact fraction), of MR10's gain and of MR10.BOTTOM's gain (floating-point). They let the
     reports' approximate Z be explored over any run of draws. A figure newly made that way is exploratory, not a
     reported one. A spread of nought is kept as nought.
   If no: the reported summaries through each endpoint are still IN where the methods CSV is held; D and the two mean
   places are supplied as views; MR10's figures draw by draw and the variances are not held.
7. **A report-only failure (section 6).** If no: such a game waits for one more research job before it can be
   loaded.

## 8. Sizes

Unchanged from v0.2's section 4: arithmetic ceilings for 106 variants (`size_ceilings.py`), not measurements. With a
complete CSV history, the ranking CSVs are the largest part: up to about 96,000 track rows and 1.3 million hit-rate
rows for Powerball. Column counts are widths, not numbers of independent tests. The count and the trial measure.

## 9. Differences from what the owner decided or was shown before (one line each)

**New in v0.5:**
- Retirement is of the method in both games. Claude's example of one retired in Powerball only was wrong.
- So a variant with a valid retirement file is omitted from both databases, whatever draws the file names.
- `has_drawn_results` is a stored field, set at import and never by a view (his decision).
- One column of the track CSV, which names omitted methods, is not imported; v0.4 wrongly called it a count.
- The latest job covering a game is what counts; v0.4 had lost the word "latest".
- v0.4's claim that a freshly copied tree is always detected is withdrawn; the copy's own job and lock cover it.
- A failed backup after a job does not stop a load; a refusal at discovery stops both games.
- The summaries under the shaded tables cannot always be rebuilt once retired rows are omitted.
- If choice 6 is declined, D and the mean places are still supplied, as views.

**Carried from v0.4:**
- His rule of 21:21 and 21:25 is recorded as decided: active, unretired variants only; everything else omitted.
- Omitted results appear only in the validation report; v0.3 had them "named and counted apart", deferred.
- Retired variants are omitted too. Both AIs had recommended keeping them, marked; he decided otherwise.
- Reported ranks stay as reported, over the report's own population, gaps included; nothing is renumbered (21:37).
- Both OV-1 series are kept whole though old cohorts can name a retired member (he agreed, 21:40).
- A separate database for each game (his word, 21:40); v0.3 had it as not decided.
- A caution is stated, not a change: figures over the active variants alone are figures over survivors.
- A fourth origin, CALC, is named: values the reviewed code works out at the build, held in no file.
- The fair reference is added as CALC, MR11's fair chances included; v0.3 had only the CSVs' yardsticks.
- v0.3's promise of probabilities for MR10 is withdrawn: those cells are empty by design.
- `Run_Reports.bat ALL` no longer promises a CSV for every draw: the CSV format must be on and the run must succeed.
- The supplementary wording now says forecasting views and permitted-view digests, so his own SQL views are allowed.
- Acceptance reads every failure a job recorded for the game; only a report-only failure may be set aside.
- The ledger's earlier lines are kept as uncertified history, with what each version added.
- "Every forecast ever made" is reworded: the retained records of the present versions.
- Choice 6 now covers all the method figures draw by draw, and proposes their fair variances as well.
- The shaded tables' summary counts are named as derived and deferred.
- The choices are numbered 1 to 7 throughout; v0.3 mixed 4a, 4b and 5.

**Carried from v0.3:**
- Oz Lotto's three supplementary numbers are proposed IN with an extended use; v0.2 had them out, v0.1 in.
- That extension goes beyond MRD-03 (evaluator only) and RAT-80 (display), and needs his express decision.
- The configured supplementary count is restored; v0.2 dropped it without saying so.
- Every ledger line's version, action, digest and draws are proposed IN (no times); v0.2 kept the last line only.
- The start file's fingerprint and the prevailing series' block reason are explicitly IN.
- The roster is taken from the installed record in QA and PROD, and from the declarations in DEV.
- The workbook is classed sheet by sheet; v0.2 named three figures and called the rest duplicates.
- Views (derived, labelled) are part of what is supplied; v0.2 left derivations to chance.
- For the draw-by-draw figures the loader would call the reporting part's reviewed code: the facility then depends
  on it.
- The studies' reports are deferred, no longer excluded for a reason that has gone.
- The job's ending must be clearly "finished"; v0.2 asked only that it not be STOPPED.
- The build's time is optional administration, not a decided field.

## 10. What changed from v0.4 (for the reviewer's confirmation)

- **B1:** 2.0 (names of omitted methods), 2.7 (the one exception), 2.8 (held by digest), section 7 item 2.
- **B2:** section 6, points 2 to 4, the paragraphs on failures, backups and copies.
- **Retirement:** 2.0 and 2.3. The reasons are in the turn 9 response, section 4.
- **`has_drawn_results`:** 2.2; section 0; section 7's opening.
- **F01:** 2.1 (fractions and bits; like with like; S for the barrel's size; MR8). **F02:** section 0's CALC; 2.5,
  section 3 and section 7 item 6 (one fallback); section 4 (missing figures and ends). **F06:** 2.2.
- **F07, D-5:** 2.0 (the counts; what the yardsticks describe); section 3 (the lines under the tables).
- **D-3:** 2.6. **D-4, F08:** section 7 item 6. **D-6, F09 to F11:** stage 3 and the companion paper.
- **Claude's own additions,** for scrutiny: the retirement file as the single test (2.0); the backup line and the
  refusal at discovery (section 6); the lock's part after a copy (section 6).
- What v0.4 changed from v0.3 is in v0.4's own section 10.

END.
