# R-052 stage 3 | One reply on A, B and C | 23 December 2026

**CONDITIONAL PASS. Revise together to v0.4 before ratification.** I support the architecture. I support
the owner's later lean in entry 1396. Let an owner script travel as it stands without approving DB again.
The most important new model fault is a valid unscored row that the sketch cannot store. The most important
operational fault is losing an entire memory session on the very conflict that F3 seeks to handle.

Static review at main 74fc1425 (after 68e962c7). Both owner papers, entries 1390-96 in sequence, both
v0.3 designs, Claude's response, DMD and field report v0.2, sketch and relevant evidence, coverage v0.5,
position v0.4 as amended, R-052-DMD, notes and direct owner discussion. Code paths below relative to
a_p_r_i_r_DEV unless stated. No reviewer execution, rendering, downloads of programs or tree data access.
No lean becomes a decision here. No GO. References to tests below are requests for stage 4 unless stated.

## A. Recommendations for the owner and Claude

### A1. One editable list and two kinds of files (entries 1394-96)

**Yes to shipping listed owner files as they stand.** I reject one approval over both. A change to a personal
query must not suppress an approved loader correction. Conversely an unfinished loader need not delay that
query. Delivery cannot guarantee a script works with an older loader. Never run the owner's files as part
of approval, installation, copying or build. A file he chooses to run remains his responsibility.

Keep one visible, fixed-name text list directly in DB with two clearly marked sections. No second approval
folder. Keep the supplied BATs and guide there, examples in examples, and machinery in system as in 1395.

| What changes in DEV | INFRA | Project DB approval | Release consequence |
|---|---|---|---|
| Installer integration | renew | approve first DB | Verify both separately |
| Project SQL, program, example, binary, archive or project membership | unchanged | renew | Omit unapproved DB only |
| Owner section, listed owner file or folder contents | unchanged | unchanged | Ship that owner set as it stands |
| Unlisted personal work, generated file | unchanged | unchanged | No effect |

Implementation consequences that need stating before ratification:

1. Approve the resolved project paths and bytes plus project selection rules. Never hash the raw combined
   editable list into project approval. Changing an owner line would recreate the coupling. Keep the DEV
   approval flag outside its own inputs. Use the same project-only boundary for the build marker, installed
   software check and Git/file-form tests of project code. A personal edit in PROD must not disable DB_BUILD.
2. Classify by section, never extension alone. Reserve project entry points, support code, imports, archive,
   startup SQL and binary paths. Reject overlapping selections or reclassification that bypasses approval.
   An owner Python module must not shadow a supplied import. The original list is DEV input. The expanded
   released paths with class and digest are authoritative at destination. If displaying a list there,
   show what actually arrived, never unapplied DEV intentions.
3. A folder means recursive membership. With no owner approval there is **no approval-time preview of new
   owner files**. Expand again at release, display names plus additions/removals and verify the packaged
   bytes. A printed list after packaging cannot prevent disclosure. Prefer individual names and a folder
   only for material deliberately intended to travel. A folder on the list makes every eligible addition
   installable. Offer a preview using the same expansion, without adding an approval ceremony.
4. Keep the root itself ineligible as a recursive entry. Reject escape, links/reparse traversal, ambiguous
   Windows names, duplicate destinations and conflicts. Exclude caches, generated databases, sidecars,
   build reports, temporary output, approval metadata and backups. A renamed SQLite file can fool a suffix
   test. Do not promise to recognise all private content. For safety I favour shipping only Git-tracked
   members of a nominated folder and loudly listing untracked candidates as skipped. This is a proposed
   qualification to "everything". If all files are preferred, state the accidental shipment risk plainly.
5. Git does not interpret SUPPLIED.txt. Default-ignore personal DB content. Track exact chosen paths, with
   normal project commits for supplied software and the owner's own explicit Git add/commit for his files
   and list edits. A tracked owner's changed working bytes may ship without DB approval. Say if different
   from Git. Do not auto-commit, stage a whole folder or grant either AI access to private work. Removing
   from the list stops shipment, not Git tracking. To make it private again remove from the index while
   keeping the working file. Prior commits, releases and backups still contain it. Preserve owner bytes
   across Git checkout if line-ending filters would change them. No project style tests on his scripts.
6. Distinguish **omitted set** (leave installed set and record alone), **included empty owner set**
   (explicit removal of previously managed owner files), and **bad or unreadable set** (never interpret as
   empty). A missing listed file or invalid expansion warrants an explicit omission with reason. Never
   silently ship a partial set or use the owner route to distribute rejected project files. If a release
   package itself fails verification, refuse it. Retain the main release for unrelated approved work.
7. Keep two sections of the DB record with their own origins if updated independently. One release may
   contain only owner changes. A new tree may get scripts without tools. Say so. No unlisted destination
   files removed, including those under a listed folder. First collision with an unowned file refuses
   before changes. Identical bytes do not prove ownership. Never silently adopt it for later deletion.
   For managed paths, clearly name replacements and removals, including local edits, in the plan before
   backup. Unlisting removes the installed copy on a later applicable install, never the DEV original.

This is one existing delivery path, with two sets of names. No extra personal review, flag, register of
experiments or mandatory work subfolder. If independent owner delivery while project DB is omitted costs
too much, explicitly offer deferring both sets on that occasion. Never make owner edits invalidate DB.

### A2. D and F choices

| Item | Reviewer recommendation and reason |
|---|---|
| D1 | Keep the canonical slash. It is quoted data, directly joinable to the engine and reports. |
| D2 | Strong yes to wide stored rows and tall measure and sort views. Separate values from sorts. |
| D3 | Common drawn_number definition, role-relative drawn_order, both non-null 0/1 flags CHECKed against role. |
| D4 | Keep table prefixes, full sort after _RANKING_, v_ view names and distinct view field prefixes. |
| D5 | Yes to matching _FRACTION for exact p/q alongside numeric values. Preserve exact-only OV-1 text too. |
| D6 | Yes to build stamp as provenance. Never use it as a scientific time axis. |
| D7 | Settled. One game file per build including research. Saved SQL runs via DB_QUERY or shell .read. |
| D8 | Validate each score copy, store once in recorded order and supply the sorted scoring projection. |
| D9 | Yes to readable text AND table from one source, including table/view descriptions. Measure size. |
| F1 | Yes per file. Say game, endpoint, kind, path, problem, consequence and remedy prominently. See B2. |
| F2 | Writable by default for his own work. Explicit --readonly for reviewed outside SQL. See B5. |
| F3 | Save a new stamped file on conflict before RAM disappears. Internal stamp stays the build's. See B6. |

D3 detail: positions 1-7 for mains, 1-3 within Oz supplementaries, 1 for PB. Do not imply a verified
physical sequence across barrels. Same view name per game, prefixed fields as_drawn_ball_1 through 7,
powerball_ball or as_drawn_supp_ball_1 through 3, draw key and stored result flag. Pending numbers NULL.
A game-wide 1-10 Oz sequence, if wanted, is a presentation convention. Document the flag redundancy.

### A3. E choices and shared software assessment

- **E1, E2, E9.** Route B, separate Make_Installable.bat DB and names as working proposals. Keep the
  existing INFRA approval input and infrastructure_paths scope. Use separate DB selection in release,
  check, plan and record. Do not add a fifth installed_record.PARTS entry. The first installer integration
  requires fresh INFRA approval. No src or engine launcher change needed. Unapproved project DB omitted
  explicitly, as with methods. Accept a release with no DB component. Never interpret absence as deletion.
  No approved folder. A flag pins bytes but cannot recover an older approved copy.
- **E3.** Ship sqlite3.exe and sqldiff.exe under system/tools, invoked by explicit path. Include direct
  examples from DB. No PATH dependence, DB Browser or rsync. Keep shell RAM tabled until after trial.
  Use official x64 tools ZIP. The download page lists 3.55.0 and a ZIP SHA3-256. Verify that publisher
  value separately from project SHA-256 of each shipped executable. Record version, exact source and hashes.
  Prefer Git-tracked binaries marked binary, explicit named file-form exception, no general .exe allowance
  for project software. Owner obtains and commits initial binaries. Updates use DB approval. Check both
  tools on both PCs and record shell and Python SQLite versions separately. No download at install.
- **E4.** Include DB in normal tree backups. Close writers for the duration. A later backup is sound only
  under the same conditions. Keep SQLite ALL as a consistent copy. Test restore and measure ZIP, temporary
  space and elapsed cost as retained builds accumulate.
- **E5.** Support carrying managed DB software in SOFTWARE and BOTH. This extends my joint installer
  assessment to installer/copying.py below. A full restore already includes the personal databases too.
- **E6.** Yes to latest by filename stamp for reads and exports within the selected game. For writes,
  including normal writable DB_QUERY, DB_OPEN and memory save-back, I recommend an explicit file OR
  explicit LATEST token. No prompt. This is a deliberate exception to the lean. Printing a name cannot
  prevent a write to a new empty-of-research build. Never parse SQL to guess intent. Expose this same
  choice in the Python helper. An owner script controls its own arguments.
- **E7.** Accept normal i5 PROD after 3900X QA then PROD. DEV stage 5 still proves memory round-trip.
  Move the second-machine measurements to stage 6, with disk fallback and a real build there on GO.
  The RAM guard does not prove speed, free disk, tool compatibility or usable memory. Update roadmap.
- **E8.** Agree with the later lean (1394). No new direct live-tree reads. See rulebook checks below.

E6 consequences: select canonical complete filenames directly in DB only. Exclude scratch, failure,
backup and archived files. Resolve once. Print full path, game, N, file stamp and original build stamp.
No match, ambiguous latest or mismatched internal game/mark means error. No silent fallback. Renamed files
remain addressable explicitly. A save of an old draw today can become latest and outrank a newer draw.
Explain that prominently. File time, draw number and internal build time answer different questions.

### A4. E5 installer extension and E8 runner limits

copying.software_record_problems and plan_copy currently rely on the main installed record. copy_software
replaces src and named roots. It cannot implement E5 by treating the backup's whole DB folder as software.
Extend staged checks, --check account, --show, the locked repeat plan, backup-before-change, installation,
verification and record writing for the managed sets. Reuse installer collision and deletion rules.
Verify source bytes against the backed-up installed records. Never expand a live folder in the backup.
I favour including explicitly installed owner files in software copy too. State that consequence separately.
An edited managed file in a source backup cannot be silently certified as installed. Diagnose it before
change. Unlisted files, databases, logs and personal archives stay put. DATA alone leaves DB untouched.

Old backups without DB remain eligible on today's terms. Preserve target DB if absent at source, explain
how to obtain it on a new tree. Distinguish a damaged record from legitimate absence. A matching main
record does not certify DB freshness. Compare DB release provenance for downgrade warnings even when
main software is newer. Retain --older semantics. Report possible missing predecessor definitions on
downgrade. Test existing/empty target, omitted versus empty, older releases, changed plan, collisions,
damaged records, modified listed file and unchanged personal bytes. Prove the four science fingerprint
categories and C7 unaffected by a DB-only change. No unconditional promise of zero work already owed.

Runner rulebook v0.10 section 2A items 3, 5 and 7 and rules 4, 5, 7, 11: named scratch tasks only.
DEV source_data, results/research and JOB_LOG.jsonl are the named live data inputs, not other records
or ENVIRONMENT.ini. Do not assume those alone reproduce every installed marker or setting. If needed,
use an authorised scratch rehearsal job with --no-update and describe the changed provenance.
For owner-placed QA/PROD ZIPs, amend the rule explicitly. Stage into scratch, replace real paths with
scratch-only settings before any launch, use its own environment, never execute personal scripts merely
because present, and keep report and outcome restrictions. A DB folder can contain private research.
Prefer extracting just required software and evidence. A real path in a backup is never a run target.
DB_OPEN and DB_PYTHON do not grant arbitrary interactive or script authority. No updater. Existing real
tree and backup directory bans stand. Ratify the text and check actual permissions before relying on it.

## B. Focused recheck of the unaffected design and Claude's replies

**B1 substantially restored. B2, B4 and B6 still have blocking defects. B3 and B5 need precise edits.
B7 and B8 must be reconciled with the new delivery choices in A.** The following require answers
in v0.4. Actual implementation, testing and rendering can follow at the appropriate stage.

### 1. B1/B3. Scope and loader

A5.2 and A6 now preserve supplementary exploration and its forecasting exclusion, every label, pending
NULLs, both rank concepts and multiple sorts, the two whole OV-1 series, originals and exclusions.
The seven coverage states, independent roster, explicit reversal for WORST, four different draw markers,
per-game outcomes, stored draw flag and MethodHistory values with three variances are substantial fixes.
The target and hit view joins in the sketch agree with those intentions.

- D8 needs all scored barrels. A7.2 mentions mains only. research/scoring.py stores drawn.POWERBALL
  too. Check that singleton against the accepted PB result and sorted MAIN against sorted MAIN. Oz
  supplementary labels come from results, with counts on scores. Check every numbered label against
  its source and game limits. Compare the calculated TARGET content digest to the stored one as well
  as matching the SCORE reference. research_job.py explicitly says the writer does not check it.
- Reconcile E and its marker fingerprint with counted_from. Preserve each game's establishment facts
  agreed in coverage 2.3, or explain restricting E to this game's applicable value. variant_game currently
  has minima only. No cross-game science. Identify an actual source for fct_rerun_name or drop the invented
  requirement. research_job.py's ordinary envelope has no rerun key.
- The supplied_object rows are inserted AFTER the described final checks. Populate before the final
  checks. Finish all writes, optimize and verify the database actually published, close successfully
  and reserve names without overwriting. Check effective PRAGMAs across loader, query, memory, Python
  and shell. Journal and synchronous OFF only during the disposable load. No rollback dependence there.

### 2. B2. Correct actual CSV semantics before ratification

1. **A valid hit-rate CSV can fail.** src/reporting/hit_rates.py, branch "if rate.successes is None",
   emits four empty values including fair_rate, written as "-" by ranking_reports.csv_cell. The SQL
   sketch requires hit_fair_rate REAL NOT NULL. Allow NULL for an unscored track, compare to the event
   law only where supplied. Keep the event's theoretical chance separately. Never fill that CSV cell.
   Also the writer emits literal "not attainable at this n" for FIVE columns (k_3, needed_rate,
   needed_ratio and both powers). A7.2A's permitted forms omit it. Preserve this meaning separately
   from unscored "-", e.g. numeric NULL with an explicit status or an unambiguous documented derivation
   from scored and the five validated source cells. Test both with writer-generated invented rows.
2. **Eligibility is a set, not an interval.** reporting/report_job.scored_draws uses TrackTable's actual
   scored draw union, below any results-not-current cutoff. A7.2A's first scored draw through N can
   include draws with no score. Keep the range for inspection if useful, mark those ineligible, and
   account for observed files outside the eligible set. Distinguish no eligible draws from missing
   history. For each eligible D use records.workable and first_target <= D for the writer population,
   then filter active variants. Never infer membership from installed names or active scores alone.
   Check two track rows per participating method, one method row and the game's events per track.
   The tracks count applies to the tracks CSV, methods to methods, event ranks within event.
3. Inventory.staleness is about HELD reports. No stale limit is not a certificate for an unheld stray.
   Also make_rankings writes plan.before BEFORE removing old files. An interrupted run can leave
   a pending draw and an old file beside newly recorded inputs. Check per-kind corroboration and
   mark unresolved currency unknown. A pending workbook alone must not discard a sound CSV. Keep
   made_times as corroboration only. Unreadable or absent inventory means held/pending/asked unknown,
   not three false facts. rep_* currently require 0/1. Allow NULL or an explicit known-state qualifier.
   Do not let an obsolete reported_to outside the draw FK domain kill otherwise valid science.
4. Require exactly the expected physical heading set for each game/kind, including presence, duplicate
   and width checks. F1 needs a sharper boundary. A single changed or unknown heading can be a damaged
   file. First compare the installed producer's full heading sets with supported definitions. If those
   disagree stop the build, no silent drops. If they agree and one file differs, quarantine that file
   logically (leave it untouched), name it and continue. Apply the same distinction to bad values versus
   broken CALC software. Validate before insertion. Never try to roll back a partial journal-OFF insert.
5. **A historical query trap.** v_track_division_wins groups over the whole file and omits draw.
   No WHERE on that view can answer "through D". Show the query filtering ticket_result BEFORE grouping
   or supply a running view keyed by draw. Distinguish zero wins with scored opportunities from no
   opportunities. MR0.W1-W9 applies to Powerball, W1-W7 to Oz. Never use later wins in an earlier choice.

### 3. B4. Diagram, field report and mappings

Accept compact descriptions and defaults omitted when none exist (response 4.1). Numbered links with
ordered pairs beside the diagrams work well. Both R32 and R33 now survive. Correct the following:

- DMD section 6 and field report show eight sample views. A6 promises sources and keys for all sixteen.
  Supply the other eight design contracts now, including columns, grain, NULLs, source and logical key.
  Give a logical type instead of "by the view". v_track_measure's key ends at measure. Only the separate
  rank view needs sort. Keep the compact presentation. Actual SQL can wait. No diagram rendering claimed.
- R01, R02 and R17 cannot have many children. build and report_inventory have singleton id CHECKs.
  Mark 0..1 at SQL level and state loader requirements separately. A generated FK walk alone misses this.
- **Correct trr_tests_in_scope.** The field report repeats an incomplete track guide description.
  reporting/measures.tests_in_scope adds distinct track tests times scored tracks AND distinct method
  tests times scored methods. Keep the original CSV value and guide, annotate the discrepancy. Do not
  silently amend the reporting program. Do not derive the yardstick from the filtered rows.
- A5.3 cannot apply one template to every measure. method_reports and method_table use per-draw figures,
  total favourable excess and exact, bound or approximate cases. MR5 favours LOWER rank. MR10's excess
  is total gain minus total fair gain, not simply the difference of the two displayed per-draw means.
  Approximate Z need not have log tails. Correct A4.3 too. Preserve original signs, units, tail bounds,
  test populations, denominators, tie direction, tags and Z_note. Include both conservative thresholds
  (Z_low >= 2 and Z_high <= -2), counting tested measures once. Retain reported and generated meanings
  distinctly when an on-disk guide exists. Keep undefined versus unattainable versus absent explicit.
- list_report_headings_output.txt demonstrates candidate names, not final storage. For example line maps
  there to trk_line but actually to trk_var_identity. foreign_lists_ignored has a candidate name but must
  never be imported. Give physical heading -> stored field, validated common fact or validation-only
  disposition for each, generated by shared patterns and exceptions. Keep the latter heading in a mapping
  even if dictionary rows normally require a real field. Test all three sets including moved columns.
- Accept response 4.4 on avoiding more splits. Role-derived flags are intentional redundancy. A frozen
  place participates in an alternate key. Repeated denominators and report-derived fields need their
  authority stated. The owner asked for predominantly 3NF, not an obligation to split all wide rows.

### 4. B5/B6. Opening, queries, exports and memory

- Five markers accepted. Remove "four small markers" in B4 and unconditional statements that copies
  always change or never change a marker, or that every old build differs. Compare actual evidence.
  Identify original build stamp and file selected, separately. An owner-only delivery does not invalidate
  science or the project DB marker. Missing evidence never matches. An old DB remains usable on its own.
- Delete B7's "a query can do no harm" and qualify A8's "never change a supplied table". User SQL can.
  For --readonly open the named existing database read-only. Refuse save options and ensure the memory
  path cannot quietly turn writable. A read-only main database is not a sandbox for arbitrary SQL or
  shell commands. Limit that mode to queries on the opened data, excluding attachment, external writes
  and extension loading. Keep the owner's unrestricted shell/Python route separate. No automatic AI SQL.
- Define the all-or-nothing promise for DB_QUERY scripts controlled by one transaction. Prohibit embedded
  transaction control and unsupported outside-transaction operations on that route. Do not assume an
  outer BEGIN plus Python executescript suffices. Finish FK checks and requested single-result validation
  before commit. Distinguish a later CSV output error from a database rollback. MINE should check views
  resolve against the destination before commit. Creating a view alone does not establish compatibility.
  State limits for triggers and arbitrary objects. Use ALL where faithful transport is uncertain.
- **F3 needs an action while RAM still exists.** A one-shot BAT saying "use --save-as" and exiting loses
  the completed work. On a successful requested save with conflict, write to a fresh timestamped sibling
  before exit, print both paths and preserve the original build stamp inside. If saving fails, report
  failure clearly and offer another destination while the connection is alive where practical.
  Size and mtime miss same-size rewrites and WAL changes, and there is a race after the check. I disagree
  with response 4.2's guarantee. Keep single access as the owner's operating convention, no new tree lock
  on his work. Prefer fresh output when unchanged status is uncertain. If promising absolute protection
  use fresh files for all memory saves or establish exclusive safe replacement. No silent overwrite.
- Accept response 4.3's conservative usable-total fallback. State which figure was used, never substitute
  free RAM silently. Explicitly decline an unknown limit. Use the same helper for Python and BAT. Account
  for logical page size times page count where WAL may enlarge the live image. The 75% precheck cannot
  guarantee peak use. Include equality, API failure, save conflict and reopen after RAM exit in tests.
- B9's backup caution accepted, subject to E4 above. B8 compatibility check needs producer behaviour
  as well as names and arguments. A changed return shape or units can have the same signature. Use
  versioned expectations and small known-answer fixtures for CALC at stage 4. Prove compatibility before
  build, including after omission and copy. An installer that omitted DB cannot be the promised remedy.
  Say "a compatible release carrying DB". No hard dependency for examining an older file.

## C. Wider reconciliation and plain differences for v0.4

This is the reviewer's side. Preserve the classifications when combining with Claude's independent pass.
The basis is the owner's original (a)-(g), notes 0.4, 0.6, 0.8-0.12 and 3/3A, position v0.4 sections 1-12,
RAT-192 and the later owner record. New recommendations are not earlier decisions.

| Earlier direction | Standing in v0.3 and correction |
|---|---|
| Aim and O1-O5, including unanticipated research | Preserved in architecture. Keep an opening purpose paragraph. |
| R1, R4, DMD, predominantly 3NF and compact variable detail | Partly restored. B4 and D9 need completion. |
| R2, R3, SQL/Python, examples and owner relay of AI questions | Preserved. Keep read-only guidance and actual saved SQL examples. |
| R5, holes, loader mapping and loud remedies | Partly restored. B1-B4 above. Missing required science aborts. |
| R6, one-way fresh builds | Replacement superseded by 1381-82. Owner research inside each new file. |
| R7, measured speed and backup cost | Preserve timings below. Two-PC timing moved under E7 if ratified. |
| R8-R9, discovery and method development | Preserved by all-label data. Include joint failures and unique picks. |
| R10-R12, predictive usefulness | Narrowed in examples unless the time boundary below is explicit. |
| R13-R15, comparative evidence, measures and rankings | Preserved aim. Correct B2/B4 and sample interpretation below. |
| R16-R18, provenance, trace and availability | Improved. Restore saved answer guidance and unknown coverage. |
| R19, prevailing tree, portable, both machines | Preserved. E3 restores supplied shell. No global setup. |
| C1-C7 | Keep all as amended by RAT-192 and 1381. No forecasting access or dependence. |

Direct discussions with the owner and omissions most likely to recur:

1. **DB independence.** He endorsed "a separate database and analysis component, with its own identity
   and change consequences". An independent approval was left open in position v0.4, section 12.
   Shared INFRA approval in v0.3 narrowed this intent. I endorsed it once and withdrew that endorsement
   in 1392. Preserve separate approval, optional delivery and no recalculation as THREE distinct tests.
   No dependency on R-051, which is closed. No root word in research_command.py.
2. **Free work area.** The owner wants to CD once and work right there. No mandatory my_work, no
   auto-discovery of his scripts to run or curate and no registration. Optional personal archived/
   remains his. DB_ convention for supplied files grants no ownership. Under 1394-96 only explicit
   selection changes distribution. His selected files remain exempt from project coding practices.
   Entry 1396 restores freedom from approval. Git exposure and managed downstream replacement are real
   differences. Explain both before ratification. No extra configured working root or separate installation.
3. **Omitted archive and check files.** Restore versioned CREATE AND validation/check SQL, not just DDL.
   Current fixed names in system, version within and user_version, predecessors in system/archive with
   game and version in filenames, installed and available without Git. Keep corresponding view definitions,
   field meanings and check interpretation recoverable. No automatic migration. No second approved copy.
   Distinguish archive from the owner's archived/. Apply entries 1386 and 1388 to project SQL, including
   generated SQL. Check DQS support in the actual Python binding and shell route for supplied SQL.
4. **As at D.** Present versions through D are retrospective. Preserve what was on file as bookkeeping.
   Use D+1 forecast if appropriate, never its score or later summaries to select. Do not use full-file
   wins or later eligibility as if known then. Active-only selection conditions on survivors. Keep original
   rank gaps, retired competitors in reported populations, OV-1 exception, no invented method history.
   Keep both three leaders and a complementary group, inverse effects, no effect and "none" possible.
   Ranking measures themselves are a research avenue. No selection algorithm is ratified by this design.
5. **Evidence.** Keep samples, exclusions, uncertainty and common-draw versus whole-history comparisons.
   Label reported, CALC and exploratory values distinctly. Chat arithmetic on draw values is suggestive.
   For a kept answer retain SQL beside output with tree, game, original build, chosen file, definitions,
   inputs and exclusions. No query log. A carried research table can be older than its host. A future
   reviewed study may use a suitable verified database. No automatic study or feedback into forecasts.
6. **Stage 5.** A real memory clone, creation/population of research tables, save and reopen are mandatory
   trial objectives, subject to the 75% limit. Whether routine memory use is worthwhile stays open.
   Measure disk and RAM results, build/load, lookup, common-draw comparison, historical ranking question,
   backup/restore footprint and five-year extrapolation. Move equivalent i5 checks to stage 6 under E7,
   not out of scope. Interactive RAM shell stays tabled until after trial, never silently discarded.
7. **Narrowing avoided.** Raw Oz supplementaries for pattern research restored. Keep every applicable
   per-variant measure, ranking and sort. Hold to all validated retained endpoints in each tree without
   automatic ALL. Stage 2 counts show presence only. Preserve workbook-only summary deferral. Old notes
   0.9 still say stage 1 under way and supplementary research conditional. Mark those lines historical.
8. **Open differences for the owner.** In addition to 1395-96, call out the proposed tracked-only folder
   safeguard, independent shipment of owner files when DB omitted, their treatment in software copy,
   explicit LATEST for writes, automatic conflict save to a new name, single-file versus incompatible
   producer failures and the installed-RAM fallback. List any rejected option and its cost briefly.
   No added approval gates for private work.

### Minimum evidence for the next implementation stage

Use writer-generated invented rows including unscored and unattainable cases, cutoff, a missing middle
score endpoint, wrong per-kind columns, interrupted reporting, ties, multiple sorts, original denominator
and rank gaps after filtering. Exercise both games and a pending draw. Cover a query at D that would
change if later wins leaked in. Check regenerated diagrams and field mappings against the actual definitions.
Test the release matrix including an owner-only change, stale project approval, personal collision, stray
folder file, old backups, downgrade, same-size edit, save conflict and reopening the actual saved research.
No need for another process or registration system.

### Sources for external behaviour

- https://www.sqlite.org/download.html (Windows x64 tools and ZIP digest)
- https://sqlite.org/cli.html (startup and .read)
- https://sqlite.org/pragma.html#pragma_query_only (limits of query_only)
- https://docs.python.org/3/library/sqlite3.html (transaction control and executescript)
- https://git-scm.com/docs/gitignore (already tracked files)

Please revise both papers together with the differences and answers, then return for focused checking.
The owner alone ratifies and authorises work.

END.
