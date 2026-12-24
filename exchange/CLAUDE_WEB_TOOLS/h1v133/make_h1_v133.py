"""Make H-1 v133 and its introductory blurb from v132, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v133.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZI. Since H-1 v132: slice 5 built, working in the database; the two SQLite programs in DEV (1428 to 1430)

**Read sections 6ZE to 6ZH first. This section adds slice 5 and says what slice 6 needs.**

- **SLICE 5 IS BUILT (entry 1429; commits `05012bbd`, `3ffc0059`).** In `a_p_r_i_r_DEV/DB/`:
  - `system/db_find.py`: which file `<database>` means (a game's name is the latest by the stamp in its name) and its
    build row; `system/db_status.py`: the lines at every opening, with the five comparisons in their four words;
  - `system/db_session.py`: the connection on the file or in memory, the size check, saving back; it is also the helper
    the owner's own scripts import;
  - `DB_QUERY.bat`, `DB_SAVE.bat`, `DB_OPEN.bat`, `DB_PYTHON.bat`, each a launcher of one program in `system/`;
    `system/shell_start.sql`; twelve worked examples in `examples/`. All are on `DB_INSTALL_PROJECT.ini`.
  **Tests:** `test_research_db_session.py` 22, `_query` 22, `_save` 14, `_open` 8, `_examples` 5, with `db_fixtures.py`;
  two of the 71 run only on Windows. **Planted faults:** 112, each caught (`plant_db_working_faults.py`).
  `exchange/CLAUDE_WEB_TOOLS/r052_build/run_slice_5_checks.py` runs every check of the database so far.
  **All of it in the cloud. Nothing has run on Windows or in a tree of the owner's.**
- **THE NOTE FOR THE REVIEWER ON SLICE 5 WAITS TO BE RELAYED,** beside the two before it:
  `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md` (seventeen readings, three questions). No review of any
  of the three had come back when this was written.
- **RAT-194 (entry 1428): there is no `TOOLS_SOURCE.txt`.** The owner's direction, relayed with the reviewer's
  assessment, amends paper B sections 3.1 and 11. Where to download the two SQLite programs and how to update them is
  written once, in `DB_README.md` (slice 7), the check of the ZIP recommended and no record of it kept.
- **THE TWO PROGRAMS ARE IN DEV** (`DB/system/tools/sqlite3.exe` and `sqldiff.exe`, 3.55.0, the owner's commit
  `a2a01ee5`), byte for byte those of sqlite.org's ZIP, whose published SHA3-256 it has. The owner keeps that ZIP and
  his example script in the top-level folder `SQLite/`, which nothing reads. Neither AI fetches these programs.
- **HIS WORD ON FABLE (18:06, entry 1428): "where fable is needed pause and tell me".** A design question that needs
  Fable now stops the work until his "go". (Entry 1417 had it recorded and flagged while other work went on.)
- **INTERIM STATES, still as in 6ZH:** a build in a QA or a PROD refuses until slice 6; DEV's ignore lines for
  databases come with slice 7, so no database may be committed before.
- **NEXT: SLICE 6, the delivery, in one commit.** Reading owed first: S7 and S8 of the integrated design, the
  amendments RAT-164 to RAT-171, the requirements baseline, the manual's sections 10 and 11, paper B sections 6 to 9
  and 13 again, beside `installer/`, `deploy/` and `src/research/backup.py`. To build: DB's own approval
  (`Make_Installable.bat DB`), a release that carries the project's set and the owner's files, the install and its
  record `records/INSTALLED_DB.json` (form `INSTALLED-DB-1`, exactly as `db_software.py` reads it), and the copies with
  their boxed message. **TELL THE OWNER BEFORE THAT COMMIT, without waiting:** once he pulls it, `Make_Release.bat`
  refuses until `Make_Installable.bat INFRA` is run again, and running it approves the installer change, so the
  reviewer's reading of slice 6 is best in hand first. **Run the whole DEV suite before it.**
- **THEN** slice 7, the documents (section 6ZG lists what waits for it; add: the file-form standard's amendment takes
  `.exe` with `.sql`; the two example files are now in `SQLite/` and the root), then the native Windows tests by the
  local runner, once its rulebook has the four lines.
- **Entry 1430:** this handover. The chat that wrote it reports Opus 5.6 since the evening of 24 December.

"""

HEADER = f"""# H-1 v133 - the Claude web chat's handover (H-1 v132 with section 6ZI: R-052 stage 4, slice 5 built)

Version v133, 24 December 2026, {CLOCK}: H-1 v132 with a new section 6ZI (entries 1428 to 1430) and its stale lines
put right: sections 0 (item 11), 6ZH (its "next" is now history), 7, 8 and 9 now give **R-052 stage 4: slices 1 to 5
of 7 built, so that a results database can be built, opened, asked, worked in and saved by the owner's own commands
(tested in the cloud only); three notes for the reviewer waiting to be relayed; NEXT, slice 6, the delivery, before
whose commit the owner is told**. Nothing else changed. Read 6A to 6ZI after section 6. **Status: RATIFIED under
RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a session that reports Opus 5.6.

H-1 v132's header, kept: Version v132, 24 December 2026, 11:45: H-1 v131 with a new section 6ZH (entries 1425 to
1427) and its stale lines
"""

REPLACEMENTS = [
    ("""# H-1 v132 - the Claude web chat's handover (H-1 v131 with section 6ZH: R-052 stage 4, slice 4 built)

Version v132, 24 December 2026, 11:45: H-1 v131 with a new section 6ZH (entries 1425 to 1427) and its stale lines
""", None),
    ("""11. **While R-052 is being built (sections 6ZG and 6ZH):** the build plan,
""", """11. **While R-052 is being built (sections 6ZG to 6ZI):** the build plan,
"""),
    ("""    reading notes `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` and the note for the reviewer
    `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md`; and the code in
""", """    reading notes `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` and the notes for the reviewer
    `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md` and
    `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md`; and the code in
"""),
    ("sections 6ZG and 6ZH say what is done and what\n", "sections 6ZG to 6ZI say what is done and what\n"),
    ("- **NEXT: SLICE 5, working in the database** (paper A section 8 and 7.4;",
     "- **(Now history: slice 5 is built; section 6ZI.) NEXT: SLICE 5, working in the database**\n  (paper A section 8 "
     "and 7.4;"),
    ("""  SQLite example files in the repository root left alone, to be checked""",
     """  SQLite example files left alone (one is now in `SQLite/`: section 6ZI), to be\n  checked"""),
    ("""## 7. Where everything is
""", SECTION + """## 7. Where everything is
"""),
    (""" and `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md` |
""", """, `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md` and `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md` |
"""),
    ("""**0. Now (entry 1427): R-052 stage 4, the build, is under way on his GO: slices 1 to 4 of 7 are built
(`DB_BUILD.bat` makes a database of a game with its stored science and the ranking reports' own figures; tested in
the cloud only), a note for the reviewer on slices 3 and 4 waits to be relayed, and slice 5, working in the
database, is next; see 6ZF, 6ZG and 6ZH.** All four trees hold 106 methods
""", """**0. Now (entry 1430): R-052 stage 4, the build, is under way on his GO: slices 1 to 5 of 7 are built (a results
database can be built, opened, asked, worked in and saved by his own commands; tested in the cloud only), three notes
for the reviewer wait to be relayed, and slice 6, the delivery, is next: he is told before its commit; see 6ZF to
6ZI.** All four trees hold 106 methods
"""),
    ("1. **R-052 (sections 6ZA to 6ZH).** Stages", "1. **R-052 (sections 6ZA to 6ZI).** Stages"),
    ("is under way on his GO (sections 6ZF to 6ZH);** then\n", "is under way on his GO (sections 6ZF to 6ZI);** then\n"),
    ("Sections 6ZE to 6ZH say what to read", "Sections 6ZE to 6ZI say what to read"),
    ("""next decision log entry 1428 (1427 records this handover,
  v132); the next free RAT is RAT-194;
""", """next decision log entry 1431 (1430 records this handover,
  v133); the next free RAT is RAT-195;
"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v132:", "# Introductory blurb for H-1 v133:"),
    ("a handover, H-1 v132: doc/HANDOVER/Claude_Primary_Handover_H1_v132.md (H-1 v98,",
     "a handover, H-1 v133: doc/HANDOVER/Claude_Primary_Handover_H1_v133.md (H-1 v98,"),
    ("with sections 6A to 6ZH added on 13 to 24 December)", "with sections 6A to 6ZI added on 13 to 24 December)"),
    ("Its sections 0 to 10 and 6A to 6ZH are current;", "Its sections 0 to 10 and 6A to 6ZI are current;"),
    ("WHERE THINGS STAND (24 December 2026, 11:45):", f"WHERE THINGS STAND (24 December 2026, {CLOCK}):"),
    ("RESEARCH (H-1 v132 sections 6A to 6ZH):", "RESEARCH (H-1 v133 sections 6A to 6ZI):"),
    ("""SLICES 1 TO
4 OF 7 ARE BUILT: DB_BUILD.bat makes a database of a game with its stored science and the ranking reports' own
figures in it, tested in the cloud only, never yet on my PCs. SLICE 5, WORKING IN THE DATABASE, IS NEXT. A note for
the reviewer on slices 3 and 4 is written (exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md); ask
me whether I have relayed it. H-1 v132 sections 6ZG and 6ZH say what is built, what the next slice needs and what
reading is still owed, and section 6ZE what must not be lost.""", """SLICES 1 TO
5 OF 7 ARE BUILT: a database of a game can be built, opened, asked, worked in and saved by my own commands, tested in
the cloud only, never yet on my PCs. SLICE 6, THE DELIVERY, IS NEXT: tell me before you commit it. Three notes for the
reviewer are written (exchange/Claude_R052_Stage_4_Slice_2_, _Slices_3_And_4_ and _Slice_5_For_Review_20261224.md); ask
me whether I have relayed them. H-1 v133 sections 6ZG to 6ZI say what is built, what the next slice needs and what
reading is still owed, and section 6ZE what must not be lost."""),
    ("""a design question the build raises is recorded
and flagged for Fable and for me while unaffected work goes on. Tell me before""", """where a design question needs
Fable, pause and tell me, and wait for my go. Tell me before"""),
    ("then read H-1 v132 and the documents", "then read H-1 v133 and the documents"),
    ("HARD RULES, binding now (H-1 v132 section 2", "HARD RULES, binding now (H-1 v133 section 2"),
    ("(H-1 v132 section 9). Each code commit says", "(H-1 v133 section 9). Each code commit says"),
]


def crlf(text: str) -> str:
    return text.replace('\n', '\r\n')


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v132.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    text = old
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, HEADER if after is None else after)
    blurb_old = (FOLDER / 'Claude_Primary_Handover_H1_v132_introductory_blurb.md').read_bytes().decode('ascii')
    blurb = blurb_old.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    left = [line for line in blurb.split('\n') if 'v132' in line]
    assert not left, left
    for name, made, was in (('handover', text, old), ('blurb', blurb, blurb_old.replace('\r\n', '\n'))):
        assert made.isascii(), name
        was_lines = set(was.split('\n'))
        long = [line for line in made.split('\n') if len(line) > 120 and not line.startswith('|')
                and line not in was_lines]
        assert not long, (name, long)
    targets = (FOLDER / 'Claude_Primary_Handover_H1_v133.md',
               FOLDER / 'Claude_Primary_Handover_H1_v133_introductory_blurb.md')
    assert not any(path.exists() for path in targets)
    targets[0].write_bytes(crlf(text).encode('ascii'))
    targets[1].write_bytes(crlf(blurb).encode('ascii'))
    print(f'written: {targets[0].name} ({len(text.splitlines())} lines; v132 had {len(old.splitlines())}) and its '
          f'blurb ({len(blurb.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
