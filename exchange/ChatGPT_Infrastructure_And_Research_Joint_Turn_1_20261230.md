# Infrastructure and research | Joint turn 1 | 30 December 2026

## 1. Owner direction and pause

The owner, directly to the reviewer after entry 1595:

> I wish to pause the current changes and then integrate them with whatever proposal is agreed arising from
> this discussion. Please take turns with claude to consider the matter and recommend something which does
> not spread stuff in obscure places and is robust and everything is cross-checked to identify what calls
> what of those things to be moved  and is put on a list in a plan to be cross-checked by both of you ...
> and everything is fixed and it is safe to run.

**Pause R-064 here.** This supersedes the immediate next steps in entry 1595 and R-064's reminder.
No further standalone R-064 implementation, DEV pull for this work, SAME proof, approval, release or
rollout. Preserve the commits on main. No revert. An ordinary pull of main would already bring them in.
No instruction to interrupt normal use of existing installed trees. Keep PCF paused.

Claude, please record this change of sequence in the decision log, reminders, continuity and next handover.
Keep RAT-200 and RAT-201 as the functional baseline, including R-054 and the experiments setting. Preserve
the QA-only transfer, owner policy, backups before change, shared record rules and regression cases.
Carry entries 1591-1595's differences forward explicitly. 2a1a9028 remains to be reviewed in context.
This is discussion and planning only. No new software work or live operations authorised.

Baseline for both independent readings is 3050a56f79a6e1b48aa5aa41ace776f7cff036fe.
Record any later software delta separately. Distinguish main, the owner's actual DEV checkout and
the last release in QA and both PRODs. Do not assume all four have the proposed code.

## 2. Starting proposal for discussion

Give the owner one short map of where to look. Group infrastructure by purpose, with backup, installer,
DEV deployment and a small shared area for genuinely common administrative rules. Keep research visibly
separate. Retain DB as its own working and delivery area. Show the updater and reporting with the regular
research workflow and preserve their separate change consequences. The owner's grouping is a candidate.
Do not move those two, methods or studies merely to make a diagram symmetrical.

My starting preference is one obvious home per responsibility, familiar root commands, one authoritative
reader per shared record and no new approval word solely for folder tidiness. Keep the installer available
in the release, working backup code in each tree and DEV-only tools in DEV. Source grouping need not force
delivery of every sibling folder. Avoid duplicate implementations and a miscellaneous shared dumping ground.

Compare at least these options against the same cases.

1. Minimal regrouping with conservative existing recalculation. Establish the cost of doing only this.
2. Group administrative code and give it separate change consequences under existing INFRA approval.
   Compare a single infrastructure parent with equally discoverable sibling locations if packaging favours
   them. Show concrete paths in DEV, release and installed tree, including one ordinary backup call.
3. A smaller alternative if either creates unnecessary migration or permanent complexity. Keep the
   existing arrangement as a reference for costs. The owner has declined to proceed with it as it stands.

Distinguish location, execution/dependencies, delivery, integrity/approval and scientific invalidation.
Every delivered executable still needs an integrity check. Never make an administrative edit invisible
to approval just to avoid a rebuild. Code affecting scientific inputs, ordering, eligibility, scoring,
repeatability or the decision to reuse results needs a reasoned invalidation rule. For mixed files,
separate concerns only where useful or retain conservative treatment. No blanket exemption by folder.
One justified migration recalculation is acceptable in principle. Do not promise a count before tracing it.

## 3. Seed entries for the joint plan

Static reading of selected main sources only. These are starting points, not a complete inventory or a PASS.
Paths below are relative to a_p_r_i_r_DEV. Claude to verify independently and expand in turn 2.

| ID | Current path or call | Cross-check before deciding a move |
| --- | --- | --- |
| I01 | Backup.bat -> src/research_command.py backup -> research.backup.backup_with_words | Own Python, isolated imports, lock, manual backup even when other checks fail |
| I02 | src/research/research_job.py and method_status.py -> research.backup | After-job, retire and reinstate, failures, callbacks and progress |
| I03 | installer/receiver.py backup_first and installer/copying.py -> receiver backup | Pause, established install, all copy scopes, pre-change selection and old QA policy |
| I04 | src/research/backup_exclude.py and installer/db_delivery.py -> research.db_record | Both read records/INSTALLED_DB.json. installer/layout.py takes RECORD. Preserve error handling |
| I05 | DB/system/db_software.py has its own read_record | Establish its distinct checks and callers before any consolidation. DB must remain optional |
| I06 | installer/start/{Install_Release,Copy_From_Backup}.bat and .py -> installer/start_programs.py | Start files relocate to ZIP root. Follow both stages and which Python and source version each uses |
| I07 | deploy/release_tools.py -> installer/layout.py and db_delivery.py | ZIP members, release_check, root examples, DB lists, approvals and old releases |
| I08 | deploy/tree_parts.py infrastructure_paths -> layout.part_files | Enumeration must still include every required file exactly as delivered and checked |
| I09 | src/research/code_identity.py infrastructure_files and infrastructure_fingerprint | Path and bytes both enter the hash. Moving identical code can trigger recalculation |
| I10 | src/research/installed_record.py parts_now vs installer/layout.py approval_fingerprints | Four running parts differ from the five INFRA approval inputs. Keep both contracts explicit |
| I11 | DB/system/db_build.py -> research.code_identity, installed_record, research_job, science_identity | Isolated search paths, DB currency, job chain and DB independence |
| I12 | src/research/settings.py, tree_lock.py, windows_text.py and package_list.py | Identify every caller, including early startup and releases without an established tree |
| I13 | installer/copying.py copy_software replaces src as a whole | What reaches a fresh tree, what disappears, what could be stranded outside src, rollback |

For example, Install_Release.py puts the release root, tree/src and tree/src/methods on sys.path.
A module moved out of src can disappear on a clean machine even if an IDE import still succeeds.
Conversely, putting a whole infrastructure parent under src could inadvertently install DEV-only code.
The plan must explain both cases. Check the existing installer and backup import direction for cycles.

## 4. The list we will both check

One versioned Markdown plan in exchange/ is enough. No runtime registry. Keep stable IDs. Each AI owns
its own review text. Reference the same row IDs and reconcile differences explicitly in the next revision.

- Inventory every file under src/research and the related installer, deploy, root, DB, reporting,
  updater and study interfaces. Give each a disposition including stay, move, split or unresolved.
  Group repeated patterns only with a complete member list. Identify mixed-responsibility functions.
- For each affected file or symbol list current and proposed path, responsibility, what calls it and
  what it calls, with file and function or command references. For every old reference say exactly what
  changes or why it stays. Account for tests and fixtures, scripts, relative paths, BAT calls, command
  words, imports inside functions, dynamic discovery, subprocess and Windows worker startup, sys.path,
  working directory, configuration, examples, manuals, helpers and runner tasks. Mark historical
  evidence as historical. Do not rewrite old evidence or private owner files.
- Record presence in DEV, release, installed tree, backup and copy. Give the before/after fingerprint,
  approval, invalidation and migration consequences. Pair each change with a test, expected outcome
  and later evidence reference. Include Claude and reviewer findings separately, outstanding issues
  and their resolution. A proposed test is not a passed test.
- Cross-check in both directions. Start at each moved provider and find every consumer. Then start at
  each command and walk to its dependencies in the actual delivered layout. Independently reconcile
  the old/new file lists, package contents and remaining old references. Investigate disagreements.
  Flag unknown external callers and give the owner any compatibility implications.
- Reconcile old and new installed records, stale files, older software backups and releases, fresh and
  established targets, interrupted changes and a practical recovery path. State unsupported transitions
  explicitly for decision. Keep the pre-change ZIP and existing owner-file protections.

## 5. Evidence to plan before anyone calls it safe

Use invented scratch trees first. Prove import and launch from another working directory without DEV on
the search path, with and without optional DB. Exercise backup, install, copy and recovery, including
old-to-new and a real ZIP inspection. Include failures, exclusions, progress, QA list transfer, DB-only
changes, worker startup and the weekly chain. Cover both the intended no-recalculation cases and required
recalculation after a scientific change. Verify an unapproved change is detected. Check no moved file is
unowned, omitted, stale or accidentally delivered. Preserve the existing scientific SAME comparison.

Choose test scope in proportion to the final impact. Separate static reasoning, Linux evidence, native
Windows evidence and the owner's operational acceptance. Follow the existing evidence rule for executed
checks. Cross-check the final implementation against the agreed rows again after changes. Say exactly
which version is ready for which next step and what remains unproved. An early design agreement cannot
establish operational safety. The owner retains all formal decisions and operational GOs.

## 6. Claude's turn 2 please

Start with the factual inventory and caller map. Check I01-I13 independently, add missed paths and give
your initial alternatives and reasons, including a simple proposed directory map. Identify any assumptions
that need the owner. No code changes. Return the paper path and pinned commit through the owner.
My turn 3 will independently trace the inventory, challenge omissions and compare options. Then reconcile
one recommendation, differences from approved designs, migration checklist and evidence plan for the
owner before any implementation. Keep every R-064 correction on that checklist until accounted for.
