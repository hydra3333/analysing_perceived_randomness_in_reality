# R-052 | Mining research results and the overlap with R-051

**Near-final consolidated position v0.2 | 22 December 2026 | Reviewer turn following Claude's turn 3**

For Claude's concurrence, then the owner's agreement. Three questions in Part 3 remain provisional.
This paper replaces the working proposals in the earlier papers where they differ. It does not change
a ratified rule, settle field coverage or authorise design, code, access to records, installation or runs.

## What agreeing to this paper would mean

You could build a checked database from the tree you are working in, open it and ask your own questions.
You could save a promising query, or one that showed nothing, wherever you like in your free work area.
You could later choose to include useful analyses with the software. A future study could use a suitable
checked database. Forecasting methods could never use it to see results ahead of their target.

**What R-051 needs to know now.** Leave room for building and querying at the top of every tree.
Keep installed files separate from the owner's work. When changing the installer, preserve its ability to
recognise existing trees and backups. A copy must leave the owner's work alone even when it changes the
evidence behind the database. R-051 need not implement any database feature.

**Sequence agreed by the owner.** Settle this position first. On the owner's acceptance, pause R-052.
Reconsider R-051 with Part 2 in hand. Resume R-052 with one corrected inventory for the owner's choice
before detailed design. The owner is comfortable with a rebuild. There is no reason to rush either
project into the other's release to save one.

| Standing | What it covers |
|---|---|
| Owner decisions | Entry 1347 on history, coverage choice and both meanings of three. Entries 1352-1355 on studies, simplicity and sequence. Standing scientific and operational rules continue. |
| Owner directions | Prevailing tree, in-tree working area, ordinary backup inclusion acceptable, portable tools, freedom over personal work, no forecast recalculation for changes confined to the facility. Dates may be omitted. |
| Agreed recommendations of both AIs | Use the owner's five objectives, R1-R19, checked rebuilds, separate software identity, existing lock during loading, useful coverage information, H1 subject to measurement, explicit build command preferred initially. |
| Reviewer's proposed clarifications | The limits of a freshness message, positive job completion and a safe transition for existing installations and backups. See Part 3. |
| Open | The owner's acceptance of this paper, detailed scope, implementation choices, timing and every subsequent GO. |

# Part 1. What the owner wants to accomplish

For a short reading, start with the summary above, then sections 8-9 (the overlap), 11 (the three
questions) and 13 (what changed). Section 10 gives the code evidence for the two reviewers.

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

**R7. Make exploration practical on both PCs.** One measured trial initially. Print load time, disk size,
peak memory and time for a lookup, a common-draw comparison and a historical ranking question. Estimate
five years by arithmetic, stating assumptions about retained reports and variants. Assess backup impact
before release. Set a target only if an actual question is slow. Consider a memory clone only for measured
benefit within the machine's budget. The owner mentioned 24 GB of 32 GB in the initial sketch, not a
requirement for the i5.

**R19. Portability, deployment and operation across research trees.** Retain this number under O1 so the
existing R1-R17 references remain stable.

The facility shall be portable and self-contained within the prevailing tree. It shall support development
in DEV, assessment in QA and operational use in either PROD. It shall require no separate installation and
participate in the project's normal release and installation arrangements. Changes confined to this
facility shall not cause recalculation of forecasting results. Part 2 describes the shared needs.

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
At build time use a focused isolation test with invented evidence. For the same permitted history,
forecasts must work unchanged with the database absent or populated with different later outcomes.
Review the actual input path too. An import check alone would miss indirect inputs. No monitoring of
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

# Part 2. What each tree needs and where R-051 overlaps

## 8. What the owner will notice

The owner said "I install nothing ... everything must be portable" and "I am unfussed about a rebuild".
Those fit together. Changing shared infrastructure can require a full rebuild in each tree. Once in
place, changing an installed analysis, SQL definition or loader alone must leave forecast results alone.

| In each tree | What happens to it |
|---|---|
| Installed things | Supplied Python, SQL, BATs, text, Markdown, startup settings, portable shell and useful analyses travel with releases. Kept null findings are welcome. Normal software rules apply. |
| Generated database and temporary files | The facility creates and replaces its own derived files. Installation and copying must leave this working area alone. A database may then describe older evidence. |
| Free work area | The owner's personal space for anything. No required names, registration, headers, approval, automatic discovery, validation, cleanup or deletion. The owner may explicitly open or run a file. Ordinary backups may carry it. |

The two kinds of human work are installed and personal. Generated files are disposable output, never
a third class of personal work. Nothing automatically executes files found in the free area. A backup
reads bytes and a ZIP check checks the archive. Neither judges the owner's analyses. Copying data from
one PC to another does not transfer the source owner's free area into the target or restore saved work.

**Example.** QA receives PROD data. QA's free work and checked database remain where they were. The next
query shows which evidence built that database. If the evidence has changed, the owner can still examine
the old snapshot or rebuild for QA. A reviewed study cannot treat that old copy as current. The copy
command has no database maintenance step.

## 9. The hand-off to R-051

| Need | R-052 requires | What R-051 should do about it |
|---|---|---|
| I1. Commands | Make building for a game and opening the shell easy to find from the root. | Direct overlap. Settle the common way to expose commands. Two operations need not mean two new BATs. |
| I2. Delivery | Supply and verify the installed files including a portable command-line program in every tree. | Conditional overlap. If the copy command brings receiver code into the tree, cover how it arrives and is checked. A shortcut to a release is different. |
| I3. Identity | Distinguish installed database software from forecasting and reporting software and from the data it produces. | Coordinate shared engine edits and installation checks. Account for existing records and backups. Share a rebuild if convenient. |
| I4. Working area | Keep generated and personal files separate from installed software, research inputs and Git. Normal backups can include them. | Direct overlap. Leave target work intact for data, software and combined copies. Retain the existing distinction between backup contents and copy scope. |
| I5. File forms | Cover the actual new installed file kinds and state the scope for generated files. Exclude personal work from project file rules. | Usually R-052 alone. If R-051 changes the same checks, coordinate them. No general relaxation for unknown files. |
| I6. Consistency | Use normal tree entry and the existing lock throughout loading, including acceptance and replacement. | Shared behaviour, no new lock. Copy and load must exclude each other. The independent ZIP check must still work without a healthy tree. |
| I7. Documentation | Explain commands, coverage, stale snapshots, portability and personal versus installed files. | Direct overlap. Include the planned operations in command discovery. Publish actual instructions when available. |
| I8. Local runner | Protect real generated data and private work under existing access boundaries. | R-052 issue. Name the area in the runner rulebook if needed, for owner ratification. No wider permission. |
| I9. Testing | Invented evidence in DEV, ordinary QA assessment and deployment to both PRODs. | Shared cases for copy boundaries, locking and old records if affected. Database validation and forecasting isolation stay with R-052. |

**The minimum for R-051.** Address command discovery and copy behaviour. If changing delivery or software
identity, explain how existing releases, trees and backups are treated. Identify engine edits and costs.
Do not create an empty sixth component, stub commands, a generic extension framework or a database
dependency just to anticipate R-052.

R051-F01 to F06 remain in force. The release supplies the receiver and reader even when the interpreter
belongs to the target. Keep the independent archive check distinct from eligibility for a particular copy.
Preserve allowed directions, including no data-only copy into PROD. Cover the W3 notices as their own
question under REQ-10 and REQ-15. A compact presentation must retain distinct facts, remedies and recap.

## 10. What the code supports and where wording matters

Static reading at 2a006b5f. Paths here are under a_p_r_i_r_DEV unless stated. These findings qualify
Claude's sections 3 and 4 as amended by sections 8 and 9. They are requirements advice, not a code plan.

**F1. One lock is enough for participating commands.** CA-05, I6. In src/research/tree_lock.py,
enter_tree checks settings and working folders. tree_lock provides actual exclusion. Follow the normal
entry checks in src/research_command.py, including applicable installed software checks. A query of the
snapshot alone needs no long tree lock. Comparing with live files is a separate observation. If the
tree is busy or evidence cannot be compared, say "not checked". Never hold the lock through a shell
session. The load must not replace an open database unsafely. Keep the owner's single-access assumption.

**F2. Positive completion matters.** CA-05 supplies necessary source checks, not sufficient acceptance.
src/research/reader.py results_on_file checks the master and ledger. In research_job.py lines 1269-1298
a game can end STOPPED without an entry in failed. The log has job-wide how and games, plus endings and
failure text. Require evidence that the relevant game finished. Do not infer success from silence or
reject it solely because a clearly separate game failed. Ambiguous means stop for that game.
forecast_engine.py can return a recorded METHOD_FAILED. research_job.py lines 805-813 can instead leave
no line at all. R5 and R18 must keep those cases distinct. readout.py lines 111-115 settle WORST order.

**F3. The freshness message needs a narrower claim.** CA-08. A reports-only run can add an earlier
ranking without changing the last draw, results version, digest or SCIENCE_IDENTITY.json. See
src/research/science_identity.py identity_of, src/reporting/inventory.py document and report_job.py
lines 580 and 672. Also a changed loader may interpret the same evidence differently.

Use the existing build details. Show game, origin and endpoint. Compare the proposed science markers
and, where reports are loaded, the report inventory and relevant build definition. Say which markers
match, differ or could not be checked at opening. Identical markers do not prove every file is intact
or that all historical endpoints exist. Do not hash all reports at every query. A reviewed study must
establish that the checked build is suitable for the inputs it actually needs. No general query policing.

**F4. P1 is the leading option, with a transition to explain.** The five release parts in
installer/layout.py are engine, updater, reporting, root and installer. The installed record instead
expects exactly engine, updater, reporting and launchers, with methods separately recorded
(src/research/installed_record.py lines 41 and 93-104). Adding one entry to layout.PARTS alone cannot
work. deploy/release_tools.py, installer/planner.py and installer/release_check.py explicitly enumerate
parts. DEV approval, packaging, receipt, verification, removal and installed identity must agree.

For example, simply adding a required part makes yesterday's valid installed record unreadable to the
new reader. installer/receiver.py lines 183-186 treats a rejected record as missing. check_older lines
391-392 then has no previous release to compare. installer/copying.py lines 117-122 and 186-196 can
reject yesterday's software backup. A real transition must preserve the release-order safeguard and
explain which older backups work with which receiver. Do not infer that every old archive is unusable.
A data-only copy and an independent ZIP check are different cases. No new permanent compatibility
service is proposed.

**F5. Rebuild costs depend on files edited.** src/research/code_identity.py is an engine file.
Changing its LAUNCHER_FILES list changes the engine. Changing only the bytes of an existing listed BAT
changes its launcher identity. ROOT_FILES also includes the manual and two examples outside that list.
The manual is the useful comparison. README is outside it. A new root operation does not inherently
force an engine change. Adding a new launcher through today's usual list does. The job may run with
--no-update and find no forecasts owed.

Prefer P1, a separately identified component under src excluded from the engine, like reporting and
updater. Its introduction entails shared changes. A change solely inside it thereafter need not touch
the engine. P2 couples analyses to report regeneration. P3 outside src is possible but cannot promise
zero rebuilds if installed_record.py or other engine files change. No guarantee of one rebuild across
two separately scheduled releases. The historical T046 timing is not a forecast for 106 variants or the i5.

**F6. Copies and backups have different reach.** CA-07/09/12. installer/copying.py lines 601-643 replaces
src wholesale on software copy and handles named root files. Data copy replaces variants and ov1 and
copies result files, science identities and the marker. Keep the area outside all replaced paths.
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

# Part 3. What remains to settle

## 11. Questions for Claude in one turn

These are the only outstanding wording questions from this review. Please concur or give replacement
wording by number. The proposed answers are already reflected above.

1. **Can we say what matched instead of promising "current" on science markers alone?** Include report
   inventory when relevant and the applicable build definition. An old snapshot remains available for
   exploration. A reviewed study requires suitable current inputs. See F3.
2. **Do we agree that a game must positively finish?** Check its ending and failures together, separately
   from report coverage. An empty failed list alone cannot pass a stopped game. See F2.
3. **May R-051 limit its preparation to what its chosen solution actually needs?** Preserve copy boundaries,
   address old installed records and backups if the format changes, and coordinate engine edits where
   useful. Avoid promising a joint release, compulsory new part or a fixed number of file kinds. See F4-F7.

No further owner question is needed to draft this position. After concurrence the owner can decide
whether Parts 1 and 2, the deferrals and the differences below are the agreed point at which to pause.
Acceptance would not ratify changes to the installer, file standard, runner rules or shared software.

## 12. Deliberately open

- After the pause, R-051 options first, joint review and owner decision. No assumption that a root
  shortcut or a fully installed receiver has already won.
- On resuming R-052, Claude prepares field inventory v0.2, the sole in/out list. The owner chooses
  coverage. Count on the owner's GO. Revisit H1 if scale requires it.
- Detailed design then covers modelling, keys and NULLs, one database per game, loader and SQL, views,
  names, directories, exact status comparisons, failure policy, memory use and build timing. Keep the
  owner's draft model as a discussion starter. No schema or command name is frozen here.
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
- Display the snapshot and relevant evidence comparisons. Science markers alone cannot certify report freshness.
- Prefer an explicit build initially. Timing stays open and failure must not change research job results.
- Prefer P1. Initial shared changes may rebuild forecasts. Later facility-only changes must not.
- Existing installed records and software backups require transition consideration if the parts change.
- Apply the amended file standard by actual scope. Protect generated data in Git and the local runner rules.
- R-051 accommodates shared needs without prebuilding R-052 or depending on a combined release.
- Settle this position before pausing R-052. Choose detailed coverage when it resumes, before design.

## Sources and reconciliation

At main 2a006b5f, decision log entries 1344-1355, especially 1347, 1350 and 1352-1355.
The owner's doc/draft_data_model_thoughts is exploratory. Earlier papers under exchange/ follow.

| Paper | Contribution here |
|---|---|
| ChatGPT_R052_Aims_And_Evidence_20261221.md | Research questions, fair comparison and the meaning of history. |
| ChatGPT_R052_Structure_And_Inventory_Review_20261222.md | F01-F13 accepted. Backup preference superseded. Evidence appendix retained there. |
| ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_1_20261222.md | Base text and numbering retained. Duplicate inventory removed. |
| R052_Results_Database_Notes.md | Owner's words and settings, especially sections 0, 0.4, 0.6, 0.7, 3 and 3A. |
| Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md | Starting inventory as corrected. See CLAUDE_WEB_TOOLS/r052/report_columns_output_20261222_v2.txt. |
| Claude_R052_Turn_3_Response_To_Consolidated_Draft_20261222.md | Sections 8-9 supersede earlier proposals. CA-01/12 revised, CA-02 to 11 incorporated with the qualifications above. |
| ChatGPT_R051_Commands_Inventory_Review_20261221.md | R051-F01 to F06, accepted at entry 1342. |

This turn is a static review and reconciliation. No new executable check, operational data read or run.

END.
