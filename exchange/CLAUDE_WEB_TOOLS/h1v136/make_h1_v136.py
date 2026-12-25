"""Make H-1 v136 and its introductory blurb from v135, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v136.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZL. Since H-1 v135: the delivery passed; slice 7's review answered; STAGE 4 PASSES ON WINDOWS (1438 to 1443)

**Read sections 6ZE to 6ZK first. This section says what is left before stage 4 closes.**

- **RAT-195, RAT-196 and RAT-197 are the owner's yes to section 6ZK's A, B and C** (entry 1439): the runner's rulebook
  is v0.11; `doc/FILE_FORM_STANDARD_Amendment_SQL_And_SQLite_Programs_v0_1.md`; the narrower rule for removing a file.
- **THE REVIEWER HAS READ SLICE 7** (`06778fe9`): **delivery PASS**; slice 7 CONDITIONAL PASS, G1 to G4, all in the
  words, all accepted and corrected (`884097ca`, entry 1440; the answer is
  `exchange/Claude_R052_Stage_4_Response_To_Slice_7_Review_20261225.md`). Worth remembering: what a dictionary says of
  an empty cell is now held by a test that asks the reporting part itself; `report_coverage`, and never the rows of
  the wide tables, says whether a report was loaded; "every build is a new file" is true of a build only, so every
  database's name must end in `.sqlite`.
- **THE NATIVE WINDOWS TESTS ARE DONE** (entries 1441 to 1443). TASK_T053: all 27 cases by the real BATs, the reviewer's
  three among them, and 2,036 tests without a failure; it stopped at one skip that Claude had not named, which showed
  that one rule had never been tried on Windows. TASK_T054, PASS, tried it (`b151783a`). The reports are in the
  runner's `outbox/`. DEV's suite now has 2,037 tests; on the 3900X six are always skipped, each with its reason.
- **REHEARSE A WINDOWS TASK UNDER WINE FIRST:** `exchange/CLAUDE_WEB_TOOLS/windows_rehearsal_under_wine/README.txt` says
  how. It found 25 tests that would have ended in an error on his PC (a folder removed while a database in it was open;
  `2d739cac`). It is a rehearsal and never Windows evidence.
- **LEFT BEFORE STAGE 4 CLOSES: the reviewer's focused recheck of `884097ca`.** Nothing else.
- **THEN, HIS: `Make_Installable.bat INFRA`, once** (the installer and the manual). Advised to wait for that recheck,
  since a correction to the manual would undo the approval; nothing else waits on it. `Make_Installable.bat DB` when
  he wants the database software in a release. **Stage 5, the trial in DEV on his real results, only on his own GO.**
- **For stage 5:** Ctrl+C in a long query can only be pressed by his own hand; the diagrams are for him to look at on
  GitHub (neither AI can judge how they read to him).
- **For the rulebook's next version** (nothing is asked now): its section 2A item 5 describes a settings file that names
  all three trees, a form the software has refused since 12 December; T053 named them in comment lines.
- **Entry 1443:** this handover.

"""

HEADER = f"""# H-1 v136 - the Claude web chat's handover (H-1 v135 with section 6ZL: R-052 stage 4 passes on Windows)

Version v136, 25 December 2026, {CLOCK}: H-1 v135 with a new section 6ZL (entries 1438 to 1443) and its stale lines
put right: sections 0 (item 11), 1 (the reviewer's handover; the runner), 6ZK (what waited is now history), 7, 8 and 9
now give **R-052 stage 4 coded and tested on Windows, everything the reviewer found answered; NEXT, its focused recheck
of slice 7's corrections, which closes stage 4; then the owner's INFRA approval, and stage 5 on his own GO**. Nothing
else changed. Read 6A to 6ZL after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude
chat that took over at entry 1417, in a session that reports Opus 5.6.

H-1 v135's header, kept: Version v135, 24 December 2026, 23:26: H-1 v134 with a new section 6ZK (entries 1435 to 1437)
and its stale lines
"""

REPLACEMENTS = [
    ("""# H-1 v135 - the Claude web chat's handover (H-1 v134 with section 6ZK: R-052 stage 4 coded, slices 1 to 7)

Version v135, 24 December 2026, 23:26: H-1 v134 with a new section 6ZK (entries 1435 to 1437) and its stale lines
""", None),
    ("11. **While R-052 is being built (sections 6ZG to 6ZK):** the build plan,",
     "11. **While R-052 is being built (sections 6ZG to 6ZL):** the build plan,"),
    ("sections 6ZG to 6ZK say what is done and what\n", "sections 6ZG to 6ZL say what is done and what\n"),
    ("""**Its handover in force: H-2 v141, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v141_20261224.md`, `787e9ee8`,
  SHA-256 `0dedd525125db43949bc8f857f693bf262db17f0bbdf4a7196bad9f90fe421aa`;
  its blurb SHA-256 `020406baac95a605e223fdacf7bac4ba5ca4e51ff6f69d528b2f37f1013fe289`;
  recorded at entry 1435).""", """**Its handover in force: H-2 v143, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v143_20261225.md`, `90d9e735`,
  SHA-256 `856363fb89dc19a0cb31821bfe5d9107293598036774c4c0d9c3c7a92ecb72a0`;
  its blurb SHA-256 `329a03a966415fc82bf0b053c48b9888397d7c17686293b1643ad02596c06401`;
  recorded at entry 1440)."""),
    ("under its rulebook **v0.10** (RAT-151,", "under its rulebook **v0.11** (RAT-195,"),
    ("""Its last task was **TASK_T052, PASSED** (entry 1312); the next number is T053.
  **Known stale words in the rulebook** (for its next revision, which only the owner ratifies): section 1 and rule 11
  still place QA at `T:\\a_p_r_i_r_QA`; QA is now `G:\\a_p_r_i_r_QA`. The protection is unchanged, since rule 11 forbids
  anything on the `T:` or `G:` drives, but the words should be corrected when the rulebook is next touched.
""", """Its last task was **TASK_T054, PASSED** (entry 1443); the next number is T055.
  **Known stale words in the rulebook** (for its next revision, which only the owner ratifies): section 2A item 5 and
  the settings file (section 6ZL).
"""),
    ("- **FOR THE OWNER'S YES** (`exchange/Claude_R052_Slice_7", "- **(Now history: his yes is RAT-195 to RAT-197; section "
     "6ZL.) FOR THE OWNER'S YES**\n  (`exchange/Claude_R052_Slice_7"),
    ("- **WHAT IS LEFT OF STAGE 4:** the reviewer's reading of slice 7\n",
     "- **(Now history: both are done; section 6ZL.) WHAT IS LEFT OF STAGE 4:** the reviewer's reading of slice 7\n"),
    ("""## 7. Where everything is
""", SECTION + """## 7. Where everything is
"""),
    ("(rulebook v0.10), `.claude/settings.json`, `inbox/`, `outbox/`, `tools/cc_clone.py`; next task T053 |",
     "(rulebook v0.11, RAT-195), `.claude/settings.json`, `inbox/`, `outbox/`, `tools/cc_clone.py`; next task T055; how "
     "to rehearse a Windows task in the cloud: `exchange/CLAUDE_WEB_TOOLS/windows_rehearsal_under_wine/` |"),
    ("(H-1 v135; H-2 v141 or later)", "(H-1 v136; H-2 v143 or later)"),
    ("""**0. Now (entry 1437): R-052 stage 4, the build, is CODED on his GO, all seven slices, tested in the cloud only. The
installer and the manual are changed, so `Make_Installable.bat INFRA` is due once before the next release. The
reviewer's review of slice 6 is answered; a note on slice 7 waits for it; three short matters wait for the owner's yes;
the native Windows tests by the local runner come next, then stage 5 on his own GO; see 6ZF to
6ZK.** All four""", """**0. Now (entry 1443): R-052 stage 4, the build, is CODED on his GO, all seven slices, and passes its native Windows
tests (TASK_T053 and TASK_T054). Everything the reviewer found is answered; its focused recheck of slice 7's corrections
is awaited, and closes stage 4. Then `Make_Installable.bat INFRA`, once (the installer and the manual are changed), and
stage 5, the trial in DEV, on his own GO; see 6ZF to 6ZL.** All four"""),
    ("1. **R-052 (sections 6ZA to 6ZK).** Stages", "1. **R-052 (sections 6ZA to 6ZL).** Stages"),
    ("is coded on his GO (sections 6ZF to 6ZK);** then\n", "is coded on his GO (sections 6ZF to 6ZL);** then\n"),
    ("Sections 6ZE to 6ZK say what to read", "Sections 6ZE to 6ZL say what to read"),
    ("""next decision log entry 1438 (1437 records this handover,
  v135); the next free RAT is RAT-195;
  the next local-runner task is T053;""", """next decision log entry 1444 (1443 records this handover,
  v136); the next free RAT is RAT-198;
  the next local-runner task is T055;"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v135:", "# Introductory blurb for H-1 v136:"),
    ("H-2 v141 or later)", "H-2 v143 or later)"),
    ("a handover, H-1 v135: doc/HANDOVER/Claude_Primary_Handover_H1_v135.md (H-1 v98,",
     "a handover, H-1 v136: doc/HANDOVER/Claude_Primary_Handover_H1_v136.md (H-1 v98,"),
    ("with sections 6A to 6ZK added on 13 to 24 December)", "with sections 6A to 6ZL added on 13 to 25 December)"),
    ("Its sections 0 to 10 and 6A to 6ZK are current;", "Its sections 0 to 10 and 6A to 6ZL are current;"),
    ("WHERE THINGS STAND (24 December 2026, 23:26):", f"WHERE THINGS STAND (25 December 2026, {CLOCK}):"),
    ("RESEARCH (H-1 v135 sections 6A to 6ZK):", "RESEARCH (H-1 v136 sections 6A to 6ZL):"),
    ("""written; tested in the cloud only, never yet on my PCs. The installer and the manual have changed, so
Make_Installable.bat INFRA is due once before my next release. The reviewer has read slices 2 to 6 and everything it
found is answered. A note on slice 7 is written for it
(exchange/Claude_R052_Stage_4_Slice_7_For_Review_20261224.md); ask me whether I have relayed it. Three short matters
wait for my yes (exchange/Claude_R052_Slice_7_Three_Matters_For_Ratification_20261224.md); ask me whether I have given
it. NEXT: what the reviewer finds, and the native Windows tests by the local runner in scratch trees. H-1 v135
sections 6ZG to 6ZK say what is built and what is left, and section 6ZE what must not be lost.""", """written. IT PASSES ITS NATIVE WINDOWS TESTS on my 3900X, in scratch trees on invented results (TASK_T053 and TASK_T054).
The reviewer has read all seven slices and everything it found is answered. NEXT: its focused recheck of slice 7's
corrections (884097ca; the answer is exchange/Claude_R052_Stage_4_Response_To_Slice_7_Review_20261225.md); ask me
whether I have relayed it. That closes stage 4. The installer and the manual have changed, so I run
Make_Installable.bat INFRA once after it. STAGE 5, THE TRIAL IN DEV ON MY REAL RESULTS, NEEDS MY OWN GO. H-1 v136
sections 6ZG to 6ZL say what is built and what is left, and section 6ZE what must not be lost."""),
    ("then read H-1 v135 and the documents", "then read H-1 v136 and the documents"),
    ("HARD RULES, binding now (H-1 v135 section 2", "HARD RULES, binding now (H-1 v136 section 2"),
    ("(H-1 v135 section 9). Each code commit says", "(H-1 v136 section 9). Each code commit says"),
]


def crlf(text: str) -> str:
    return text.replace('\n', '\r\n')


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v135.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    text = old
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, HEADER if after is None else after)
    blurb_old = (FOLDER / 'Claude_Primary_Handover_H1_v135_introductory_blurb.md').read_bytes().decode('ascii')
    blurb = blurb_old.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    left = [line for line in blurb.split('\n') if 'v135' in line]
    assert not left, left
    assert '@@' not in text and '@@' not in blurb
    for name, made, was in (('handover', text, old), ('blurb', blurb, blurb_old.replace('\r\n', '\n'))):
        assert made.isascii(), name
        was_lines = set(was.split('\n'))
        long = [line for line in made.split('\n') if len(line) > 120 and not line.startswith('|')
                and line not in was_lines]
        assert not long, (name, long)
    targets = (FOLDER / 'Claude_Primary_Handover_H1_v136.md',
               FOLDER / 'Claude_Primary_Handover_H1_v136_introductory_blurb.md')
    assert not any(path.exists() for path in targets)
    if '--try' in sys.argv:
        print('every replacement is found once; nothing written')
        return 0
    targets[0].write_bytes(crlf(text).encode('ascii'))
    targets[1].write_bytes(crlf(blurb).encode('ascii'))
    print(f'written: {targets[0].name} ({len(text.splitlines())} lines; v135 had {len(old.splitlines())}) and its '
          f'blurb ({len(blurb.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
