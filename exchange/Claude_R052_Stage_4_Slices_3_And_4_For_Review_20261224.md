# R-052 stage 4: slices 3 and 4 as built, for the reviewer (24 December 2026)

Written by the Claude web chat (the build's coder since entry 1417). **It asks for no approval and holds nothing:** by
the owner's word of entry 1417 a review after a slice is an opportunity, not a gate. It says what was built, what was
read first, each reading taken where the ratified papers leave the detail to the build, and the questions that the
build raised. The decision log (entries 1420 to 1426) is the record; this note gathers what a review needs.

**What is and is not evidence here.** Everything below was executed in the cloud (Linux, Python 3.13, SQLite 3.55),
on invented trees worked by the project's real research job and real reports job. **Nothing has run on Windows or in
a tree of the owner's;** no install, release, trial or run is authorised. The whole DEV suite has not been run in
this build (assessed each time; it is due before slice 6's commit).

## 1. What exists, and where

In `a_p_r_i_r_DEV/DB/`: `DB_BUILD.bat` and `DB_INSTALL_PROJECT.ini`. In `a_p_r_i_r_DEV/DB/system/`:

| File | What it does | Paper |
|---|---|---|
| `db_acceptance.py` | the roster made by the loader itself; the five conditions; the job log judged at N | A 7.1 steps 2, 3 |
| `db_rows.py` | every source file read whole into rows, a source at a time; each refusal with its kind | A 7.1 step 6, 7.2 |
| `db_reference.py` | the game's own rows: the fair reference and the registry, each chance kept twice | coverage 2.1 |
| `db_software.py` | the project's DB software of a tree and its fingerprint; a QA's or PROD's set against its record | B 4, 6.2, 7 |
| `db_fit.py` | the reports' columns against the definition; reviewed functions against known answers | A 7.1 step 4 (N1) |
| `db_writer.py` | the new file, the rows, what the build made, the checks, the read-only confirmation, the name | A 4.5, 7.1 steps 5, 7, 8 |
| `db_report_state.py` | for each draw and kind: eligible, held, pending, present, current; the reasons; the report's head | A 7.2A |
| `db_report_files.py` | a CSV read whole; the seven checks; the owner's rule; its rows as fields | A 7.2A "Valid" |
| `db_build.py` | the command: the start, each game by itself, the validation report, the report of a failure | A 7.1, 7.3; B 4 |
| `check_<GAME>.sql` | 30 checks: the 25 of slice 2 and five that hold the loaded reports together | A 7.2 |

Tests, in `a_p_r_i_r_DEV/tests/`: `test_research_db_acceptance.py` 17, `_rows` 16, `_reference` 6, `_build` 34,
`_report_state` 12, `_report_files` 13, `_checks` 12, `_definitions` 26, `_lists` 20. Planted faults, each with its
script and printed output, in `exchange/CLAUDE_WEB_TOOLS/r052_build/`; `run_slice_4_checks.py` runs every check.

## 2. The readings taken, to weigh

**Slice 3 (the science, the writer, the command): fifteen, set out in section 8 of
`exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md`.** The ones most worth a second pair of eyes:

- **DB's installed record as the build reads it** (`records/INSTALLED_DB.json`: the form `INSTALLED-DB-1`; a
  `project` section with the release, the fingerprint and each file's SHA-256, or null; an `owner` section no build
  reads). Slice 6's installer has to write exactly that. Until then a build in a QA or a PROD refuses, by design.
- **What is tried of the reviewed functions** before anything is loaded: the fair laws against the game's own rules,
  worked afresh; `method_table.barrel_draw` on an invented barrel of four numbers with a tie. **`load_game` is not
  tried** (it reads a whole tree, and a build writes only inside `DB`); what it gives is held by the loader's own
  reading and the checks.
- **The kinds of finding in a failed build's report:** paper A's five for a source file, and four more for what is
  not one (not accepted; the software does not fit; a check on the finished database; the build itself).
- **`source_file` also lists the science identity and the job log,** each with its size and SHA-256 as read.

**Slice 4 (the reports):**

1. **The order in which a reason is given** for a draw a report can run to: no inventory; a draw the inventory does
   not hold (a file there is a stray; none there is "none was kept"); pending; settings unreadable, or CSV off;
   stale; held and missing; otherwise the file is examined, and a failure names the check.
2. **Report settings that cannot be read** are a reason of their own. Paper A's list does not name the case.
3. **Only a file that is present and current is opened.** Every other file is "not examined" (valid is empty).
4. **A rank's population:** in the track file and the method file, the file's rows; in the hit-rate file, its
   tracks, for both of its rank columns.
5. **A number's form** is what Python writes for a float or a whole number, with `inf` and `-inf`; `nan` is refused.
   A cell of words may not be empty.
6. **"The file's own repeated facts"** are every heading that is stored once, validated or not imported, but the two
   retirement headings (which are a row's own); in the hit-rate file each event's title and measure are held
   against the game's own events.
7. **A row of a variant that is neither included nor left out by name** refuses the file. So does a kept row whose
   file says the variant is retired.
8. **A CSV row that SQLite refuses at insertion fails the build,** not the file: the file's forms were already
   checked, so a refusal there means the loader's rule and the definition disagree.
9. **`dic_report_words`** is filled from the reporting part's own list of columns (the list it writes the guide
   from), for each kind whose guide file the tree has; the guide's text is not parsed.
10. **Five checks were added to `check_<GAME>.sql`:** every draw an endpoint with its three kinds; a loaded CSV only
    for a draw that is eligible, held and not pending; rows only where a file is loaded; the hit-rate files' fair
    rate equal to the fair reference's, the same number, and their expectation n times it; the track files' luck
    (main hits; prizes) n times the reference's figure. The expectations are compared to one part in a thousand
    million, since SQLite multiplies floats where the reporting part multiplies exact fractions. **Luck's Powerball
    hits are held in Python instead, to the bit,** because the two games' check files are one file and Oz Lotto has
    no such field.
11. **`report_setting`** holds the three formats and whether each sort of this game's two tables has a text file.

## 3. Questions the build raised (none holds it)

- From slice 2's note: the four there (`exchange/Claude_R052_Stage_4_Slice_2_For_Review_20261224.md`).
- **A ledger whose earlier lines cannot be stored.** S2 lets the updater continue a ledger whatever its earlier
  lines are, and research reads only the last. The loader stores every line and stops the build at one it cannot
  store. Stop, as now, or leave the line out and say so in the validation report?
- **Should the loader work the main and Powerball matches of a score out afresh** from the ticket and the draw, as it
  does the supplementary matches? Today it checks the score's copy of the draw and takes the matches as stored.
- **Is the identity's counted-from draw always E + 1?** The check holds it where E is known.

## 4. What the build found by being run (each fixed, each recorded)

- The reviewed reader leaves the tree's role empty on its records and a reports run sets it afterwards; without the
  same line in the loader, the stale rule called every report stale ("the tree's role changed"). Entry 1425.
- Planted faults that no test caught, each time a test too weak (strengthened) or a clause that could never matter
  (removed): the outputs beside each script show the first and the second run.
- **On real output of the reporting part, both games:** the three CSVs of a draw load and all 30 checks pass; every
  one of the 17 views returns rows (but the one that lists what a sound tree lacks), each field of the type its
  dictionary entry says; the loader's own count equals the reviewed track table's at every draw.

## 5. Interim states

No QA or PROD has `records/INSTALLED_DB.json` until slice 6. DEV's ignore lines for databases come with slice 7:
until then a database built in DEV would show in Git as a new file and must not be committed. What the start of a
build says about how long it takes is provisional until the trial's measurements.

END.
