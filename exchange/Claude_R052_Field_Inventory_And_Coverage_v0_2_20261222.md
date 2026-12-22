# R-052 field inventory and coverage v0.2: the one list of what is in and what is out

The Claude web chat, 22 December 2026, 19:50. Written on Fable 5.2. For the reviewer's check, then the project
owner's informed choice of coverage before any design (his decision 3 of entry 1347). Not a data model. Nothing here
is built, installed or run.

**This replaces v0.1** (`exchange/Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md`), which stays as history.
It is v0.1 with the reviewer's corrections F09 to F13 applied
(`exchange/ChatGPT_R052_Structure_And_Inventory_Review_20261222.md`, `bdf5e9cf`) and brought into line with the agreed
position (`exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_4_20261222.md`, `01c5993d`; "the position").
Section 7 lists every change from v0.1.

**Basis.** The static reading of `a_p_r_i_r_DEV` at `d59029c4` behind v0.1 and the reviewer's review, and two
scripts with committed outputs in `exchange/CLAUDE_WEB_TOOLS/r052/` (`report_columns.py`, corrected, output
`report_columns_output_20261222_v2.txt`; `size_ceilings.py`). No data file was read. Counts are arithmetic ceilings,
not measurements.

## 1. Where a build reads from (decided; here for completeness)

- **The prevailing tree:** the tree the facility runs in (DEV, QA or either PROD), on that tree's own evidence,
  read-only, with the tree's existing lock held for the whole load (the position, section 3 Q5 and C4, C5).
- **A game is loaded only if** (the position, section 4):
  - its accepted results agree with its ledger;
  - its `SCIENCE_IDENTITY.json` exists and agrees with the files, the software and the roster;
  - the latest job that covered it shows that it positively finished: its own ending is not STOPPED and no failure
    is recorded for it.
  Otherwise that game is not loaded, and the load report says why.
- The studies (E_68) are outside the first scope.

## 2. The list, record by record

Each item is **in** or **out**. Every "out" has its reason.

### 2.1 The game (`src/methods/_common/GAME_DEFINITIONS.json`)

- **In:** game, profile version, era, first draw (Powerball 1144, Oz Lotto 1474), each barrel's id, its lowest and
  highest number and how many are drawn. The two Powerball barrels stay separate.
- **Out:**
  - dates, the nominal draw time, the time zone and the closing time: the draw number is the only time axis;
  - the old holdout configuration and everything of Mode H (the owner's decision). Ordinary draws of the present
    system that happen to lie in the old holdout range stay in;
  - the results website's page details: the updater's.

### 2.2 The accepted results (`source_data/{GAME}_results_master.csv` and its ledger)

- **In:**
  - the draw number;
  - the main numbers in their published order, labelled as the operator's drawn order assumed by the owner's
    decision;
  - Powerball's Powerball number;
  - the identity of the results used: the ledger's last line (version, master SHA-256, first and last draw, count).
- **Out:**
  - **Oz Lotto's raw supplementary numbers.** They are reserved to the evaluator (R2 section 2.5). What scoring
    recorded from them, the supplementary match counts and the prize divisions, is in (2.5). Any wider use would
    need the owner's separate decision;
  - the Date column;
  - the ledger's earlier lines and its bookkeeping columns.

### 2.3 The variants

- **In, from each `VARIANT.json`:** family, variant, title, description, games, minimum earlier draws for each
  game, and observation view. Which games a variant supports comes from this declaration.
- **In, from the lists' headers:** the variant's actual fingerprint (both headers carry it), and the first target
  (the forecast header alone carries it).
- **In, from each game's `SCIENCE_IDENTITY.json`:** for each variant its first target, the draw it is counted from,
  the draw it is retired from and why, its last target and last scored draw, and the files' identities.
- **In, from the small files beside a method:** `I_AM_RETIRED` (the retirement draw R, itself excluded) and
  `IN_PLACE_SINCE` (the establishment draw, which governs the prevailing OV-1 series, not where a history begins).
- **In, for reconciling only:** the installed roster (which methods the tree is authorised to hold).
- **Out:**
  - a "status" of supported or held: no such field is stored, and nothing is ever held in this scheme;
  - the release's name as a variant's identity: a tree can hold versions held back from a release, so the actual
    fingerprints identify the software. The release's name is kept once, as context for the build;
  - packaging files (`I_AM_INSTALLABLE`, the file and helper lists);
  - the manual's Appendix B and the specifications: pointed to, not loaded.
- **Lists with no installed software** are kept out of the population for analysis, and are named and counted
  apart. A missing list for an installed variant that owes records is a fault, not an exclusion.

### 2.4 Forecasts (`results/research/{GAME}/variants/{family}/{variant}/forecasts.jsonl`)

One header, then one TARGET line for each target due.

- **In, from each TARGET line:**
  - target, status (FORECAST or NO_FORECAST) and reason (INSUFFICIENT_HISTORY or METHOD_FAILED);
  - the permitted-view digest and the variant's fingerprint;
  - the content digest, which stands beside the content and is what a score names;
  - the seed, which is empty today;
  - for each barrel of a FORECAST: the number range and the count selected; **every number's score, in label
    order; the ranking, an ordered list of every label, from which each number's frozen place follows; TOP and
    WORST in their recorded order**.
- **In, from the envelope:** the results version and digest it was made from; where it was computed (role, tree
  folder, and PC where recorded: older lines can lack the PC, and "unknown" is kept distinct); whether the target's
  result was already on file, as local bookkeeping only (it proves neither foreknowledge nor ignorance); the
  failure's text for METHOD_FAILED.
- **Out:** the time a line was written.
- **Never stored, so never in:** a probability vector. Nothing is made up in its place.
- **Kept distinct:** a number's frozen place in the ranking, and the mid-rank of a tied score. They are different
  quantities, and the second is not in these files.

### 2.5 Scores (the sibling `scores.jsonl`)

One header, then one SCORE line for each scored FORECAST. A NO_FORECAST is never scored.

- **In:** target and the forecast's content digest; the numbers drawn in each barrel as scoring recorded them
  (main numbers sorted); matches for each barrel, for TOP and for WORST; the prize division of each ticket; for
  Oz Lotto the supplementary match counts; the envelope's results version and digest and where it was computed.
- **To be read rightly:** division 0 means "no prize" only for a ticket that was scored. A forecast with no score
  is not a loss; it is pending (target N+1) or a fault.
- **Out:** the time a line was written.

### 2.6 The two OV-1 series (`.../{GAME}/ov1/exploratory.jsonl` and `prevailing.jsonl`)

- **In, whole, as supplied:** the headers; for each draw the cohort and each member's reason; every main number's
  weight and X; whether the factor is one; the six log-factors and their running sums; the exact variance pair; Z,
  which can be undefined; the lower bound as text; whether it crossed; the audit.
- **Kept exact:** the large integers and the bound are stored as the text supplied, never turned into ordinary
  floating-point numbers.
- **To be read rightly:** the exploratory series covers the draws with a scored pair; the prevailing series has its
  own start and can be blocked. A file with a header alone can be legitimate. A block is a finding to report, never a
  series completed through N. Neither series is any one variant's performance.

### 2.7 The reports (`.../{GAME}/reports/`)

- **In (option H1, subject to the count): every validated, current ranking CSV at each endpoint the tree retains,
  every column, with the coverage shown.** For a draw D there are three:

  | CSV | One row | Powerball columns | Oz Lotto columns |
  |---|---|---|---|
  | `rank_{GAME}_dNNNNN.csv` | a track (one method's TOP or WORST) | 615 | 466 |
  | `rank_{GAME}_dNNNNN_methods.csv` | a method (its whole ranking) | 216 | 122 |
  | `rank_{GAME}_dNNNNN_hit_rates.csv` | a track and an event (14 or 11 events) | 32 | 32 |

- **How they are read:**
  - by their actual headings, never by position: the track CSV's physical column order differs from the logical
    order (first at Powerball column 38 and Oz Lotto column 34);
  - a "-" is read by its column's own meaning (no tags, no missing reasons, an undefined number);
  - leading zeros in `last_ten`, the bounds and the infinite ends are kept as written;
  - track rows and whole-method rows mean different things and are never joined naively;
  - a track with no scores can still have hit-rate rows;
  - a report's "missing" (counted from the first due draw, retirement included) is a different thing from a hole
    in storage. Both meanings are kept.
- **In, for coverage:** `REPORT_INVENTORY.json` (held, pending, reported-to, complete, the formats enabled), checked
  against the files actually there, and each report's currency status from `made_times.csv` (the status only, not
  its times). A file found on disk is not assumed current.
- **In, as the dictionary:** each CSV's column guide, where the tree has it.
- **What H1 does not promise:** a ranking at every draw. Endpoints accumulate as reports are run (`LAST` adds each
  new draw, `DRAW n` adds a named one, `ALL` adds every one). A draw with no retained report is shown as
  unavailable. It is never filled from a later ranking, and the loader never runs the reports.
- **Out:**
  - **the workbooks and the text reports.** Most of what they show is in the CSVs, but not all. **Workbook-only
    figures the owner could not query as imported values:** the per-draw running excess hits (for example
    `powerball_above_luck_so_far`), the gains, and the mid-ranks shown in a workbook's draw detail. If one is later
    worked out by a query, it is labelled as newly derived, not as the report's figure;
  - the "At a glance" sheet's two counts (tested measures at +2 or beyond, and at -2 or beyond): a view can make
    them from the track CSV, counting each tested measure once (lower Z bound at least 2; upper Z bound at most
    -2). There are 28 tested measures for Powerball and 21 for Oz Lotto;
  - `next/` and the `ov1/` print-outs: renderings of facts already in (the TARGET lines, including historical
    forecasts made before their results, and the two series);
  - `made_times.csv`'s times;
  - the studies' reports (E_68).

### 2.8 The records, and the build's own identity

- **Used to accept a game** (section 1): `records/JOB_LOG.jsonl` and each game's `SCIENCE_IDENTITY.json`.
- **In, as the build's identity** (requirement R16): the tree and PC; the game and its last accepted draw N; the
  results version and digest; the relevant job's ending; the engine's and the reporting part's identities and each
  variant's fingerprint; the release last applied, as context; the facility's own definition and loader versions;
  the time of the build, as bookkeeping only.
- **Out:** the job log's other lines; the rest of `records/INSTALLED.json`.

## 3. The choices for the owner (with the recommendations)

Three of v0.1's five questions are already settled: dates and write-times are out (he accepts); the source is the
prevailing tree; and "as at" means the present versions' history. What remains:

1. **Accept the in and out list of section 2 as R-052's coverage?** **Yes (recommended).** It lets him drill from a
   ranking to a ticket to every number, including numbers never picked.
2. **Ranking history: H1** (every validated, current ranking CSV at the retained endpoints, every column)?
   **H1 (recommended), subject to the count.** H2 keeps only the latest draw's; H3 keeps chosen columns only, which
   means choosing measures before any study has asked.
3. **Lists with no installed software: named and counted apart, outside the analysis?** **Yes (recommended).**
4. **Two exclusions to accept knowingly:**
   - Oz Lotto's raw supplementary numbers are out (the recorded match counts and divisions are in). **Yes
     (recommended):** they are reserved to the evaluator.
   - The workbook-only figures of 2.7 are not imported. **Yes (recommended) for the first build;** if a study needs
     one, it is named then.

## 4. Size ceilings (arithmetic, unchanged from v0.1; not measurements)

For 106 variants, Powerball draws 1144 to 1596 and Oz Lotto 1474 to 1713, minima and retirement ignored
(`size_ceilings.py`):

| What | Powerball | Oz Lotto |
|---|---|---|
| Draws with results | 453 | 240 |
| TARGET lines | 48,124 | 25,546 |
| Number entries (55 or 47 a forecast) | 2.65 million | 1.20 million |
| SCORE lines | 48,018 | 25,440 |
| OV-1 lines (two series) | 906 | 480 |
| H1 track rows, if every draw were retained | 96,036 | 50,880 |
| H1 method rows, if every draw were retained | 48,018 | 25,440 |
| H1 hit-rate rows, if every draw were retained | 1.34 million | 0.56 million |

The column counts are widths, not numbers of independent tests. They decide no model question by themselves.

## 5. After the owner's choice

The counting step, on his GO: a small read-only count by status, endpoint and report kind in one tree, so that H1
is confirmed or revisited on real numbers before design. It is a count, not a second loader. The roadmap in the
living notes (`exchange/R052_Results_Database_Notes.md`, section 0.9) has the stages after that.

## 6. Differences from what the owner decided or was shown before (one line each)

- His draft keyed predictions by draw, variant and TOP or WORST; the list also keeps every number's score and place.
- Oz Lotto's raw supplementary numbers are out; v0.1, which he was shown, had them in.
- Workbook-only figures are named as not imported; v0.1 called the workbooks plain duplicates.
- H1 is every retained endpoint, with gaps shown; it is not a promise of a ranking at every draw.
- The source is the prevailing tree under its lock (his direction), not v0.1's backup ZIP.
- A game is accepted by three checks, among them that it positively finished; v0.1 had two.
- Lists with no installed software are named and counted apart.
- Dates and write-times are out (he accepts); the before-or-after flag is kept, as bookkeeping only.

## 7. What changed from v0.1 (for the reviewer)

- **Section 1:** the prevailing tree and the three acceptance checks replace the backup ZIP (the owner's direction;
  F05, F06; the position's section 4).
- **F09:** Oz Lotto's raw supplementary labels out; the main order labelled as assumed; the holdout wording.
- **F10:** no status field; the first target in the forecast header only; the identity's actual fields; the content
  digest's place; frozen place against mid-rank; the flag as bookkeeping; the PC sometimes unknown; division 0;
  actual fingerprints, not the release's name; the roster for reconciling.
- **F11:** the OV-1 series whole and exact, with headers, the nullable Z, the text values, and how a block or a
  header-only file is read.
- **F12:** H1's wording; coverage from the inventory, the files and the currency status; the workbook-only
  figures; `next/` covering historical forecasts.
- **F13:** physical headings, never positions; widths are not tests; the two "At a glance" counts defined.
- v0.1's questions 3 and 5 are settled and removed; its section on a counting script is shortened to section 5.

END.
