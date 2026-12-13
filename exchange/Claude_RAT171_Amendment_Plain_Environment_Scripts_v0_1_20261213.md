# RAT-171 - the amendment of the design in force: plain environment scripts (v0.1)

13 December 2026. Written by the Claude web chat on Opus 5.5 with the code (entry 1107). **Ratified by the owner as
RAT-171 (21:13, entry 1106)**: `exchange/Claude_Plain_Environment_Scripts_Proposal_v0_1_20261213.md` with its seven
differences, as corrected for the reviewer's CONDITIONAL PASS
(`exchange/ChatGPT_Plain_Environment_Scripts_Proposal_v0_1_Review_20261213.md`, `a52e3baa`: PE-B01, PE-B02, PE-C01
to PE-C03), and one difference more put to him (section 3). It is read with the RAT-170 amendment and governs where
that or any other document in force says otherwise.

## 1. REQ-21 (as RAT-170 replaced it), amended

- **The list's place and form:** the required packages are listed in the tree's
  `install_upgrade_dependencies_into_venv.bat`, one commented line each (`set "REQUIRED=%REQUIRED% <name>"`), the one
  source of install truth. Every run of it writes them, one per line (ASCII, CRLF, in its order), to
  `requirements.txt` beside it; the other programs read only that file (no program opens another program's code). A
  missing or empty `requirements.txt`, or a line that is not a plain package name, is "the list cannot be read". A
  list inside an older `.py` is no longer read: a copy of software from a backup made before RAT-171 is refused.
- **The environment scripts are four plain BATs alone:** `create_venv.bat`,
  `install_upgrade_dependencies_into_venv.bat`, `activate_venv.bat`, `deactivate_venv.bat`; no Python program beside
  any. With `requirements.txt` they are the environment files the receiver puts in at a pause.
- **`create_venv.bat`** makes the `.venv` with the Python Windows finds as `python`, says which, never overwrites or
  deletes one, and **leaves nothing active**, so a pause is resumed in the same window. Exit 0 made; 1 refused or
  failed.
- **The dependency BAT** runs only the tree's own `.venv\Scripts\python.exe`; checks its words and the `.venv` first;
  writes `requirements.txt` (a failed write is a failure); unless `VERIFY`, upgrades pip (ready-made only, no cache),
  then installs the required packages, `--no-cache-dir --only-binary=:all:`, with `--upgrade --upgrade-strategy eager`
  for no word, `UPGRADE` and `INSTALL_UPGRADE`, without for `INSTALL`; checks each required package installed and
  `pip check`; writes its record (the Python version, then `pip freeze --all`) to
  `transitory_data\dependency_snapshots\installed_packages.txt`, overwritten each run (a failed write is a failure).
  Exit 0 ready; 1 not ready; 2 refused.
- **The retired root programs** `create_venv.py` and `install_upgrade_dependencies_into_venv.py` are removed from a
  tree that still holds them by an install or a copy of software, after its backup, by those two names only.
- `requirements.txt` and the BATs are fingerprinted root files; a change to them never recalculates. Adding or
  removing a package: edit the BAT in DEV, run it there, commit both, flag INFRA, release.

## 2. How the other documents are read

As the RAT-170 amendment says, with: "the dependency script's `.py`" and "`THE_LIST`" read as the dependency BAT and
`requirements.txt`; "six environment files" as five; the pause's "in a NEW command window" gone; the manual as amended
in the same commit (sections 5, 9, 11.2, Appendix A).

## 3. One difference more, put to the owner with the code

8. The old dependency program also checked that the Python running it was the tree's own `.venv` (`sys.prefix`). The
   BAT runs `%~dp0.venv\Scripts\python.exe` by its full path, so it can only be that `.venv`'s Python; the extra check
   is not kept (the reviewer, PE-C01: keep one inline check, or have the owner approve its removal).
