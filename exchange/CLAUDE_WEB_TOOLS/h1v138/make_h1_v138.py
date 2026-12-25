"""Make H-1 v138 and its introductory blurb from v137, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v138.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZN. Since H-1 v137: STAGE 5 CLOSED on the reviewer's final PASS; stage 6 prepared (1452 to 1458)

**Read section 6ZM first. What it says is left of stage 5 is done.**

- **The corrected software was tried in DEV by the owner:** all 30 checks as expected (entry 1452). TASK_T055 PASS.
- **S5-5** (`7b9dac49`): the times of his build showed one check query taking two minutes, since SQLite had no
  statistics while a build loads. `ANALYZE` now runs before the checks: Powerball 4 min 38 s, where it was 6 min 36 s
  (entry 1453). **The one difference from paper A** (section 7.1, step 7); he accepted it; write it in at the paper's
  next ordinary revision.
- **S5-R1, the reviewer's** (`eec0e4e8`, entry 1455): a list file with no complete line, or a recorded score list, is
  never passed over as "not due yet".
- **His decisions** (entries 1454 to 1457): he works ON DISK every day, memory when he wants it; `DB_QUERY.bat` shows
  EVERY statement's time (Claude had narrowed his yes; put such a narrowing to him first); the diagrams are fit for
  purpose; his own words stand beside the database's names everywhere (guide, dictionary, diagrams, and the one-line
  descriptions of tables and views). No name was changed.
- **THE REVIEWER'S FINAL PASS** (`56cdec8a`; H-2 v146). **STAGE 5 IS CLOSED** (entry 1458). A few of its editorial
  suggestions wait for the next ordinary edit of the descriptions; they are listed in entry 1458.
- **NEXT: STAGE 6, ONLY ON HIS OWN GO.** `exchange/Claude_R052_Stage_6_Release_Step_Sheet_20261225.txt` is written: DB's
  first approval, one release, QA; then the 3900X's PROD; then the i5's PROD with its measurements; a stop after
  each, for Claude to read what he sends. INFRA is approved and needs nothing. The measuring program now takes a
  work folder of its own, so that it can run in the i5's PROD and write nothing there.
- **Then stage 7,** the first investigations with the databases: his choice, not begun.

"""

HEADER = f"""# H-1 v138 - the Claude web chat's handover (H-1 v137 with section 6ZN: R-052 stage 5 closed, stage 6 prepared)

Version v138, 25 December 2026, {CLOCK}: H-1 v137 with a new section 6ZN (entries 1452 to 1458) and its stale lines
put right: sections 0 (item 11), 1 (the reviewer's handover; the runner), 6ZM (what was left is now history), 7, 8 and
9 now give **R-052 stage 5 closed on the reviewer's final PASS; NEXT, stage 6, the release, on the owner's own GO**.
Nothing else changed. Read 6A to 6ZN after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the
Claude chat that took over at entry 1417, in a session that reported Opus 5.6 and, for parts of 25 December, Fable
5.2.

H-1 v137's header, kept:
"""

MARK = 'Version v137, 25 December 2026, '
REPLACEMENTS = [
    ("11. **While R-052 is being built (sections 6ZG to 6ZM):**", "11. **While R-052 is being built (sections 6ZG to 6ZN):**"),
    ("sections 6ZG to 6ZM say what is done and what\n", "sections 6ZG to 6ZN say what is done and what\n"),
    ("""**Its handover in force: H-2 v144, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v144_20261225.md`, `0fe0e218`,
  SHA-256 `4679728e1ec8104d99b34d38cec518271f55070d675104e184e65067e14fa027`;
  its blurb SHA-256 `711e8965dc90ad9b4d3c7c22b46b3775419c8cc27fcf8c2f32a00176831b9910`;
  recorded at entry 1444).""", """**Its handover in force: H-2 v146, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v146_20261225.md`, `11af99c3`,
  SHA-256 `f699656a7aee2e6bbe294c5f36de272cb755d530a89fb5a375dfe4b391e62828`;
  its blurb SHA-256 `fd2a2174d9da8f68d615fab2853f9b587ccfdd66fc8747813686fb564bfa195a`;
  recorded at entry 1458)."""),
    ("""Its last task was **TASK_T054, PASSED** (entry 1443); **TASK_T055 is written and waits for
  the owner to start it** (section 6ZM); the next number is T056.
""", """Its last task was **TASK_T055, PASSED** (entry 1452); the next number is T056.
"""),
    ("- **LEFT OF STAGE 5, IN THIS ORDER:**", "- **(Now history: all done; section 6ZN.) LEFT OF STAGE 5, IN THIS ORDER:**"),
    ("## 7. Where everything is\n", SECTION + "## 7. Where everything is\n"),
    ("(H-1 v137; H-2 v144 or later)", "(H-1 v138; H-2 v146 or later)"),
    ("""**0. Now (entry 1451): R-052 stage 4 is CLOSED on the reviewer's final PASS, and INFRA is approved in DEV. STAGE 5, THE
TRIAL IN DEV, WAS RUN BY THE OWNER on his real results on 25 December: both games' first real databases built, checked
and measured. Its four findings are corrected in the database software (`93f8cee0`). NEXT: his second step sheet and
TASK_T055; then the reviewer reads the corrections; then stage 6, the release, on his own GO; see 6ZF to 6ZM.** All
""", """**0. Now (entry 1458): R-052 stages 4 and 5 are CLOSED on the reviewer's final PASS, and INFRA is approved in DEV. The
trial was run by the owner on his real results, and everything it found is corrected. NEXT: STAGE 6, THE RELEASE, ON HIS
OWN GO, by `exchange/Claude_R052_Stage_6_Release_Step_Sheet_20261225.txt`; see 6ZF to 6ZN.** All
"""),
    ("1. **R-052 (sections 6ZA to 6ZM).** Stages", "1. **R-052 (sections 6ZA to 6ZN).** Stages"),
    ("is coded and closed (sections 6ZF to 6ZM);** then\n", "is coded and closed (sections 6ZF to 6ZN);** then\n"),
    ("Sections 6ZE to 6ZM say what to read", "Sections 6ZE to 6ZN say what to read"),
    ("""next decision log entry 1452 (1451 records this handover,
  v137);""", """next decision log entry 1459 (1458 records this handover,
  v138);"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v137:", "# Introductory blurb for H-1 v138:"),
    ("H-2 v144 or later)", "H-2 v146 or later)"),
    ("a handover, H-1 v137: doc/HANDOVER/Claude_Primary_Handover_H1_v137.md (H-1 v98,",
     "a handover, H-1 v138: doc/HANDOVER/Claude_Primary_Handover_H1_v138.md (H-1 v98,"),
    ("with sections 6A to 6ZM added on 13 to 25 December)", "with sections 6A to 6ZN added on 13 to 25 December)"),
    ("Its sections 0 to 10 and 6A to 6ZM are current;", "Its sections 0 to 10 and 6A to 6ZN are current;"),
    ("RESEARCH (H-1 v137 sections 6A to 6ZM):", "RESEARCH (H-1 v138 sections 6A to 6ZN):"),
    ("""and measured (my report is exchange/Owner_R052_Stage_5_Trial_Report_20261225.txt). Its four findings are corrected in
the database software (93f8cee0). NEXT: ask me whether I have run the second step sheet
(exchange/Claude_R052_Stage_5_Second_Step_Sheet_20261225.txt) and TASK_T055, and whether the reviewer has read the
corrections. I call a "ticket" a prediction, and chose to leave the name: my words are beside the database's in its
dictionary. STAGE 6, THE RELEASE, NEEDS MY OWN GO. H-1 v137 sections 6ZG to 6ZM say what is built and what is left,
""", """and measured. Everything it found is corrected, and STAGE 5 IS CLOSED on the reviewer's final PASS. I work on disk every
day, and in memory when I want to. I call a "ticket" a prediction, and chose to leave the name: my words are beside the
database's. NEXT: STAGE 6, THE RELEASE, NEEDS MY OWN GO; its step sheet is
exchange/Claude_R052_Stage_6_Release_Step_Sheet_20261225.txt (QA, then the 3900X's PROD, then the i5's PROD, with a stop
after each). Ask me whether I have given it and how far I am. H-1 v138 sections 6ZG to 6ZN say what is built and left,
"""),
    ("then read H-1 v137 and the documents", "then read H-1 v138 and the documents"),
    ("HARD RULES, binding now (H-1 v137 section 2", "HARD RULES, binding now (H-1 v138 section 2"),
    ("(H-1 v137 section 9). Each code commit says", "(H-1 v138 section 9). Each code commit says"),
]


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v137.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = HEADER + old[old.index(MARK):]
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v137_introductory_blurb.md').read_bytes().decode('ascii')
    was = blurb = was.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (25 December 2026, {CLOCK}')
    assert 'v137' not in blurb
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v138{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
