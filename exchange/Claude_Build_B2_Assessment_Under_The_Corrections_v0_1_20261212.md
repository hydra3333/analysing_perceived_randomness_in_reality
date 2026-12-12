# Build B2 as coded: what stands and what changes under the corrections (Claude's assessment, v0.1)

12 December 2026, 13:10. Written by the Claude web chat on **Fable 5.2**, at the owner's request (13:09), for the
reviewer to check. It assesses Claude's own four unreviewed B2 commits against the corrections of
`exchange/Claude_Consolidated_Findings_And_Draft_Corrections_Plan_v0_1_20261212.md`. **Nothing is changed by it:**
B2 stays on hold until the amended design is ratified (RAT-167) and the owner gives a separate go for code.

## 1. What B2 is today (main, `b87fed97` to `040531a2`)

Four commits, 26 files, about 3,400 lines added and 550 removed. Whole cloud suite at `040531a2`: 1308 tests OK, 7
skipped. Under `src/` exactly one file changed (`src/research/reader.py`, commit `a67db2a2`), besides the flag file
the owner committed for B1.

## 2. The two stages, as the corrected design would have them

This is what the code has to become; it is stated here so that the table below can be checked against it.

**Stage 1, on the PC's own Python** (started by `Install_Release.bat` or `Copy_From_Backup.bat` from the unpacked
release; standard library and the release's own code only; it imports nothing that needs numpy):
1. the Python running is one the installer supports;
2. the release's own check, whole;
3. the release folder and the target do not contain each other;
4. for a copy: the backup's path-and-CRC check, its staging beside the release, and every check of it that needs no
   `.venv` (its role; for software or both, its software against the installed record it carries);
5. what the target is (empty; paused on purpose; an established tree of its role; anything else, or locked: refused);
6. whether the target can take the arriving software: its settings file there, its `.venv` there, and that `.venv`
   asked for its Python and package versions against the arriving list (an extra package is a warning, never a
   reason to pause);
7. **if it cannot (an install, or a copy of software or both):** with `--show`, say that the operation would pause,
   why, and that the full plan is not yet established; write nothing. Otherwise take the lock; back up an established
   tree (a failed backup stops it, nothing changed); put in only the four environment pairs (and, in a fresh folder,
   the two example settings files); check them; release the lock; end "not finished" (exit 6) with the instructions.
   Pairs only partly put in: the lock stays (exit 7);
8. **if it can:** start the target's own `.venv` Python on the release's receiver, with the same words; wait for it
   however long it takes, never ending it (Ctrl+C is said, and the wait goes on); end with its exit code.

**Stage 2, on the target's own `.venv` Python, running the release's receiver code** (never the tree's own code,
never a backup's): the checks that need the results reader (each game's last draw; for a copy, the accepted pairs
and each game's record); the plan (`--show` ends here); the lock; the checks again under it; the backup of an
established tree; the install or the copy within its scope, launchers last; the statuses by S5's code; the
verification; the installed record; the tree's own job without fetching, under the lock by its key; the exit codes
as S8 gives them.

**A copy of data alone** never pauses: its target must already be able to run its own job; stage 1 checks that and
hands over.

**`Copy_From_Backup --check <backup>`** is stage 1 alone: path-and-CRC, the backup's facts, "the pairs were not
checked". **With `<tree>` named,** it starts that tree's `.venv` Python on the release's code for the accepted-pair
check and says "checked". Nothing is changed in either form.

## 3. File by file

| File (in `a_p_r_i_r_DEV/`) | Lines | Verdict | What changes, and why |
|---|---|---|---|
| `src/research/reader.py` | 26 changed | **REVERSED** | back to B1's accepted bytes; stage 1 no longer needs the reader. The engine's fingerprint must read `c02ca880...` again |
| `installer/layout.py` | 142 | stands | the release's shape and fingerprints do not depend on which Python runs what |
| `installer/release_check.py` | 309 | stands | stage 1; it already needs only the standard library |
| `installer/zip_check.py` | 138 | stands | stage 1; standard library only |
| `installer/planner.py` | 260 | stands | stage 2 (and its file-copy helper in stage 1's pause) |
| `installer/receiver.py` | 530 | **reworked in part** | split by stage. To stage 1 (a module that does not import the reader): what the target is, asking a `.venv` its versions, the environment's reasons and instructions, putting in the pairs, the lock and backup around the pause, waiting for a child without ending it. Stays in stage 2: the plan, the older-release check, the statuses, the authorised methods, carrying out, verifying, the record, the job and its result. `install()` no longer pauses itself; it rechecks its own environment under the lock and refuses if stage 1's finding no longer holds |
| `installer/copying.py` | 481 | **reworked in part** | `check_only` in two forms (A); the checks split by what needs the reader (ordering B): role, scope table, software against its record in stage 1; accepted pairs, each game's record, the engine's marker, older data and same-draw differences in stage 2; the copy's own pause moves to stage 1. The copying of data and software, the scope table and the record line naming the backup stand |
| `installer/start_programs.py` | 108 | **rewritten** | it becomes stage 1's driver for both commands and the hand-over (step 8); the words and usage lines stand, with `--check <backup> [<tree>]` |
| `installer/start/*.bat`, `*.py` | 4 files | stand, one addition | the BATs are unchanged. Each Python start program stays as it is for stage 1; stage 2 is entered by the same file given one more word by stage 1 (no second launcher) |
| `deploy/release_tools.py` | 216 | one small change | DEV's environment check refuses for a missing or wrong listed package or Python, not for an extra one (L2) |
| `deploy/tree_parts.py`, `dev_tools.py`, `dev_command.py` | 59, 132, 82 | stand | DEV's approval covering the installer is unaffected |
| `deploy/install_tools.py` | removed | stands | its planner lives on in `installer/planner.py` |
| `Make_Release.bat`, `.py` | 24, 35 | stand | |
| `install_upgrade_dependencies_into_venv.py` (B1 batch 2; a root file) | about 10 changed | **changed** | a package not on the list is said as a warning and no longer makes the script report failure (L2); its closing words say so. Not an engine file |
| `OPERATIONS_MANUAL.md` | section 11, Appendix A, section 5 | **revised** | which Python does what; the two forms of `--check`; an extra package; the pause's order |
| `ENVIRONMENT.example.ini`, `README.md` | | stand | (the README gains one sentence on the two stages) |
| `tests/test_research_release.py` | 700 (40 tests) | **reworked in part** | about 30 tests stand unchanged (making a release; the release's own check; the ZIP check; the plan; statuses; held-back and unknown methods; the scopes; the record). The pause tests move to stage 1. The two tests that ran a start program with numpy made unimportable become: stage 1 runs with numpy unimportable (check-only, a first pause, a backup's basic check). New: the hand-over starts the target's `.venv` Python with the release's code and passes its exit code on; `--show` with an unready environment writes nothing; `--check` says truthfully whether the pairs were checked; a copy of software that pauses checks the pairs only afterwards and refuses a bad backup then; the release command with an extra package |
| `tests/test_research_job_under_lock.py` | 108 | stands | the wait-without-ending tests follow the function to its stage 1 module |
| `tests/test_research_environment_scripts.py` (B1) | one case | changed | the dependency script's extra-package case expects a warning, not a failure |

**No file under `src/` changes** once `reader.py` is reversed. `src/research/package_list.py` keeps reporting an
extra package as a line ending "installed, not on the list"; `research_command.py` already says it as a warning (W6).
The receiver, the release command and the dependency script are where that line stops counting as a difference.

## 4. What this means for testing and for DEV

- **The engine:** unchanged from B1's accepted `c02ca880...`, to be verified by fingerprint at the code review, not
  assumed. So nothing is calculated again in DEV and no second DEV SAME proof is due.
- **The flag:** the root files (the dependency script, the manual, the example settings) and the installer differ
  from the flag the owner made this morning, so `Make_Installable.bat INFRA` is due once B2 is accepted, as it was
  before these corrections. Only the root files' and the installer's fingerprints change.
- **Tests:** targeted modules while coding; the whole cloud suite once at the end; then the suite on the owner's PC
  by the local runner (TASK_T050), which is also the first Windows run on the new 23-package `.venv`.
- **One thing only Windows can show:** stage 1 starting the target's `.venv\Scripts\python.exe` and waiting for it
  through a Ctrl+C. The cloud tests cover the logic; the owner's B3 exercise covers the real thing. No extra
  campaign is proposed.

## 5. Size of the rework, honestly

About a third of `receiver.py` and `copying.py` moves or is rewritten, `start_programs.py` is rewritten, and about
ten tests change or are added. The release's layout, its own check, the ZIP check, the planner, `Make_Release`, the
statuses, the installed record and the manual's checklists stand. Claude's estimate: one coding session on Opus,
smaller than B2 itself was.

## 6. If the owner chooses L4 now

Allowing a network share for `backup_root` and `transfer_root` is a few lines in `src/research/settings.py`, an
engine file: DEV would then calculate everything again and the DEV SAME proof would be due once more. Claude
recommends deferring it to the next engine change (the consolidated paper, section 4).

## 7. Questions for the reviewer

1. Is the split of section 2 the simplest one that keeps REQ-20, REQ-21 and REQ-25's order (your DP-B02)?
2. Stage 2 entered by the same start program with one more word: acceptable, or do you see a simpler hand-over?
3. Anything in the "stands" rows that you expect the corrections to touch?

END.
