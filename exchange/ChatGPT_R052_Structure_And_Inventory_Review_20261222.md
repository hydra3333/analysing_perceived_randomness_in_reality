# R-052 | Structure and field inventory | Reviewer discussion

22 December 2026. Notes 0.1-0.6 and inventory v0.1 at 5071de24. Source at d59029c4.
Entries 1347 and 1350. References below are relative to a_p_r_i_r_DEV/src unless otherwise stated.

**Concur on the aim and all five objectives. Revise the coverage wording before the owner's choice.**
No sixth objective, new project rule or design needed. Entry 1347 stands. This is a discussion response,
not authority to implement, run on a PC or obtain a backup.

## 1. The owner's structure

**F01. Keep the owner's Aim and O1-O5 in that order.** O1 supplies the tool, O2-O4 say what the owner
wants to learn, and O5 tells him when to trust an answer. O2 asks what pattern is worth pursuing,
O3 whether it helps later, O4 how methods compare on stated evidence. They are complementary.
The first application remains a question about three individual leaders or a useful group of three.
It requires O5 as well. No promise that three worthwhile variants exist.

Proposed O1 wording: "Enable the owner to investigate existing and unforeseen questions directly
in SQL or Python, including questions proposed by either AI, using one understandable, checked
relational account of a game's results without repeatedly assembling the source files."
Keep the owner's O2-O5 wording. Design and implementation are the means of delivering O1.

Keep Aim > Objective > Requirement > Action. Put one short test of success beside a requirement
where ambiguity matters. Mark a decision, proposed option or constraint as such where it occurs.
A requirement says what must be possible. An action says what someone will do. A technical choice
can sit beside the action it informs. No additional hierarchy or duplicated requirements document.

**F02. Proposed edits to 0.6, keeping Claude's numbers.** The classified-items table fits. Retain
the owner's (b) under O2 and (c) under O5 explicitly when the old tables go.

| Where | Proposed wording or placement |
|---|---|
| R1 | The owner can identify the meaning, unit, keys, permitted values and joins of each item. Apply consistent names and enforce required values, valid ranges and real relationships. Keep A1-A5 as implementation notes or tasks, with one database per game still proposed. |
| R2 | The owner can submit his own SQL and run equivalent queries in Python, identify the snapshot in use and maintain the tools. Provide a simple way to run AI-supplied read-only SQL and return selected output. |
| R3 | Show worked examples with expected interpretation, including a coverage check, a comparison on common draws and a choice through D assessed later. A sample selection is illustrative only. |
| R4 | Retain the diagram, short dictionary, worked joins and NULL guidance. Include cardinality, source name, direction, denominator and a warning where joining rows multiplies counts. |
| R5 | Accept a build only for its explicitly declared scope. Validate source, load and resulting contents. Identify exceptions and remedy without modifying the source. See F05-F08. |
| R6 | A checked snapshot stays available until its replacement passes. Rebuild from scratch at the next draw or after a correction. Identify same-endpoint replacements by source and build version. No write-back or clone-back into the accepted copy. |
| R7 | Measure representative owner queries on disk first, including a single lookup, two variants' common draws and a historical ranking comparison. Report elapsed time, load cost and peak memory. Choose a memory copy only for a demonstrated benefit. |
| R8-R9 | Compare agreement, shared and unique picks, overlap, joint successes and joint failures for specified variants over chosen draws. Keep all candidate scores and frozen places for actual FORECASTs, with their variant versions, descriptions and views. |
| R10-R12 | For a choice after D, use outcomes and cumulative evidence through D only. The forecast for D+1 formed from earlier draws is available to inspect. Its outcome, score and later summaries are unavailable to the choice. Keep the rule and evaluation draws distinct. |
| R13-R15 | Compare individual variants, TOP and WORST tracks, and groups against the game's fair reference over stated draws. Show sample size, common and excluded draws and reasons, uncertainty and available historical report endpoints. Preserve method-level and track-level meanings. |
| R16-R17 | Identify the source, game, endpoint, relevant job, method versions and build definition. Trace stored facts by source member and record key, and derived answers by query, inputs, exclusions and definitions. |

R8-R15 now express uses as well as content. Example of success: ask which of two variants' unique
picks made the difference on their common draws, then show the exact draws behind the answer.
Do not precompute every pair or group. Nobody needs a whole selection engine to meet this objective.

**F03. Keep O1 proportionate.** The SQL shell with the owner's startup file and Python satisfy the
two access modes. DB Browser is an optional client unless the owner wants to support it explicitly.
Owner-run query files and selected outputs are a good default. Correct the reason in R2 A2:
CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md rules 5 and 11 protect real trees and backups, but
section 2A item 3 permits specified scratch work with real results. No blanket prohibition on
scratch data, and no implied runner access or task here.

Use the owner's field prefixes. Keep a short unique prefix register. For example drw_number is the
draw's key, tgt_drw_number its reference from a target, and distinct roles need distinct names.
Name a view's calculated outputs unambiguously. Keep the exact source heading in the dictionary
even when the query name differs. The 615 columns include identifiers and metadata as well as
measures. Prefixes do not decide wide versus long storage. No need for a table for every text
reference, log message or digest. Enforce genuine parent relationships within the chosen scope.
A historical results version need not join to a ledger row deliberately excluded from the load.

**F04. Constraints and status.** Retain C1-C4. Exclusion of dates and write-times is a proposed
scope choice. Draw number alone orders the science. Treat C5 (one backup, no live reads) as the
recommended source policy pending question 5. Keep C6 precise: an unchanged reported figure can
be quoted as reported. New query-derived findings are exploratory and chat calculations from draw
values are labelled suggestive. Reviewing a program does not establish predictive benefit.
Neither AI contacts a lottery site, runs the updater or changes the source.

Add explicitly: "Respect the information available to each method before its target. Preserve one
ranking per forecast barrel, with TOP and WORST from its two ends. Keep the games separate,
barrel meanings intact, and Oz supplementary labels evaluator-only." Selection across many alternatives
needs the appropriate yardstick and later evaluation. No persistent choice log or formal test added.
Data dictionary, examples and versioned loader mapping are deliverables. Counting and timing are
tasks. PRAGMAs, data types, database layout and clients remain choices at the levels already stated.

## 2. What constitutes a complete and consistent build?

**F05. Separate three questions.** Is the source acceptable? Did the load faithfully preserve the
required facts? What optional material was actually available? A clean job and a matching identity
are useful, but cannot answer all three.

1. **Source.** Use the named archive, accepted master and ledger, game definition, applicable completed
   job and matching science identity. Verify the requested game and endpoint. JOB_LOG.jsonl has
   job-wide how, games, failed, warnings and endings, not an independent clean Boolean for each game.
   The latest job can cover only the other game. Retain the relevant run evidence for each game,
   not just the final line. An after-job ZIP can follow an incomplete job. For simplicity prefer a
   clean covering job. If evidence is ambiguous, say so. Do not silently borrow another tree or
   present an unrelated job as proof. A reporting failure can coexist with finished science.
2. **Required facts.** Reconcile expected and actual keys both ways, including duplicates. Reconcile
   the supported installed roster independently of list discovery. Check the score-to-forecast link
   and outcomes. A successful forecast needs every required barrel, a score per label, a permutation
   of the labels and TOP/WORST of the right size in the recorded order. Check against the frozen
   ranking, including ties. One row per target alone would miss an omitted barrel or repeated label.
   Check loaded keys and counts against the source, retain SQL integrity and foreign-key checks.
   No second forecasting, division or reporting engine.
3. **Coverage.** State the available, absent, excluded or unresolved report endpoints by game and
   format. Validate imported headers, endpoint, row identities and completeness. An optional absence
   is not a contradiction. A pending or malformed extract cannot pass as current. Keep the last
   checked build intact if required facts fail. The report must distinguish expected absence,
   recorded inability, missing required facts, contradictions and unavailable optional material.

**F06. Source mechanics.** backup.py files_to_back_up confirms the stated exclusions. In
research_job.py the prior identity is removed after results_on_file succeeds, not on every attempted
start. An early refusal can leave the old identity. It is written after the series, before reporting.
The ordinary job writes its log before the backup. E_68 runs later via the ordinary launcher, so a ZIP
can contain earlier study files, possibly still current, without proving the latest study ran.

reporting/report_inputs.py load_game is a useful read-only reference for the standalone report path.
The in-job report path passes records directly. load_game expects a tree layout, discovers methods,
skips some refusals and compares science, not report files or database contents. science_identity.py
differences does not compare the prevailing blocked reason. Resolve 0.5 versus R5 A2 by requiring
agreement with the existing checks and leaving the means open. Reuse trusted compatible code where
practical. Never execute code out of a backup. The archive supplies data. No shared change implied.

**F07. Two distinct meanings of missing.** For storage, F = first game draw + declared minimum.
A TARGET is due from F through N+1 while T < retirement R. A NO_FORECAST with its reason is present
and unscored. Only FORECAST through N gets one SCORE. No result or score at N+1. Missing due lines
are defects. Establishment affects prevailing OV-1, not F.

For reporting, track_table.py _take_in increments expected_count from F even after retirement,
then records retired draws as missing. A method retired from draw 1500 can correctly have no stored
TARGET at 1500 and a reported missing draw at 1500. Preserve both meanings. Never force report
missing to equal loader holes. A track with zero scores can still have hit-rate rows.

**F08. Traceability without excess.** Retain source identity, endpoint, results version and digest,
actual variant fingerprints, engine and reporting identities, release, and schema/loader versions.
A ZIP digest identifies bytes, not correctness. Avoid a compulsory physical line number on each
derived cell. A member plus stable key is usually enough. Record line numbers on faults where useful.
Do not require all envelopes to name today's results version, PC or release. A copied line retains
its origin. Earlier ledger rows can stay out unless reconstructing earlier sources becomes an aim.

## 3. Field inventory corrections, by section

**F09. Sections 2.1-2.2.** Keep the game facts and the published main order, labelled as the
operator order assumed by owner decision. Keep Powerball separate. Leave out the old holdout
configuration and all Mode H material. This does not remove ordinary current-system draws that
happen to fall in the old range. Keep the master/ledger identity. Calendar fields need not be loaded.

I correct my earlier source map on Oz Lotto. **Exclude raw supplementary labels from general mining.**
Keep the recorded supplementary match counts and divisions for both tracks. R2 v0.5 section 2.5,
MRD-03 and entry 1211 reserve the labels to the evaluator. scoring.py sorts mains and stores the
supplementary counts, not the labels. Structural master checks and whole-file identity do not
require exposing them. Wider use would require a separate owner decision.

**F10. Sections 2.3-2.5 and 2.8.** Keep the declarations, version, establishment and retirement
facts, forecast and score detail as proposed, with these corrections.

- variant_lists.py make_header gives both headers the fingerprint. Only the forecast header has
  first_target. Support comes from the declaration. SCIENCE_IDENTITY records first_target,
  counted_from, retired_from, retired_reason, last_target, last_scored and file identities.
  No stored supported/held status field. game_state.py says held is always false in this scheme.
- forecast_engine.py stores seed as null today and omits probabilities. content_digest is alongside
  content. The score references it. Number scores are in label order. Ranking is an ordered list
  of labels, from which each frozen place follows. A tied score's mid-rank is a different quantity.
- Preserve before/after as local bookkeeping, never proof of foreknowledge or ignorance. Older
  computed_in can lack pc (research_job.py computed_in). Keep unknown distinct. Division 0 means
  no prize only on a scored ticket. No score is not a loss.
- INSTALLED.json release name is context, not the identity of every method that generated a line.
  installed_record.py record_of permits held-back software versions. Retain actual identities.
  Use the installed roster for reconciliation even if packaging fields stay out of mining tables.
  Keep lists lacking software outside the first analysis population and name/count them separately.

**F11. Section 2.6.** Support both OV-1 series in full, including headers, factor_is_one, nullable
z, the exact variance pair, all six log factors and running sums as supplied, lower-bound text,
crossing, cohort reasons and audit. Do not coerce the large integer strings to ordinary floats.
ov1_ledger.py exploratory_series uses draws with a scored pair. Prevailing has its own start and
possible block. A header-only file can be legitimate. A block is a finding, never a completed run
through N. A clean-only policy will normally exclude blocked runs. Keep the reason in diagnostics.

**F12. Sections 2.7 and 3.** H1 is the best fit subject to actual counts. Say "all validated, current
ranking CSVs at retained endpoints, with coverage shown". inventory.py detects stale inputs and
report_job.py plans remakes of wanted formats. This is not a guarantee for any file found on disk.
Check held, pending, reported_to, complete, enabled formats and actual files. LAST accumulates
endpoints and DRAW adds named ones. ALL is not the only way to retain history. Workbooks can be
retained for explicitly requested draws too. made_times.csv also records NOT CURRENT. Use the status
where relevant even if timestamps stay out. A standalone Run_Reports ALL makes no backup. If later
requested, a subsequent source snapshot must actually contain its output.

Workbooks are not entirely duplicates. draw_detail.py supplies per-draw running excess hits,
mid-ranks, frozen places and gains not all present as fields in the three CSVs. For example,
powerball_above_luck_so_far is not a column of the stored SCORE. Exclude workbook ingestion initially
but name those derived outputs as outside direct coverage. An independently derived equivalent must
be labelled. Fair reference and Legends also explain interpretation. next/ covers historical
before-result forecasts too (report_job.py), recoverable from TARGET envelopes, not only N+1.
Retain column guides when available. Interpret '-' per column, including no tags, no missing reasons
and undefined numeric values. Preserve leading zeros in last_ten, bounds and infinite ends.

**F13. Section 4 and scripts.** Both scripts match their committed outputs. The six widths and
14/11 events check out. Widths count columns, not independent tests. report_columns.py calls
canonical_columns, which is not the track CSV's physical order. First disagreement is Powerball
column 38 and Oz Lotto column 34, MR0.W1 versus actual last_ten. Use csv_header or column_definitions
and validate actual names. No position-only mapping from the inventory. shading.py counts_at_two
counts each tested measure once using low >= 2 and high <= -2. All required Z bounds are present.
Do not count sorts or aliases again.

The ceilings are correct for 106 variants at these endpoints, excluding headers. They do not measure
database bytes, future growth or memory. A count by status, endpoint and report kind is sufficient
for the next feasibility task. Keep discovery of exceptions visible. Do not build a second loader
in the counter. No model choice follows from the widths alone.

## 4. My answers to the inventory's five questions

1. **Yes with F05-F13 incorporated.** Preserve number detail, both tracks and whole-method reports.
   Exclude raw Oz supplementary labels. Declare the workbook-only omissions.
2. **H1, subject to measurement.** H2 drops useful history. H3 makes a premature column selection.
   State retained endpoints, not a promise of all draws. No automatic report-generation job.
3. **Yes.** Omit results dates and line write-times. Keep the before/after flag. Any build timestamp
   is administrative only. No scientific query ordered by date.
4. **Yes.** Count and name foreign lists outside comparisons. A missing due installed variant is a
   separate error. Do not disguise it by excluding it.
5. **Yes with F05-F06.** One named 3900X PROD after-job archive is a reasonable default. Check the
   relevant game and evidence. No silent fallback or requirement for a second zero-work run.

## 5. Differences to carry forward for the owner

Keep the inventory's seven existing differences, amended for the scope above. Add these explicitly.

- The owner's new O1 gives tool use its own objective. Existing comparison becomes O4 and quality O5.
- Historical options are H1-H3. R numbers remain requirements. No change to entry 1347.
- Field prefixes are retained. Exact incoming headings remain identifiable independently of SQL names.
- SQL and Python are required. DB Browser is optional. AI query exchange is a proposed workflow.
- The source choice and use of existing validation code are separate decisions. Direct reuse is open.
- Raw Oz supplementary labels leave the proposed inventory, correcting both AIs' earlier mapping.
- Historical H1 coverage is checked per endpoint and format. Workbook-only derived values are explicit exclusions.
- R5 distinguishes source acceptance, faithful loading and optional coverage. Report gaps and storage holes differ.
- Build and software versions supplement release provenance. Physical line numbers are not required on every cell.

Template and shared-system impact of this review: none. No change to forecasting, scoring, reports,
updater or runner permissions. Next: Claude incorporates agreed corrections into the owner's two
tables and in/out list for informed choice before design. No new review ceremony proposed.

## Appendix. Reproduction under entry 1257

Isolated Linux scratch with source from the 6c157d6c review, unchanged reporting and supporting
Python files through d59029c4 and 5071de24, and Claude's two scripts and output files at 5071de24.
No draw data, owner ZIP or operational tree used. The source inspection above is separate from
the checks below. Save the following as review_r052.py at a scratch checkout root and use
python -I -B review_r052.py. The two original scripts and complete reference outputs are in
exchange/CLAUDE_WEB_TOOLS/r052/. The wrapper compares every output line before printing its summary.

```python
"""R-052 review. Run at 5071de24 from the repository root with python -I -B."""
from pathlib import Path
import subprocess
import sys
from collections import Counter

tools = Path('exchange/CLAUDE_WEB_TOOLS/r052')
print('Python', sys.version.split()[0])
for name in ('size_ceilings', 'report_columns'):
    actual = subprocess.check_output([sys.executable, '-I', '-B', str(tools / (name + '.py'))])
    expected = (tools / (name + '_output_20261222.txt')).read_text(encoding='utf-8')
    assert actual.decode('utf-8').splitlines() == expected.splitlines()
    print(name, 'matches committed output line for line')
    if name == 'size_ceilings':
        print(actual.decode('utf-8').rstrip())

src = Path('a_p_r_i_r_DEV/src').resolve()
sys.path[:0] = [str(src), str(src / 'methods')]
from reporting import fair_laws, hit_rates, method_reports, ranking_reports, measures
for game in ('POWERBALL', 'OZLOTTO'):
    laws = fair_laws.laws_of_game(game)
    canonical = [c.name for c in ranking_reports.canonical_columns(laws)]
    header = ranking_reports.csv_header(laws)
    method = [c.name for c in method_reports.columns(laws)]
    hits = [c.name for c in hit_rates.columns()]
    assert Counter(header) == Counter(canonical)
    for cols in (header, method, hits):
        assert len(set(cols)) == len(cols)
    print(game, 'columns', len(header), len(method), len(hits), 'events', len(hit_rates.events_of(laws)))
    first = next(i for i, (a, b) in enumerate(zip(canonical, header)) if a != b)
    print('First differing position (1-based)', first + 1, 'canonical', canonical[first], 'CSV', header[first])
    tested = [m.identity for m in measures.measures_of(laws) if m.tested]
    print('Tested measures', len(tested), 'all Z bounds in CSV',
          all(m + suffix in header for m in tested for suffix in ('.Z_low', '.Z_high')))
```

Actual printed output

```text
Python 3.12.16
size_ceilings matches committed output line for line
== POWERBALL: draws with results 453 (1144 to 1596), next 1597
TARGET lines                48,124
number entries           2,646,820
SCORE lines                 48,018
OV-1 lines                     906
H1 track rows               96,036
H1 method rows              48,018
H1 hit-rate rows         1,344,504
== OZLOTTO: draws with results 240 (1474 to 1713), next 1714
TARGET lines                25,546
number entries           1,200,662
SCORE lines                 25,440
OV-1 lines                     480
H1 track rows               50,880
H1 method rows              25,440
H1 hit-rate rows           559,680
report_columns matches committed output line for line
POWERBALL columns 615 216 32 events 14
First differing position (1-based) 38 canonical MR0.W1 CSV last_ten
Tested measures 28 all Z bounds in CSV True
OZLOTTO columns 466 122 32 events 11
First differing position (1-based) 34 canonical MR0.W1 CSV last_ten
Tested measures 21 all Z bounds in CSV True
```

END.
