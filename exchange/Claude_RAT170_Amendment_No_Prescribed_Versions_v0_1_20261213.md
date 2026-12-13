# RAT-170 - the amendment of the design in force: no prescribed Python or package versions (v0.1)

13 December 2026. Written by the Claude web chat on Opus 5.5 with the code (entry 1099). **Ratified by the owner as
RAT-170 (16:51, entry 1097)**: `exchange/Claude_Python_Version_Removal_Proposal_v0_3_20261213.md` with its eight
differences (section 6), less the end-of-run version printing, read with his clarification of the outcome (entry
1096). This paper carries that decision into the documents in force named by
`doc/Predictive_Randomness_Integrated_Design_RATIFIED_Index_RAT163_to_RAT170.md`; none of them is rewritten (no
history is changed). **Where a document in force says otherwise, this paper governs.**

## 1. REQ-21 of the baseline (v1.4 r1), replaced whole

**REQ-21. Python and packages: required packages only, no versions**
- One short list, `THE_LIST` in each tree's `install_upgrade_dependencies_into_venv.py`, names the packages the
  project and its tests require directly, **without versions**: numpy, scipy, selenium, threadpoolctl, xlsxwriter.
  Pip brings what they need. It travels in every release; other programs read it as data, never by running it. An
  older list naming a Python and versions is read as its names alone.
- **No Python version and no package version is prescribed, compared, warned of or refused anywhere** (no minimum,
  maximum or range; no "not on the list" warning). Python installation, version selection and upgrades, and package
  upgrades, are the owner's responsibility.
- The dependency script installs the required packages into the tree's own `.venv` with pip's ordinary resolution,
  ready-made packages only: with no word, `INSTALL_UPGRADE` or `UPGRADE` it also upgrades them; `INSTALL` installs
  only those missing; `VERIFY` installs nothing. It then checks that every required package is installed and that
  `pip check` passes; a failed install, a required package missing or an inconsistency is a failure (`NOT READY`),
  never done. It writes its record of what is installed, as before.
- **A `.venv` is ready** when every required package is installed (and, for the dependency script, `pip check`
  passes). The start of every command warns (W6) of each required package not installed; `Make_Release` refuses
  while DEV's `.venv` lacks one; an install or a copy of software pauses for the environment while the target's
  `.venv` lacks one; a copy of data alone refuses without a pause. Nothing else about the environment is checked.
- `create_venv` makes the `.venv` with the Python Windows finds as `python`, whichever version, and says which; it
  never overwrites, deletes or repairs a `.venv`. No program makes, fills or deletes a `.venv` by itself.
- **The actual Python and package versions are recorded for provenance only** (each job's log; the dependency
  script's record; the comparison tool reports a difference between a backup's and a tree's as information). Recording
  never becomes enforcement. No version change makes anything again: the fingerprints are made from files only.
- **Ordinary maintenance is the owner's own step, with no software change, flag, release, install into another tree,
  recalculation or test campaign:** a new Python, install it, delete and remake each tree's `.venv` (`create_venv.bat`,
  then the dependency script); newer packages, run the dependency script in that tree. Changing the list of required
  names is a software change like any other.
- The owner accepts knowingly that other Python or package versions may change numerical results, reproducibility or
  compatibility, possibly silently, and that stored calculations may come from more than one set of versions; a
  fault is dealt with if and when it occurs. No replacement mechanism, policy, detection, record or safeguard.

## 2. How the other documents in force are read

| Where the document says | Read |
|---|---|
| The baseline, elsewhere ("the listed Python", "brought to the listed versions", "Python stays at 3.15.2", the Python 3.15.3 reminder) | Python, whichever the owner installs; given the required packages; the 3.15.3 change is the owner's own step (section 1) |
| The frame: its REQ-21 restatement, its pause wording, its `Make_Release` row | section 1: only a required package missing is a reason; no version, no extras warning |
| S1 step 5: "the environment against the one exact list, each difference a warning" | each required package not installed is a warning (W6); nothing else |
| S6 section 4: the exact list, its Python, its versions, "at the list", the extras warning, deliberate upgrades by DEV, Python 3.15.2 for now | section 1; the environment scripts' row: `create_venv` uses any Python and says which; the dependency script's words as in section 1 |
| S7: DEV's environment "at DEV's list"; the target's `.venv` "at the list" (its Python and listed versions); extras a warning; "install the listed Python"; the stage-1 check that the Python running is one the installer supports (`MINIMUM_PYTHON`) | a required package installed; the pause's step 2 reads "Install Python on this PC if it is not there"; no Python version is checked at any stage (the 3.12 floor removed) |
| The manual | as amended in the same commit (sections 5, 9, 11.2 and Appendix A) |

## 3. What did not change

Each tree's own `.venv`; each launcher and stage 2 running only on the tree's own `.venv` Python; ready-made packages
only; `pip check` in the dependency script alone; the receiver's probe of a `.venv`'s actual versions; the job log's
and the dependency record's provenance; every other part of the design.
