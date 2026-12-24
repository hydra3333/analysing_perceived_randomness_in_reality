"""Make H-1 v135 and its introductory blurb from v134, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v135.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZK. Since H-1 v134: the slice 6 review answered; slice 7 built; STAGE 4 IS CODED (1435 to 1437)

**Read sections 6ZE to 6ZJ first. This section says what is left of stage 4.**

- **THE REVIEWER HAS READ SLICE 6** (`6a56a995`): CONDITIONAL PASS, findings S6-1 to S6-4, all accepted and corrected
  (`a2656578`, entry 1435). Worth remembering: a record that does not hold the whole approved set may have a file
  removed only if it is byte for byte the one it gives; the combined record is judged before any change; the project's
  list must cover itself and its approval flag; a replay is only evidence on a database that has never held the names.
- **SLICE 7 IS BUILT** (`3bb05681`, entry 1436): the guide `DB/DB_README.md`; the field report and the diagrams of
  each game, made by `deploy/db_documents.py` (`CHECK`, `WRITE`), which a test holds to the definitions; the manual's
  section 13 and its changed lines; DEV's ignore lines. **After any change to a definition, a dictionary source or the
  reports' registry, run `deploy/db_definitions.py` and then `deploy/db_documents.py`, each with `WRITE`, and commit
  what they write.**
- **R-052-DMD is met** (the owner's requirement of 22 December; the note for the reviewer, section 3, point by point).
  The drawings are seen by opening the file on GitHub.
- **`Make_Installable.bat INFRA` is due once** (the installer and the manual), then `Make_Installable.bat DB` when he
  wants the database software in a release. Both are his. Helper BAT 1 runs `ALL INFRA` and not `DB`.
- **FOR THE OWNER'S YES** (`exchange/Claude_R052_Slice_7_Three_Matters_For_Ratification_20261224.md`): A, the runner's
  rulebook v0.11; B, the file-form standard's two additions; C, the narrower rule for removing a file. On his yes: A
  goes into `CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md` with its status words changed, B into `doc/` as an amendment,
  C is recorded beside RAT-193.
- **WHAT IS LEFT OF STAGE 4:** the reviewer's reading of slice 7
  (`exchange/Claude_R052_Stage_4_Slice_7_For_Review_20261224.md`); then the native Windows tests by the local runner,
  by task files, in scratch trees under `D:\\DELETE_ME` only, which need A: the build plan's section 4, with the
  launchers, the shell and its settings read back, a folder that may not be listed, a junction, files held open, a
  release, an install and a copy with `DB` files. Then what they find. **Stage 5, the trial in DEV, only on his own
  GO.**
- **Checks at the end of slice 7:** the whole DEV suite, 2,033 tests OK, 9 skipped; `run_slice_7_checks.py`, 16 of 16.
  All in the cloud.
- **Entry 1437:** this handover.

"""

HEADER = f"""# H-1 v135 - the Claude web chat's handover (H-1 v134 with section 6ZK: R-052 stage 4 coded, slices 1 to 7)

Version v135, 24 December 2026, {CLOCK}: H-1 v134 with a new section 6ZK (entries 1435 to 1437) and its stale lines
put right: sections 0 (item 11), 1 (the reviewer's handover), 6ZJ (its "next" is now history), 7, 8 and 9 now give
**R-052 stage 4 coded, all seven slices, tested in the cloud only; the reviewer's review of slice 6 answered; a note on
slice 7 for the reviewer; three short matters for the owner's yes; NEXT, the reviewer's reading of slice 7 and the
native Windows tests**. Nothing else changed. Read 6A to 6ZK after section 6. **Status: RATIFIED under RAT-153** as
committed. Written by the Claude chat that took over at entry 1417, in a session that reports Opus 5.6.

H-1 v134's header, kept: Version v134, 24 December 2026, 21:56: H-1 v133 with a new section 6ZJ (entries 1431 to 1434)
"""

REPLACEMENTS = [
    ("""# H-1 v134 - the Claude web chat's handover (H-1 v133 with section 6ZJ: R-052 stage 4, slice 6 built)

Version v134, 24 December 2026, 21:56: H-1 v133 with a new section 6ZJ (entries 1431 to 1434) and its stale lines
""", None),
    ("11. **While R-052 is being built (sections 6ZG to 6ZJ):** the build plan,",
     "11. **While R-052 is being built (sections 6ZG to 6ZK):** the build plan,"),
    ("""    `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md`; and the code in
""", """    `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md` and
    `exchange/Claude_R052_Stage_4_Slice_7_For_Review_20261224.md`; and the code in
"""),
    ("sections 6ZG to 6ZJ say what is done and what\n", "sections 6ZG to 6ZK say what is done and what\n"),
    ("""**Its handover in force: H-2 v140, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v140_20261224.md`, `9c58c64b`,
  SHA-256 `6b37a830ebd5eac82f83c94084660683ab484b5d7cc697a58a817d99d19bbc17`;
  its blurb SHA-256 `9a4b9d7e5c0e034e9f7816e95851b502df2ad54926cce94457ec3e93b687853d`;
  recorded at entry 1431).""", """**Its handover in force: H-2 v141, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v141_20261224.md`, `787e9ee8`,
  SHA-256 `0dedd525125db43949bc8f857f693bf262db17f0bbdf4a7196bad9f90fe421aa`;
  its blurb SHA-256 `020406baac95a605e223fdacf7bac4ba5ca4e51ff6f69d528b2f37f1013fe289`;
  recorded at entry 1435)."""),
    ("- **NEXT: SLICE 7, THE DOCUMENTS.** What waits for it:",
     "- **(Now history: slice 7 is built; section 6ZK.) NEXT: SLICE 7, THE DOCUMENTS.** What waits for it:"),
    ("""## 7. Where everything is
""", SECTION + """## 7. Where everything is
"""),
    ("(H-1 v134; H-2 v140 or later)", "(H-1 v135; H-2 v141 or later)"),
    (" and `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md`; the two answers",
     ", `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md` and "
     "`exchange/Claude_R052_Stage_4_Slice_7_For_Review_20261224.md` (with the answers on slice 6); the guide "
     "`a_p_r_i_r_DEV/DB/DB_README.md`; the two answers"),
    ("""**0. Now (entry 1434): R-052 stage 4, the build, is under way on his GO: slices 1 to 6 of 7 are built (a results
database can be built and worked in by his own commands, and its software and his listed files approved, released,
installed and copied; tested in the cloud only). The installer is changed, so `Make_Installable.bat INFRA` is due before
the next release. The reviewer's review of slices 2 to 5 is answered; a note on slice 6 waits for it; slice 7, the
documents, is next; see 6ZF to 6ZJ.** All four""", """**0. Now (entry 1437): R-052 stage 4, the build, is CODED on his GO, all seven slices, tested in the cloud only. The
installer and the manual are changed, so `Make_Installable.bat INFRA` is due once before the next release. The
reviewer's review of slice 6 is answered; a note on slice 7 waits for it; three short matters wait for the owner's yes;
the native Windows tests by the local runner come next, then stage 5 on his own GO; see 6ZF to
6ZK.** All four"""),
    ("1. **R-052 (sections 6ZA to 6ZJ).** Stages", "1. **R-052 (sections 6ZA to 6ZK).** Stages"),
    ("is under way on his GO (sections 6ZF to 6ZJ);** then\n", "is coded on his GO (sections 6ZF to 6ZK);** then\n"),
    ("Sections 6ZE to 6ZJ say what to read", "Sections 6ZE to 6ZK say what to read"),
    ("""next decision log entry 1435 (1434 records this handover,
  v134); the next free RAT is RAT-195;
""", """next decision log entry 1438 (1437 records this handover,
  v135); the next free RAT is RAT-195;
"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v134:", "# Introductory blurb for H-1 v135:"),
    ("H-2 v140 or later)", "H-2 v141 or later)"),
    ("a handover, H-1 v134: doc/HANDOVER/Claude_Primary_Handover_H1_v134.md (H-1 v98,",
     "a handover, H-1 v135: doc/HANDOVER/Claude_Primary_Handover_H1_v135.md (H-1 v98,"),
    ("with sections 6A to 6ZJ added on 13 to 24 December)", "with sections 6A to 6ZK added on 13 to 24 December)"),
    ("Its sections 0 to 10 and 6A to 6ZJ are current;", "Its sections 0 to 10 and 6A to 6ZK are current;"),
    ("WHERE THINGS STAND (24 December 2026, 21:56):", f"WHERE THINGS STAND (24 December 2026, {CLOCK}):"),
    ("RESEARCH (H-1 v134 sections 6A to 6ZJ):", "RESEARCH (H-1 v135 sections 6A to 6ZK):"),
    ("""SLICES 1 TO
6 OF 7 ARE BUILT: a database of a game can be built and worked in by my own commands, and the database software and my
own listed files can be approved, released, installed and copied; tested in the cloud only, never yet on my PCs. The
installer has changed, so Make_Installable.bat INFRA is due before my next release. The reviewer has read slices 2 to 5
twice and everything it found is answered. A note on slice 6 is written for it
(exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md); ask me whether I have relayed it. SLICE 7, THE DOCUMENTS,
IS NEXT. H-1 v134 sections 6ZG to 6ZJ say what is built, what the next slice needs and what
reading is still owed, and section 6ZE what must not be lost.""", """ALL SEVEN
SLICES ARE CODED: a database of a game can be built and worked in by my own commands, the database software and my own
listed files can be approved, released, installed and copied, and the guide, field reports, diagrams and manual are
written; tested in the cloud only, never yet on my PCs. The installer and the manual have changed, so
Make_Installable.bat INFRA is due once before my next release. The reviewer has read slices 2 to 6 and everything it
found is answered. A note on slice 7 is written for it
(exchange/Claude_R052_Stage_4_Slice_7_For_Review_20261224.md); ask me whether I have relayed it. Three short matters
wait for my yes (exchange/Claude_R052_Slice_7_Three_Matters_For_Ratification_20261224.md); ask me whether I have given
it. NEXT: what the reviewer finds, and the native Windows tests by the local runner in scratch trees. H-1 v135
sections 6ZG to 6ZK say what is built and what is left, and section 6ZE what must not be lost."""),
    ("then read H-1 v134 and the documents", "then read H-1 v135 and the documents"),
    ("HARD RULES, binding now (H-1 v134 section 2", "HARD RULES, binding now (H-1 v135 section 2"),
    ("(H-1 v134 section 9). Each code commit says", "(H-1 v135 section 9). Each code commit says"),
]


def crlf(text: str) -> str:
    return text.replace('\n', '\r\n')


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v134.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    text = old
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, HEADER if after is None else after)
    blurb_old = (FOLDER / 'Claude_Primary_Handover_H1_v134_introductory_blurb.md').read_bytes().decode('ascii')
    blurb = blurb_old.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    left = [line for line in blurb.split('\n') if 'v134' in line]
    assert not left, left
    assert '@@' not in text and '@@' not in blurb
    for name, made, was in (('handover', text, old), ('blurb', blurb, blurb_old.replace('\r\n', '\n'))):
        assert made.isascii(), name
        was_lines = set(was.split('\n'))
        long = [line for line in made.split('\n') if len(line) > 120 and not line.startswith('|')
                and line not in was_lines]
        assert not long, (name, long)
    targets = (FOLDER / 'Claude_Primary_Handover_H1_v135.md',
               FOLDER / 'Claude_Primary_Handover_H1_v135_introductory_blurb.md')
    assert not any(path.exists() for path in targets)
    if '--try' in sys.argv:
        print('every replacement is found once; nothing written')
        return 0
    targets[0].write_bytes(crlf(text).encode('ascii'))
    targets[1].write_bytes(crlf(blurb).encode('ascii'))
    print(f'written: {targets[0].name} ({len(text.splitlines())} lines; v134 had {len(old.splitlines())}) and its '
          f'blurb ({len(blurb.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
