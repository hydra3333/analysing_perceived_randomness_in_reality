# R-052 stage 4, slice 6 (the delivery): a note for the reviewer (24 December 2026)

Built to paper B (RAT-193) sections 3.2, 6, 7, 9 and 13. Code commit `08fe817a`, decision log entry 1433. **Cloud only,
on invented data. It asks for no approval, holds nothing, and authorises no install, release or run.** The owner was
told before the commit. Once he pulls it, `Make_Release.bat` refuses until `Make_Installable.bat INFRA` is run again.

## 1. What exists

| Where | What |
|---|---|
| `installer/db_delivery.py` (new) | everything the installer does with DB's files: the form of a release's list and its check; the record `records\INSTALLED_DB.json`, read strictly and written; what a release or a staged backup delivers; the plan; carrying it out; the check before the record |
| `installer/layout.py` | DB's folder, flag and record; the release's form is now `RELEASE-2`. `PARTS`, `part_files` and `approval_fingerprints` unchanged |
| `installer/release_check.py`, `planner.py`, `receiver.py`, `copying.py` | the calls: the DB part checked, planned, counted as work, shown, compared again under the lock, carried out before the root files, verified, recorded |
| `deploy/dev_tools.py`, `deploy/release_tools.py`, `deploy/db_lists.py` | `Make_Installable.bat DB`; the two sets in a release; a list at fault refuses; the digests of a reading |
| `tests/test_research_db_delivery.py` (new) | 34 tests |

**What the owner sees at each command** is printed by `r052_build/show_what_the_delivery_says.py`.

**Not changed:** any file under `src`; the launchers at the tree's root but `Make_Installable.bat`'s remarks (DEV only,
in no fingerprint); `records\INSTALLED.json` and its reader; the backup program; any method.

## 2. Your cases for this slice

- **A record written by a real install, read by `db_software.py`:** tested on the invented set, and on DEV's real DB
  folder, with a database then built by what was installed.
- **A takeover with no project set:** his file installed, the box, the old fingerprint kept, `DB_BUILD` refusing, a
  later project set putting it right and leaving his file; with his bytes the same as the project's too.
- **Obsolete and skipped paths, a selection of none, an old and a damaged backup record, a stop between files and
  record:** each a test.
- **The shallow reader is no authority to delete:** the installer reads the record by its own strict rule. A record that
  names a path climbing out, a database, one path twice or in both sections counts as unreadable, and nothing is
  removed on its word. Only an ordinary file, reached through no link, is ever removed.
- **One comparison of Windows names:** `key_of` in the installer and the lists' own, both without regard to case; a test
  holds the two sides' rules for paths together.
- **Fingerprints of the four parts and of every method** the same before and after an install of DB alone, and a job
  after it finds nothing owed.

## 3. Readings taken where the paper leaves the detail to the build - please challenge

1. **A file already there with the same bytes is not written again.** It is counted, and recorded as delivered.
2. **A link in a file's own place is replaced; a link on the way to it refuses the plan.** So does a folder in a file's
   way, even where the files in it are the project's and would go in the same release.
3. **The approval flag is among the set's files** (in `RELEASE.json` and in the record, checked by its bytes) and is
   left out of the set's fingerprint.
4. **The project's section of the record names the backup it was copied from too,** not his alone.
5. **An ordinary release into a tree with no DB record leaves none.** Where there is one, his section follows every
   release, so it changes with each.
6. **The box uses the same words in the plan and at the end** ("is left out", "is copied"). The paper lets them differ.
7. **A backup that holds no DB software, copied into a tree that does, is boxed as well:** the tree will not be a clone.
   Into a tree without any, it is one plain line.
8. **`--older` for DB is asked only where a project set is carried,** and in stage 1 too, before any pause.
9. **`ALL` does not include `DB`.** It means every method, as before.
10. **A name in a listed folder that Windows would not take as written** refuses the release when it is made, and not
    first at the check of the unpacked one.

## 4. Checks (all in the cloud)

Outputs in `exchange/CLAUDE_WEB_TOOLS/r052_build/`.

- **The whole DEV suite, twice:** 2,003 tests OK on slice 6, and 2,006 OK with the corrections of your recheck in, 9
  skipped each time (`whole_dev_suite_before_slice_6_output.txt`, which says what was changed after it began: one phrase
  and some tests, whose files were run again).
- `run_slice_6_checks.py`: 19 of 19 on the final code.
- `plant_db_delivery_faults.py`: 71 planted faults, every one caught in the end. The first runs missed three: a change
  of the record alone, the plan compared again under the lock, and a path climbing out. The first two asked for new
  tests. The third stands twice in the code, and the test now holds its own words.

## 5. Not shown yet

Windows itself: launchers, files held open, a junction, a folder that may not be listed; a real release and install.
The staging space a copy needs belongs to stage 5. The manual's lines, the guide and the file-form amendment are slice
7.

## 6. Differences from what the owner decided or was shown

None known. Reading 6 is a difference from the paper's wording, not from what it asks for.

## 7. How it went

Writing the design's test list first as tests made most of the code plain. The planted faults found three rules with
no test behind them, and the checks found that the new test file worked only when another had been loaded before it.

END.
