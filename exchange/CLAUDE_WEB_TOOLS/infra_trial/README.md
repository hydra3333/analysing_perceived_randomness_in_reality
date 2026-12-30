# The throwaway trial of the move (30 December 2026)

The owner's word: 30 December 2026, 20:23, "yes please". Made in the cloud on a copy of `d2f7a1c4`; nothing of it was ever
in DEV. On invented draws and invented trees; the results updater was replaced by a stub before anything started.

| File | What it does |
| --- | --- |
| `move.py` | step 1: moves the files on the copy and changes what names them |
| `wire.py` | step 2: gives the two new folders their part in the approval, a release, an install, a copy and the record |
| `tests_fix.py` | step 3: the tests follow |
| `transitions.py`, `transitions_steps.py` | step 4: today's released software (`db9820c4`) and the moved software, each by its own commands: 72 checks |
| `origins.py` | step 5: where every program's modules come from, started from another folder; a DB build and a query |
| `nothing_old.py` | step 6: does anything still use an old place or name (205 lines before the move, 0 after) |
| `old_copier_data.py` | step 7: data alone, by both copiers, between both layouts |
| `*.out.txt` | what each printed; `tests.out.txt` the project's own tests |

The first run (69 checks, commit `0208e04f`) had one check that watched no file (that a change in
`infrastructure/shared` calculates nothing again), found by the reviewer (`62271746`). This is the second run, at 22:56
to 23:05, with that check and others made stronger.

To repeat it: two worktrees, one at `db9820c4`, one at `d2f7a1c4`; on the second `move.py`, `wire.py`, `tests_fix.py`,
then `infrastructure/deploy/db_documents.py WRITE`; then the others. These scripts are evidence and are not used again: the
real change is made by hand from them. Exception to the coding practices: some of their lines are longer than 140, because
they quote the code they replace.
