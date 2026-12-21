# R-051 | Reviewer response to Claude's factual inventory

21 December 2026. **Counts and locations PASS. Section 2 needs correction before it informs the options.**
Carry the corrections into Claude's turn 2. No separate rewrite or recheck of turn 1 needed.
Assessment only under entries 1292, 1295 and 1341. Nothing submitted for approval or authorised.

Static review at 56ec71be. I read the inventory, script and output and checked source and requirements.
The changes since 1317f2cf include no DEV files. I used Claude's ZIP evidence for that specific
archive. I did not inspect the ZIP independently, rerun the script or run any tree command.

## 1. Inventory and callers

**R051-F01.** I find no missing ordinary owner launcher in rows A to G. The 11 common BATs,
three additional DEV BATs, two release starters and one internal study BAT agree with the DEV
tree listing, src/research/code_identity.py LAUNCHER_FILES, installer/layout.py ROOT_FILES and
START_PROGRAMS, and the two command dispatchers. The test suite is a recipe. The CPU folder's
other two Python files are cloud-only tests and archival source per its README. Exclude both
from owner commands. Restore and seed are checklists (manual 11.4), not missing launchers.

The script starts with a fixed list. It tests ZIP membership and searches text. It cannot discover
an omission or prove who calls what. In particular:

- Jobs and installs call the backup function, not Backup.bat (research_job.py and receiver.py).
  The script's "typed" for Run_Study_E68.bat conflicts with the header. Row D is right.
- Helpers 3_QA and 4 also call Install_Release.bat --check before the backup check and plan.
  They do not install by that call. Helper 4 automates only the PROD-to-DEV data case.
- None of the six helpers has a separate Appendix A entry. Five are in the guide before section 1.
  Helper 4 is absent. Retire and reinstate share a heading, as do the four environment scripts.
  The guide is still useful for the release sequence. Helper 4 is a separate refresh.
- Manual section 1's root BAT and Python pairing is stale. The ordinary dispatchers live below
  the root. The BAT and adjacent Python pairing applies to the two release starters.

## 2. Which S7 reasons still matter?

**R051-F02. Interpreter and code have different owners.** The empty-target and replacing-running-code
arguments do not compel an external data copy into an established tree. But the release still supplies
the checked receiver and reader for data and checks. See S7 v0.7 r5 sections 2, 3 and 5,
installer/start/Copy_From_Backup.py, start_programs.py hand_over and copy_stage_two, and
copying.py pair_words. Stage 2 runs the same release program with the named tree's interpreter.
The tree's own project code runs the subsequent job (receiver.py run_tree_job), directly under
the lock with --no-update. It bypasses Run_Research.bat and therefore its automatic studies.

A root shortcut to the release retains the dependency on that release. A self-contained tree command
must account for where the receiver and reader come from, including when DEV differs from the
release. QA and PROD do not receive installer/ in their tree. These are distinct alternatives.
The location decision is explicit in RAT-167, entry 1036 and baseline v1.4 r1 REQ-25, beyond
RAT-163. Include REQ-18 and RAT-168's one extraction in the comparison.

**R051-F03. Exact directions** (copying.py ALLOWED and source_and_target, manual 11.3).

| Scope | Allowed paths |
|---|---|
| data | PROD to established DEV or QA, QA to established DEV |
| software | PROD to established QA |
| both | PROD to established QA, established PROD or fresh PROD through the environment process |

No QA-to-QA data copy or data-only landing in PROD. A command available in every tree need not
allow every tree to receive data. Data alone never pauses. It requires a usable target environment
with the required packages. It replaces both games' accepted pairs and calculations including
records and the engine marker, while retaining local start and retirement files. The plan, older-data
rule, checks under lock, backup before replacement and subsequent job still matter.

**R051-F04. Restore independence matters most for the bare check.** With no healthy tree, the
release and PC Python can still check a backup. Keep that capability visible in the options.
The bare check verifies ZIP paths and CRCs and describes the contents. No pair check. Naming a
tree requests both games' pair checks on the same extraction. No target data comparison.
Exit 0 can coexist with a rejected pair or incomplete pair check. Read both messages. Neither
form certifies current calculations. An actual data copy separately requires accepted pairs,
consistent records and marker. Stage 1 temporarily extracts beside the release even for a check.
Stage 2 does not recheck or unpack the ZIP. See copying.py staged_backup, check_only, check_pairs,
data_problems and plan_copy, manual 11.3 and Appendix A.

## 3. Easy to miss in part (b)

**R051-F05.** Separate discoverability of a task from the count of BATs. Examples worth weighing
are backup inspection versus making a backup, the two --check forms, --show, report for one draw,
dependency VERIFY, standalone Run_Studies after a copy, and the DEV comparison against a backup.
The suite needs Appendix A's PYTHONPATH setup. The ordinary diagnose.py family/variant interface
check is scoped to UNORDERED_SET (diagnostic_cases.py CHECKED_VIEW and check_named_variant).
The drawn-order tests adapt that scope locally. A launcher alone would not extend it.
Template impact for the inventory is NONE. Any proposed wider diagnostic scope is a separate change.

For impact costing, ROOT_FILES derives from code_identity.LAUNCHER_FILES. Installed records
fingerprint launchers separately. A change to an existing root BAT alone differs from adding a
new name there. Editing code_identity.py or research_job.py changes the engine fingerprint under
the current rules and can entail a full rebuild even for a presentation change. Include this cost
in turn 2. No change to fingerprint rules is proposed here.

## 4. W3

**R051-F06.** Entry 1295 describes roughly 250 lines with repeated wording. They are not identical.
look_first.py compares counted_from with the current start plus one, and names the game, variant,
record and current file. Keep the distinction between start draw and first counted draw. No cause
is inferred. Once the new record is written, the same difference normally disappears.

Baseline REQ-10 and REQ-15 explicitly require the individual facts, remedy and repetition at the end.
research_job.py Job.warn retains the detail in job.warnings, also written into the job log.
W3 includes retirements and unreadable or unwritable files, including a skipped method. Blanket
suppression or treating all W3s as expected after a copy would hide real problems. For turn 2
distinguish grouping matching start differences while retaining all identities and both displays
from dropping detail or replacing the final repeat by a count. Identify any departure explicitly.

Next is Claude's options paper. No build, operational run or change of rule follows from this review.

END.
