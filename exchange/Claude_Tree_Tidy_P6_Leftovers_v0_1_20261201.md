# The tidy's P6: the leftovers the owner deletes (list v0.1)

1 December 2026, the Claude web chat (decision log entry 547). **Not authorised by itself:** the owner deletes
these only after his full-tree backup is run and its external copies verified (P0, stage 2), by hand, in his own
time. The rulebook v0.9 is installed (RAT-109), so the runner no longer needs any of them.

## A. Delete whole (from his `dir` after the pull; untracked, the first system's or his answer of 12:51)

    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\.venv
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\ENVIRONMENT.ini
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\GAIS
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\private_results_checks        (dated 25 October 2026; not the owner's; "can be deleted")
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\records                       (the owner: "can be deleted")
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\source_data
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\src
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\tests
    E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\transitory_data

## B. `review\`: not whole

Four tracked files stay in it (kept by name, T-C01):

    review\W1_Install_v1\tools\reference_wave1_examples.py
    review\W2_Install_v1\tools\reference_wave2.py
    review\Claude_Review_Methods_Kit_v2\scripts\07_statistical_toys.py
    review\Claude_Review_Methods_Kit_v2\README_How_Claude_Checked_v2.md

What else is left in `review\` is untracked. Claude gives its exact paths from the owner's `dir /s /b review`.

## C. Anything else

From the owner's `git status --ignored --short` (read-only) at the repository root, Claude names any other leftover
of the first system (for example `__pycache__` folders, or inactive task clones under
`CLAUDE_CODE_WORKING_FOLDER_TREE\scratch\`). **Never** anything in `a_p_r_i_r_DEV\` (its `.venv`, `source_data`,
`results` and `records` are DEV's own and ignored by Git on purpose), `results\`, the real QA and PROD trees or their
backups; and `D:\DELETE_ME\` only folder by folder, never as a whole (C03).

## Afterwards

`git status` at the root: clean, as before. Then P7.
