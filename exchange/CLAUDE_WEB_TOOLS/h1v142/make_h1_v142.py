"""Make H-1 v142 and its introductory blurb from v141: section 6ZQ written afresh, the rest by named replacements, each
found exactly once. Every check is made before anything is written. Run:  python3 make_h1_v142.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZQ. Since H-1 v140: THE STUDY MV, HIS DRAWS AS MOVIES OF BLOBS (1489 to 1502; rewritten in H-1 v142)

**This is the latest. Read it first, then 6ZP, then the joint paper named here.** (H-1 v141's form of this section
told of line-ups; he dropped them, entry 1498.)

- **THE LISTS ARE SETTLED (entry 1489):** decision E is answered; priorities C and E_54's wider question stayed held.
- **FABLE HAS RUN OUT (his words, 26 December, 23:52).** Work since is under Opus 5.6, and he asked the reviewer "to
  be a tad extra vigilant"; it was, and it found real errors. A study's statistical design is still Fable's: ask him.
- **HIS IDEA:** each draw is a picture, its numbers shaded circles in a grid of boxes, a blob round each group that
  touches, played as a movie. His words: `exchange/Owner_Draws_As_Movies_Idea_Iteration_3_20261226.txt` and entries
  1490 to 1500. **THE JOINT PAPER, reconciled with the reviewer:**
  `exchange/Claude_Draws_As_Movies_Concept_Paper_v0_3_20261227.md` (v0.1 and v0.2 are history).
- **DECIDED BY HIM:**
  - "explore freely, then check what you find": a viewer; invented movies first; then real draws as he likes; what he
    spots is written in his words, real or not ("Faces in the clouds may very well be what we are looking for"); then
    the maths. No picks, no scores: the aim is to spot something, not to measure him.
  - **The held-back draws are a TEMPORARY reserve:** "once watched and discussed then we unlock the reserve and watch
    the lot." Any agreed check is made in the reserve just before it is opened.
  - It is a study. Start with (b).B1: outer circles, loose blobs, filled, holes open. The look of the movie is agreed.
- **WAITING FOR HIM (the paper's section 8), all recommended:** A, MV on "studies to perform"; B, the first viewing is
  Powerball 1144 to 1446 and Oz Lotto 1474 to 1634; C, **GO to build the viewer**; D, priorities C discarded.
- **THE VIEWER, NOT BUILT:** one script run by `DB_PYTHON.bat`, the database opened with `readonly=True`, writing one
  web page. Draws of the reserve are never put in the page; that is tested on an invented database first. The drawing
  is done: `exchange/CLAUDE_WEB_TOOLS/diffusion_idea/invented_movie_3.html`. The paper's 7.6 and the reviewer's
  section 9 (`exchange/ChatGPT_Draws_As_Movies_Concept_Review_20261227.md`) say what it must check.
- **Optional parts, not decided:** a table in the manner of the Game of Life (he saw the likeness), and the number and
  size of blobs. **Bridges** (the reviewer's) is the first named question to try if one is wanted.
- **MATRIX_A already tried this idea's forecasting forms on Oz Lotto** (HEAT, LOCAL4, LOCAL8, CENTRE, CURVE; within
  chance).
- **Until he has agreed B, nobody plays a movie of real draws; until the reserve is opened, nobody plays its draws.**
- **Claude's slips, so that they are not repeated:** it claimed that diffusion and NL-means are one question (wrong
  for forecasting), and it turned his exploration into a test of him. Listen for what he wants to find.
- **Still open from 6ZP:** the release's name and QA's screen; plainer table descriptions; "blurb now" for the
  reviewer's reading of `260b5c58`, `bf7d52d3`, stage 6's parts B and C.

"""

HEADER = f"""# H-1 v142 - the Claude web chat's handover (H-1 v141 with section 6ZQ rewritten: the study MV, draws as movies)

Version v142, 27 December 2026, {CLOCK}: H-1 v141 with section 6ZQ written afresh (entries 1489 to 1502) and the lines
of sections 1, 7, 8 and 9 that it touches put right: **the owner's draws-as-movies idea is now a study with a
joint paper;
NEXT, his decisions A to D, the GO to build the viewer among them**. Nothing else changed. Read 6A to 6ZQ after section
6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a
session that reported Opus 5.6.

H-1 v141's header, kept:
"""

MARK = 'Version v141, 27 December 2026, '
REPLACEMENTS = [
    ("(H-1 v141; H-2 v149 or later)", "(H-1 v142; H-2 v150 or later)"),
    ("""**Its handover in force: H-2 v149, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v149_20261226.md`, `86018e42`,
  SHA-256 `8031b99d0866c8e01de46680856c5c8e6fcca957ece8c3bfc9819e7fcafa20ec`;
  its blurb SHA-256 `2b39d40f1a9710d8caa47d132a5c3f554fe13d0c85a081e4c794ca0ea09e1cb0`;
  recorded at entry 1488).""", """**Its handover in force: H-2 v150, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v150_20261227.md`, `4cd80d86`,
  SHA-256 `9b29e63eaa2c22301b1b866c67f0930bce4a8de2a346453da1cd666b8b55ddfa`;
  its blurb SHA-256 `5eb0f55d8b593eaf5f2c150c106a6e275b4f3cf080ad22d77055effa0d176da3`;
  recorded at entry 1502)."""),
    ("""**0. NEWEST (entry 1495): his draws-as-movies idea is defined and Claude's concept paper on it waits for the
reviewer's turn, then for his decision; section 6ZQ.""", """**0. NEWEST (entry 1502): his draws-as-movies idea is a study with a joint paper; it waits for his decisions A to D,
the GO to build the viewer among them; section 6ZQ."""),
    ("NEXT: the reviewer's turn and his decision on that paper; then", "NEXT: his decisions on that paper; the viewer; then"),
    ("""next decision log entry 1496 (1495 records this handover,
  v141);""", """next decision log entry 1503 (1502 records this handover,
  v142);"""),
]

BLURB = [
    ("H-2 v149 or later)", "H-2 v150 or later)"),
    ("# Introductory blurb for H-1 v141:", "# Introductory blurb for H-1 v142:"),
    ("a handover, H-1 v141: doc/HANDOVER/Claude_Primary_Handover_H1_v141.md (H-1 v98,",
     "a handover, H-1 v142: doc/HANDOVER/Claude_Primary_Handover_H1_v142.md (H-1 v98,"),
    ("RESEARCH (H-1 v141 sections 6A to 6ZQ):", "RESEARCH (H-1 v142 sections 6A to 6ZQ):"),
    ("Read it and H-1 v141 section 6ZP before", "Read it and H-1 v142 section 6ZP before"),
    ("""I defined it in three iterations; Claude's concept paper on it is
exchange/Claude_Draws_As_Movies_Concept_Paper_v0_1_20261227.md. It goes to the reviewer, then to me. Read H-1 v141
section 6ZQ and that paper. DO NOT make or play a movie of real draws before I have decided on its line-up test. My""",
     """It is now a study, with a joint paper that both AIs agree:
exchange/Claude_Draws_As_Movies_Concept_Paper_v0_3_20261227.md. Read H-1 v142 section 6ZQ and that paper. I explore
freely, then the maths checks what I find; the held-back draws are a temporary reserve, opened after the first look is
discussed. Ask me whether I have answered its section 8 (A to D), the GO to build the viewer among them. My"""),
    ("H-1 v141 sections 6ZQ, 6ZP and 6ZO say where it all stands,", "H-1 v142 sections 6ZQ, 6ZP and 6ZO say where it all stands,"),
    ("then read H-1 v141 and the documents", "then read H-1 v142 and the documents"),
    ("HARD RULES, binding now (H-1 v141 section 2", "HARD RULES, binding now (H-1 v142 section 2"),
    ("(H-1 v141 section 9). Each code commit says", "(H-1 v142 section 9). Each code commit says"),
]


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v141.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = HEADER + old[old.index(MARK):]
    a = text.index('## 6ZQ. Since H-1 v140:'); b = text.index('## 7. Where everything is\n', a)
    text = text[:a] + SECTION + text[b:]
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v141_introductory_blurb.md').read_bytes().decode('ascii')
    was = blurb = was.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (27 December 2026, {CLOCK}')
    assert 'v141' not in blurb
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v142{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
