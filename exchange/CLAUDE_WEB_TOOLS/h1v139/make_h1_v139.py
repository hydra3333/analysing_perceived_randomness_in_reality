"""Make H-1 v139 and its introductory blurb from v138, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v139.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZO. Since H-1 v138: STAGE 6, THE RELEASE, CLOSED: the results database is in all four trees (1459 to 1472)

**This is where R-052 stands. Sections 6ZF to 6ZN are how it got here.**

- **ALL FOUR TREES HAVE IT, built and whole:** DEV; QA (`RELEASE_3900X_20261225_224458`); the 3900X's PROD and the
  i5's PROD (both `RELEASE_3900X_20261226_002644`, the same software under a later name). Engine `821891e4459b`,
  updater `643fb965d5b3`, reporting `570792214c17`, root files `bb83ba790363`, installer `9df9de8e0682`, database
  software `d3af6968f891` (52 files; 53 with its flag), 106 methods. Each PROD's record was compared with DEV in Git
  (`exchange/CLAUDE_WEB_TOOLS/r052_stage6_part_b/` and `r052_stage6_part_c/`). In every tree: 0 ranking reports not
  loaded, the five conditions passed. Results through Powerball 1597 and Oz Lotto 1714.
- **The i5 measured (entry 1471):** 30 of 30 in each game; Powerball builds in 5 min 39 s, Oz Lotto in 1 min 54 s;
  either fits in memory (12 GB allowed; 1.14 GB at most held); the 16 questions take 5.0 s on disk for Powerball.
- **What a database holds of the ranking reports is what its tree holds.** One `Run_Reports.bat ALL` in a tree makes
  every draw's, and every later run keeps them. The defaults of `Run_Research.bat` and `Run_Reports.bat` stay as they
  are (his decision, entry 1462).
- **What using it found, all corrected before PROD:** S6-1 (his: QA's database was a third of DEV's size and nothing
  said why loudly): a box at the end of a build and at every opening where reports are missing (entries 1461, 1465).
  S6-2 (his: minutes of silence in an install): the backup before a change says how much, how far, how long (entry
  1466). S6-R1 and S6-R2 (the reviewer's), in the measuring program only (entries 1464, 1468).
- **His helper 1 now approves the database software too** (`Make_Installable.bat ALL INFRA DB`); in the software the
  two approvals stay apart.
- **HIS LESSON (25 December): nothing is left to "the next ordinary edit": "It will be forgotten, of that I am fairly
  sure."** Give every deferred thing a definite point, written where it will be met. Those there are: **R-054** (a
  job's own silent backup, and compression level 6) before the next ENGINE change is approved; **R-055** (the thread
  of the installer's backup messages) before the next installer or copy change is approved; one question to him at the
  START OF STAGE 7 (is any table's or view's one-line description to be plainer?); the runner's rulebook at its next
  version (section 6ZL).
- **Not seen on Windows:** the box at the end of a build, and the box's newest words. Seen there: the box at an
  opening (first wording), the backup's words, "NOT FINISHED" for a failed statement.
- **Keep testing in proportion:** he asked whether a change of messages needed real backups to test it. It did not.
- **The reviewer has passed everything up to part B** (`49dcc4d9`). It has not read parts B and C as run; that reading
  is an opportunity, not a gate (entry 1417).
- **NEXT: STAGE 7, THE FIRST INVESTIGATIONS, ON HIS WORD.** Section 0.9 of the notes says what it holds: choosing three
  is the first use, not a limit; the yardstick and the rule are set BEFORE later outcomes are looked at; "none" is a
  possible answer; a study that is to count is specified and reviewed as a study. **Its statistical design is Fable's:
  pause and tell him.** What is read from a database in the chat is "suggestive".

"""

HEADER = f"""# H-1 v139 - the Claude web chat's handover (H-1 v138 with section 6ZO: R-052 stage 6 closed, all four trees)

Version v139, 26 December 2026, {CLOCK}: H-1 v138 with a new section 6ZO (entries 1459 to 1472) and its stale lines
put right: sections 0 (item 11), 1 (the reviewer's handover and what it has read), 5 (the release in force, the state of
the results, which reports a tree holds), 6ZN (its "next" is now history), 7, 8 and 9 now give **R-052 stage 6 closed:
the results database is in all four trees; NEXT, stage 7, the first investigations, on the owner's word**. Nothing
else changed. Read 6A to 6ZO after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude
chat that took over at entry 1417, in a session that reported Opus 5.6.

H-1 v138's header, kept:
"""

MARK = 'Version v138, 25 December 2026, '
REPLACEMENTS = [
    ("11. **While R-052 is being built (sections 6ZG to 6ZN):** the build plan,",
     "11. **For R-052, now built and released (section 6ZO first, then 6ZG to 6ZN):** its guide\n"
     "    `a_p_r_i_r_DEV/DB/DB_README.md` and the notes' section 0.9 (stage 7); then, for the code, the build plan,"),
    ("sections 6ZG to 6ZN say what is done and what\n", "sections 6ZG to 6ZO say what is done and what\n"),
    ("""**Its handover in force: H-2 v146, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v146_20261225.md`, `11af99c3`,
  SHA-256 `f699656a7aee2e6bbe294c5f36de272cb755d530a89fb5a375dfe4b391e62828`;
  its blurb SHA-256 `fd2a2174d9da8f68d615fab2853f9b587ccfdd66fc8747813686fb564bfa195a`;
  recorded at entry 1458).""", """**Its handover in force: H-2 v148, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v148_20261226.md`, `2587730c`,
  SHA-256 `7ef6815f236c64a497f2b8cc462a2300bc9ea7db2aa45645b123d9414c2008bf`;
  its blurb SHA-256 `c39f3e1ea0e971063e13915a39c420f0155d16fba880e1dea05a4a4f7a78f435`;
  recorded at entry 1468)."""),
    ("""ratified** (section 6ZE). Owed to it next: the code of stage 4, when it is built.
""", """ratified** (section 6ZE). Stages 4 and 5: FINAL PASS (`ca9071e5`, `56cdec8a`). Stage 6: PASS up to part B
  (`1a97cdab`, `49dcc4d9`); parts B and C as run are not yet read by it (section 6ZO).
"""),
    ("""  methods in 40 families (section 6Z).**
  (E_056's release""", """  methods in 40 families (section 6Z).** **Since 26 December, with the results database: QA
  `RELEASE_3900X_20261225_224458`, both PRODs `RELEASE_3900X_20261226_002644`, the same software (section 6ZO).**
  (E_056's release"""),
    ("""**QA and PROD hold only the latest draw's reports** (their first reports were
  LAST; a backup about 29 MB); DEV holds every draw's (about 294 MB).
""", """**By
  26 December every tree holds every draw's reports** (`Run_Reports.bat ALL` run once in each; a
  backup of a PROD is about 430 MB without a results database, and each one kept adds to it).
"""),
    ("""- **State of the results:** when last looked at, DEV and the 3900X's PROD had results through **Powerball 1596
  and Oz Lotto 1714** (entries 1377 and 1378), with 106 methods in every tree (entries 1340 and 1343); QA and the
  i5's PROD were not looked at since. (At 18 December:""", """- **State of the results:** when last looked at, all four trees had results through **Powerball 1597 and Oz
  Lotto 1714** (entries 1462, 1467, 1470 and 1472), with 106 methods in every tree.
  (At 18 December:"""),
    ("- **NEXT: STAGE 6, ONLY ON HIS OWN GO.** `exchange/", "- **(Now history: done; section 6ZO.) NEXT: STAGE 6, ONLY ON HIS OWN GO.**\n  `exchange/"),
    ("## 7. Where everything is\n", SECTION + "## 7. Where everything is\n"),
    ("(H-1 v138; H-2 v146 or later)", "(H-1 v139; H-2 v148 or later)"),
    ("the installer's part `a_p_r_i_r_DEV/installer/db_delivery.py` |",
     "the installer's part `a_p_r_i_r_DEV/installer/db_delivery.py`; **the release (stage 6):** the step sheets "
     "`exchange/Claude_R052_Stage_6_*`, what the owner sent `exchange/Owner_R052_Stage_6_*`, the checks "
     "`exchange/CLAUDE_WEB_TOOLS/r052_s6_1/` and `r052_stage6_part_*/`, the measuring program "
     "`exchange/CLAUDE_WEB_TOOLS/r052_trial/` |"),
    ("""**0. Now (entry 1458): R-052 stages 4 and 5 are CLOSED on the reviewer's final PASS, and INFRA is approved in DEV. The
trial was run by the owner on his real results, and everything it found is corrected. NEXT: STAGE 6, THE RELEASE, ON HIS
OWN GO, by `exchange/Claude_R052_Stage_6_Release_Step_Sheet_20261225.txt`; see 6ZF to 6ZN.** All
four trees hold 106 methods
in 40 families (RAT-191's release, entries 1340 and 1343); results through Powerball 1596 and Oz Lotto 1714 in DEV and
the 3900X PROD (entries 1377 and 1378; QA and the i5's PROD not looked at since). The""",
     """**0. Now (entry 1472): R-052 STAGE 6 IS CLOSED: the results database is built, whole and checked in all four trees.
NEXT: STAGE 7, THE FIRST INVESTIGATIONS WITH IT, ON THE OWNER'S WORD; see section 6ZO.** All four trees hold 106 methods
in 40 families; results through Powerball 1597 and Oz Lotto 1714 in each. The"""),
    ("1. **R-052 (sections 6ZA to 6ZN).** Stages", "1. **R-052 (sections 6ZA to 6ZO).** Stages"),
    ("""is coded and closed (sections 6ZF to 6ZN);** then
   stage 5, the trial in DEV; stage 6, the release (QA, the 3900X's PROD, the i5's PROD); stage 7, the first
   investigations. Sections 6ZE to 6ZN say what to read and where it stands. Only the build is authorised. The
""", """is coded and closed (sections 6ZF to 6ZN);**
   stage 5, the trial in DEV, closed; stage 6, the release (QA, the 3900X's PROD, the i5's PROD), closed (6ZO).
   **Left: stage 7, the first investigations, not begun, on his word** (the notes, section 0.9). The
"""),
    ("""next decision log entry 1459 (1458 records this handover,
  v138);""", """next decision log entry 1473 (1472 records this handover,
  v139);"""),
    ("""  database; design ratified, RAT-193; stage 4 being built; R-051 is closed), R-053 (the reports' left-behind file; for
  the next reporting change), with""", """  database; stages 1 to 6 done, stage 7 on his word; R-051 is closed), R-053 (the reports' left-behind file; for
  the next reporting change), R-054 (before the next engine change is approved), R-055 (before the next installer or
  copy change is approved), with"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v138:", "# Introductory blurb for H-1 v139:"),
    ("H-2 v146 or later)", "H-2 v148 or later)"),
    ("a handover, H-1 v138: doc/HANDOVER/Claude_Primary_Handover_H1_v138.md (H-1 v98,",
     "a handover, H-1 v139: doc/HANDOVER/Claude_Primary_Handover_H1_v139.md (H-1 v98,"),
    ("with sections 6A to 6ZN added on 13 to 25 December)", "with sections 6A to 6ZO added on 13 to 26 December)"),
    ("Its sections 0 to 10 and 6A to 6ZN are current;", "Its sections 0 to 10 and 6A to 6ZO are current;"),
    ("""methods in 40 families (RAT-191's release of 21 December: E_29 and E_30, the exit order), results through Powerball 1596
and Oz Lotto 1714 in DEV and the 3900X PROD when last looked at.
The two PRODs agree: 106 methods in each and the same OV-1 values (entry 1343).
""", """methods in 40 families, as DEV does, results through Powerball 1597 and Oz Lotto 1714 in every tree when last looked
at. Every tree has the results database (R-052, below) and every draw's ranking reports.
"""),
    ("RESEARCH (H-1 v138 sections 6A to 6ZN):", "RESEARCH (H-1 v139 sections 6A to 6ZO):"),
    ("NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Its seven-stage\n"
     "roadmap is jointly agreed; stages 1 to 3 are done. THE DESIGN IS RATIFIED",
     "NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Of its seven stages\n"
     "SIX ARE DONE. THE DESIGN IS RATIFIED"),
    ("""I HAVE GIVEN MY GO FOR STAGE 4, THE BUILD, AS "LARGE CODE ONLY": code it slice by slice without waiting for my
approval between slices, commit each slice when its tests pass, and do not ask me for the GO again. The build plan
is exchange/Claude_R052_Stage_4_Build_Plan_20261224.md, whose section 5 says where each slice stands. ALL SEVEN
SLICES ARE CODED: a database of a game can be built and worked in by my own commands, the database software and my own
listed files can be approved, released, installed and copied, and the guide, field reports, diagrams and manual are
written. STAGE 4 IS CLOSED: it passed its native Windows tests and the reviewer's final PASS, and I have approved INFRA.
STAGE 5, THE TRIAL IN DEV ON MY REAL RESULTS, I RAN ON 25 DECEMBER: both games' first databases were built, checked
and measured. Everything it found is corrected, and STAGE 5 IS CLOSED on the reviewer's final PASS. I work on disk every
day, and in memory when I want to. I call a "ticket" a prediction, and chose to leave the name: my words are beside the
database's. NEXT: STAGE 6, THE RELEASE, NEEDS MY OWN GO; its step sheet is
exchange/Claude_R052_Stage_6_Release_Step_Sheet_20261225.txt (QA, then the 3900X's PROD, then the i5's PROD, with a stop
after each). Ask me whether I have given it and how far I am. H-1 v138 sections 6ZG to 6ZN say what is built and left,
and section 6ZE what must not be lost.""", """Stage 4, the build, and stage 5, my trial in DEV, are closed on the reviewer's final PASS. STAGE 6, THE RELEASE, IS
CLOSED (26 December, decision log entry 1472): both games' databases are built, whole and checked in DEV, QA and both
PRODs, and the i5 is measured. Its guide is a_p_r_i_r_DEV/DB/DB_README.md. I work on disk every day, and in memory when
I want to. I call a "ticket" a prediction, and chose to leave the name: my words are beside the database's. NEXT: STAGE
7, THE FIRST INVESTIGATIONS WITH IT, ON MY WORD (exchange/R052_Results_Database_Notes.md, section 0.9). Ask me whether
I have given it and what I want to look at first. Choosing three methods is the first use, not a limit; its yardstick is
set before later outcomes are looked at. At its start ask me once whether any table's or view's one-line description
should be in plainer words. NOTHING IS LEFT TO "THE NEXT ORDINARY EDIT": give every deferred thing a definite point.
H-1 v139 section 6ZO says where it all stands, and section 6ZE what must not be lost."""),
    ("then read H-1 v138 and the documents", "then read H-1 v139 and the documents"),
    ("HARD RULES, binding now (H-1 v138 section 2", "HARD RULES, binding now (H-1 v139 section 2"),
    ("(H-1 v138 section 9). Each code commit says", "(H-1 v139 section 9). Each code commit says"),
]


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v138.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = HEADER + old[old.index(MARK):]
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v138_introductory_blurb.md').read_bytes().decode('ascii')
    was = blurb = was.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (26 December 2026, {CLOCK}')
    assert 'v138' not in blurb
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v139{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
