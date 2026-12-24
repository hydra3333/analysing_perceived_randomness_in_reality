"""Make H-1 v134 and its introductory blurb from v133, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v134.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZJ. Since H-1 v133: the reviewer's review and recheck answered; slice 6 built, the delivery (1431 to 1434)

**Read sections 6ZE to 6ZI first. This section adds the review, slice 6, and what slice 7 needs.**

- **THE REVIEWER HAS READ SLICES 2 TO 5 TWICE.** Its review (`d77939ac`, findings R01 to R10) and its recheck
  (`e6826075`): CONDITIONAL PASS each time. Everything it found is corrected (`4308b644`, `3c4f55a3`) and answered
  point by point: `exchange/Claude_R052_Stage_4_Response_To_Slices_2_to_5_Review_20261224.md` and
  `exchange/Claude_R052_Stage_4_Response_To_Recheck_20261224.md` (entries 1431, 1432). Rules worth remembering: one bad
  report CSV costs that one file and not the build; nothing the database keeps of a fault names a method; a file is
  cleaned up only by the program that claimed it; a save is noted before it is announced. The check queries are 31.
- **SLICE 6 IS BUILT (entry 1433; commit `08fe817a`), AND THE INSTALLER IS CHANGED.** The owner was told before the
  commit. **Once he has pulled it, `Make_Release.bat` refuses until `Make_Installable.bat INFRA` is run again.** Claude
  advised him to wait for slice 7, whose manual lines the same approval covers, unless he needs a release sooner.
  - `installer/db_delivery.py` (new) holds everything the installer does with DB's files; `layout`, `release_check`,
    `planner`, `receiver` and `copying` call it. DEV's side: `Make_Installable.bat DB` (`deploy/dev_tools.py`), the two
    sets of a release (`deploy/release_tools.py`), the lists' reader (`deploy/db_lists.py`). `RELEASE.json` is
    RELEASE-2.
  - The tree's record `records/INSTALLED_DB.json`: a section for the project's set and one for the owner's files.
  - Tests: `test_research_db_delivery.py` (34); planted faults `plant_db_delivery_faults.py` (71, each caught); the
    checks `run_slice_6_checks.py`; what the owner sees, `show_what_the_delivery_says.py`; **the whole DEV suite, 2,006
    tests OK, 9 skipped.** All in the cloud. **Nothing has run on Windows or in a tree of the owner's.**
  - **For the reviewer:** `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md` (ten readings to challenge). Not
    yet relayed when this was written.
- **THE READING OWED BEFORE SLICE 6 IS DONE** (S7 v0.7 r5 and S8, the entries of RAT-164 to RAT-171, the baseline's
  REQ-01 to REQ-37, the manual's sections 10 and 11). Entries 956 to 1114 stay owed as their subjects arise.
- **NEXT: SLICE 7, THE DOCUMENTS.** What waits for it:
  - `DB_README.md`, the guide (paper B 10.4), with the SQLite tools' download and update once (RAT-194), the fields that
    only the wide tables have, what exit code 4 of `DB_QUERY` means, and that a ranking CSV whose numbers are spelt
    another way is refused;
  - the field reports and diagrams of both games, made from the definitions, all named on `DB_INSTALL_PROJECT.ini`;
  - the manual: a short section that points to the guide, the word `DB` for `Make_Installable.bat`, what a release, an
    install and a copy of software now carry (sections 11.1 to 11.3 and Appendix A), and its three stale lines;
  - DEV's `.gitignore` lines (paper B 10.2), tried against the names a build and a save really write
    (`DB_<GAME>_SAVING_<stamp>.sqlite` among them);
  - for the owner's ratification: the rulebook's next version with the four lines (and QA on `G:`), and the file-form
    standard's amendment for `.sql` and the two SQLite programs by their exact paths;
  - the owner's two example files looked at for anything the design dropped.
  The whole suite is run at its end.
- **THEN** the native Windows tests by the local runner (build plan section 4; add a folder that may not be listed, a
  junction, files held open, the shell's settings read back), and only then stage 5, on the owner's own GO.
- **Entry 1434:** this handover.

"""

HEADER = f"""# H-1 v134 - the Claude web chat's handover (H-1 v133 with section 6ZJ: R-052 stage 4, slice 6 built)

Version v134, 24 December 2026, {CLOCK}: H-1 v133 with a new section 6ZJ (entries 1431 to 1434) and its stale lines
put right: sections 0 (item 11), 1 (the reviewer's handover), 6ZI (its "next" is now history), 7, 8 and 9 now give
**R-052 stage 4: slices 1 to 6 of 7 built (tested in the cloud only), the installer changed among them, so that
`Make_Installable.bat INFRA` is due before the next release; the reviewer's review and recheck of slices 2 to 5
answered; a note on slice 6 for the reviewer; NEXT, slice 7, the documents**. Nothing else changed. Read 6A to 6ZJ
after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry
1417, in a session that reports Opus 5.6.

H-1 v133's header, kept: Version v133, 24 December 2026, 19:22: H-1 v132 with a new section 6ZI (entries 1428 to
1430) and its stale lines
"""

REPLACEMENTS = [
    ("""# H-1 v133 - the Claude web chat's handover (H-1 v132 with section 6ZI: R-052 stage 4, slice 5 built)

Version v133, 24 December 2026, 19:22: H-1 v132 with a new section 6ZI (entries 1428 to 1430) and its stale lines
""", None),
    ("11. **While R-052 is being built (sections 6ZG to 6ZI):** the build plan,",
     "11. **While R-052 is being built (sections 6ZG to 6ZJ):** the build plan,"),
    ("""    `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md`; and the code in
""", """    `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md` and
    `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md`; and the code in
"""),
    ("sections 6ZG to 6ZI say what is done and what\n", "sections 6ZG to 6ZJ say what is done and what\n"),
    ("""**Its handover in force: H-2 v139**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v139_20261224.md`, `ab83c2ae`,
  SHA-256 `c8f87a1f73b0acdcfdd4bf19ba3a9b8d4a50b39c308a38a0512f3389cd52f5de`;
  its blurb SHA-256 `1a365dd486d82b51bbb1141f68b8684233617b18c34318cfc96a83bf73a0dc12`;
  recorded at entry 1410).""", """**Its handover in force: H-2 v140, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v140_20261224.md`, `9c58c64b`,
  SHA-256 `6b37a830ebd5eac82f83c94084660683ab484b5d7cc697a58a817d99d19bbc17`;
  its blurb SHA-256 `9a4b9d7e5c0e034e9f7816e95851b502df2ad54926cce94457ec3e93b687853d`;
  recorded at entry 1431)."""),
    ("- **NEXT: SLICE 6, the delivery, in one commit.** Reading owed first:",
     "- **(Now history: slice 6 is built; section 6ZJ.) NEXT: SLICE 6, the delivery, in one commit.** Reading\n"
     "  owed first:"),
    ("""## 7. Where everything is
""", SECTION + """## 7. Where everything is
"""),
    ("(H-1 v130; H-2 v139 or later)", "(H-1 v134; H-2 v140 or later)"),
    (""" and `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md` |
""", """, `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md` and `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md`; the two answers to the reviewer `exchange/Claude_R052_Stage_4_Response_To_*`; the installer's part `a_p_r_i_r_DEV/installer/db_delivery.py` |
"""),
    ("""**0. Now (entry 1430): R-052 stage 4, the build, is under way on his GO: slices 1 to 5 of 7 are built (a results
database can be built, opened, asked, worked in and saved by his own commands; tested in the cloud only), three notes
for the reviewer wait to be relayed, and slice 6, the delivery, is next: he is told before its commit; see 6ZF to
6ZI.** All four""", """**0. Now (entry 1434): R-052 stage 4, the build, is under way on his GO: slices 1 to 6 of 7 are built (a results
database can be built and worked in by his own commands, and its software and his listed files approved, released,
installed and copied; tested in the cloud only). The installer is changed, so `Make_Installable.bat INFRA` is due before
the next release. The reviewer's review of slices 2 to 5 is answered; a note on slice 6 waits for it; slice 7, the
documents, is next; see 6ZF to 6ZJ.** All four"""),
    ("1. **R-052 (sections 6ZA to 6ZI).** Stages", "1. **R-052 (sections 6ZA to 6ZJ).** Stages"),
    ("is under way on his GO (sections 6ZF to 6ZI);** then\n", "is under way on his GO (sections 6ZF to 6ZJ);** then\n"),
    ("Sections 6ZE to 6ZI say what to read", "Sections 6ZE to 6ZJ say what to read"),
    ("""next decision log entry 1431 (1430 records this handover,
  v133); the next free RAT is RAT-195;
""", """next decision log entry 1435 (1434 records this handover,
  v134); the next free RAT is RAT-195;
"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v133:", "# Introductory blurb for H-1 v134:"),
    ("H-2 v139 or later)", "H-2 v140 or later)"),
    ("a handover, H-1 v133: doc/HANDOVER/Claude_Primary_Handover_H1_v133.md (H-1 v98,",
     "a handover, H-1 v134: doc/HANDOVER/Claude_Primary_Handover_H1_v134.md (H-1 v98,"),
    ("with sections 6A to 6ZI added on 13 to 24 December)", "with sections 6A to 6ZJ added on 13 to 24 December)"),
    ("Its sections 0 to 10 and 6A to 6ZI are current;", "Its sections 0 to 10 and 6A to 6ZJ are current;"),
    ("WHERE THINGS STAND (24 December 2026, 19:22):", f"WHERE THINGS STAND (24 December 2026, {CLOCK}):"),
    ("RESEARCH (H-1 v133 sections 6A to 6ZI):", "RESEARCH (H-1 v134 sections 6A to 6ZJ):"),
    ("""SLICES 1 TO
5 OF 7 ARE BUILT: a database of a game can be built, opened, asked, worked in and saved by my own commands, tested in
the cloud only, never yet on my PCs. SLICE 6, THE DELIVERY, IS NEXT: tell me before you commit it. Three notes for the
reviewer are written (exchange/Claude_R052_Stage_4_Slice_2_, _Slices_3_And_4_ and _Slice_5_For_Review_20261224.md); ask
me whether I have relayed them. H-1 v133 sections 6ZG to 6ZI say what is built, what the next slice needs and what
reading is still owed, and section 6ZE what must not be lost.""", """SLICES 1 TO
6 OF 7 ARE BUILT: a database of a game can be built and worked in by my own commands, and the database software and my
own listed files can be approved, released, installed and copied; tested in the cloud only, never yet on my PCs. The
installer has changed, so Make_Installable.bat INFRA is due before my next release. The reviewer has read slices 2 to 5
twice and everything it found is answered. A note on slice 6 is written for it
(exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md); ask me whether I have relayed it. SLICE 7, THE DOCUMENTS,
IS NEXT. H-1 v134 sections 6ZG to 6ZJ say what is built, what the next slice needs and what
reading is still owed, and section 6ZE what must not be lost."""),
    ("then read H-1 v133 and the documents", "then read H-1 v134 and the documents"),
    ("HARD RULES, binding now (H-1 v133 section 2", "HARD RULES, binding now (H-1 v134 section 2"),
    ("(H-1 v133 section 9). Each code commit says", "(H-1 v134 section 9). Each code commit says"),
]


def crlf(text: str) -> str:
    return text.replace('\n', '\r\n')


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v133.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    text = old
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, HEADER if after is None else after)
    blurb_old = (FOLDER / 'Claude_Primary_Handover_H1_v133_introductory_blurb.md').read_bytes().decode('ascii')
    blurb = blurb_old.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    left = [line for line in blurb.split('\n') if 'v133' in line]
    assert not left, left
    for name, made, was in (('handover', text, old), ('blurb', blurb, blurb_old.replace('\r\n', '\n'))):
        assert made.isascii(), name
        was_lines = set(was.split('\n'))
        long = [line for line in made.split('\n') if len(line) > 120 and not line.startswith('|')
                and line not in was_lines]
        assert not long, (name, long)
    targets = (FOLDER / 'Claude_Primary_Handover_H1_v134.md',
               FOLDER / 'Claude_Primary_Handover_H1_v134_introductory_blurb.md')
    assert not any(path.exists() for path in targets)
    targets[0].write_bytes(crlf(text).encode('ascii'))
    targets[1].write_bytes(crlf(blurb).encode('ascii'))
    print(f'written: {targets[0].name} ({len(text.splitlines())} lines; v133 had {len(old.splitlines())}) and its '
          f'blurb ({len(blurb.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
