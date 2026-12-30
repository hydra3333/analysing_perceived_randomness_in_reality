# The build of RAT-202: infrastructure apart from research (31 December 2026)

The plan: `exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md`. What was run, and what each printed, **on
the code as corrected after the review** (`exchange/Claude_RAT202_Corrections_After_The_Build_Review_20261231.md`); only
`tests.out.txt` is of the code as first built, `e13fd2d4`. All in the cloud, on Linux, on invented draws and invented
trees; the results updater was replaced by a stub before anything of the transitions started.

| File | What it shows |
| --- | --- |
| `callers.py`, `callers.out.txt` | every file that used a moved module, read from the code before and after: none lost |
| `nothing_old.py`, `nothing_old.out.txt` | what still names an old place or name: 5 live lines and 23 lines of words, explained below |
| `transitions.out.txt` | rows A to J: today's released software (`db9820c4`) against the final code, 72 checks (the scripts: `../infra_trial/transitions.py` and `transitions_steps.py`) |
| `origins.out.txt` | where every program's modules come from, started from another folder (`../infra_trial/origins.py`) |
| `old_copier_data.out.txt` | data alone, by both copiers, between both layouts (`../infra_trial/old_copier_data.py`) |
| `tests.out.txt` | the project's own tests that use what moved or changed, on the code as first built: 44 files |
| `tests_corrections.out.txt` | those that the corrections touch, on the corrected code: 27 files |
| `planted_faults.py`, `planted_faults.out.txt` | each rule's fault put in, one at a time, and which tests notice |

**The 5 live lines** are in the new test file, on purpose: it builds a tree of the old layout, and writes an import by a
wrong name to see it caught. **The 23 lines of words:** 20 are in the made parts and opening remarks of DB's definitions
and dictionaries, which still say `deploy/db_definitions.py`. They are left as they were, byte for byte: a definition
that changes needs a new version, and no database should be made different by a remark. They follow at the next real
change of the definitions; the note that says so, in `db_definitions.py`, is one more. The other 2 are history in DEV's
`README.md`.

**Not shown here:** Windows, a real junction and the BATs; real results (the SAME proof in DEV); the methods' own tests
(loaded, not run, since only the lines that find the tree changed in them); DEV's whole test suite.
