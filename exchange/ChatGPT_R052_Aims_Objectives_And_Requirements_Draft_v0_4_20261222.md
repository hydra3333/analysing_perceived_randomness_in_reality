# R-052 | Mining research results in each tree

**Consolidated position v0.4 | 22 December 2026 | Owner's working concept and separate projects**

This revision carries forward v0.3, including Claude's turn 5 concurrence on the earlier questions.
It records the owner's subsequent agreement in concept to the working arrangement below and explicit
decision to design and implement R-051 and R-052 separately. The new layout is an illustration.
No detailed design, file inventory, code, installation, data access or run is authorised.

## What this means in everyday use

From the tree's top folder you type `cd DB` once. Stay there to run the supplied commands, work in
SQL or Python and save your own BAT, Python and SQL files. There is no compulsory personal subfolder.
You can move old experiments into `archived` when you wish. The project's own installer supplies and
updates its tools and examples. Nothing needs a separate Windows installation.

You could later choose to include useful analyses with the software. A future study could use a suitable
checked database. Forecasting methods could never use it to see results ahead of their target.

**Owner decision.** Design, implement, test and release R-051 and R-052 separately. R-051 proceeds
on its own merits. Avoid making the later facility harder to provide, but do no advance database work.
There is no shared release, placeholder command or requirement to avoid a second full rebuild.

**Sequence.** R-052 is at the agreed conceptual stopping point. Return to R-051. Part 2 is background
information only. When R-052 resumes, consider what R-051 actually delivered and put the one corrected
field inventory to the owner for informed choice before detailed design.

| Standing | What it covers |
|---|---|
| Owner decisions | Entry 1347 on history, coverage choice and both meanings of three. Entries 1352-1355 on studies, simplicity and sequence. Standing scientific and operational rules continue. |
| Owner directions | Prevailing tree, in-tree working area, ordinary backup inclusion acceptable, portable tools, freedom over personal work, no forecast recalculation for changes confined to the facility. Dates may be omitted. |
| Agreed recommendations of both AIs | Use the owner's five objectives, R1-R19, checked rebuilds, separate software identity, existing lock during loading, useful coverage information, H1 subject to measurement, explicit build command preferred initially. |
| Owner's follow-up after v0.3 | Separate design and implementation confirmed. One working directory, DB_ for supplied commands there, and managed system and examples folders accepted in concept. See section 8. |
| Owner's earlier idea, entry 1356 | A separate DB category along the lines of INFRA. Its exact software identity and approval mechanism remain open. |
| Owner's limit, 17:13 | Any trial of an in-memory copy may use at most 75% of that machine's physical RAM. This applies on every machine. |
| Agreed clarifications | Identify which evidence matches, require positive game completion and keep valid installed records and backups readable across a change. |
| Open | Detailed coverage, implementation, exact names, release mechanics, build timing and each subsequent GO. |

# Part 1. What the owner wants to accomplish

For a short reading, see the opening summary, section 8 on the owner's work and section 13 for the
single list of differences. Sections 9 and 10 explain the infrastructure implications.

## 1. Aim in the owner's words

> To enable the owner to investigate the behaviour and performance of forecasting methods, individually and
> collectively, and use the resulting evidence to inform decisions about their development, evaluation and use.
> Importantly, you should be able to investigate questions neither AI nor you have yet thought of, without repeatedly
> assembling and reconciling hundreds of files.

**First application.** For one game, which three variants, if any, merit consideration for the next draw,
and on what evidence? Keep both meanings open. Three individual leaders may make nearly identical picks.
A group of three might contribute different strengths. The owner may find that no choice is justified.
The definition of "best", the selection rule and its later assessment belong to the investigation.

## 2. Objectives and requirements

O1 supplies the tool. O2 to O4 say what the owner wants to learn. O5 establishes how far the evidence can
be trusted. A numbers are local actions. Technical preferences are collected in section 6.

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
  output. No AI access to a real tree is assumed. DB Browser is optional and is not shipped.
- A3. Preserve owner work even when it sits beside supplied commands. Let the owner work from DB itself
  throughout a session. Use explicit project file ownership, not an enforced personal filing scheme.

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

**R7. Make exploration practical on both PCs.** One measured trial initially. Print load time, disk size,
peak memory and time for a lookup, a common-draw comparison and a historical ranking question. Estimate
five years by arithmetic, stating assumptions about retained reports and variants. Assess backup impact
before release. Set a target only if an actual question is slow. Consider a memory clone only for measured
benefit. On every machine the trial of an in-memory database may use at most 75% of that machine's
physical RAM (owner, 17:13, entry 1357). Use less if appropriate. The ceiling is not a target.

**R19. Portability, deployment and operation across research trees.** Retain this number under O1 so the
existing R1-R17 references remain stable.

The facility shall be portable and self-contained within the prevailing tree. It shall support development
in DEV, assessment in QA and operational use in either PROD. It shall require no separate installation and
participate in the project's normal release and installation arrangements. Changes confined to this
facility shall not cause recalculation of forecasting results. Section 8 illustrates the owner's preferred
workflow. No DB command in the tree root or change to the research dispatcher is assumed.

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
  reports or choices actually existed then. Label surviving contemporary evidence separately.
  Draw number is the only scientific time axis.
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
  can legitimately name another PC, an earlier version or no PC. For an answer worth keeping, a query
  file beside its output with the build identity shown by the launcher is enough. No query log, compulsory
  saving or database of answers.
- **R18. Explicitly identify unavailable history.** Let the owner ask which draws, variants, scores and
  reports are available, which are absent and why. Preserve useful coverage information for SQL and Python
  after a successful build. On failure provide diagnostics without publishing a defective database.

R5 decides whether the build can be used. R18 lets the owner judge whether it can answer a particular
question. A database can pass validation while lacking an optional historical ranking.

## 3. The five inventory questions in plain English

| Question | What it means to the owner | Current position |
|---|---|---|
| Q1. What goes in and what stays out? | Can I drill down from a ranking to a ticket and then to every number, including numbers never picked? Which figures would I still need to obtain elsewhere? | Use one corrected inventory v0.2 when R-052 resumes. The owner chooses coverage before design. |
| Q2. How much ranking history? | Can I see how a variant ranked at an earlier draw, or only its latest standing? What if no report was kept for that draw? | Recommend H1 subject to measurement. Import every column of each validated retained ranking CSV and show gaps. H2 keeps only the latest endpoint. H3 keeps selected columns across retained endpoints. |
| Q3. Include dates and write-times? | Do I need calendar dates or the time a record was written to study performance? | Owner accepts omission. Keep the result-on-file flag. Use draw number alone for science. See section 6 for any future administrative timestamps. |
| Q4. Include lists with no installed software? | Should leftover results for a variant the tree no longer has compete with its installed variants? | Recommend naming and counting them separately. A missing list for an installed variant that owes records is a fault. Retirement is a separate case. |
| Q5. Where does a build get its evidence? | Can I develop against DEV, assess QA and use either PROD without first finding a particular PC's backup? | Yes. Use the tree from which the facility runs. Read its research inputs under its existing lock. No mandatory ZIP or second source. |

There will be **one** detailed in/out list. Claude's inventory v0.1 must be read with F09-F13 until v0.2
incorporates them. In particular preserve exact values and actual identities, use physical CSV headings,
distinguish mid-ranks from places, name workbook-only omissions and keep raw Oz supplementary labels out
of mining. A report can exist for some draws only. Earlier arithmetic ceilings are not measured sizes.

## 4. What does "fully filled-in and consistent" mean?

**Proposed acceptance rule.** Every required fact in the declared scope is present exactly as required,
agrees with its source and related records, and belongs to a coherent game snapshot. All exceptions are
classified. Missing optional coverage is visible. No unresolved contradiction passes as good data.

### R5 and R18 actions

1. **Before loading a game**, hold the tree lock. Check its accepted results against the ledger and the
   matching science identity against the actual files, software and applicable roster. Require clear
   completion for this game in the latest job covering it. Look at the ending as well as failures. A
   STOPPED ending can coexist with an empty failure list. A note about backup or a job for the other
   game is not a covering job. Do not go back to an earlier success to excuse a later ambiguous attempt.
   If failed or unclear, say why and do not load that game. A warning alone need not invalidate it.
2. **During loading**, check consecutive draws, types, keys, digests, links to forecasts and outcomes,
   each required barrel, one score per label, ranking a permutation in non-increasing score order, TOP
   from the front and WORST from the back in reverse order. Preserve ties as supplied. Never rank again.
   Check report inventory, pending status, actual files, headers, keys and endpoints separately. Neither
   a clean job nor a science identity proves the reports are current.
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
| A recorded NO_FORECAST | Target accounted for. Keep the actual reason, including insufficient history or method failure. No ticket or outcome score. Distinguish a recorded METHOD_FAILED from an error that produced no record. |
| An expected target with no record | A hole. Do not infer a deliberate non-forecast. Reject the build. |
| FORECAST through N | Require exactly one matching outcome score. A scored division zero is a non-winning ticket. An absent score is a fault. |
| Due forecast at N+1 | Pending outcome. No result or score allowed. |
| Duplicate, unexpected key, broken link or conflicting value | Contradiction. Identify it and reject the build. |
| Report says missing after retirement | May be correct under the report's denominator even though no storage record is due. Preserve both meanings. |
| Earlier optional report never retained | Show unavailable. Do not assign a zero, borrow a later ranking or silently drop the draw from a comparison. |
| Stale, pending, malformed or blocked material | Identify separately. Never present it as current. Agree which optional failures permit a narrower build. |

Reuse the expected-versus-found comparison for R18. The owner can inspect coverage after a successful
load. A failed load gives the owner diagnostics without pretending the failed database is usable.
A missing report never authorises generating reports. If a required check fails, keep the previous
checked database and identify the draw it actually covers.

## 5. Constraints

- **C1.** Mode H is excluded. Leave sealed records untouched.
- **C2.** Never pool or align games. Preserve barrel meanings. Raw Oz supplementary numbers remain
  evaluator-only. Recorded supplementary match counts and divisions can inform evaluation.
- **C3.** Draw number is the only scientific time axis, never date.
- **C4.** The original text records remain authoritative. Read research inputs only. Write derived work
  in the designated area. Normal temporary use of the existing tree lock remains possible.
- **C5.** One consistent source per build, the prevailing tree. No borrowing from another tree.
- **C6.** Quote existing figures as reported. Identify new SQL analyses as exploratory. Label chat
  calculations from draw values "suggestive". Program review alone cannot establish predictive value.
- **C7.** No forecasting method or input supplied to one may depend directly or indirectly on the
  database, studies using it or the work area. Only permitted earlier draws may influence the target,
  including ties, seeds and cached inputs. TOP and WORST come from one frozen ranking per barrel.
  Studies and saved analyses may read the database. A study producing project results must be reviewed
  and use a checked build current for the evidence it uses. Its output cannot feed back into forecasts.

The owner may use discoveries to develop new methods under ordinary scientific review.
Use a focused isolation test with invented evidence. Hold permitted history and other inputs fixed.
Compare forecasts with the database area absent and again with arbitrary files in it. Forecast content
must be byte for byte identical. Exclude bookkeeping such as the time of writing. No database build
is needed for this test. Also review the actual input path, including any conditional access when
a usable database exists. Arbitrary files alone cannot exercise every such path. No monitoring of
personal files. No change to E_68 or its running order is implied.

## 6. Technical preferences and boundaries

Existing access rules stand. Neither AI contacts a lottery site or runs the results updater. No new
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

# Part 2. Infrastructure information for later R-052 work

R-051 proceeds separately. This part describes possible points of contact and creates no preparatory
work for R-051.

## 8. What the owner will notice

The owner said "I install nothing ... everything must be portable" and "I am unfussed about a rebuild".
Those fit together. Changing shared infrastructure can require a full rebuild in each tree. Once in
place, changing an installed analysis, SQL definition or loader alone must leave forecast results alone.

At 16:58 the owner independently suggested a separate category (entry 1356).

> I am beginning to think that maybe there could be a separate category for DB stuff maybe "DB" or
> something, similar in some ways to INFRA (and perhaps even having a bat or three living in root ... or
> not if that is more than simple to manage) which the installer recognises as separate and does separate
> things with ?

The owner's follow-up after v0.3 makes the distinction between two roots important. The **tree root**
contains DB alongside src. The **DB folder** is where the owner works, with supplied commands at hand.

### Preferred working concept, names illustrative

```text
DB/
    DB_BUILD.bat
    DB_OPEN.bat
    DB_QUERY.py
    my_query.sql
    compare_methods.py
    try_this.bat
    archived/
    examples/
    system/
```

| Location | Ownership and purpose |
|---|---|
| DB itself | The owner's everyday work area. Personal files may live directly here. No my_work folder, filing rules, registration, automatic execution, checks on analyses or housekeeping. |
| Supplied files directly in DB | Use DB_ for exposed BAT, Python or SQL files. Keep the prefix for supplied names by convention. The installer manages only explicitly supplied paths. |
| archived | Optional and personal. The owner alone decides what moves there and when. |
| examples | Managed examples supplied by the project's installer. Copy an example into DB to adapt it and keep personal edits through updates. |
| system | Managed implementation files, SQL, startup settings, documentation and portable tools. Meaningful names suffice inside managed folders, without repeating DB_. |
| Generated databases and temporary output | The facility owns only its identified outputs. They can be used from DB without changing directory. Their precise paths remain open. |

**Preservation rule.** Never replace DB wholesale or treat a DB_* match as proof of ownership. Never
delete or overwrite an unrelated file just because a release wants that name. If an incoming name
collides with personal work, leave it intact and explain the conflict. This applies to managed paths
and generated outputs as well. No automatic inventory of personal work is needed.

Within DB, only project-supplied files belong in release checks, software fingerprints and Git. Keep local output,
personal files and archives out. A rule ignoring the entire DB folder would also hide supplied files
in DEV unless the design provides for them. Normal backups may carry the whole area. A backup reads
bytes. It does not judge the owner's analyses. A normal copy between trees does not transfer personal
work or restore it from backup. Software copy must recognise the managed subset if it is to carry it.

"Installed" means supplied through the project's own installer. No separate setup or global changes.
Self-contained describes the owner's working experience. The facility still uses the prevailing tree's
Python, settings, lock and research evidence. Its absence must not alter forecasting behaviour.

**Example.** QA receives PROD data. QA's free work and checked database remain where they were. The next
query shows which evidence built that database. If the evidence has changed, the owner can still examine
the old snapshot or rebuild for QA. A reviewed study cannot treat that old copy as current. The copy
command has no database maintenance step.

## 9. Infrastructure needs and points of contact

| Need | R-052 when it resumes | Relevance to R-051, for information only |
|---|---|---|
| I1. Commands | Work from DB itself. Provide convenient build and query operations there. | R-051 chooses its own commands. No database launcher is due. |
| I2. Delivery | Supply and verify Python, SQL, BATs, documentation, startup settings and a portable shell. | A copy shortcut and an installed receiver have different needs. R-052 will assess delivery separately. |
| I3. Identity | Distinguish installed database software from forecasting, reporting and generated data. | Whichever project changes the parts preserves existing records and backups. No common release required. |
| I4. Working area | Protect personal work and generated outputs within DB. Manage only supplied paths. | Preserve unrelated files when copying. No database maintenance during copy. |
| I5. File forms | Address installed file kinds and generated-file scope. Keep personal work outside project file rules. | No database file rules for R-051. |
| I6. Consistency | Use normal tree entry and hold the existing lock throughout loading, acceptance and replacement. | Existing mutual exclusion is useful. No new database lock for R-051. |
| I7. Documentation | Explain commands, coverage, old snapshots, portability and personal work when the facility exists. | R-051 documents its own operations. |
| I8. Local runner | Protect private work and generated data. Name the area in the rulebook if needed, subject to owner ratification. | No access change for R-051. |
| I9. Testing | Use invented evidence in DEV, then ordinary QA assessment and deployment to both PRODs. | Each project demonstrates its own changes separately. |

**One rule for R-051.** Do nothing that makes the later facility harder to provide. For instance, keep
the existing practice of copying only what the operation names. No reserved folder, placeholder part,
advance design or change to R-051 is required merely because R-052 is planned.

R051-F01 to F06 remain in force. The release supplies the receiver and reader even when the interpreter
belongs to the target. Keep the independent archive check distinct from eligibility for a particular copy.
Preserve allowed directions, including no data-only copy into PROD. Cover the W3 notices as their own
question under REQ-10 and REQ-15. A compact presentation must retain distinct facts, remedies and recap.

## 10. What the code supports and where wording matters

Static reading at 2a006b5f. Paths here are under a_p_r_i_r_DEV unless stated. These findings qualify
Claude's turn 3 as amended by its sections 8 and 9 and turn 5 at e6369ff6. No design is approved.

**F1. One lock is enough for participating commands.** CA-05, I6. In src/research/tree_lock.py,
enter_tree checks settings and working folders. tree_lock provides actual exclusion. Follow the normal
entry checks in src/research_command.py, including applicable installed software checks. A query of the
snapshot alone needs no long tree lock. Comparing with live files is a separate observation. If the
tree is busy or evidence cannot be compared, say "not checked". Never hold the lock through a shell
session. The load must not replace an open database unsafely. Keep the owner's single-access assumption.

**F2. Positive completion matters.** CA-05 supplies necessary source checks, not sufficient acceptance.
src/research/reader.py results_on_file checks the master and ledger. In research_job.py lines 1269-1298
a game can end STOPPED without an entry in failed. The log has job-wide how and games, plus endings and
failure text. In the latest job covering the game require its own clear finished ending and no failure
for it. A STOPPED, missing or ambiguous ending cannot pass. A clearly unrelated game failure need not
reject this game.
forecast_engine.py can return a recorded METHOD_FAILED. research_job.py lines 805-813 can instead leave
no line at all. R5 and R18 must keep those cases distinct. readout.py lines 111-115 settle WORST order.

**F3. The freshness message needs a narrower claim.** CA-08. A reports-only run can add an earlier
ranking without changing the last draw, results version, digest or SCIENCE_IDENTITY.json. See
src/research/science_identity.py identity_of, src/reporting/inventory.py document and report_job.py
lines 580 and 672. Also a changed loader may interpret the same evidence differently.

At opening show the snapshot's tree, game and last draw. Show one line each for the accepted results,
science identity, report inventory and facility definitions. Use "matches" or "differs" for compared
markers, "not loaded" for omitted material and "not checked" when the tree is busy or a comparison
cannot be made. Missing required evidence cannot be called a match. This is a comparison at opening,
not a guarantee that every file is intact or all historical endpoints exist. No per-query hashing of
reports. A reviewed study must establish suitability for the inputs it uses. No general query policing.

**F4. Changing software identity needs a safe transition.** The five release parts in
installer/layout.py are engine, updater, reporting, root and installer. The installed record instead
expects exactly engine, updater, reporting and launchers, with methods separately recorded
(src/research/installed_record.py lines 41 and 93-104). Adding one entry to layout.PARTS alone cannot
work. deploy/release_tools.py, installer/planner.py and installer/release_check.py explicitly enumerate
parts. DEV approval, packaging, receipt, verification, removal and installed identity must agree.

For example, simply adding a required part makes yesterday's valid installed record unreadable to the
new reader. installer/receiver.py lines 183-186 treats a rejected record as missing. check_older lines
391-392 then has no previous release to compare. installer/copying.py lines 117-122 and 186-196 can
reject yesterday's software backup. **A record or a backup valid before the change stays readable after
it.** Whichever project first changes the parts must explain how it preserves this and the release-order
safeguard. Readability does not override copy eligibility. For example, recognise an older record format
without the DB part as predating that installation. Never excuse a missing required part in a new record.
This is an illustration only. No permanent compatibility service is proposed.

**F5. Rebuild costs depend on files edited.** src/research/code_identity.py is an engine file.
Changing its LAUNCHER_FILES list changes the engine. Changing only the bytes of an existing listed BAT
changes its launcher identity. ROOT_FILES also includes the manual and two examples outside that list.
The manual is the useful comparison. README is outside it. Adding a command word to
src/research_command.py also changes the engine because infrastructure_files includes that program.
A BAT starting a program outside the engine can avoid that edit. Adding its name to LAUNCHER_FILES
still changes the engine. Listing it in installer/layout.py ROOT_FILES alone avoids that particular
edit but does not by itself give it the installed launcher checks. Confirm delivery and verification
together. An install can run the job with --no-update and find no forecasts owed.

The new working concept makes P3 (a component outside src) a natural candidate to examine first.
A DB-local BAT can call software in its own system folder. This avoids requiring a new top-level BAT
or a new command word merely to expose that operation. Today's copy of src and named root files
would not automatically carry such a component. Assess that cost against P1 (a separate part under src
with DB-local entry points). P2 would couple analyses to report regeneration. The working arrangement
does not choose an internal architecture. Changes to installed_record.py or other engine files can
still trigger a rebuild. Separate releases may entail separate rebuilds.

**F6. Copies and backups have different reach.** CA-07/09/12. installer/copying.py lines 601-643 replaces
src wholesale on software copy and handles named root files. Data copy replaces variants and ov1 and
copies result files, science identities and the marker. Keep personal and generated work outside
all wholesale replacements.
src/research/backup.py files_to_back_up generally carries it, subject to environment, lock and cache
exclusions. installer/zip_check.py checks and stages the archive as a whole. Include backup and staging
space in the trial before release. Altering backup.py changes the engine. DEV's own .gitignore exists.
Keep local data out of Git without editing the frozen top level.

**F7. File form applies by scope.** I5. Read doc/FILE_FORM_STANDARD_v0_2.md sections 3B and 6 with
doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md (RAT-142). deploy/file_form.py FORM_BY_SUFFIX and
faults_of_file refuse unknown kinds presented for checking. Installed .sql needs a text rule, UTF-8
without BOM and CRLF. A shipped .exe needs binary treatment. Account for the actual startup file too,
perhaps ordinary SQL. A generated database is binary. It does not follow that the software checker
walks a separate generated folder. Define that scope explicitly and add only rules actually needed,
by owner decision. No extension checks on personal work. No blanket binary exception.

**F8. Portability and simplicity.** CA-02/03/10/11. Use the tree's Python and a supplied portable shell.
Check the SQLite versions used by Python and the shell separately on both machines when authorised.
Confirm origin, dependencies, distribution and updating before supplying the executable. No separate
installation for the owner. Neither the acquisition route nor committing a binary has been decided.
An optional GUI adds no delivery obligation. An explicit build command initially keeps a database
failure separate from the research job's outcome. No automatic study dependency is introduced.

# Part 3. Decision and deferrals

## 11. Position reached

The three review questions are resolved in F2, F3 and F4. The owner agreed to the DB working concept
and explicitly confirmed separate designs and implementations. This records the point to pause R-052.
It does not claim formal ratification of the complete text or any technical changes.

Claude can point the living notes at this paper, record the owner directions and update H-1.
Next comes Claude's R-051 options paper addressing R051-F01 to F06, reviewer assessment and the owner's
formal decision before shared changes. No R-052 design work is needed in that round.

## 12. Deliberately open

- After the pause, R-051 options first, joint review and owner decision. No assumption that a root
  shortcut or a fully installed receiver has already won.
- On resuming R-052, Claude prepares field inventory v0.2, the sole in/out list. The owner chooses
  coverage. Count on the owner's GO. Revisit H1 if scale requires it.
- Detailed design then covers modelling, keys and NULLs, one database per game, loader and SQL, views,
  names, directories, exact status comparisons, failure policy, memory use and build timing. Keep the
  owner's draft model as a discussion starter. No schema or command name is frozen here.
- Decide whether DB needs its own DEV approval like INFRA, how to package the managed subset,
  how to preserve existing records and backups, and how supplied commands find the tree's resources.
  No separate approval procedure for personal analyses.
- Decide the package route, executable source and Git treatment, rule amendments, measurement and
  rollout separately. No new method template requirement.

## 13. One list of differences from earlier proposals

- The tool is O1, comparison O4 and quality O5. H1-H3 denote history options.
- The initial three can be individual leaders or a complementary group, with no guaranteed worthwhile pick.
- Earlier draw queries use current versions and distinguish surviving evidence of what was known then.
- Retain the owner's field prefixes and exact source headings. SQL and Python are required, a GUI is optional.
- Prefer full number detail and validated retained ranking history, subject to the single later coverage decision.
- Correct raw Oz labels, header/status assumptions, physical CSV order and workbook-only omissions per F09-F13.
- Omit dates and write-times. Sortable text for possible future administration adds no scientific field.
- Identify lists without installed software separately. Point to manuals and specifications rather than importing them.
- R5 adds source, structural and post-load checks beyond join counts. Never re-rank or resolve ties again.
- Require a completed game, not just a surviving identity or absence of failures in one log field.
- R18 reuses validation to explain unavailable history, including retirement, recorded inability and genuine holes.
- R17 needs no query register. R7 begins with one measured trial and simple growth arithmetic.
- R19 uses each prevailing tree under its own lock instead of a nominated PROD ZIP.
- In-tree working files replace external scratch. Normal backup inclusion is acceptable.
- Portable supplied tools replace any separate installation. Acquisition and Git treatment remain open.
- C7 allows saved analyses and studies while excluding direct and indirect forecast access.
- The free work area has no administrative controls. Installed things follow ordinary delivery.
- Compare forecast content with the area absent and with arbitrary files present. Review the input path too.
- Show four comparisons at opening, including reports and facility definitions. Avoid a blanket currency claim.
- Prefer an explicit build initially. Timing stays open and failure must not change research job results.
- Reconsider the earlier P1 preference in light of DB-local commands. Internal packaging remains open.
- A valid installed record or backup must stay readable after a change to the parts.
- Adding a command word in research_command.py also changes the engine fingerprint.
- Keep the owner's DB category idea open. The preferred place for its commands is now DB itself.
- Apply the amended file standard by actual scope. Protect generated data in Git and the local runner rules.
- The owner confirmed separate R-051 and R-052 design and implementation. No joint release or groundwork.
- Part 2 is information only. Two full rebuilds may be needed.
- The owner capped an in-memory trial at 75% of physical RAM on each machine.
- DB itself is the personal work area. No compulsory my_work folder. An archive is optional.
- Supplied BAT, Python and SQL files directly in DB use DB_ by convention. The prefix grants no ownership.
- The project installer supplies system and examples. No redundant prefix is needed inside them.
- Preserve personal files on collision. No wildcard replacement, wholesale DB replacement or personal checks.
- Pause at the agreed concept. Choose detailed coverage when R-052 resumes, before design.

## Sources and reconciliation

Based on v0.3 at 1e4a0ca2, decision log entries 1344-1357 and the owner's later instructions in chat 29.
The owner's doc/draft_data_model_thoughts is exploratory. Earlier papers under exchange/ follow.

| Paper | Contribution here |
|---|---|
| ChatGPT_R052_Aims_And_Evidence_20261221.md | Research questions, fair comparison and the meaning of history. |
| ChatGPT_R052_Structure_And_Inventory_Review_20261222.md | F01-F13 accepted. Backup preference superseded. Evidence appendix retained there. |
| ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_1_20261222.md | Base text and numbering retained. Duplicate inventory removed. |
| R052_Results_Database_Notes.md | Owner's words and settings, especially sections 0, 0.4, 0.6, 0.7, 3 and 3A. |
| Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md | Starting inventory as corrected. See CLAUDE_WEB_TOOLS/r052/report_columns_output_20261222_v2.txt. |
| Claude_R052_Turn_3_Response_To_Consolidated_Draft_20261222.md | Sections 8-9 supersede earlier proposals. CA-01/12 revised, CA-02 to 11 incorporated with the qualifications above. |
| ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_2_20261222.md | Position at 1b8f91ea. Its three questions are closed. |
| Claude_R052_Turn_5_Concurrence_With_Position_v0_2_20261222.md | Concurrence, E1-E7 and the owner's proposals and memory limit. |
| ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_3_20261222.md | Earlier joint position. The subsequent owner directions are incorporated here. |
| ChatGPT_R051_Commands_Inventory_Review_20261221.md | R051-F01 to F06, accepted at entry 1342. |

This turn is a static review and reconciliation. No new executable check, operational data read or run.

END.
