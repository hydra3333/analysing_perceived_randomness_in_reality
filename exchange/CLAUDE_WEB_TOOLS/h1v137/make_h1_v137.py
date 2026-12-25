"""Make H-1 v137 and its introductory blurb from v136, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v137.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZM. Since H-1 v136: STAGE 4 CLOSED; STAGE 5, THE TRIAL, RUN BY THE OWNER; its corrections made (1444 to 1451)

**Read sections 6ZE to 6ZL first. This section says where stage 5 stands and what is left before stage 6.**

- **STAGE 4 IS CLOSED** on the reviewer's final PASS (`ca9071e5`, entry 1444). The owner approved INFRA in DEV
  (`dd7379bf`); nothing since has changed a file INFRA covers. **His GO for stage 5: "me: go step 5" (12:44).**
- **THE TRIAL WAS RUN BY HIM IN DEV ON THE 3900X, ON HIS REAL RESULTS** (entries 1445, 1448, 1449). His report is
  `exchange/Owner_R052_Stage_5_Trial_Report_20261225.txt`; the step sheet and the measuring program are
  `exchange/Claude_R052_Stage_5_Trial_Step_Sheet_20261225.txt` and `exchange/CLAUDE_WEB_TOOLS/r052_trial/`.
  - Powerball: 1.01 GB, built in 431 s; Oz Lotto: 0.38 GB, 129 s. 106 variants each; every ranking report loaded.
  - 67 of 70 checks as expected. **The three others are not faults of the database:** he ran `Run_Research.bat` after
    the build, which added a Powerball draw, and the program compares with the tree as it is. They are to be repeated.
  - Every cell compared of the ranking reports is the same in the database (1.9 million). No question took much over
    a second on disk; memory loads in about a second and peaked at 1.13 GB of 32 GB. Ctrl+C by his hand: as designed.
    A kept database adds 0.17 GB (Powerball) or 52 MB (Oz Lotto) to every backup.
- **FOUR FINDINGS, ALL CORRECTED (`93f8cee0`, entry 1450), in the database software only:**
  S5-1, a variant with no forecast due yet stopped a game's build (found by rehearsing DEV's whole roster on invented
  draws: always rehearse at the real roster's size); S5-2, the build said nothing for minutes (his: "is the text not
  flushed ?"); S5-3, the report's words on the checks claimed too much; S5-4, his request and yes for start, end and
  elapsed times (`ddd hh:mm:ss.mmm`) in the commands. A new module, `DB/system/db_times.py`.
- **HIS WORDS FOR THINGS (entry 1450; read it before naming anything to him).** He calls a ticket a prediction (TOP
  prediction, WORST prediction, predicted numbers) and asked that it never be confused with the drawn numbers. He
  weighed renaming "ticket" and **decided to leave it**. The dictionary and the guide (part 4) now give his terms
  beside the database's; no name was changed. His terms are in `doc/draft_data_model_thoughts`.
- **LEFT OF STAGE 5, IN THIS ORDER:**
  1. **His:** `exchange/Claude_R052_Stage_5_Second_Step_Sheet_20261225.txt` (one new Powerball build with the corrected
     software, and the three checks again), and **TASK_T055** (the runner, the five test files on Windows).
  2. **The reviewer reads `93f8cee0`** (stage 5's defects go back through stage 4); a block for it only on his word.
  3. **His two open matters of the trial:** how the diagrams read to him on GitHub; disk or memory as his everyday
     way (Claude's recommendation: disk every day, memory when he wants it).
- **THEN STAGE 6, THE RELEASE, ONLY ON HIS OWN GO:** `Make_Installable.bat DB` (the first approval of DB; never yet
  run), a release, QA first, then each PROD; the i5's measurements belong to stage 6.
- **Yours to remember when writing for him:** a step sheet must say which of his own commands not to run between its
  steps (the trial's did not, and three checks were upset); say before any silence of more than a few minutes.
- **Entry 1451:** this handover.

"""

HEADER = f"""# H-1 v137 - the Claude web chat's handover (H-1 v136 with section 6ZM: R-052 stage 5, the trial, run)

Version v137, 25 December 2026, {CLOCK}: H-1 v136 with a new section 6ZM (entries 1444 to 1451) and its stale lines
put right: sections 0 (item 11), 1 (the reviewer's handover; the runner), 6ZL (what waited is now history), 7, 8 and 9
now give **R-052 stage 4 closed; stage 5, the trial in DEV, run by the owner on his real results, and its four findings
corrected; NEXT, his second step sheet and TASK_T055, then the reviewer's reading of the corrections; stage 6 on his
own GO**. Nothing else changed. Read 6A to 6ZM after section 6. **Status: RATIFIED under RAT-153** as committed.
Written by the Claude chat that took over at entry 1417, in a session that reported Opus 5.6 and, for part of 25
December, Fable 5.2.

H-1 v136's header, kept: Version v136, 25 December 2026, 12:28: H-1 v135 with a new section 6ZL (entries 1438 to 1443)
and its stale lines
"""

REPLACEMENTS = [
    ("""# H-1 v136 - the Claude web chat's handover (H-1 v135 with section 6ZL: R-052 stage 4 passes on Windows)

Version v136, 25 December 2026, 12:28: H-1 v135 with a new section 6ZL (entries 1438 to 1443) and its stale lines
""", None),
    ("11. **While R-052 is being built (sections 6ZG to 6ZL):** the build plan,",
     "11. **While R-052 is being built (sections 6ZG to 6ZM):** the build plan,"),
    ("sections 6ZG to 6ZL say what is done and what\n", "sections 6ZG to 6ZM say what is done and what\n"),
    ("""**Its handover in force: H-2 v143, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v143_20261225.md`, `90d9e735`,
  SHA-256 `856363fb89dc19a0cb31821bfe5d9107293598036774c4c0d9c3c7a92ecb72a0`;
  its blurb SHA-256 `329a03a966415fc82bf0b053c48b9888397d7c17686293b1643ad02596c06401`;
  recorded at entry 1440).""", """**Its handover in force: H-2 v144, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v144_20261225.md`, `0fe0e218`,
  SHA-256 `4679728e1ec8104d99b34d38cec518271f55070d675104e184e65067e14fa027`;
  its blurb SHA-256 `711e8965dc90ad9b4d3c7c22b46b3775419c8cc27fcf8c2f32a00176831b9910`;
  recorded at entry 1444)."""),
    ("""Its last task was **TASK_T054, PASSED** (entry 1443); the next number is T055.
""", """Its last task was **TASK_T054, PASSED** (entry 1443); **TASK_T055 is written and waits for
  the owner to start it** (section 6ZM); the next number is T056.
"""),
    ("- **LEFT BEFORE STAGE 4 CLOSES: the reviewer's focused recheck of `884097ca`.** Nothing else.\n",
     "- **(Now history: it passed, and stage 4 is closed; section 6ZM.) LEFT BEFORE STAGE 4 CLOSES: the reviewer's "
     "focused\n  recheck of `884097ca`.** Nothing else.\n"),
    ("- **THEN, HIS: `Make_Installable.bat INFRA`, once** (the installer and the manual).",
     "- **(Now history: he has run it, `dd7379bf`.) THEN, HIS: `Make_Installable.bat INFRA`, once** (the installer and\n"
     "  the manual)."),
    ("""## 7. Where everything is
""", SECTION + """## 7. Where everything is
"""),
    ("`inbox/`, `outbox/`, `tools/cc_clone.py`; next task T055; how ", "`inbox/`, `outbox/`, `tools/cc_clone.py`; next task T056; how "),
    ("(H-1 v136; H-2 v143 or later)", "(H-1 v137; H-2 v144 or later)"),
    ("""**0. Now (entry 1443): R-052 stage 4, the build, is CODED on his GO, all seven slices, and passes its native Windows
tests (TASK_T053 and TASK_T054). Everything the reviewer found is answered; its focused recheck of slice 7's corrections
is awaited, and closes stage 4. Then `Make_Installable.bat INFRA`, once (the installer and the manual are changed), and
stage 5, the trial in DEV, on his own GO; see 6ZF to 6ZL.** All four""", """**0. Now (entry 1451): R-052 stage 4 is CLOSED on the reviewer's final PASS, and INFRA is approved in DEV. STAGE 5, THE
TRIAL IN DEV, WAS RUN BY THE OWNER on his real results on 25 December: both games' first real databases built, checked
and measured. Its four findings are corrected in the database software (`93f8cee0`). NEXT: his second step sheet and
TASK_T055; then the reviewer reads the corrections; then stage 6, the release, on his own GO; see 6ZF to 6ZM.** All
four"""),
    ("1. **R-052 (sections 6ZA to 6ZL).** Stages", "1. **R-052 (sections 6ZA to 6ZM).** Stages"),
    ("is coded on his GO (sections 6ZF to 6ZL);** then\n", "is coded and closed (sections 6ZF to 6ZM);** then\n"),
    ("Sections 6ZE to 6ZL say what to read", "Sections 6ZE to 6ZM say what to read"),
    ("""next decision log entry 1444 (1443 records this handover,
  v136); the next free RAT is RAT-198;
  the next local-runner task is T055;""", """next decision log entry 1452 (1451 records this handover,
  v137); the next free RAT is RAT-198;
  the next local-runner task is T056;"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v136:", "# Introductory blurb for H-1 v137:"),
    ("H-2 v143 or later)", "H-2 v144 or later)"),
    ("a handover, H-1 v136: doc/HANDOVER/Claude_Primary_Handover_H1_v136.md (H-1 v98,",
     "a handover, H-1 v137: doc/HANDOVER/Claude_Primary_Handover_H1_v137.md (H-1 v98,"),
    ("with sections 6A to 6ZL added on 13 to 25 December)", "with sections 6A to 6ZM added on 13 to 25 December)"),
    ("Its sections 0 to 10 and 6A to 6ZL are current;", "Its sections 0 to 10 and 6A to 6ZM are current;"),
    ("WHERE THINGS STAND (25 December 2026, 12:28):", f"WHERE THINGS STAND (25 December 2026, {CLOCK}):"),
    ("RESEARCH (H-1 v136 sections 6A to 6ZL):", "RESEARCH (H-1 v137 sections 6A to 6ZM):"),
    ("""written. IT PASSES ITS NATIVE WINDOWS TESTS on my 3900X, in scratch trees on invented results (TASK_T053 and TASK_T054).
The reviewer has read all seven slices and everything it found is answered. NEXT: its focused recheck of slice 7's
corrections (884097ca; the answer is exchange/Claude_R052_Stage_4_Response_To_Slice_7_Review_20261225.md); ask me
whether I have relayed it. That closes stage 4. The installer and the manual have changed, so I run
Make_Installable.bat INFRA once after it. STAGE 5, THE TRIAL IN DEV ON MY REAL RESULTS, NEEDS MY OWN GO. H-1 v136
sections 6ZG to 6ZL say what is built and what is left, and section 6ZE what must not be lost.""", """written. STAGE 4 IS CLOSED: it passed its native Windows tests and the reviewer's final PASS, and I have approved INFRA.
STAGE 5, THE TRIAL IN DEV ON MY REAL RESULTS, I RAN ON 25 DECEMBER: both games' first databases were built, checked
and measured (my report is exchange/Owner_R052_Stage_5_Trial_Report_20261225.txt). Its four findings are corrected in
the database software (93f8cee0). NEXT: ask me whether I have run the second step sheet
(exchange/Claude_R052_Stage_5_Second_Step_Sheet_20261225.txt) and TASK_T055, and whether the reviewer has read the
corrections. I call a "ticket" a prediction, and chose to leave the name: my words are beside the database's in its
dictionary. STAGE 6, THE RELEASE, NEEDS MY OWN GO. H-1 v137 sections 6ZG to 6ZM say what is built and what is left,
and section 6ZE what must not be lost."""),
    ("then read H-1 v136 and the documents", "then read H-1 v137 and the documents"),
    ("HARD RULES, binding now (H-1 v136 section 2", "HARD RULES, binding now (H-1 v137 section 2"),
    ("(H-1 v136 section 9). Each code commit says", "(H-1 v137 section 9). Each code commit says"),
]


def crlf(text: str) -> str:
    return text.replace('\n', '\r\n')


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v136.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    text = old
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, HEADER if after is None else after)
    blurb_old = (FOLDER / 'Claude_Primary_Handover_H1_v136_introductory_blurb.md').read_bytes().decode('ascii')
    blurb = blurb_old.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    left = [line for line in blurb.split('\n') if 'v136' in line]
    assert not left, left
    for name, made, was in (('handover', text, old), ('blurb', blurb, blurb_old.replace('\r\n', '\n'))):
        assert made.isascii(), name
        was_lines = set(was.split('\n'))
        long = [line for line in made.split('\n') if len(line) > 120 and not line.startswith('|')
                and line not in was_lines]
        assert not long, (name, long)
    targets = (FOLDER / 'Claude_Primary_Handover_H1_v137.md',
               FOLDER / 'Claude_Primary_Handover_H1_v137_introductory_blurb.md')
    assert not any(path.exists() for path in targets)
    if '--try' in sys.argv:
        print('every replacement is found once; nothing written')
        return 0
    targets[0].write_bytes(crlf(text).encode('ascii'))
    targets[1].write_bytes(crlf(blurb).encode('ascii'))
    print(f'written: {targets[0].name} ({len(text.splitlines())} lines; v136 had {len(old.splitlines())}) and its '
          f'blurb ({len(blurb.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
