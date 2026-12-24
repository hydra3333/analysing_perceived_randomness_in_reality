"""Make H-1 v132 and its introductory blurb from v131, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v132.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZH. Since H-1 v131: slice 4 built; a database now holds the ranking reports' own figures (1425 to 1427)

**Read sections 6ZE, 6ZF and 6ZG first: the design, the GO, the arrangements of the takeover and slices 1 to 3. This
section adds slice 4 and says what slice 5 needs. The build plan's section 5 table is the place to look for where
each slice stands; the decision log's last entry is the authority.**

- **SLICE 4 IS BUILT (entries 1425 and 1426; commits `7fae31d6`, `53bbc6a7`): a build now loads every ranking CSV
  that is there, current and valid, and says loudly which it left out and why.** In `a_p_r_i_r_DEV/DB/system/`:
  - `db_report_state.py`: for every draw of the database and each kind of CSV (tracks, methods, hit rates), each
    fact apart: eligible (the reviewed `report_job.scored_draws`); held, pending and asked (the inventory; not
    known, never "no", where none could be read); present; current (held, not pending, not stale by the reviewed
    `inventory.staleness`, and the CSV format on now); and one of a short list of reasons in plain words, with
    what puts it right. The rows of `report_inventory`, `report_setting`, `report_endpoint` and `report_coverage`;
    the head of the validation report; the guide's words for `dic_report_words`.
  - `db_report_files.py`: one CSV read whole and the seven checks of paper A 7.2A before any row of it exists
    (headings; game, draw and keys; the keys the reporting part makes; repeated facts; ranks; forms, with the
    hit-rate file's two kinds of empty; counts against the loader's own count of the loaded science), then the
    owner's rule, then its rows as fields. A file that fails is left out with which check failed, and only that
    file; the build goes on.
  - `check_<GAME>.sql`: five checks added, 30 in all, the same in both games.
  - `db_build.py`: the CSVs are examined after the science, draw by draw; `db_acceptance.py` gives the accepted
    records the tree's role, as a reports run does (without it the stale rule called every report stale).
  **Tests:** `test_research_db_report_state.py` 12, `test_research_db_report_files.py` 13,
  `test_research_db_build.py` 34, `test_research_db_checks.py` 12 (its sound database has report rows now).
  **Planted faults, each caught:** the state's 24, the files' 46, the build's 47 again.
  `exchange/CLAUDE_WEB_TOOLS/r052_build/run_slice_4_checks.py` runs every check of the database so far.
- **What running it showed, on the reporting part's own output in both games:** the three CSVs of a draw load; all
  30 checks pass; every one of the 17 views returns rows on a built database (but the one that lists what a sound
  tree lacks), each field of the type its dictionary entry says; the loader's own count equals the reviewed track
  table's at every draw. **All of it in the cloud. Nothing has run on Windows or in a tree of the owner's.**
- **A NOTE FOR THE REVIEWER ON SLICES 3 AND 4 IS WRITTEN AND WAITS FOR THE OWNER TO RELAY IT:**
  `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md` (what exists; the readings taken, fifteen
  for slice 3 and eleven for slice 4; the questions the build raised). It asks for no approval and holds nothing.
  **No review of slice 2's note, or of this one, had come back when this was written.** When one does: answer each
  finding in a table that says where it is settled, and change the code by its own slice of commits and records.
- **INTERIM STATES NOW:** no QA or PROD has `records/INSTALLED_DB.json` until slice 6's installer writes it, so a
  build there refuses; DEV's `.gitignore` has no line for databases yet (slice 7), so **a database built in DEV
  before then would show in Git as a new file and must not be committed;** what the start of a build says about
  how long it takes is provisional until the trial.
- **NEXT: SLICE 5, working in the database** (paper A section 8 and 7.4; paper B sections 4, 5 and 11). Reading owed
  first: those sections again, with the examples of paper B 3.1 and its tests (B 13); `research/settings.py`,
  `tree_lock.py` and `backup.py` for what a command of the tree must and must not do; and the SQLite tools'
  provisions (B 11). To build, each with tests and planted faults: **the status lines** (the five comparisons at
  opening, each "matches", "differs", "not loaded" or "not checked"; it warns and never refuses);
  **`DB_QUERY.bat`** (one transaction around the owner's SQL file, refusing statements that would end it;
  `--readonly`; `--csv` with a temporary file named only after the commit; `--memory` with the size check against
  75 per cent of memory, `--save` and `--save-as`; a database named by a game means the latest by the stamp in its
  name; a name that does not exist is an error and nothing is ever created by opening); **`DB_SAVE.bat`**
  (the schema, a table, everything, or his own work: `MINE`); **`DB_OPEN.bat`** (how a database stands, then the
  SQLite shell with `shell_start.sql`); **`DB_PYTHON.bat`** and the helper for his own scripts; **the worked
  examples** in `DB/examples/`. Each new launcher and the `examples` folder go on `DB_INSTALL_PROJECT.ini` as they
  arrive (a named file that is missing is a fault of the list). The two shipped tools (`sqlite3.exe`,
  `sqldiff.exe`) are the owner's to download when the trial comes; nothing fetches them.
- **THEN** slice 6 (delivery, in one commit: tell the owner first, without waiting; run the whole DEV suite before
  it) and slice 7 (the documents). Section 6ZG has the reading still owed for each and what is known and waiting;
  of that list, **the views' types are now observed and done.**
- **Entry 1427:** this handover.

"""

HEADER = f"""# H-1 v132 - the Claude web chat's handover (H-1 v131 with section 6ZH: R-052 stage 4, slice 4 built)

Version v132, 24 December 2026, {CLOCK}: H-1 v131 with a new section 6ZH (entries 1425 to 1427) and its stale lines
put right: sections 0 (item 11), 6ZG (its "next" and two of its lines are now history), 7, 8 and 9 now give **R-052
stage 4: slices 1 to 4 of 7 built, so that `DB_BUILD.bat` makes a database of a game with its stored science and
with the ranking reports' own figures from every CSV that is there, current and valid (tested in the cloud only); a
note for the reviewer on slices 3 and 4 waiting to be relayed; NEXT, slice 5, working in the database**. Nothing
else changed. Read 6A to 6ZH after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude
chat that took over at entry 1417, in a session that reports Fable 5.2.

H-1 v131's header, kept: Version v131, 24 December 2026, 10:30: H-1 v130 with a new section 6ZG (entries 1417 to
1424) and its stale lines put right: sections 0 (the manual's count of methods; a line on the build's own reading),
5 (the state of the results), 6ZF (its "next" is now history), 7, 8 and 9 now give **a new Claude chat since entry
1417, accepted by the owner with the reviewer's adjustments; R-052 stage 4: slices 1, 2 and 3 of 7 built, so that
`DB_BUILD.bat` makes a database of a game from a tree's stored science (tested in the cloud only); NEXT, slice 4, the
loader of the reports**. Nothing else changed. Read 6A to 6ZG after section 6. **Status: RATIFIED under RAT-153** as
committed. Written by the Claude chat that took over at entry 1417, in a session that reports Fable 5.2.
"""

REPLACEMENTS = [
    ("""# H-1 v131 - the Claude web chat's handover (H-1 v130 with section 6ZG: R-052 stage 4, slices 2 and 3 built)

Version v131, 24 December 2026, 10:30: H-1 v130 with a new section 6ZG (entries 1417 to 1424) and its stale lines
put right: sections 0 (the manual's count of methods; a line on the build's own reading), 5 (the state of the
results), 6ZF (its "next" is now history), 7, 8 and 9 now give **a new Claude chat since entry 1417, accepted by the
owner with the reviewer's adjustments; R-052 stage 4: slices 1, 2 and 3 of 7 built, so that `DB_BUILD.bat` makes a
database of a game from a tree's stored science (tested in the cloud only); NEXT, slice 4, the loader of the
reports**. Nothing else changed. Read 6A to 6ZG after section 6. **Status: RATIFIED under RAT-153** as committed.
Written by the Claude chat that took over at entry 1417, in a session that reports Fable 5.2.
""", None),
    ("""11. **While R-052 is being built (section 6ZG):** the build plan,
""", """11. **While R-052 is being built (sections 6ZG and 6ZH):** the build plan,
"""),
    ("""    reading notes `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md`; and the code in
""", """    reading notes `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` and the note for the reviewer
    `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md`; and the code in
"""),
    ("""    progressively, each part before the slice that rests on it; section 6ZG says what is done and what is owed.
""", """    progressively, each part before the slice that rests on it; sections 6ZG and 6ZH say what is done and what
    is owed.
"""),
    ("""- **INTERIM STATES, each until its slice.** The report tables are empty and every validation report says so at its
""", """- **(Slice 4 has since filled the report tables and `dic_report_words`: section 6ZH has the interim states as
  they are now.) INTERIM STATES, each until its slice.**
  The report tables are empty and every validation report says so at its
"""),
    ("""- **NEXT: SLICE 4, the loader of the reports** (paper A 7.2A and 7.3; the coverage paper's section on reports).
""", """- **(Now history: slice 4 is built; section 6ZH.) NEXT: SLICE 4, the loader of the reports** (paper A 7.2A and
  7.3; the coverage paper's section on reports).
"""),
    ("""the types of 13 views' fields observed with the loader's tests; the owner's two""",
     """the types of the views' fields (done: section 6ZH); the owner's two"""),
    ("""## 7. Where everything is
""", SECTION + """## 7. Where everything is
"""),
    ("""the notes `exchange/Claude_R052_Stage_4_Slice_2_For_Review_20261224.md` and `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` |
""", """the notes `exchange/Claude_R052_Stage_4_Slice_2_For_Review_20261224.md`, `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` and `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md` |
"""),
    ("""**0. Now (entry 1424): R-052 stage 4, the build, is under way on his GO: slices 1, 2 and 3 of 7 are built
(`DB_BUILD.bat` makes a database of a game from a tree's stored science; tested in the cloud only), and slice 4, the
loader of the reports, is next; see 6ZF and 6ZG.** All four trees hold 106 methods
""", """**0. Now (entry 1427): R-052 stage 4, the build, is under way on his GO: slices 1 to 4 of 7 are built
(`DB_BUILD.bat` makes a database of a game with its stored science and the ranking reports' own figures; tested in
the cloud only), a note for the reviewer on slices 3 and 4 waits to be relayed, and slice 5, working in the
database, is next; see 6ZF, 6ZG and 6ZH.** All four trees hold 106 methods
"""),
    ("""1. **R-052 (sections 6ZA to 6ZG).** Stages 1, 2 and 3 are done:""",
     """1. **R-052 (sections 6ZA to 6ZH).** Stages 1, 2 and 3 are done:"""),
    ("""   decision on the installer change.** **Stage 4, the build, is under way on his GO (sections 6ZF and 6ZG);** then
""", """   decision on the installer change.** **Stage 4, the build, is under way on his GO (sections 6ZF to 6ZH);** then
"""),
    ("""   investigations. Sections 6ZE, 6ZF and 6ZG say what to read and where it stands. Only the build is authorised. The
""", """   investigations. Sections 6ZE to 6ZH say what to read and where it stands. Only the build is authorised. The
"""),
    ("""- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1425 (1424 records this handover,
  v131); the next free RAT is RAT-194;
""", """- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1428 (1427 records this handover,
  v132); the next free RAT is RAT-194;
"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v131: for a new Claude chat (paste everything below the line)",
     "# Introductory blurb for H-1 v132: for a new Claude chat (paste everything below the line)"),
    ("""The previous Claude chat left you a handover, H-1 v131: doc/HANDOVER/Claude_Primary_Handover_H1_v131.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6ZG added on 13 to 24 December).
Its sections 0 to 10 and 6A to 6ZG are current; its Appendix H keeps the previous handover's history unchanged.

WHERE THINGS STAND (24 December 2026, 10:30):""",
     f"""The previous Claude chat left you a handover, H-1 v132: doc/HANDOVER/Claude_Primary_Handover_H1_v132.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6ZH added on 13 to 24 December).
Its sections 0 to 10 and 6A to 6ZH are current; its Appendix H keeps the previous handover's history unchanged.

WHERE THINGS STAND (24 December 2026, {CLOCK}):"""),
    ("RESEARCH (H-1 v131 sections 6A to 6ZG):", "RESEARCH (H-1 v132 sections 6A to 6ZH):"),
    ("""is exchange/Claude_R052_Stage_4_Build_Plan_20261224.md, whose section 5 says where each slice stands. SLICES 1, 2
AND 3 OF 7 ARE BUILT: DB_BUILD.bat makes a database of a game from a tree's stored science, tested in the cloud
only, never yet on my PCs. SLICE 4, THE LOADER OF THE REPORTS, IS NEXT. H-1 v131 section 6ZG says what is built,
what the next slice needs and what reading is still owed, and section 6ZE what must not be lost. On 24 December I
""", """is exchange/Claude_R052_Stage_4_Build_Plan_20261224.md, whose section 5 says where each slice stands. SLICES 1 TO
4 OF 7 ARE BUILT: DB_BUILD.bat makes a database of a game with its stored science and the ranking reports' own
figures in it, tested in the cloud only, never yet on my PCs. SLICE 5, WORKING IN THE DATABASE, IS NEXT. A note for
the reviewer on slices 3 and 4 is written (exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md); ask
me whether I have relayed it. H-1 v132 sections 6ZG and 6ZH say what is built, what the next slice needs and what
reading is still owed, and section 6ZE what must not be lost. On 24 December I
"""),
    ("""DO THIS FIRST, and nothing else: add the repository (you will need push access), then read H-1 v131 and the documents""",
     """DO THIS FIRST, and nothing else: add the repository (you will need push access), then read H-1 v132 and the documents"""),
    ("HARD RULES, binding now (H-1 v131 section 2 has them in full):",
     "HARD RULES, binding now (H-1 v132 section 2 has them in full):"),
    ("(H-1 v131 section 9). Each code commit says", "(H-1 v132 section 9). Each code commit says"),
]


def crlf(text: str) -> str:
    return text.replace('\n', '\r\n')


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v131.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    text = old
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, HEADER if after is None else after)
    blurb_old = (FOLDER / 'Claude_Primary_Handover_H1_v131_introductory_blurb.md').read_bytes().decode('ascii')
    blurb = blurb_old.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    left = [line for line in blurb.split('\n') if 'v131' in line]
    assert not left, left
    for name, made, was in (('handover', text, old), ('blurb', blurb, blurb_old.replace('\r\n', '\n'))):
        assert made.isascii(), name
        was_lines = set(was.split('\n'))
        long = [line for line in made.split('\n') if len(line) > 120 and not line.startswith('|')
                and line not in was_lines]
        assert not long, (name, long)
    targets = (FOLDER / 'Claude_Primary_Handover_H1_v132.md',
               FOLDER / 'Claude_Primary_Handover_H1_v132_introductory_blurb.md')
    assert not any(path.exists() for path in targets)
    targets[0].write_bytes(crlf(text).encode('ascii'))
    targets[1].write_bytes(crlf(blurb).encode('ascii'))
    print(f'written: {targets[0].name} ({len(text.splitlines())} lines; v131 had {len(old.splitlines())}) and its '
          f'blurb ({len(blurb.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
