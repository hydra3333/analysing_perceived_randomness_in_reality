# Build B1, batch 2: what was built, for the reviewer (v0.1)

11 December 2026. By the Claude web chat, on Opus 5.5. The owner's GO of 13:12 (decision log entry 1006) was for
writing and committing batch 2's code only, under his directions on proportionate testing and large chunks
(entry 1004). Nothing was run on his PC for batch 2, no lottery website was contacted, nothing was installed.

## 1. How the work was shaped

- **Seven pieces, each its own commit with its own tests,** in the order that lets each stand on the one before:
  the launchers (S1 section 1), the environment and its list (S6 section 4), the installed record (S1 section 4),
  the start of every command (S1 section 2), the job's look-before-change (S3 sections 2 and 3), the new settings
  form with its backups and the removal of today's cross-tree commands (S6 sections 1 to 3), and the manual (S8).
- **Before each piece,** what the affected commands do today was read in the code and the manual (entry 988), and
  the section's design was followed as ratified (RAT-163, with RAT-164's amendments).
- **Testing, chosen case by case (entry 1004):** the affected modules while coding each piece; the whole cloud suite
  after pieces 5 and 6 and at the end (Linux, Python 3.13.18). The end run: 1258 tests, OK, 7 skipped (the
  Windows-only tests and the POSIX one; the cloud runs as root). Not run on Windows or on Python 3.15.2:
  that is TASK_T049, by the local runner, once this batch is read and on the owner's GO.

## 2. The commits

| Commit | Piece | What it does |
|---|---|---|
| `761a1463` | **1. S1 section 1** the launchers | Every launcher is a thin BAT that checks `ENVIRONMENT.ini`, the tree's `.venv` Python and its own `.py`, then starts that `.py` with `-I -B -u`; the `.py` names the program it hands over to (`src\research_command.py` with its word, or `deploy\dev_command.py`) and runs it as `__main__`. An unreadable program: `REFUSED`, exit 2. |
| `4da167ec` | **2. S6 section 4** the environment | `create_venv`, `install_upgrade_dependencies_into_venv`, `activate_venv`, `deactivate_venv`, each a BAT and a `.py`. The one exact list (`THE_LIST` in the installer: Python 3.15.2 and 21 packages) is read as data by `src/research/package_list.py`; ready-made packages only (`--only-binary=:all:`), exact pins; the result is checked against the list (`NOT AT THE LIST` is a failure); `VERIFY` installs nothing. `create_venv` refuses, making nothing, unless this PC's Python is the listed version. |
| `e3d6a7cb` | **3. S1 section 4** the installed record | `src/research/installed_record.py`: `records\INSTALLED.json` (form `INSTALLED-1`) holds the fingerprints of the engine, the updater, the reporting, the launchers and each method; its check names every difference. `code_identity.launchers_fingerprint` covers the BAT and `.py` pairs. |
| `ee74d7fa` | **4. S1 section 2** the start of every command | In order: settings, own Python, the lock (each command's own, as before), in QA and PROD the installed record (`STOP: THE INSTALLED SOFTWARE DIFFERS FROM ITS RECORD`), the environment against the list (`WARNING W6`, said again at the end), the game definitions. A backup makes the first three only. |
| `34b91174`, `b3377405` | **5. S3 sections 2 and 3** look before change | `src/research/look_first.py`: the job reads what is stored before changing anything. A list changed outside a job is made again (`W2`); a start or retirement that differs from the job's last record is a notice (`W3`); a stored file that cannot be read is a true stop (`StoredWorkUnreachable`), and a whole-tree rebuild that cannot read is refused before anything is deleted. Warnings are numbered (`WARNING Wn: ...`). |
| `b5f6192e`, `d5619aa3` | **6. S6 sections 1 to 3** the settings | `ENVIRONMENT.ini` in its new form (role, `backup_root`, `pc`, optional `transfer_root`, `workers`, `spread`, `instance`); the earlier form is refused, saying to write it afresh. Backups are named `<ROLE>_<PC>[_<instance>]_<date>_<time>_<why>.zip`, written under a temporary name and never written over. Another PC: `WARNING W6`. Today's cross-tree commands removed (section 4). |
| `ab9dc9db` | your S4 item 3 reading | A lost status file is warned of (`W4`) whenever earlier reporting is known, even when every file is dated again. |
| `14a6e12d` | **7. S8** the manual | `OPERATIONS_MANUAL.md` revised, not written anew: the launchers, the settings file, the exact list and its scripts, the start of every command, W1 to W6, retire and reinstate; every passage on the removed commands replaced by one note that their work passes to the release and its receiver in B2, where those sections are written afresh with their checklists. |

## 3. Choices made while coding (each small; please confirm or correct)

1. **The installed-record check and the environment check are made before the command takes its own lock,** where
   S1 section 2 lists the lock before them. Each command takes its lock inside its own program (as today), and
   both checks only read; a STOP or a warning there changes nothing, so the order makes no difference to what is
   kept. A backup makes the settings, own-Python and lock steps only, so a tree whose software or environment is in
   trouble can still be backed up (S6 section 3).
2. **An unreadable or damaged exact list is a `W6` warning at a command's start, not a refusal.** The list is read
   only to compare; the installer itself refuses it (exit 2). A refusal would stop every command over a file that
   changes no result.
3. **`Job.warn(text, kind)`** gives each warning its number once, in one place; the earlier unnumbered warnings now
   carry theirs.
4. **Today's cross-tree commands were removed now, not at B2** (`Create_Tree`, `Install`, `Retire`, `Copy_From_PROD`,
   `Restore`, `deploy/tree_tools.py`, the command parts of `deploy/install_tools.py`). The new settings file no longer
   names the other trees, so they could not run; keeping them would mean keeping the old form. The install planner
   in `install_tools.py` is kept for S7, untested until then. QA and PROD keep their own installed edition until the
   first install of the new release (the manual says so).
5. **The interim installed record of today's `Install`** went with it; the new record (piece 3) replaces it.
6. **`deploy/compare_science_with_backup.py`** (the science proof's tool) now finds its backup by the new name and
   checks only that the backup's settings name the role DEV (either form read), not its folders.
7. **A copied tree whose folder ends in its role is a tree:** the tree is the folder its launchers lie in (S6), so
   one test that copied DEV and expected a refusal now expects the job to run.
8. **The package versions in the list are those of DEV's job log of 9 December** (the packages it reported). What
   selenium 4.54.0 brings in was taken from that same environment; it is proved only when DEV's `.venv` is rebuilt
   from the list, which is the owner's step, not this batch's.

## 4. Files removed, and tests changed

- **Removed:** the five BATs above, `deploy/tree_tools.py`, `tests/test_research_install.py`,
  `tests/test_research_tree_moves.py`, `tests/tree_fixtures.py` (they tested only the removed commands).
- **New tests:** `test_research_environment_scripts` (8, one builds a real environment),
  `test_research_installed_record`, `test_research_command_start`, `test_research_look_first` (6),
  `test_research_job_under_lock`; the W4 reading in `test_research_reporting_recovery`.
- **Changed, each because the design changes the behaviour on purpose:** the settings fixtures write the new form
  (`research_fixtures.settings_text`); backup names carry the PC; tests that count output lines leave out the W6
  line of a cloud environment that is not at the list; three reader tests and one compare test remove the installed
  record or the stored file first; the launcher tests check the BAT and `.py` pairs.

## 5. Not done in this batch (to come)

- S7 (B2): `Make_Release`, `Install_Release`, `Copy_From_Backup`, and with them the manual's sections 5, 6 and the
  restore checklist, written afresh. RAT-164's amended documents are reissued before B2's coding begins.
- B3 and the first install, each on the owner's separate GO.
- The Windows run of the whole suite at this batch's end: TASK_T049, drafted for the owner's GO once you have read
  the batch.

## 6. For the reviewer

Please read the commits above against S1 v0.5, S3 v0.5, S6 v0.3 (with RAT-164), S8 v0.5 and what the commands do
today; say whether each may stand, and number anything to correct. Nothing is authorised on the owner's PC.

END.
