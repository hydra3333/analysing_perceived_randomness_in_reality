# Removing the prescribed Python and package versions - Claude's proposal (v0.2, for the owner's decisions)

13 December 2026. Written by the Claude web chat on Opus 5.5 (Fable unavailable: the reviewer is asked for extra
vigilance). **v0.2 (entry 1090)** incorporates the reviewer's CONDITIONAL PASS on v0.1
(`exchange/ChatGPT_Python_Version_Removal_Proposal_v0_1_Review_20261213.md`, `a4d3a28e`: PV-B01, PV-C01, PV-C02),
the reviewer's revised position on question 1 (remove the 3.12 floor too) and **the owner's second direction (12:25):
the same simplification for package versions, in the same software change.** Nothing here is coded, installed or run
without the owner's GO. Checked against the code at `6309eaa0`.

**The owner's directions.** (12:15, entry 1088) Remove the prescribed Python version and every check that matches it;
keep recording the Python actually used; keep the package list, the dependency verification and the checks that each
program uses its own tree's `.venv`; no replacement mechanism, no configurable range; thereafter no project software
change for ordinary Python upgrades. (12:25) "Remove exact package-version prescriptions and all associated
version-matching checks. Retain a simple unversioned list of required packages, normal pip dependency resolution,
dependency consistency verification, interpreter ownership checks and recording of the actual Python and package
versions used. No replacement version restrictions or additional mechanisms. Please incorporate this into the same
simplification proposal rather than undertake two separate software changes."

## 1. Where versions are enforced today (the whole inventory)

| Place | What it does now |
|---|---|
| `install_upgrade_dependencies_into_venv.py` (root file) | holds `THE_LIST = {'python': '3.15.2', 'packages': {21 names: exact versions}}` (the owner's five, numpy, scipy, selenium, xlsxwriter, threadpoolctl, and the 16 they bring in); installs `name==version`, wheels only, `--upgrade`; refuses when the `.venv` runs another Python; checks every package's version, warns of a package not on the list, runs `pip check` |
| `create_venv.py` (root file) | reads the list's Python and refuses to make a `.venv` with any other |
| `src/research/package_list.py` | `read_list` demands both keys; `differences` names another Python, a listed package missing or at another version, and a package not on the list. Every check below goes through it: |
| - `src/research_command.py` | W6 at each command's start (a warning, the run still clean) |
| - `deploy/release_tools.py` | `Make_Release` refuses when DEV's `.venv` differs (extras only warn) |
| - `installer/receiver.py` (`environment_reasons`), `installer/copying.py` (three calls) | an install or copy pauses when the `.venv` differs (extras only warn) |
| `installer/receiver.py`: `pause_for_environment`, `environment_instructions(target, python_wanted, command)` | reads `read_list(...)['python']` for the pause's step 2, "Install Python 3.15.2 on this PC if it is not there"; for installs and copies |
| `installer/release_check.py`, `installer/start/Install_Release.py`, `Copy_From_Backup.py` | `MINIMUM_PYTHON = (3, 12)`, a floor for stage 1; `release_check.py`'s refusal says "Install the Python the release's list names" |

Recorded as provenance, and kept: the job log's `python` and `packages` (each job's actual versions); the dependency
script's record file (`Python: <sys.version>`, the interpreter, pip's own list); the receiver's probe of a `.venv`'s
actual versions; `deploy/compare_science_with_backup.py`'s report of the recorded versions, "saying loudly where they
differ" (manual section 6).

## 2. The simplest coordinated removal (one software change)

1. **The list becomes a plain list of the five required names:** `THE_LIST = {'packages': ['numpy', 'scipy',
   'selenium', 'xlsxwriter', 'threadpoolctl']}` (still one literal other programs read as data). The 16 brought-in
   packages leave it: pip brings them.
2. **`package_list.py`:** `read_list` accepts the new form, or an older list (`{'python', 'packages'}` with versions)
   read as its package names with the Python and the versions ignored; nothing wider. `differences` names only **a
   required package not installed**: no Python, no version, no "not on the list" warning (pip's ordinary dependencies
   would otherwise all be named). W6, `Make_Release`, the receiver's reasons and the copy follow with no edit of their
   own. (Older software restored or copied as a whole still carries and enforces its own historical checks; no old
   backup is rewritten.)
3. **The receiver:** `environment_instructions` loses `python_wanted`; `pause_for_environment` no longer reads the
   list's Python; every caller (install and copy) follows; step 2 reads "Install Python on this PC if it is not
   there".
4. **The dependency script:** installs the five names with normal pip resolution, ready-made packages only (as today);
   then **verifies**: each required package installed, and `pip check` (consistency) passes; otherwise
   `NOT READY`, never "done". No Python refusal, no version checks, no extras warning. Its first line says which
   Python the `.venv` runs; at the end it prints the versions installed; its record file (Python, interpreter, pip's
   list) is unchanged. **Words:** `VERIFY` installs nothing and checks; `UPGRADE` (and `INSTALL_UPGRADE`, kept so that
   habits and documents still work) runs `pip install --upgrade` of the five; `INSTALL` installs what is missing and
   upgrades nothing. **Question 3** is which of these runs when no word is typed.
5. **`create_venv.py`:** no longer reads the list; it makes the `.venv` with the Python Windows finds as `python` and
   says which.
6. **No floor:** `MINIMUM_PYTHON` and its refusals removed from `release_check.py`, `Install_Release.py` and
   `Copy_From_Backup.py` (the reviewer's revised position; question 1). A Python too old for the code then fails with
   Python's own error.
7. **Kept unchanged:** each launcher runs its own tree's `.venv\Scripts\python.exe` (`%~dp0`); stage 2 runs the
   target's `.venv`; a required package missing still pauses an install, refuses `Make_Release` and gives W6; the
   provenance above.
8. **Tests:** those asserting 3.15.2, exact versions, extras warnings or a floor are changed, and tests show both
   sides: another Python or another package version alone no longer refuses, warns or pauses; a required package
   missing, or a failed `pip check`, still does; the new and the older list forms are read; the words do what they
   say. Every literal `['python']` and version comparison in code and tests is looked at, provenance kept apart from
   matching.
9. **Documents** (new versions of the parts in force and a new index; no history rewritten; one targeted text search,
   not a new audit): the baseline REQ-21 (rewritten: the five names, pip's resolution, verification, provenance; no
   "same exact versions on every PC"); the frame (its REQ-21 restatement, start wording, environment-scripts row); S1
   step 5; S6 section 4; S7 (the pause, `Make_Release`'s check); the manual (section 5's list paragraph, "Rebuilding a
   tree's `.venv`", "Changing Python versions"; section 11.2's pause step); R-036; each changed place in the owner's
   list of differences.

## 3. What follows from it (said plainly)

- **One automatic recalculation in every tree.** `package_list.py` lies under `src\`, so the engine's fingerprint
  changes and each tree's next ordinary job makes everything again, both games (about 18 minutes on the 3900X). Nothing
  scientific changes; no file is carved out of the fingerprint to save it.
- **Python and package changes become the owner's own steps, with no software change:** install the Python he wants;
  in each tree, delete its `.venv`, run `create_venv.bat`, then the dependency script (his preferred way). No promise is
  made about what an in-place Python upgrade does to an existing `.venv`. A tree, old backup or old software left on an
  old Python or old packages may need them to run.
- **Python 3.15.3 (R-036, his exception, entry 1086):** after this release is in DEV, QA and PROD, he installs it and
  replaces each tree's `.venv`; no release of its own, no suite, no forced rebuild, no SAME proof for it.
- **What the exact list gave, and is now given up (for the owner to accept knowingly):**
  1. **The same packages on every tree is no longer assured.** A `.venv` made later, on another tree or the i5, may
     hold newer numpy or scipy. A calculation is the same only on the same packages: last digits can differ, and where
     two numbers are nearly tied a method can rank them the other way and forecast differently. What has been
     calculated is kept as calculated; a recalculation on other packages may not reproduce every earlier line exactly.
     The job log records each job's versions, and the comparison tool names any difference, so this stays visible
     provenance (the owner's principle: when a line was computed is provenance, not science).
  2. **A future package release can break something** (a new numpy or selenium changing what the code relies on).
     It shows as an ordinary failure (a method failing, W5, or the updater stopping), never silently as "done"; the
     remedy is then the owner's: install the older version by hand, or a software change at that time.
  3. **Upgrades become something that happens when a `.venv` is made,** not only when DEV decides; question 3 keeps an
     existing `.venv` unchanged unless he asks.

## 4. Implementation and acceptance

- **Sequence:** PROD's install and acceptance first; then this change, coded and released **with DEV's `.venv` left
  exactly as it is** (Python 3.15.2, today's packages), so that the one recalculation is judged on an unchanged
  environment; installed into QA and PROD by the normal receiver (no pause: the five packages are installed); each
  tree's next ordinary job recalculates once; then the owner's Python and `.venv` steps when he wishes.
- **Tests:** targeted while coding, then the whole cloud suite. No Windows suite.
- **Acceptance:** the reviewer reads the commit; the release made in DEV; DEV's ordinary job recalculates, no W6;
  **one comparison in DEV** of the recalculated results with the backup taken just before (question 2); QA and PROD
  install without a pause, each ordinary job recalculates, exit 0.

## 5. Questions for the owner

1. **The 3.12 floor:** remove it (the reviewer's revised position: no prescribed, minimum or range of versions), or
   keep it as a technical bootstrap refusal (Claude's earlier view; it never needs changing for an upgrade). Claude
   accepts removal as the simpler reading of the direction; a too-old Python then fails with Python's own error.
2. **One comparison in DEV** with the existing `deploy/compare_science_with_backup.py`, on the unchanged environment,
   during the recalculation that happens anyway: Claude and the reviewer recommend YES.
3. **What the dependency script does when no word is typed:** Claude recommends `INSTALL` (install what is missing,
   upgrade nothing: pip's ordinary behaviour, so an existing `.venv` changes only when he types `UPGRADE` or makes it
   again). The alternative is `UPGRADE` (today's default name, `INSTALL_UPGRADE`), which would move a tree to the
   newest packages each time the script runs.

## 6. Differences from what the owner decided or was shown before (his rule, entry 1036)

1. REQ-21, the frame, S1 and S6: the list names neither the Python nor package versions, only five required packages;
   "the same exact versions on every PC" is given up (his directions, 12:15 and 12:25; section 3's three points).
2. The "not on the list" warning (RAT-167, L2) is removed: pip's own dependencies are expected.
3. The receiver's and copy's pause, `Make_Release` and W6 match no Python or version, only a required package missing;
   the pause's step 2 names no version (S7; follows).
4. The dependency script's default word (question 3).
5. The manual's "Changing Python versions" (backup, suite, `--rebuild-all`, comparison) and "upgrading is deliberate:
   DEV changes the list" are replaced by his own steps: install Python, replace each `.venv`.
6. R-036's planned release for 3.15.3 is not needed; his exception (entry 1086) covers the patch itself.
7. One automatic recalculation in each tree from the engine fingerprint (a consequence, not chosen).
8. `MINIMUM_PYTHON` removed (question 1); one comparison in DEV (question 2).
