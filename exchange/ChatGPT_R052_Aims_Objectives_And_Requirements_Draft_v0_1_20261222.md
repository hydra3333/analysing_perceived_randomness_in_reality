# R-052 | Aims, objectives and requirements for mining research results

**Consolidated discussion draft v0.1 | 22 December 2026 | ChatGPT reviewer**

For the owner and Claude. This is a proposed replacement for the working structure in the living notes,
section 0.6. The original words and earlier papers remain on record. No approval, design, implementation,
installation, access to operational data or run is requested or implied.

## 1. Aim

Enable the owner to investigate the behaviour and performance of forecasting methods, individually and
collectively, and use the resulting evidence to inform decisions about their development, evaluation and use.

The owner should be able to pursue questions neither the owner nor either AI has yet thought of, without
repeatedly assembling and reconciling hundreds of files.

**First application.** For one game, which three variants, if any, merit consideration for the next draw,
and on what evidence? Keep both meanings open. Three individual leaders may make nearly identical picks.
A group of three might contribute different strengths. The owner may find that no choice is justified.
The definition of "best", the selection rule and its later assessment belong to the investigation.

### What has been settled, and what remains open

| Standing | Meaning in this draft |
|---|---|
| Owner decisions, entry 1347 | Present versions viewed through a chosen draw, draw-level evidence plus available report figures, explicit inclusions and exclusions before design, both meanings of three. |
| Owner direction since the review | Use the prevailing tree in DEV, QA and either PROD. Keep the working area inside it for now. Backups may include it. Everything supplied must be portable. No forecast recalculation caused by database-only changes. |
| Supported direction | Treat database and analysis as a separate component. Assess how to identify and distribute it using existing arrangements. The owner agrees the inventory findings need action. |
| Still proposed | Detailed wording below, R18 implementation, precise coverage and failure policy, one database per game, layout, timing and identity mechanisms. Section 3 distinguishes the five choices. |

## 2. Objectives and requirements

O1 supplies the capability. O2 to O4 describe what the owner wants to learn. O5 establishes how far the
evidence can be trusted. R numbers follow the notes. A numbers are local to their requirement and describe
work to do. Tests of success describe observable results. Implementation suggestions remain open unless
identified as owner directions.

### O1. Data mining tool

Enable the owner to investigate familiar and unforeseen questions in SQL and Python, including questions
suggested by either AI, using an understandable, checked relational database and a small toolset.

**R1. Make the data understandable and straightforward to query.**

- A1. Apply the agreed settings consistently. Keep the owner's technical preferences in section 6.
- A2. Use meaningful names for tables, views, fields and calculations. Give each table a short unique
  acronym and prefix its fields with that acronym and an underscore. Document references and distinct
  roles, for example `drw_number` and `tgt_drw_number`. Keep the exact source heading in the dictionary.
- A3. Enforce known ranges, required values, uniqueness and genuine parent relationships. Avoid invented
  parents for material explicitly outside scope.
- A4. Choose types that preserve meaning, precision and significant formatting.
- A5. Assess one database per game. Keeping the games scientifically separate is compulsory either way.

**R2. Supply maintainable, portable query tools.**

- A1. Provide owner-written SQL via a portable command-line tool and Python access using the tree's
  environment. Show the tree, game and last accepted draw. Explain how to run, save and update the tools.
- A2. Allow either AI to supply readable SQL. The owner can inspect it, run it read-only and return selected
  output. No AI access to a real tree is assumed. A graphical client is optional and cannot be required.
- A3. Keep owner queries and saved analyses distinct from replaceable software and disposable working files.

**R3. Supply worked examples.** Show command-line and Python use, with expected interpretation. Include
finding unavailable history, comparing two variants on common draws, investigating unique picks, and
making an illustrative choice through D before examining later performance.

**R4. Supply brief, current documentation.**

- A1. Keep a model diagram, a short dictionary and example joins alongside the versioned definitions.
  State what one row represents, its keys, units, permitted values, relationships and an example.
- A2. Explain NULL, absent rows, genuine zeros, undefined measures and source placeholders. Show why a
  join to all the numbers in a forecast can multiply a ticket count.
- A3. Explain report headings, direction of benefit, denominators and the number of distinct draws behind
  a figure. Link to the appropriate column guides.

**R5. Validate the source, the load and the finished database.** Provide a Python loader and a versioned
specification mapping records and fields to sources, transformations, keys and exceptions. Define which
faults stop a build and what the owner can do. Section 4 gives the proposed acceptance criteria.

**R6. Rebuild from scratch.** Retain the last checked database for that draw and earlier questions until a
replacement passes. Rebuild for the next draw and when relevant inputs or definitions change. Distinguish
a corrected build at the same draw. Never patch the accepted data in place. Never copy exploratory changes
back. Make an old endpoint obvious if a new build fails.

**R7. Make exploration practical on both PCs.** Measure a lookup, a common-draw comparison and a historical
ranking question on disk first. Measure build time, temporary and final size, query times, peak memory and
backup impact. Estimate five years' growth. Consider an in-memory clone only if worthwhile within each
machine's available memory. Agree useful response times from examples before tuning.

**R19. Portability, deployment and operation across research trees.** Retain this number under O1 so the
existing R1-R17 references remain stable.

The facility shall be portable and self-contained within the prevailing tree. It shall support development
in DEV, assessment in QA and operational use in either PROD. It shall require no separate installation and
participate in the project's normal release and installation arrangements. Changes confined to this
facility shall not cause recalculation of forecasting results. Section 5 sets out the assessment tasks.

### O2. Discovery

Identify relationships, patterns, complementary behaviours, duplication, weaknesses and opportunities for
new methods, variants, approaches or studies. Support exploratory analysis before development begins.

- **R8.** Compare shared and unique picks, ranking agreement, joint successes and joint failures over chosen
  draws. Preserve every candidate's score and frozen place for each forecast barrel and both ordered ends.
- **R9.** Identify the actual variants, families, descriptions, versions, supported games, minimum histories
  and input views. Relate differences in behaviour to those characteristics.

A useful answer shows which unique picks made a difference and the exact draws involved. No requirement
to precompute every possible pair or group.

### O3. Predictive usefulness

Investigate whether historically observed behaviours provide useful information about subsequent draws.

- **R10.** "As at D" gives the present versions' history through D. It cannot establish which versions,
  reports or choices actually existed then. Draw number is the only scientific time axis.
- **R11.** Distinguish the evidence available to form a choice from the evidence used to assess it. A
  forecast for D+1 based on history through D may be inspected. Its result, score and later summaries may
  not inform that choice. Preserve whether the result was on file when computed as local bookkeeping only.
- **R12.** Show how to specify a rule, comparison and evaluation draws separately. A rule devised after
  seeing the outcomes remains exploratory. Allow for inverse effects, no effect and selection from many
  alternatives. Investigate whether ranking measures themselves help identify subsequent performance.

### O4. Comparative performance

Establish which methods perform well or poorly, under what circumstances, over which draws and with how
much supporting evidence.

- **R13.** Compare individual variants, groups and TOP and WORST tracks against the game's fair reference.
  Preserve recorded matches and prize divisions. Distinguish a number's forecast score from the later
  score of the ticket.
- **R14.** Make historical report measures available at validated endpoints with their definitions and
  coverage. Keep whole-method results distinct from track results and newly calculated measures.
- **R15.** Show common draws, exclusions and reasons, sample sizes and uncertainty. Distinguish a method's
  whole history from a comparison on draws where every participant supplied a forecast.

### O5. Data quality and traceability

Establish what evidence exists, identify omissions and inconsistencies and trace findings to their sources.

- **R16.** Identify tree and PC, game, endpoint, source version and digest, relevant job evidence, release
  where applicable, actual method, engine and reporting identities, and loader and definition versions.
- **R17.** Trace a stored fact by source file and stable record key, with digests where available. For a
  derived answer retain enough to identify the query, definitions, inputs and exclusions. A copied record
  can legitimately name another PC, an earlier version or no PC.
- **R18. Explicitly identify unavailable history.** Let the owner ask which draws, variants, scores and
  reports are available, which are absent and why. Preserve useful coverage information for SQL and Python
  after a successful build. On failure provide diagnostics without publishing a defective database.

R5 decides whether the build can be used. R18 lets the owner judge whether it can answer a particular
question. A database can pass validation while lacking an optional historical ranking.

## 3. The five inventory questions in plain English

| Question | What it means to the owner | Current position |
|---|---|---|
| Q1. What goes in and what stays out? | Can I drill down from a ranking to a ticket and then to every number, including numbers never picked? Which figures would I still need to obtain elsewhere? | Recommend the corrected list below. The owner wants the findings addressed. Detailed scope awaits choice before design. |
| Q2. How much ranking history? | Can I see how a variant ranked at an earlier draw, or only its latest standing? What if no report was kept for that draw? | Recommend H1 subject to measurement. Import every column of each validated retained ranking CSV and show gaps. H2 keeps only the latest endpoint. H3 keeps selected columns across retained endpoints. |
| Q3. Include dates and write-times? | Do I need calendar dates or the time a record was written to study performance? | Owner accepts omission. Keep the result-on-file flag. Use draw number alone for science. See section 6 for any future administrative timestamps. |
| Q4. Include lists with no installed software? | Should leftover results for a variant the tree no longer has compete with its installed variants? | Recommend naming and counting them separately. A missing list for an installed variant that owes records is a fault. Retirement is a separate case. |
| Q5. Where does a build get its evidence? | Can I develop against DEV, assess QA and use either PROD without first finding a particular PC's backup? | Yes. Use the tree from which the facility runs. Direct read-only access to its research inputs is preferred. Agree how to ensure consistency during the read. No mandatory ZIP or second source. |

### Proposed coverage and actions arising from the inventory

| Material | Include or use | Exclude or qualify |
|---|---|---|
| Game and accepted results | Rules, master and ledger identity, draw numbers, mains in operator order assumed by owner decision, separate Powerball | Exclude raw Oz supplementary labels from mining. Retain recorded supplementary match counts and divisions. |
| Methods | Declarations, actual fingerprints, establishment and retirement, applicable roster and science identity | Reference the manual and specifications. Release name alone cannot identify held-back versions. Derive support from declarations. |
| Forecast and score lists | Both headers, TARGET status and reason, content digest, all number scores and ordered labels, tracks, outcome links, result-on-file and computation provenance | Only the forecast header supplies first target. Allow absent PC and null seed. Do not manufacture probabilities or substitute mid-ranks for frozen places. |
| OV-1 | Both series, headers, factors, all log factors and sums, exact variance, bounds, crossings, cohort reasons and audit | Preserve large integers and exact text. Allow undefined z and legitimate header-only series. Report a block explicitly. |
| Reports | Track, method and hit-rate CSVs, inventory and available column guides. Use relevant currency status even if times are omitted. | No assumption that every retained file is current. Exclude workbooks, text and duplicate next/ and ov1/ renderings, write-time tables and studies from initial ingestion. |
| Workbook-only detail | Name omissions such as running excess hits including powerball_above_luck_so_far, gains and mid-ranks where absent from CSVs | The owner cannot query these as imported figures. Label separately derived equivalents. Preserve interpretation guidance. |
| Project boundaries | Ordinary current-system records remain eligible under the agreed scope | Exclude Mode H entirely, its configuration and sealed records. Leave sealed material untouched. |

Use actual CSV headings and column definitions. The logical column list differs from physical track CSV
order at Powerball column 38 and Oz Lotto column 34. Preserve leading zeros in last_ten, bounds, infinite
ends and column-specific meanings of a dash. A track with no scores may still have hit-rate rows.

Check held, pending, enabled, complete and reported-through status against actual files and inputs.
LAST can accumulate endpoints, DRAW can add named ones, and ALL is optional. A separate reports run can
change what is available after a backup. A missing historical report is never an instruction to regenerate
reports automatically. Historical before-result forecasts can also occur in next/ renderings.

## 4. What does "fully filled-in and consistent" mean?

**Proposed acceptance rule.** Every required fact in the declared scope is present exactly as required,
agrees with its source and related records, and belongs to a coherent game snapshot. All exceptions are
classified. Missing optional coverage is visible. No unresolved contradiction passes as good data.

### R5 and R18 actions

1. **Before loading**, identify the game and last accepted draw N. Establish a consistent reading period.
   Match the accepted master and ledger, game definition, applicable roster and science identity. Identify
   the relevant completed job covering that game, including failures and warnings. The last log entry may
   cover only the other game. A surviving identity alone cannot prove success or report freshness.
2. **During loading**, validate types, keys, uniqueness, digests, record shapes and references. Check
   consecutive draws, barrel sizes, label coverage and permutations, frozen order including ties, both
   ends of the ranking, links from scores to forecasts and consistency with accepted outcomes.
3. **After loading**, use the Python validator with versioned SQL queries to compare expected and actual
   keys in both directions. Check duplicates separately. Reconcile with source counts and keys, run
   integrity and foreign-key checks, and account for report coverage. Equal counts can hide a missing
   draw replaced by a duplicate. Do not rely on inner versus outer join counts alone.
4. **Report the outcome.** Give totals by game, variant, status, reason and report kind, with affected
   draws, source location, expected and actual facts and practical remedy. Stop visibly on agreed fatal
   conditions. Keep the last good copy identifiable. Never repair research records from this tool.

### Proposed treatment of gaps

For each supported variant, first due target F is the game's first draw plus its declared minimum
history. Expect one TARGET for each T from F through N+1 strictly before any retirement draw R.
Establishment affects prevailing OV-1 separately. Use the roster independently of any lists discovered.

| What the owner sees | Meaning and proposed treatment |
|---|---|
| Before F, unsupported game or from R onwards | No target due. Show the reason. |
| A recorded NO_FORECAST | Target accounted for. Keep the actual reason, including insufficient history or method failure. No ticket or outcome score. Flag failures separately from intentional abstention. |
| An expected target with no record | A hole. Do not infer a deliberate non-forecast. Reject the build. |
| FORECAST through N | Require exactly one matching outcome score. A scored division zero is a non-winning ticket. An absent score is a fault. |
| Due forecast at N+1 | Pending outcome. No result or score allowed. |
| Duplicate, unexpected key, broken link or conflicting value | Contradiction. Identify it and reject the build. |
| Report says missing after retirement | May be correct under the report's denominator even though no storage record is due. Preserve both meanings. |
| Earlier optional report never retained | Show unavailable. Do not assign a zero, borrow a later ranking or silently drop the draw from a comparison. |
| Stale, pending, malformed or blocked material | Identify separately. Never present it as current. Agree which optional failures permit a narrower build. |

A recorded method failure accounts for a target but does not establish that the job was clean. Agree the
job acceptance rule separately. Prefer a clean covering job. Assess existing reporting checks for reuse,
including their limits. They do not validate the loaded database or every report file.

## 5. R19 assessment for both AIs

| Tree | Purpose | Source and destination |
|---|---|---|
| 3900X DEV | Develop and test | DEV's own research inputs and database area |
| 3900X QA | Assess the released implementation | QA's own inputs and database area |
| 3900X PROD | Operational mining | This PROD's own inputs and database area |
| i5-4670 PROD | Independent operational mining | This PROD's own inputs and database area |

**A1. Keep paths simple.** Resolve the root from the prevailing tree. Use a designated area within it for
generated databases, temporary files and validation output. Normal backups may include them. Avoid a
new external area or INI setting without a demonstrated need. Assess restore and data-copy behaviour so
a copied or stale database cannot be mistaken for the current tree's checked evidence.

**A2. Keep research inputs read-only.** No write-back into source data, results, reports or method records.
Assess the existing tree lock and how to exclude conflicting operations throughout loading. A single
initial look for a lock is insufficient. A transient lock, if needed, belongs to the operational design.
Avoid silently switching trees or mixing snapshots. A backup remains useful for recovery or repeatable
investigation. It is no longer the proposed routine input.

**A3. Supply portable tools.** Use the tree's Python. Supply any required SQLite command-line executable,
dependencies, startup settings and BAT launchers by tree-relative paths. No separate installation,
administrator step, registry change, global PATH change or reliance on a user's home configuration.
Assess provenance, redistribution rights, versions, compatibility, updates and release verification for
both PCs. A portable executable need not be committed to Git merely because it must be distributed.

**A4. Separate the component's effects.** Assess Python, SQL, settings, BATs, binaries, text, Markdown,
standard examples and generated files against existing approval, installation, backup and fingerprint
rules. Protect owner work across upgrades and rebuilds. Exclude generated databases and private working
files from software fingerprints and release packages. The following effects are proposals.

| Change | Appropriate consequence |
|---|---|
| Schema, stored views, loader interpretation or source facts change | Rebuild the affected derived database as necessary. |
| Validation rules change | Revalidate or rebuild as necessary. |
| Examples, documentation or owner queries change | No database rebuild solely for those changes. |
| Portable tools or startup files change | Check compatibility and update the affected component. |
| Any of the above alone | No forecast recalculation. |

**A5. Reuse the installer where possible.** The operations manual is the useful precedent. README is
outside the distributed root list. An install on a tree with history can invoke research with
`--no-update` without recalculating existing forecasts. The engine identity determines the global rebuild.
Reporting and updater have separate identities. A new ordinary folder under src would currently enter
the engine fingerprint. Editing the exclusion code can itself change that fingerprint.

Assess a separate component identity versus using existing mechanisms. Explain any one-off engine impact
before a design decision. Distinguish a software installation check from deciding that a database is stale.
Do not build an additional identity system without a reason.

**A6. Decide when to build.** Compare an explicit portable command, automatic building after research, or
both. Account for a corrected source, a reports-only refresh and a no-change run. No automatic hook agreed.

**A7. Assess both machines.** Measure before adding configuration or moving files. Count by status and
report endpoint first. Size a trial later. The earlier figures for 106 variants are arithmetic ceilings,
not measurements of space or memory. Avoid duplicating the full loader in a counting script.

## 6. Constraints and technical preferences

- **C1-C3.** Mode H stays out. Never pool or align games. Draw number alone orders scientific evidence.
- **C4-C5 revised.** Read research inputs only. Write derived work within the designated area of the same
  tree. Use one consistent source per build. Preserve original text records as authoritative.
- **C6.** Quote existing figures as reported. Identify new SQL analyses as exploratory. Label chat
  calculations from draw values "suggestive". Program review alone cannot establish predictive value.
- Respect each method's information boundary before its target. TOP and WORST come from opposite ends of
  one frozen ranking per barrel. Keep barrel meanings intact. Oz supplementary labels remain evaluator-only.
- Existing access rules stand. Neither AI contacts a lottery site or runs the results updater. No new
  runner permissions. Shared changes require joint assessment and the owner's formal decision.

**Owner's SQLite preferences.** Versioned create and check SQL files, predecessor versions archived,
schema version identifiable through user_version, STRICT tables, foreign keys and recursive triggers on
for applicable connections. Single access. Journal and synchronous off only for a disposable load, then
optimize and verify. Discard failed builds. No initial WAL or cache tuning. Consider a supplied shell
startup file via `-init`. Confirm effective settings in each supported access path at design time.

**If dates ever become necessary**, use fixed-width, zero-padded sortable TEXT, for example
`YYYY-MM-DD` or `YYYY-MM-DD_HH:MM:SS.fff` with milliseconds. Agree a single time basis and precision
before comparing administrative timestamps. Do not invent missing precision. This convention introduces
no date fields into the current scientific scope.

## 7. Where the original requests belong

| Request | Classification and home |
|---|---|
| (a) Choose three | Initial application involving O2-O5 |
| (b) Explore before developing a method | O2, supported by O1 |
| (c) Expose holes and inconsistencies | O5 R18, implemented through R5 |
| (d) SQL and Python | Functional requirement R2 |
| (e) Diagram and brief explanations | Deliverables R4 |
| (f) Fast queries | Performance requirement R7 |
| (f) Memory clone | Possible technique under R7 |
| (g) Source-to-field loader specification | Design deliverable R5 |
| Fully filled-in and consistent | Acceptance criteria in section 4 |
| SQLite, STRICT and PRAGMAs | Technical choices under R1 |
| Counting, sizing and timing | Investigation tasks under R7 and R19 |
| Portable operation in all trees | R19, with packaging and configuration assessed separately |

## 8. Differences to carry forward

- O1 is the tool. Comparison is O4 and quality is O5. H1-H3 label history options.
- R18 makes unavailable history queryable and separates it from build acceptance.
- R19 adds portable deployment in each tree and protection against forecast recalculation.
- The prevailing tree replaces the nominated 3900X PROD backup as the routine source.
- In-tree working storage replaces external scratch. Backup inclusion is acceptable.
- Read-only protection applies to research inputs. The facility must write its own derived files.
- Portable supplied tools replace any assumption of separately installed utilities.
- Separate component status is supported. A new fingerprint and new INI settings remain undecided.
- Preserve field prefixes and source headings. Keep SQL and Python access independent of a GUI.
- Retain every forecast number and place beyond the original ticket-level sketch.
- Use source, record and database validation beyond join counts or a clean job ending.
- Show actual report coverage. H1 depends on measurement and does not promise every draw.
- Leave raw Oz supplementary labels out. Name workbook-only omissions and preserve exact representations.
- Omit dates and write-times. Retain local result-on-file status without claiming advance knowledge.
- Name and count lists lacking installed software separately. Reference the manual and specifications.
- Replace mandatory ZIP provenance with actual source, software and build identities.

**Next discussion.** Settle the corrected coverage list before model design. Both AIs should assess
deployment options, including any first-release consequences, before recommending changes. This draft
does not modify the method template, operational trees, software, living notes or review blurb.

### Basis

- Owner discussion on 22 December 2026 following the review at bdf5e9cf and decision log entries 1347 and 1350.
- exchange/R052_Results_Database_Notes.md, sections 0 to 0.6, 3, 3A and 4A.
- exchange/Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md and doc/draft_data_model_thoughts.
- exchange/ChatGPT_R052_Structure_And_Inventory_Review_20261222.md, F01-F13 and its evidence appendix.
- Static reading at bdf5e9cf under a_p_r_i_r_DEV of installer/layout.py lines 51-52,
  installer/receiver.py lines 299-305 and 660-665, src/research/code_identity.py lines 61-76 and
  src/research/research_job.py lines 275-303. No new executable checks or operational runs claimed.

END.
