"""Make H-1 v141 and its introductory blurb from v140, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v141.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZQ. Since H-1 v140: HIS DRAWS-AS-MOVIES (IMAGE-DIFFUSION) IDEA, DEFINED; CLAUDE'S PAPER (1489 to 1495)

**This is the latest. Read it first, then 6ZP, then the two papers named here.**

- **THE LISTS ARE SETTLED (entry 1489).** Decision E is answered: priorities C is HELD until this idea has been
  looked at; E_54's wider question is KEPT. Section 6ZP's "not yet answered" is history.
- **FABLE HAS RUN OUT (his words, 26 December, 23:52).** Work since then is under Opus 5.6. He asks the reviewer "to
  be a tad extra vigilant". His standing rule stands: a study's statistical design is Fable's; pause and tell him.
- **HIS IDEA, his words:** `exchange/Owner_Draws_As_Movies_Idea_Iteration_3_20261226.txt` (iteration 3, whole);
  entries 1490 to 1493 hold what led to it. Each draw is a frame in one layout (rows x columns, MATRIX_A's); each
  number a box p x p sub-pixels (p = 10); each occupied box a shaded circle, black at the middle and PERCENT_FILL
  (50) at the edge; (a) the inner circle, (b) the outer; partly contained sub-pixels included; a blob round each
  group of touching boxes; **holes kept** (the empty box counts as outside); B1 loose and B2 tight blobs; so four
  blob spaces, each a movie of frames 0 to N. He asked four questions of it (morphing; diffusion; NL-means; other).
- **CLAUDE'S PAPER:** `exchange/Claude_Draws_As_Movies_Concept_Paper_v0_1_20261227.md`. It defines all of it exactly
  and answers him. It is a concept paper: no design, and no real draw was read. What must not be lost:
  - The four spaces differ in outline only; they are not four chances and not four confirmations.
  - Diffusion as in VOVR: no. At 450 or 240 frames it shrinks to NL-means, forms of which are installed (E_45, E_46,
    E_27) or were tried on Oz Lotto by MATRIX_A on 18 December (HEAT, LOCAL4, LOCAL8, CENTRE, CURVE: within chance).
  - On invented draws a plain count of touching boxes between frames beat the morph's length.
  - **Proposed, NOT decided:** one study, MV: MV1 is the order of the frames special (shuffled frames as yardstick);
    MV2 the blobs' number and size; MV3 the line-up: his eye picks the real movie out of twenty. Priorities C: a
    lean to discard. No ranking method.
  - **DO NOT MAKE OR PLAY A MOVIE OF REAL DRAWS before he has decided on MV3:** once seen, that game's test is spent.
- **NEXT:** the reviewer's turn on the paper (its section 9 has seven questions); reconcile; then his decision. After
  that, his GO for the first study's design note (S1), which needs Fable.
- **To tell him if he asks for pictures:** `exchange/CLAUDE_WEB_TOOLS/diffusion_idea/four_blob_spaces.html` is the
  accepted drawing with both kinds of blob; its occupied boxes are invented.
- **Still open from 6ZP:** the release's name and QA's screen; plainer table descriptions; "blurb now" for the
  reviewer's reading of `260b5c58`, `bf7d52d3`, stage 6's parts B and C, and the lists v0.5.

"""

HEADER = f"""# H-1 v141 - the Claude web chat's handover (H-1 v140 with section 6ZQ: the owner's draws-as-movies idea)

Version v141, 27 December 2026, {CLOCK}: H-1 v140 with a new section 6ZQ (entries 1489 to 1495) and its stale lines
put right: sections 0 (item 11), 6ZP (two lines now history), 7, 8 and 9 now give **the lists settled; the owner's
image-diffusion idea defined and answered in a concept paper; NEXT, the reviewer's turn on it, then his decision**.
Nothing else changed. Read 6A to 6ZQ after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the
Claude chat that took over at entry 1417, in a session that reported Opus 5.6 (Fable had run out).

H-1 v140's header, kept:
"""

MARK = 'Version v140, 26 December 2026, '
REPLACEMENTS = [
    ("11. **For where the project stands now, section 6ZP first, and the lists paper it names**",
     "11. **For where the project stands now, section 6ZQ first, then 6ZP, and the lists paper it names**"),
    ("  - **HELD FOR HIS WORD, two (the paper's decision E, NOT YET ANSWERED):**",
     "  - **HELD FOR HIS WORD, two (the paper's decision E; ANSWERED at entry 1489: both stay):**\n   "),
    ("- **NEXT, HIS OWN IDEA, TABLED AND NOT YET ASSESSED:**",
     "- **(Now defined and answered: section 6ZQ.) NEXT, HIS OWN IDEA, TABLED AND NOT YET ASSESSED:**\n "),
    ("- **Open with him:** decision E above;", "- **Open with him** (decision E is answered: section 6ZQ):\n "),
    ("## 7. Where everything is\n", SECTION + "## 7. Where everything is\n"),
    ("(H-1 v140; H-2 v149 or later)", "(H-1 v141; H-2 v149 or later)"),
    ("""**0. Now (entry 1487): THE FUTURE METHODS LISTS ARE DECIDED""",
     """**0. NEWEST (entry 1495): his draws-as-movies idea is defined and Claude's concept paper on it waits for the
reviewer's turn, then for his decision; section 6ZQ. Before it (entry 1487): THE FUTURE METHODS LISTS ARE
DECIDED"""),
    ("NEXT: his answer on the two held lines; his image-diffusion idea; then his GO for the first study's design note. The",
     "NEXT: the reviewer's turn and his decision on that paper; then his GO for the first study's design note. The"),
    ("""next decision log entry 1489 (1488 records this handover,
  v140);""", """next decision log entry 1496 (1495 records this handover,
  v141);"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v140:", "# Introductory blurb for H-1 v141:"),
    ("a handover, H-1 v140: doc/HANDOVER/Claude_Primary_Handover_H1_v140.md (H-1 v98,",
     "a handover, H-1 v141: doc/HANDOVER/Claude_Primary_Handover_H1_v141.md (H-1 v98,"),
    ("with sections 6A to 6ZP added on 13 to 26 December)", "with sections 6A to 6ZQ added on 13 to 27 December)"),
    ("Its sections 0 to 10 and 6A to 6ZP are current;", "Its sections 0 to 10 and 6A to 6ZQ are current;"),
    ("RESEARCH (H-1 v140 sections 6A to 6ZP):", "RESEARCH (H-1 v141 sections 6A to 6ZQ):"),
    ("Read it and H-1 v140 section 6ZP before", "Read it and H-1 v141 section 6ZP before"),
    ("""NEXT I
WANT TO TABLE MY OWN IDEA: an adaptation of the image-diffusion technique that borrows only the set of matrix layouts
of a draw (1x47 to 47x1 for Oz Lotto, 1x35 to 35x1 for Powerball); ask me for it. The history""", """I
have said that the two held lines stay. NEWEST: MY OWN IDEA, DRAWS AS MOVIES OF BLOBS (it began from image diffusion).
I defined it in three iterations; Claude's concept paper on it is
exchange/Claude_Draws_As_Movies_Concept_Paper_v0_1_20261227.md. It goes to the reviewer, then to me. Read H-1 v141
section 6ZQ and that paper. DO NOT make or play a movie of real draws before I have decided on its line-up test. My
Fable allowance had run out on 26 December: ask me whether it is back before any statistical design.
The history"""),
    ("H-1 v140 sections 6ZP and 6ZO say where it all stands,", "H-1 v141 sections 6ZQ, 6ZP and 6ZO say where it all stands,"),
    ("then read H-1 v140 and the documents", "then read H-1 v141 and the documents"),
    ("HARD RULES, binding now (H-1 v140 section 2", "HARD RULES, binding now (H-1 v141 section 2"),
    ("(H-1 v140 section 9). Each code commit says", "(H-1 v141 section 9). Each code commit says"),
]


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v140.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = HEADER + old[old.index(MARK):]
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v140_introductory_blurb.md').read_bytes().decode('ascii')
    was = blurb = was.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (27 December 2026, {CLOCK}')
    assert 'v140' not in blurb
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v141{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
