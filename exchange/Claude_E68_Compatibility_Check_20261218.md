# E_68 study: compatibility check against today's DEV (18 December 2026)

**What this is.** The short check RAT-187 (entry 1285, decision A) asked for before E_68's study is built: do the
operational details of the ratified specification still match today's DEV? Checked against
`doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127) and the DEV tree at commit `7a44184`, by
reading the code. Nothing was run and nothing was changed.

**Result: compatible. No substantive change is needed.** One instruction names a command that no longer exists
(item 9); its meaning carries over unchanged to today's command. Two small points are for the build (items 10 and
11). The frozen law, the bands, the forward first draws (Powerball 1594, Oz Lotto 1712) and every scientific
choice are untouched.

## The checks (the reviewer's list, `7f18f66`, section 2)

1. **Entering the tree as DEV.** `research.tree_lock.enter_tree(tree_folder, must_be='DEV')` exists with that
   signature. It reads the settings, checks the role (`DEV`, `QA` or `PROD`) and checks the working folders.
   **Matches.**
2. **The tree's ordinary lock.** `research.tree_lock.tree_lock(tree_root, purpose, when)` gives `FileLock` on
   `records/TREE.lock`: an exclusive create, refused if the file exists, removed when the block ends. Called
   without a held key it takes the lock itself, so there is no bypass. **Matches** (specification section 5 and
   ratification clarification 2).
3. **The results, read once.** `research.reader.results_on_file(tree_root, game_id)` exists. It checks the file
   against its ledger and that the draws run upward by one, and returns the game's results with its version, its
   first draw (Powerball 1144, Oz Lotto 1474) and its last draw. **Matches.**
4. **The earlier-draws-only view.** `research.reader.permitted_view(results, *, method_id, variant_id, target,
   observation_view, include_dates=False)` exists with exactly the arguments the specification gives. It decodes
   only the draws before the target, and `view.main` holds their main numbers, seven a row. The identities are
   stored, not looked up, so the study's own names register nothing. **Matches.**
5. **The outcome, read only after the laws are fixed.** `research.scoring.read_outcome(results, draw)` returns
   `{'MAIN': the seven main numbers in rising order, ...}`. It is a separate call, so the program decides when it
   is made. **Matches.**
6. **The frozen constants.** `src/methods/_shared/wave_fit_v1.py` still holds the 512-step table with the pinned
   SHA-256 `8f4425a9...58ba3f0` and `lowest_step`; `src/methods/E_061/core_v1.py` still has `place(number, low,
   high)`. The study's tests compare its own copies with these, as specified. **Matches.**
7. **The launch route.** Every root launcher has the same form: `.venv\Scripts\python.exe -I -B -u` on one
   program, refusing if `ENVIRONMENT.ini`, the Python or the program is missing. `studies\E_068\Run_Study_E68.bat`
   follows that form with the tree root two folders up. The program puts DEV's `src` on its import path itself,
   because `-I` leaves only the program's own folder there. **Compatible.**
8. **Fingerprints and release scope.** The engine's fingerprint covers `src` (methods apart from `_common`, the
   updater and the reporting part left out). The root fingerprint covers the named root files. A release ships
   `src` and the root files only (`installer/layout.py`). `studies\` is in none of these, so **no fingerprint
   moves, nothing is shipped to QA or PROD, and no tree is rebuilt.** The test file
   `tests/test_research_study_E_068.py` is not in any fingerprint either.
9. **Backups and copies between trees.** A backup (`research/backup.py`) holds the whole tree except `.venv` and
   the lock, so it holds `studies\` and `results\studies\`. **One instruction is out of date:** specification
   section 5 says DEV's data is as current as "the owner's last `Copy_From_PROD.bat data DEV`". That command was
   retired in build stage B1. Today DEV's data comes from `Copy_From_Backup.bat <a PROD or QA backup> <DEV> data`
   (manual section 11.3). Its data copy replaces the two results files and the research folders of each game
   (`installer/copying.py`, `copy_data`) and leaves `results\studies\` alone, exactly as the specification meant.
   **Translated, not changed:** the study's README and reports will name today's command. The report still names
   the last draw it read.
10. **The output folder.** `results\studies\E_068\` lies under `results\`, which `check_working_folders` already
    checks. The study checks `results/studies` and `results/studies/E_068` with the engine's own
    `check_real_folder` before writing anything. This is what section 5 requires; noted for the build.
11. **Text form of the new files.** The project's automatic check that code names its encodings and line endings
    walks `src` and `deploy` only (`tests/test_research_file_form_utf8.py`). So `studies\E_068\` would not be
    covered by it. **For the build:** the study's own test file applies the same `deploy/file_form.py` checks to
    its folder. No shared test is changed.

## Also noted

- **The manual's catalogue line** for E_68 (around line 1688) still reads "to specify". The specification already
  says it is corrected at the next manual change, so that the root fingerprint does not move now. Unchanged.
- **The forward first draws are already drawn.** The specification foresaw this: every scored line is computed
  after its draw from the frozen law, and the NEXT line is "the next draw not on file". Nothing is moved or
  restarted.
- **The local runner's rulebook** lists no study launcher. The specification already leaves a line for it to the
  rulebook's next version, at the owner's decision.

## Differences from what the owner decided or was shown

1. Section 5's `Copy_From_PROD.bat data DEV` is read as today's `Copy_From_Backup.bat ... DEV data`. Same meaning;
   the retired name is not used.
2. The study's own tests add a text-form check of `studies\E_068\` (the shared check does not reach it).

## Next

The build, as specified: the pure module (both routes), the program, the launcher, the README and the tests, then
the reviewer's code review. Running it in DEV needs the owner's separate GO.
