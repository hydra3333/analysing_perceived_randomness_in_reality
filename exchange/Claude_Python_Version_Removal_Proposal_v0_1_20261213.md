# Removing the prescribed Python version - Claude's proposal (v0.1, for the reviewer, then the owner)

13 December 2026. Written by the Claude web chat on Opus 5.5 (Fable unavailable: the reviewer is asked for extra
vigilance). **The owner's direction (12:15, entry 1088):** after PROD's acceptance, remove the prescribed Python
version and every check that matches it; keep recording the Python actually used; keep the exact package list, the
dependency verification and the checks that each program uses its own tree's `.venv`; no replacement mechanism, no
configurable range; one software change now, and no project software change for ordinary Python upgrades afterwards.
Nothing here is coded, installed or run without the owner's GO. Checked against the code at `6309eaa0`.

## 1. Where the version is enforced today (the whole inventory)

| Place | What it does now |
|---|---|
| `install_upgrade_dependencies_into_venv.py` (root file) | holds the list `THE_LIST = {'python': '3.15.2', 'packages': {...}}`; refuses to install when the `.venv` runs another Python; its own copy of "differences" names the Python |
| `create_venv.py` (root file) | reads the list's Python and refuses to make a `.venv` with any other |
| `src/research/package_list.py` | `read_list` demands both keys `python` and `packages`; `differences` puts "Python X: this environment runs Y" first. **Every other check goes through this one function:** |
| - `src/research_command.py` | W6 at each command's start (a warning, the run still clean) |
| - `deploy/release_tools.py` | `Make_Release` refuses when DEV's `.venv` differs |
| - `installer/receiver.py`, `installer/copying.py` | an install or copy pauses for the environment when the `.venv` differs; the pause's step 2 says "Install Python 3.15.2 on this PC if it is not there" |
| `installer/release_check.py`, `installer/start/Install_Release.py`, `Copy_From_Backup.py` | `MINIMUM_PYTHON = (3, 12)`: a floor for stage 1, not a prescribed version (section 4, question 1) |

Recorded, and kept: the job log's `python` (each job's `platform.python_version()` and packages) and the dependency
script's record file (`Python: <sys.version>`, the interpreter, pip's list).

## 2. The simplest coordinated removal

1. **The list loses its `python` key:** `THE_LIST = {'packages': {...}}`, the 21 packages unchanged.
2. **`package_list.py`:** `read_list` accepts `{'packages'}` (a `python` key still present in an older tree's or an
   older backup's list is accepted and ignored, so a copy of older software reads); `differences` no longer compares
   the Python. With that one change W6, `Make_Release`, the receiver and the copy stop matching the Python, with no
   edit of their own.
3. **The dependency script:** the refusal and its own Python line removed; its first line says which Python the
   `.venv` runs (`The list: 21 packages; this .venv runs Python 3.15.2`), so the version is shown where it is
   installed. Its record file is unchanged.
4. **`create_venv.py`:** no longer reads the list; it makes the `.venv` with the Python Windows finds as `python` and
   says which (`Making .venv beside this script with Python 3.15.2 (C:\...\python.exe) ...`).
5. **The receiver's pause:** step 2 reads "Install Python on this PC if it is not there" (no version).
6. **Kept unchanged:** each launcher runs its own tree's `.venv\Scripts\python.exe` (`%~dp0`); stage 2 runs the
   target's `.venv`; the exact package list and its verification (a missing or wrong package still pauses an install
   and still gives W6); an extra package still only warns; the job log's record of the Python used.
7. **Tests:** those that assert 3.15.2 or a Python mismatch are changed to the new behaviour (in
   `tests/test_research_environment_scripts.py`, `test_research_command_start.py`, `test_research_release.py`, and
   any other the whole cloud suite shows).
8. **Documents:** the manual (section 5's list paragraph and "Changing Python versions", which becomes: install the
   new Python yourself; a minor version (3.16) needs each `.venv` made again, a patch (3.15.3) does not; DEV checks the
   packages still install; section 11.2's pause step), REQ-21 in the baseline (the version leaves the list; "a
   `.venv` is at the list" no longer names the Python; "Python stays at 3.15.2" removed), S6 section 4 and S7's pause
   wording. A list of differences goes with them (the owner's rule, entry 1036).

## 3. What follows from it (to be said plainly)

- **One automatic recalculation in every tree.** `package_list.py` lies under `src\`, so the engine's fingerprint
  changes, and each tree's next ordinary job makes everything again, both games (about 18 minutes on the 3900X, as
  QA's first run). Nothing scientific changes; it is the ordinary fingerprint rule, not a forced rebuild. It cannot be
  avoided without leaving the version in the list.
- **Afterwards, no software change for a Python upgrade.** A patch release (3.15.3) installs over 3.15.2 in place
  (python.org's Windows installer keeps one patch per minor version); every `.venv` then runs on it with its
  packages unchanged; no check objects; the job log records the new version. A new minor version is the owner's own
  step: install it, make each `.venv` again (create_venv, the dependency script), and DEV changes the package list
  only if a package needs it.
- **The owner's R-036 exception (entry 1086) becomes simpler:** once this release is in DEV, QA and PROD, 3.15.3 is
  just installed; no release of its own, no W6, no pause. The question put to him at entry 1086 (3.15.2 cannot be kept
  beside 3.15.3) answers itself: every tree moves at once, and nothing objects.

## 4. Implementation and acceptance (Claude's recommendation)

- **Sequence:** PROD's install and acceptance first (unchanged); then this change, coded on Python 3.15.2 and
  released; installed into QA and PROD by the normal receiver (no pause: the packages already match); each tree's
  next ordinary job recalculates once; then 3.15.3 installed whenever the owner wishes, with no software change.
  Keeping the two apart means the recalculation is judged on an unchanged Python.
- **Tests:** targeted tests while coding, then the whole cloud suite (the change touches a module several commands
  share). No Windows suite (T-task): the real Windows evidence is DEV's own run and the two installs.
- **Acceptance:** the reviewer reads the commit; the release made in DEV (`Make_Release` no longer naming the Python);
  DEV's ordinary job recalculates, no W6; QA and PROD install it without a pause, each ordinary job recalculates,
  exit 0. Then 3.15.3: install it; in each tree the dependency script's VERIFY says the `.venv` is at the list and
  shows Python 3.15.3; ordinary jobs, exit 0.
- **Question 1 (for the reviewer and the owner): the `MINIMUM_PYTHON = (3, 12)` floor.** Claude recommends keeping
  it: it prescribes no version, never needs changing for an upgrade, and turns a far older Python into a plain refusal
  instead of a traceback; removing it is a further edit for no benefit. The owner's "no minimum-version rule" is read
  as "add none".
- **Question 2: one comparison in DEV.** Since DEV recalculates anyway, the existing tool
  (`deploy/compare_science_with_backup.py`, the "full proof", minutes) could compare its new results with the backup
  taken just before. Claude leans to doing it once, as it costs one command and no new mechanism; the owner's exception
  for 3.15.3 waived a dedicated SAME proof, and this is his call.
- **A cost the owner may weigh:** doing this change before PROD's install would spare PROD one recalculation (about
  18 minutes), but delays PROD by the coding and review; his direction ("after PROD acceptance") is kept here.

## 5. Differences from what the owner decided or was shown before (his rule, entry 1036)

1. REQ-21 and S6: the list no longer names the Python version; "at the list" no longer includes the Python (his
   direction, 12:15).
2. The manual's "Changing Python versions" procedure is replaced by the owner's own step (his direction).
3. R-036's planned release for 3.15.3 is not needed; 3.15.3 is installed with no software change (follows).
4. One automatic recalculation in each tree from the engine fingerprint (a consequence, not chosen).
5. `MINIMUM_PYTHON` kept as a floor (question 1); one comparison in DEV (question 2): each his decision.
