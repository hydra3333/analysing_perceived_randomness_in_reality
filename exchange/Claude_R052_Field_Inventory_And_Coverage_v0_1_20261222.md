# R-052 field inventory and coverage: what is in and what is excluded (v0.1)

The Claude web chat, 22 December 2026. For the reviewer's check, then the owner's informed choice before any design
(his answer 3, entry 1347). Not a data model, and nothing here is built, installed or run. The options for
historical rankings are named H1 to H3 (renamed from R1 to R3 on 22 December, entry 1350, so that R stays
for requirements).

**Basis.** A static reading of the living system's code at `d59029c4` (the last commit that changed
`a_p_r_i_r_DEV/src`), and one executed script, `exchange/CLAUDE_WEB_TOOLS/r052/report_columns.py`, whose printed output
is `exchange/CLAUDE_WEB_TOOLS/r052/report_columns_output_20261222.txt`: it lists the three ranking CSVs' columns from
the reviewed reporting code. No data file was read and no tree was touched. Every count below is an arithmetic
ceiling, not a measurement; the counting script (section 5) measures.

**What is already decided (entry 1347):** R-052's aim and objectives (notes section 0.1); "as at" means the present
method versions' history through an earlier draw D; coverage is the draw-level evidence plus the report figures
available, with this list of what is in and what is excluded; "three" keeps both meanings. Mode H is excluded.

## 1. The source of one build

- **One after-job backup ZIP of one named PROD tree**, read from the ZIP (extracted to a working folder), never
  from a live tree, so that nothing is read while a job runs. The 3900X PROD is proposed as the normal source, so the
  source never switches silently between PCs. Two trees are never mixed.
- **What the ZIP holds** (`src/research/backup.py`): the whole tree less its `.venv`, its lock file and Python's cache
  folders. So it holds the accepted results, every method's lists, both OV-1 series, the reports (made at the end of
  each game's work, before the backup), the records, and the software with its small files. The studies (E_68) run
  after the backup, so the ZIP does not hold their latest output.
- **A game is accepted for loading only if:**
  - the job log's last line for that game shows it ended clean (`records/JOB_LOG.jsonl`); and
  - the game's `SCIENCE_IDENTITY.json` exists and agrees with the files. The job writes it only when the game's
    scientific work has finished, and removes it when the work begins. The comparison is the one the reporting part
    already makes before any report (`reporting/report_inputs.py`), reused read-only and not rewritten.
  - Otherwise that game is not loaded, and the load report says why.

## 2. The inventory, record by record

Each item is marked **in** or **out**, with the reason for every "out".

### 2.1 The game (`src/methods/_common/GAME_DEFINITIONS.json`)

- **In:** game, profile version, era, first draw (Powerball 1144, Oz Lotto 1474), each barrel's id, lowest and highest
  number and how many are drawn, and the count of raw supplementary numbers.
- **Out:**
  - the first date, nominal draw time, time zone and closing time: calendar facts, and the draw number is the only
    time axis;
  - the holdout draws: Mode H's;
  - the results website's page details: the updater's, not evidence.

### 2.2 The accepted results (`source_data/{GAME}_results_master.csv` and its ledger)

- **In:**
  - the draw number;
  - the seven main numbers in their published order (scoring sorts its own copy);
  - the Powerball, or Oz Lotto's three supplementary numbers (which scoring uses for prize divisions only).
- **Out: the Date column.** It is never a time axis, and leaving it out removes the temptation.
- **The ledger:** only its last line's version, master SHA-256, first and last draw and draw count are in, to name
  the results the build used. Every score's envelope names the results version it was made from. **Out:** the earlier
  ledger lines and the other columns (times, files fetched, tool), which are the updater's bookkeeping.

### 2.3 The variants

- **`VARIANT.json`, in:** family, variant, title, description, games, minimum earlier draws for each game, and
  observation view.
- **`VARIANT.json`, out:** the file and helper lists, which are packaging.
- **From each list's header, in:** the variant's fingerprint and first target.
- **The small files beside a method:**
  - `I_AM_RETIRED` is in: for each game, the retirement draw R, which is excluded, along with every draw after it;
  - `IN_PLACE_SINCE` is in: the fingerprint and, for each game, the establishment draw, which governs the prevailing
    OV-1 series and not where a variant's history begins;
  - `I_AM_INSTALLABLE` is out: DEV's packaging.
- **Out:** the manual's Appendix B and the specifications. They are documents; the title and description name each
  variant, and the dictionary points to the documents.
- **Status from the science identity, in:** each variant's status (supported, retired, held). Lists that have no
  installed software (the identity's `not_installed`) are out of the first scope. They are counted and named in the
  load report only.

### 2.4 Forecasts (`results/research/{GAME}/variants/{family}/{variant}/forecasts.jsonl`)

One header, then one TARGET line for each target from the first target upward. Every content field is in:
- target, status (FORECAST or NO_FORECAST) and reason (INSUFFICIENT_HISTORY or METHOD_FAILED);
- the permitted-view digest and the variant fingerprint in the configuration;
- the seed, which is always empty today;
- for each barrel of a FORECAST:
  - the number range and the count selected;
  - **every number's score, in label order;**
  - **the ranking, every number in merit order;**
  - **TOP and WORST, in their recorded order** (from the one ranking);
- the content digest, by which a score names its forecast.

**Envelope, in:**
- the results version and SHA-256;
- where it was computed (role, tree folder, PC);
- **whether the target's result was already on file** (made before or after the result);
- for METHOD_FAILED, the failure's text.

**Envelope, out: the time it was written** (a clock time; the before-or-after flag carries the scientific meaning).

**Not stored anywhere, so never in:** a probability vector. The engine keeps only the fields above
(`research/forecast_engine.py`).

### 2.5 Scores (the sibling `scores.jsonl`)

- One header, then one SCORE line for each scored FORECAST. A NO_FORECAST is never scored.
- **Content, in:**
  - target and the forecast's content digest;
  - the numbers drawn in each barrel (main numbers sorted);
  - matches for each barrel, for TOP and for WORST;
  - the prize division of the TOP ticket and of the WORST ticket (0 means no prize);
  - for Oz Lotto, the supplementary matches.
- **Envelope, in:** the results version and SHA-256, and where it was computed.
- **Envelope, out:** the time.

### 2.6 The two OV-1 series (`.../{GAME}/ov1/exploratory.jsonl` and `prevailing.jsonl`)

- **In, every field** (a few hundred lines a game):
  - the draw;
  - the cohort, each member counted or with no pair, and why;
  - the weight of every main number, and X;
  - the kernel's six log-factors and running sums;
  - the variance fraction, Z, the score's lower bound, and whether it crossed;
  - the audit: forecasts counted before and after their result, and where they were computed.
- **Also in,** from the science identity: why the prevailing series stopped early, if it did.
- **Caution:** neither series is any one variant's performance, and their populations differ.

### 2.7 The reports (`.../{GAME}/reports/`)

- **The ranking CSVs of a draw D** (`rankings/dNNNNN/`), counted by the script:

  | CSV | One row | Powerball columns | Oz Lotto columns |
  |---|---|---|---|
  | `rank_{GAME}_dNNNNN.csv` | a track (one method's TOP or WORST) | 615 | 466 |
  | `rank_{GAME}_dNNNNN_methods.csv` | a method (its whole ranking) | 216 | 122 |
  | `rank_{GAME}_dNNNNN_hit_rates.csv` | a track and an event (14 or 11 events) | 32 | 32 |

  **In:** these CSVs, as found, for the draws chosen in section 3. Track rows and method rows mean different things
  and are never joined naively. A "-" means undefined, and infinite bounds are kept distinct.
- **Each CSV's column guide, in, as the data dictionary** (`rank_{GAME}_csv_columns.txt` and the methods and hit-rate
  guides): every column's meaning, made from the same definitions as the CSV.
- **`REPORT_INVENTORY.json`, in:** which draws the reports hold, whether coverage is complete, and how far they were
  brought. It is what states the report coverage.
- **Out:**
  - **the text reports and the workbooks:** presentations of the same values. The workbook is kept for the latest
    draw only. Its "At a glance" adds two counts, the tested measures at +2 or beyond and at -2 or beyond, which a
    view can make from the track CSV's Z columns (`reporting/shading.py`, `counts_at_two`), using the reporting code's
    own list of tested measures in the dictionary;
  - **`next/` and the `ov1/` print-outs:** presentations; the TARGET lines for N+1 and the series hold the facts;
  - **`made_times.csv`:** times;
  - **the studies (E_68):** run after the backup, so they are outside the first promise.

### 2.8 The records

- **`records/JOB_LOG.jsonl`:** used for acceptance (section 1). **In:** the last job's line, as the build's
  provenance: the games covered, their endings, the counts and the environment's versions. **Out:** earlier lines.
- **`SCIENCE_IDENTITY.json` (each game):** used for acceptance. **In:** each variant's status, and why the prevailing
  series stopped early.
- **`records/INSTALLED.json`:** **in:** the last release applied (one name), for tracing which software made the
  figures. **Out:** the rest (install bookkeeping).
- **Build identity, made by the loader, in:**
  - the ZIP's name and SHA-256;
  - the tree's role and PC;
  - each game's last accepted draw N and its results version and digest;
  - the job log's ending;
  - the time of the build, as bookkeeping only.

## 3. Historical scores and rankings (the owner's remark on answer 3)

- **Historical scores are already in, in full:**
  - every score line of every draw (matches and prize divisions);
  - every number's forecast score and rank at every target.

  So any question "as at an earlier draw D" on draw-level evidence is answered by keeping targets up to D: the present
  versions' history, as decided.
- **Historical rankings (the reports at earlier draws) are in the source too, for every draw its reports hold:**
  - a report for draw D uses the scored draws through D only;
  - every run makes again each held report that has gone stale (a method added, retired or changed, or the results
    corrected: `reporting/inventory.py`), so the held reports always come from the present software and science.
    That fits decision 2 exactly;
  - which draws are held depends on whether the reports were ever made for ALL draws in that tree. The counting
    script will say.

- **H1 (recommended, subject to the count):** every held draw's three CSVs, every column, as found. The reviewed
  figures at every draw, none recomputed; the largest option (section 4).
- **H2:** the latest draw's CSVs only. The smallest; earlier rankings would be worked out by hand from the scores, as
  exploratory, and could differ from the reports' own figures.
- **H3:** every held draw, chosen columns only. Smaller than H1, but it needs a choice of measures now, before any
  study has asked.

If some draws are not held and are wanted, filling them is an ordinary `Run_Reports.bat` ALL in that PROD, on the
owner's go. It is never part of the loader.

## 4. Size ceilings (arithmetic, not measurements)

For 106 variants and the draws of entry 1343 (Powerball 1144 to 1596 with 1597 next; Oz Lotto 1474 to 1713 with 1714
next), ignoring minima and retirement, worked out by `exchange/CLAUDE_WEB_TOOLS/r052/size_ceilings.py` (its
output is `size_ceilings_output_20261222.txt` beside it):

| What | Powerball | Oz Lotto |
|---|---|---|
| Draws with results | 453 | 240 |
| TARGET lines (106 x targets) | 48,124 | 25,546 |
| Number entries (55 or 47 a forecast) | 2.65 million | 1.20 million |
| SCORE lines | 48,018 | 25,440 |
| OV-1 lines (two series) | 906 | 480 |
| H1: track rows (212 a draw) x columns | 96,036 x 615 | 50,880 x 466 |
| H1: method rows (106 a draw) x columns | 48,018 x 216 | 25,440 x 122 |
| H1: hit-rate rows (212 x 14 or 11 a draw) | 1.34 million | 0.56 million |

H1's track table is the widest item. SQLite allows 2,000 columns a table by default, so 615 fit. Whether it is kept
wide or turned into rows of (draw, track, measure, value) is a data-model question.

## 5. The counting script (next, on the owner's go)

A read-only Python script that opens one backup ZIP (or its extracted copy under `D:\DELETE_ME`) and prints, for each
game, the counts of everything in section 2:
- draws;
- variants by status;
- TARGET lines by status and reason;
- SCORE lines;
- number entries;
- OV-1 lines;
- the report draws held, with the rows of each CSV kind;
- the sizes of the files.

It also checks the expected keys against the actual ones in both directions (the reviewer's hole test), so the first
load report's numbers are known before any design. It writes nothing outside its own output under `D:\DELETE_ME`.
Measuring a trial load (load time, size on disk, query times) comes after the model, not before.

## 6. Questions for the owner (with the recommendations)

1. **Accept the in and out list of section 2** as R-052's coverage, each "out" with its reason? **Yes (recommended).**
2. **Historical rankings:** H1, every held draw's three CSVs, as found, subject to the count? **H1 (recommended).**
3. **Dates and times out:** the results' Date column, and the time each line was written? **Yes (recommended);** the
   before-or-after flag carries the meaning, and the draw number stays the only time axis.
4. **Lists with no installed software out** of the first scope, counted and named in the load report? **Yes
   (recommended).**
5. **The source:** the 3900X PROD's after-job ZIP, read from the ZIP, with each game accepted by its job-log ending
   and its science identity? **Yes (recommended).**

## 7. Differences from what the owner decided or was shown before (one line each)

- His draft keyed predictions by (draw, variant, TOP or WORST); the inventory keeps every number's score and rank too,
  for the number-level questions of O2.
- His draft checked completeness by comparing inner and outer join counts; here a game is accepted by its job-log
  ending and its science identity, and the expected-key test (notes 0.3, C) finds holes.
- "The report figures available" is read as every draw the source's reports hold, not only the latest (option H1).
- Dates and times are left out, although his draft did not mention them.
- Lists with no installed software are left out of the first scope.
- The build reads a backup ZIP, never a live tree.
- The manual's Appendix B and the specifications are pointed to, not loaded.

END.
