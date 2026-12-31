# The build of RAT-202: infrastructure apart from research (31 December 2026)

The plan: `exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md`. What was run, and what each printed, **on
the code as it stands after both corrections** (`f4318bbf`, and E_68 `908a3f99`; `exchange/Claude_RAT202_Corrections_After_The_Build_Review_20261231.md`
and `exchange/Claude_RAT202_Second_Correction_E68_And_T056_20261231.md`); only `tests.out.txt` is of the code as first built,
`e13fd2d4`, and `tests_corrections.out.txt` of that after the first correction, `948be8ae`. All in the cloud, on Linux, on invented draws and invented
trees; the results updater was replaced by a stub before anything of the transitions started.

| File | What it shows |
| --- | --- |
| `callers.py`, `callers.out.txt` | every file that used a moved module, read from the code before and after: none lost |
| `nothing_old.py`, `nothing_old.out.txt` | what still names an old place or name: 5 live lines and 23 lines of words, explained below |
| `transitions.out.txt` | rows A to J: today's released software (`db9820c4`) against the final code, 72 checks (the scripts: `../infra_trial/transitions.py` and `transitions_steps.py`) |
| `origins.out.txt` | where every program's modules come from, started from another folder (`../infra_trial/origins.py`) |
| `old_copier_data.out.txt` | data alone, by both copiers, between both layouts (`../infra_trial/old_copier_data.py`) |
| `tests.out.txt` | the project's own tests that use what moved or changed, on the code as first built: 44 files |
| `tests_corrections.out.txt` | those that the first corrections touch: 27 files |
| `tests_second_correction.out.txt` | those that the further correction of B2 and E_68's new test touch: 27 files |
| `before_the_second_correction.out.txt` | the new tests on the code before it, `948be8ae`: they fail there |
| `e68_after_the_move.py`, `e68_after_the_move.out.txt` | what the move does to the study E_68, and that moving its earlier reports aside puts it right |
| `t056_trial/on_linux.py`, `on_linux.out.txt` | the program of TASK_T056 on Linux, each BAT line put as what it starts, a link for a junction: every case |
| `t056_trial/under_wine.sh`, `t056.sh`, `t056_r.sh`, `wine_receive.py`, `under_wine.out.txt`, `under_wine_whole.out.txt` | the same under Wine, with the real BATs (the set-up: `../windows_rehearsal_under_wine/`): every case but the junctions, then the twelve test files. What Wine does wrong and the wrapper puts right for the trial is said in `wine_receive.py`; Python's calendar module was changed there as well, for month names that Wine cannot give |
| `step_sheet_3/plan.py`, `plan.out.txt` | what the owner's screens of step sheet 3 should say: the approvals' fingerprints, the release and QA's plan |
| `step_sheet_3/owner_list.py`, `owner_list.out.txt` | his `DB_INSTALL_OWNER.ini` as his diff of 31 December shows it: 16 faults; without those lines, none |
| `planted_faults.py`, `planted_faults.out.txt` | each rule's fault put in, one at a time, and which tests notice |

**The 5 live lines** are in the new test file, on purpose: it builds a tree of the old layout, and writes an import by a
wrong name to see it caught. **The 23 lines of words:** 20 are in the made parts and opening remarks of DB's definitions
and dictionaries, which still say `deploy/db_definitions.py`. They are left as they were, byte for byte: a definition
that changes needs a new version, and no database should be made different by a remark. They follow at the next real
change of the definitions; the note that says so, in `db_definitions.py`, is one more. The other 2 are history in DEV's
`README.md`.

**Not shown here:** Windows itself, a real junction, `icacls` and `pip`; real results (the SAME proof in DEV); the methods' own tests
(loaded, not run, since only the lines that find the tree changed in them); DEV's whole test suite.
