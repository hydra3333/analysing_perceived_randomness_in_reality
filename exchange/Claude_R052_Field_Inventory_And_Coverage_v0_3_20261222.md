# R-052 coverage v0.3: what the database would hold, what it would not, and what can be derived

The Claude web chat, 22 December 2026, 20:30. Written on Fable 5.2. For the reviewer's focused review, then the
project owner's inspection and choices before any design (his decision 3 of entry 1347). **Everything here is
provisional until he chooses.** Not a data model. Nothing is built, counted, installed or run.

**This is the one list.** It replaces v0.2 (`exchange/Claude_R052_Field_Inventory_And_Coverage_v0_2_20261222.md`), which
stays as history. It takes in the reviewer's findings F01 to F11 and gaps G01 to G11
(`exchange/ChatGPT_R052_Inventory_v0_2_And_Roadmap_Review_20261222.md`, `861852fa`, and its relay of 22 December) and
the owner's directions of that evening: guard against unintended narrowing; "i can imagine research probing to see
if supps have any patterns"; "the per-variant stats stuff including measures and rankings etc is important to me
for future research avenues"; and the in-memory trial (the roadmap, notes section 0.9).

**Basis.** A static reading of `a_p_r_i_r_DEV` at `d59029c4` (each fact names its file), the ratified RAT-80 paper
(`doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md`), and the two committed scripts in
`exchange/CLAUDE_WEB_TOOLS/r052/`. No data file was read. Nothing new was executed.

## 0. How to read this list

- **IN:** loaded as the tree stores it, exactly.
- **VIEW:** not stored anywhere as a value, but worked out from what is IN by a short, named calculation that is
  supplied with the facility. A view's figures are labelled as derived, never as the reports' own.
- **CHOICE:** the owner's to decide. Each has a recommendation.
- **OUT:** not loaded. Each says why, what is forgone, and whether it is **deferred** (it can be added later) or
  barred by a standing rule. Nothing is left out merely because no use for it is known today.

## 1. In one page: what the owner would have

- **Every accepted draw** of each game, by draw number: the main numbers in their published order, Powerball's
  Powerball, and (choice 4a) Oz Lotto's three supplementary numbers.
- **Every variant:** what it is, its version, where its history begins and ends in each game.
- **Every forecast ever made by the present versions:** every number's score and place in the ranking, both
  tickets (TOP and WORST), whether it was made before its result was on file, and where it was computed.
- **Every outcome:** each ticket's matches in each barrel and its prize division, draw by draw.
- **Every reviewed statistic of the ranking reports, for every track and every method, at every draw whose report the
  tree holds:** hits against luck, each measure's observed and expected values, tail probabilities with their
  bounds, Z bounds, ranks, tags, hit rates, division wins, coverage and missing draws. Section 4 maps this in full.
- **Both OV-1 series,** whole and exact.
- **A truthful account of coverage:** what exists, what is absent and why, and which evidence a database was
  built from.

**The chain he can follow:** from a ranking at draw D, to the track's draws, to a ticket, to every number of the
forecast including numbers never picked, to the draw's numbers; and back.

## 2. The list, by source

### 2.1 The game (`src/methods/_common/GAME_DEFINITIONS.json`)

- **IN:** game; profile version (an identifier only, whatever its historic name); era; first draw (Powerball 1144,
  Oz Lotto 1474); each barrel's id, lowest and highest number and how many are drawn; **the configured count of
  supplementary numbers (Powerball 0, Oz Lotto 3)**. The two Powerball barrels stay separate.
- **VIEW:** luck's expectation of hits a draw for each barrel (for example 7 x 7 / N for the main barrel, 1 in 20 for
  the Powerball), from the facts above. The views of section 3 need it.
- **OUT, barred by the standing rule that the draw number is the only time axis:** the first date, the nominal
  draw time, the time zone, the closing time. Forgone: looking up a draw's calendar date in the database. The
  results file still has it.
- **OUT by the owner's decision:** the old holdout configuration and everything of Mode H. Ordinary draws of the
  present system that lie in the old holdout range are IN.
- **OUT:** the results website's page details (the updater's own; no research content).

### 2.2 The accepted results (`source_data/{GAME}_results_master.csv` and its ledger)

- **IN:** the draw number; the seven main numbers in their published order, labelled as the operator's drawn order
  assumed by the owner's decision (recorded order is not verified physical order); Powerball's Powerball number.
- **CHOICE 4a: Oz Lotto's three supplementary numbers, in recorded order, kept apart from the seven mains.**
  **Recommended: IN, by the owner's express decision** (section 7 has the wording). The facts:
  - the accepted results file already holds them (R2 section 2.5);
  - the evaluator uses them to count matches and settle the division (MRD-03);
  - the ratified workbook already shows all three, in recorded order, with matches highlighted (RAT-80, entry 438;
    `reporting/workbook.py`, `actual_numbers`);
  - none of those by itself authorises studying them for patterns in a database. That is the extension asked for.
  **If OUT, forgone:** which number matched a supplementary; any study of the supplementary numbers themselves; a
  fresh check of any ticket's division. The recorded match counts and divisions would still be IN (2.5).
  **Unchanged either way:** no method, view, fit, seed, digest, tie decision or readout ever sees a supplementary
  number, and nothing found by studying them feeds back into a forecast (C7).
- **IN:** the identity of the results a build used: the ledger's last line (version, action, master SHA-256, first
  and last draw, count).
- **IN (new in v0.3; small): the same fields of every earlier ledger line,** without its times. Each forecast and
  score names the results version it was made from; the ledger's lines are what make a version number mean
  something (which draws the results held then).
- **OUT, barred as above:** the Date column, and the ledger's time column.
- **OUT, deferred:** the ledger's other bookkeeping columns (files fetched, tool).

### 2.3 The variants

- **IN, from each `VARIANT.json`:** family, variant, title, description, games, minimum earlier draws for each game,
  observation view. Which games a variant supports comes from this declaration.
- **IN, from the lists' headers:** each header's format and identity (for validation); the variant's actual
  fingerprint (both headers); the first target (the forecast header alone).
- **IN, from each game's `SCIENCE_IDENTITY.json`:** for each variant its first target, the draw it is counted from,
  the draw it is retired from and why, its last target and last scored draw, and the files' identities; and
  **whether the prevailing OV-1 series is blocked, with the reason** (2.6).
- **IN, from the small files beside a method:** `I_AM_RETIRED` (for each game, the retirement draw) and
  `IN_PLACE_SINCE` (**the fingerprint it was written for**, and for each game the establishment draw).
- **Four different draws, kept apart:**
  - E, the establishment draw (`IN_PLACE_SINCE`): the last draw the tree held when this version was first used;
  - E+1, the draw from which the variant counts in the prevailing OV-1 series;
  - F, the first due target: the game's first draw plus the variant's minimum earlier draws;
  - R, the retirement draw: no forecast is due for R or any later draw.
- **IN, for reconciling: the roster that applies in the tree.**
  - In a QA or a PROD: the installed record (what the tree is authorised to hold) and the software found.
  - In DEV: the declarations and the software found. DEV has no installed record to answer to
    (`src/research_command.py`, `installed_refusal`), and none is required to build there.
  - Told apart, never silently skipped: a declaration that cannot be read or is refused; a list whose software is
    absent; a list that is foreign to the tree.
- **IN, once, as context:** the release last applied, where the tree records one. It does not identify a variant's
  software: a tree can hold versions held back from a release, so the actual fingerprints do.
- **OUT (no such thing is stored):** a "status" of supported or held.
- **OUT, deferred:** packaging files (`I_AM_INSTALLABLE`, the file and helper lists).
- **OUT, pointed to:** the manual's Appendix B and the method specifications (documents, not records).
- **CHOICE 3: lists with no installed software.** Recommended: named and counted apart, not loaded. Forgone: their
  forecasts and scores cannot be queried. Deferred, not rejected: the count (stage 2) will show whether any exist;
  the alternative is to load them marked as such and kept out of every ordinary comparison. A missing list for an
  installed variant that owes records is a fault, never an exclusion.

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
- **VIEW:** a number's mid-rank among tied scores (a different quantity from its frozen place).
- **OUT, barred as above:** the time a line was written.
- **Not stored anywhere, so never in:** a probability vector. Nothing is made up in its place.

### 2.5 Scores (the sibling `scores.jsonl`)

One header, then one SCORE line for each scored FORECAST. A NO_FORECAST is never scored.

- **IN:** target; the forecast's content digest; the numbers drawn in each barrel as scoring recorded them (main
  numbers sorted); matches for each barrel, for TOP and for WORST; each ticket's prize division; for Oz Lotto each
  ticket's supplementary match count; the envelope's results version and digest and where it was computed.
- **VIEW:** D, a method's TOP hits less its WORST hits at a draw; wins by division for each track; and, if choice 4a
  is yes, exactly which forecast numbers matched which supplementary numbers.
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
- **IN:** whether the prevailing series is blocked, and the reason, from `SCIENCE_IDENTITY.json`. If a game is not
  accepted for loading, the reason still appears in the load report.
- **To be read rightly:** the exploratory series covers the draws with a scored pair; the prevailing series has its
  own start. A file with a header alone can be legitimate; that differs from an incomplete series. A block is a
  finding, never a series completed through N. Neither series is any one variant's performance.

### 2.7 The ranking reports (`.../{GAME}/reports/`)

- **IN (option H1, subject to the count): every column of every validated, current ranking CSV at each endpoint the
  tree holds.** At a draw D there can be three:

  | CSV | One row | Powerball columns | Oz Lotto columns |
  |---|---|---|---|
  | `rank_{GAME}_dNNNNN.csv` | a track (one method's TOP or WORST) | 615 | 466 |
  | `rank_{GAME}_dNNNNN_methods.csv` | a method (its whole ranking) | 216 | 122 |
  | `rank_{GAME}_dNNNNN_hit_rates.csv` | a track and an event (14 or 11 events) | 32 | 32 |

  Each is the report through draw D: its figures use the scored draws through D and nothing later. Section 4 says
  what the columns are. Section 5 says how much history that gives, and how to have all of it.
- **How they are read:** by their actual headings, never by position (the track CSV's physical order differs from
  the logical order, first at Powerball column 38 and Oz Lotto column 34); a "-" by its own column's meaning;
  signs, undefined values, infinite ends and leading zeros (as in `last_ten`) kept as written; numbers compared as
  numbers, not as text; track rows and whole-method rows never joined naively; a track with no scores can still
  have hit-rate rows.
- **IN, as the account of coverage,** by endpoint and by kind of file: held and current; pending; stale; missing;
  switched off now; not applicable. From `REPORT_INVENTORY.json` (`held`, `pending`, `reported_to`, `complete`,
  `workbooks_asked`, and what the reports were made from), from the files actually there, and from each report's
  currency status in `made_times.csv` (the status only; it corroborates and does not certify).
- **IN, as context only:** the report settings in force now (which formats are switched on). The inventory holds no
  such field; they come from the tree's effective report settings. Settings now are not evidence of what was made
  earlier, and no earlier settings are invented. An endpoint that is held need not have all three CSVs.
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

- **IN, as the build's identity:** the tree and PC; the game and its last accepted draw N; **the four markers the
  opening message compares** (the accepted results' version and digest; the science identity; the report inventory;
  the facility's own definition and loader versions); the engine's and the reporting part's identities and each
  variant's fingerprint; the job that last covered the game, its ending and any problem it recorded for that game;
  the release last applied, as context.
- **IN, as queryable coverage (R18):** for every variant and target, what was expected and what was found, with the
  kind of each exception (not yet due; retired; a recorded NO_FORECAST and its reason; pending at N+1; a hole; a
  contradiction), and the report coverage of 2.7. "Not loaded" and "not checked" are different words.
- **IN, for tracing (R17):** every loaded fact can be traced to its source file and record by its keys (game,
  family, variant, target, and the digests where there are any). Line numbers are given for faults.
- **Optional administration, not decided:** the time of the build, as sortable text if kept.
- **OUT, deferred:** the job log's other content (each method's run times, what was rebuilt and why, warnings).
  Forgone: a history of how long each method takes. It is operational, not research; it can be added if wanted.
- **OUT, deferred:** the rest of `records/INSTALLED.json` (install bookkeeping).

## 3. The workbook, sheet by sheet: nothing is lost by not reading the spreadsheet, except where shown

The workbook is not read (choice 4b). Each sheet's content is classed: **(a)** IN directly from another source;
**(b)** a VIEW from what is IN; **(c)** would need the reviewed reporting calculation itself; **(d)** unavailable under
this coverage; **(e)** presentation only.

- **Rankings, Methods, Hit rates:** (a). They are the three CSVs.
- **At a glance:** its columns are copied from Rankings, (a). Its two counts (tested measures standing 2 or more
  above luck, and below) are (b): each tested measure counted once by its conservative Z bound (lower bound at
  least 2; upper bound at most -2), from the track CSV. 28 tested measures for Powerball, 21 for Oz Lotto.
- **Draw detail (tracks), one row for each scored draw of each track** (`reporting/draw_detail.py`):
  - draw, track, made before or after, main hits, Powerball hit or supplementary matches, division: (a), from the
    forecast and score lines;
  - main hits above luck so far, and Powerball hits above luck so far (the two running totals): (b);
  - the block of 50 draws: (b).
- **Draw detail (methods), one row for each scored draw of each method:**
  - D, TOP's hits less WORST's: (b);
  - the mean frozen place of the numbers drawn, for each barrel: (b), from the stored ranking;
  - the mean mid-rank of the numbers drawn, for each barrel: (b), from the stored scores and their ties;
  - **MR10's and MR10.BOTTOM's gain at the draw, and luck's expectation of each "from the method's own ties": (c).**
    The reviewed reporting code works these four figures out for every scored draw at every report run
    (`reporting/method_table.py`, `barrel_draw`), to make the methods table's totals. Only the workbook writes them
    out draw by draw (RAT-92 decided "no CSV of them"). **Choice 5 is about them.** Their totals through each
    endpoint are IN, in the methods CSV (MR10 and MR10.BOTTOM: observed and expected a draw, excess,
    probabilities, Z).
- **The Numbers sheet (RAT-80):** the actual numbers, each method's two tickets, the matches, the division, the
  next forecast and the statuses are all (a) or (b), **provided choice 4a is yes**. If 4a is no, the three
  supplementary numbers and which number matched one are (d).
- **Fair reference:** the yardsticks and the counts of tests are (a), in the CSVs' own columns; each measure's
  expected value is (a), beside its observed value. The explanatory words are (e), pointed to.
- **Legends:** every column's meaning is (a), in the column guides. Guidance on reading the reports is pointed to
  (the manual, section 3).
- **Colours, shading, frozen panes, filters:** (e).

A view is a named definition that is supplied and checked against the workbook's own figures when it is built. It
is not a promise that every conceivable figure has a ready query.

## 4. Per-variant statistics, measures and rankings: where each comes from

The owner: "the per-variant stats stuff including measures and rankings etc is important to me for future research
avenues." The database is to serve research on the methods **and** on the measures and rankings that judge them
(for example: which measures, if any, pick out methods that later do better or worse; whether rankings persist,
reverse or wander; whether agreement between measures tells more).

**Kinds of figure:** REPORT, a reviewed report value, through an endpoint D, as the CSV has it; FACT, an underlying
stored fact for one draw; VIEW, derived as in section 0; NEW, would need a new calculation, which this list does not
supply.

| What he may want | Where it comes from | Kind |
|---|---|---|
| A variant's TOP and WORST performance, apart | The track CSV: one row for each | REPORT |
| Whole-ranking (method) statistics | The methods CSV: MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11 | REPORT |
| Performance draw by draw | Score lines: matches and division for each ticket | FACT |
| Cumulative performance at every draw | The CSVs at every endpoint held (section 5) | REPORT |
| Rankings, and how they change | Each measure's `rank` column, at every endpoint held | REPORT |
| Every measure and its parts | 28 tested measures a track (Powerball), 21 (Oz Lotto): parts below | REPORT |
| Observed and expected values | Each measure's `observed` and `expected` | REPORT |
| Counts, rates, denominators, sample sizes | `scored`, `expected_targets`, hits, rates a draw, `low_n` | REPORT |
| Probabilities, log-probabilities, bounds | `P_up` and `P_lo`, low and high, and their logs | REPORT |
| Z values and their bounds | `Z_low`, `Z_high`; excess and deficit sigma bounds | REPORT |
| Direction, tags, interpretation | Each tail apart; signed Z; `tags`, `grid_tag`; the column guides | REPORT |
| Hit rates and their statistics | The hit-rates CSV: successes, rate, fair rate, interval, Z, power | REPORT |
| Division results and cumulative wins | `divisions`, `prizes`, `prize_luck`, MR0's wins by division | REPORT, FACT |
| Main, Powerball and supplementary matches | Score lines; with 4a, which numbers matched | FACT, VIEW |
| Before-result and after-result | The flag on each forecast; `made_before`, `made_after` | FACT, REPORT |
| Coverage, missingness, retirement | `scored` range, `missing`, `missing_reasons`, `retired_from` | REPORT |
| Comparability across variants | Common scored draws of the variants compared | VIEW |
| Fair-reference values | `main_luck`, `pb_luck`, `fair_rate`, each `expected`; the yardsticks | REPORT |
| Number-level evidence | Every number's score and frozen place at every target | FACT |
| How number, track and method levels relate | The chain of section 1, by shared keys | VIEW |
| A measure at a draw the tree holds no report for | Section 5's options | REPORT, once made |
| MR10 gains and their luck, draw by draw | Choice 5 | REPORT, or not held |
| A new measure of his own | His own query or study | NEW |

**The parts of a measure in the track CSV** (from the committed column list): observed; expected; how its tails
are known (`kind`: exact, or a bracket); the upper
tail probability with its low and high bounds and their logarithms; the same for the lower tail; excess and deficit
sigma bounds; the Z bounds; and for each ranked form of the measure (raw, rate or Z) its rank and tags. MR1 adds
bits; MR8 adds its run's first and last draws; MR17.EQ its two parts. The methods CSV adds, for MR11, how often TOP
won, WORST won and they tied.

**So nothing of the per-variant statistics that the reports hold is left out.** How far back they reach depends on
section 5.

## 5. How much ranking history: three populations, and how to have all of it

1. **What the tree holds now.** A ranking report exists for the endpoints the tree has kept. The count (stage 2)
   will say which.
2. **What the reviewed reporting software can make.** A ranking report for every scored draw. `Run_Reports.bat ALL`
   makes them, from the stored forecasts and scores; it calculates no forecast or score. Once ALL has run in a
   tree, every later run keeps the coverage complete (`reporting/report_job.py`; the inventory's `complete`).
3. **What the owner may wish to study.** For research on the measures themselves, the natural wish is every measure
   at every draw: population 2.

**If the count shows gaps, the options are:**
- **C-1 (recommended if there are gaps): the owner runs `Run_Reports.bat ALL` once in that tree,** on his own GO, as
  an ordinary command. It costs time and disk (a full rebuild in DEV wrote about 13,000 Powerball report files of
  all kinds and 5,200 for Oz Lotto, entry 888). Coverage then stays complete by itself. No new software.
- **C-2: the loader asks the reviewed reporting code for the missing endpoints,** without files on disk. A design
  option for stage 3; it ties the loader to the reporting part's inner functions.
- **C-3: accept the gaps,** shown as unavailable.

The loader itself never runs the reports and never fills a gap from a later ranking. Nothing here authorises a run.

## 6. Where a build reads from, and when a game is accepted

- **The prevailing tree** (DEV, QA or either PROD), read-only, under the tree's existing lock for the whole load.
- **A game's science is accepted when:**
  - its accepted results agree with its ledger;
  - its `SCIENCE_IDENTITY.json` exists and agrees with the files, the software and the roster (2.3);
  - the latest job that covered it shows a clear finished ending for that game. An absent, unclear or stopped
    ending does not pass.
- **A reporting failure is not a failure of the science (proposed; a narrow change to the position v0.4).** A
  research job can finish a game's science, write its identity, and then record "the reports were not made"
  (`research_job.py`, `start_the_reporting_part`). `Run_Reports.bat` later repairs the reports, but writes nothing to
  the job log. Under v0.4's rule ("no failure recorded for it") that game would stay unloadable until another
  research job ran. **Proposed:** such an entry does not stop the science being loaded; the reports are judged
  separately, from the report inventory and the files (2.7). A recorded method failure is likewise shown, not hidden:
  as a NO_FORECAST with its reason, or as a hole, which rejects the build.
- **These source checks do not replace the checks during and after loading** (expected keys both ways, duplicates,
  retirement bounds, pending N+1, digests). A build that fails never replaces the last good one.

## 7. The owner's choices (each with the recommendation)

**Already decided, and not asked again:** the prevailing tree as the source; dates and write-times out; "as at" a
draw means the present versions' history (entry 1347); Mode H out. **Not decided by anything here:** one database a
game, the layout of the `DB` folder, how a database is built, and every name.

1. **The list of section 2, with section 3's classes, as the coverage to design for?** **Yes (recommended).**
2. **Ranking history: H1,** every column of every validated, current ranking CSV at each endpoint held, with C-1 to
   complete the history if the count shows gaps? **Yes (recommended), subject to the count.** H2 would keep only
   the latest endpoint and H3 chosen columns; either would cut off research on the measures themselves.
3. **Lists with no installed software: named and counted apart, not loaded?** **Yes (recommended) for the first
   build,** to be looked at again once the count shows whether any exist.
4. **4a. Oz Lotto's three supplementary numbers IN, with their use extended?** **Yes (recommended).** The proposed
   wording of the decision: *keep the configured count and, for every accepted Oz Lotto draw, the three
   supplementary numbers in recorded order, apart from the seven mains; permit looking at them, prize
   investigation, and exploratory study of them and of their relation to other recorded outcomes; keep them out of
   every forecasting method, view, fit, seed, digest, tie decision and readout, with no feedback into forecasts
   through a study or the database; any change to that is a separate scientific decision.* This extends MRD-03's
   evaluator-only use, and is recorded as a new decision, not as something already authorised. Lesser alternatives:
   looking and ticket checking only; or match counts and divisions only (v0.2's position).
5. **4b. The workbook is not read; the views of section 3 are supplied?** **Yes (recommended).**
6. **5. MR10's and MR10.BOTTOM's gain and luck, draw by draw (section 3, class (c)): wanted as reviewed values?**
   **Yes (recommended). The recommended means, M-1: the loader calls the reporting part's own reviewed code** for
   each scored draw's figures and puts them straight into the database. The code is used, not copied, so nothing
   is duplicated and the figures are the workbook's own by construction. The same call gives every row of both
   Draw detail sheets, so their other columns (the running totals above luck, the mean mid-rank, the mean frozen
   place, D) can come as reviewed values as well, in place of section 3's views for them. The alternatives:
   - M-1b, the same call written first to a CSV in the database's area and loaded from there (the owner's
     thought): one more file, and a figure that can be looked at before it is loaded;
   - M-2, read the Draw detail sheets of the latest workbook: needs a spreadsheet reader the trees do not have,
     and a workbook that is present and current;
   - M-3, have the reports write those sheets as CSVs too: a change to the reporting part that reverses RAT-92's
     decision and makes every report again once;
   - M-4, work the figures out afresh in the loader or in SQL: the calculation would then exist twice. Not
     recommended.
   If no: the totals through each endpoint are still IN, and the draw-by-draw figures are not held.
7. **A reporting failure does not stop a game's science being loaded (section 6)?** **Yes (recommended).**

## 8. Sizes

Unchanged from v0.2's section 4: arithmetic ceilings for 106 variants (`size_ceilings.py`), not measurements. With
complete history (C-1), the ranking CSVs are the largest part: up to about 96,000 track rows and 1.3 million hit-rate
rows for Powerball. Column counts are widths, not numbers of independent tests. The count and the trial measure.

## 9. Differences from what the owner decided or was shown before (one line each)

- Oz Lotto's three supplementary numbers are proposed IN with an extended use; v0.2 had them out, v0.1 in.
- That extension goes beyond MRD-03 (evaluator only) and RAT-80 (display), and needs his express decision.
- The configured supplementary count is restored; v0.2 dropped it without saying so.
- Every ledger line's version, action, digest and draws are proposed IN (no times); v0.2 kept the last line only.
- The start file's fingerprint and the prevailing series' block reason are explicitly IN.
- The roster is taken from the installed record in QA and PROD, and from the declarations in DEV.
- The workbook is classed sheet by sheet; v0.2 named three figures and called the rest duplicates.
- Views (derived, labelled) are part of what is supplied; v0.2 left derivations to chance.
- MR10's draw-by-draw gains and luck are a new choice (5): reviewed values written out nowhere but the workbook.
- For them the loader would call the reporting part's reviewed code (M-1): the facility then depends on it.
- H1 is paired with a way to complete the history (`Run_Reports.bat ALL`, his GO); v0.2 only showed the gaps.
- The studies' reports are deferred, no longer excluded for a reason that has gone.
- A reporting failure no longer blocks loading a game's science: a narrow change to the position v0.4.
- The job's ending must be clearly "finished"; v0.2 asked only that it not be STOPPED.
- Lists with no installed software: still apart, but named as deferred, with the alternative stated.
- The build's time is optional administration, not a decided field.

## 10. What changed from v0.2 (for the reviewer)

- **F01, F02, G01:** 2.2's choice 4a and section 7 item 4, with the reviewer's wording. **F03, G02:** the count
  restored; ledger version and digest; the profile version as an identifier.
- **F04, G03, G04:** the roster in DEV and in QA or PROD; refused declarations told apart; header identities; the
  `IN_PLACE_SINCE` fingerprint; the four draws E, E+1, F and R.
- **F05, G05:** the block reason IN and in diagnostics; one weight a number and one X a draw; cohort reasons where
  applicable; exact text; empty against incomplete.
- **F06, G06, G07:** no enabled-formats field claimed; settings now against what was made; LAST, DRAW and ALL as the
  code has them; coverage by endpoint and kind; an endpoint without all three CSVs.
- **F07, G08:** section 3, sheet by sheet, classes (a) to (e); choice 5.
- **F08:** numeric comparison; the conservative Z bound; views checked against the workbook when built.
- **F09, G09:** 2.8 (the four markers, queryable coverage, tracing, limited job evidence, optional build time);
  section 6 (a clear finished ending; in-load and post-load checks kept).
- **F10, G10:** section 6's proposal and section 7 item 7. **F11, G11:** section 7's opening, and 4a apart from 4b.
- **The owner's emphasis on per-variant statistics:** sections 4 and 5.
- **Claude's own additions,** for the reviewer's scrutiny: every ledger line (2.2); luck's expectation as a view
  (2.1); the studies deferred for a new reason (2.7); the job log's timings named as deferred (2.8); C-2 (section 5).

END.
