"""Make H-1 v143 and its introductory blurb from v142: section 6ZQ written afresh, the rest by named replacements, each
found exactly once. Every check is made before anything is written. Run:  python3 make_h1_v143.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZQ. Since H-1 v140: THE STUDY MV, HIS DRAWS AS MOVIES OF BLOBS (1489 to 1510; rewritten in H-1 v143)

**This is the latest. Read it first, then 6ZP.**

- **THE LISTS:** the one paper is now `exchange/Future_Methods_Plan_And_Lists_v0_6_20261227.md` (ten studies, MV among
  them; six to be developed; twenty-three discarded, priorities C among them; one line held, E_54's wider question).
- **FABLE HAS RUN OUT (his words, 26 December, 23:52).** Work since is under Opus 5.6, and the reviewer was asked "to
  be a tad extra vigilant". A study's statistical design is still Fable's: ask him whether it is back.
- **HIS IDEA:** each draw is a picture, its numbers shaded circles in a grid of boxes, a blob round each group that
  touches, played as a movie. His words: entries 1490 to 1509. The joint paper:
  `exchange/Claude_Draws_As_Movies_Concept_Paper_v0_3_20261227.md` (its section 7.2 on pairing: entry 1506 is later).
- **WHAT HAPPENED (entries 1503 to 1509):** he said yes to the paper's A to D; the viewer was built, corrected (it
  jumped sideways; he found why) and widened at his word: a choice of pairing, repeated numbers standing still, the
  middle five layouts in a row, eight in two rows of four, a size slider.
- **THE RESULT, all of it suggestive:** nothing spotted in the movement. One sighting, clumping in Powerball: 218 of
  the 303 draws he watched, where pure chance gives 211 (19 histories in 20: 195 to 226). Checked once in unwatched
  draws just before the reserve was opened: 70.3 in 100 against 69.5. Closed. No sign that numbers drift
  (`exchange/CLAUDE_WEB_TOOLS/mv_sighting_1/`).
- **THE RESERVE IS OPEN, by his word (13:57), and stays open.** Every draw is shown from now on. An idea that comes
  from watching can now be checked only in draws not yet drawn.
- **THE MOVIES ARE NOW A COMMAND OF THE DATABASE:** `DB\\DB_MOVIE.bat` (`DB/system/db_movie.py`, `movie_page.txt`) makes
  the one page `DB\\DB_MOVIE.html`, for both games, from the latest databases; `DB_BUILD.bat` calls it after a build. It
  is installable with DB. The study's own viewer (`exchange/CLAUDE_WEB_TOOLS/mv_viewer/`) is kept as the record.
- **NOT YET SEEN ON WINDOWS:** `DB_MOVIE.bat`, and `DB_BUILD.bat` calling it. Ask him. Then a release, when he wants it:
  INFRA (the manual changed) and DB. It would also carry R-055 and R-056 (6ZP), whose install has not been seen.
- **WAITING FOR HIS WORD:** the runner's rulebook v0.14, to name `DB_MOVIE.bat` (rule 7b) and its page, which holds draw
  values (rule 5).
- **THE REVIEWER** passed the first viewer (`exchange/ChatGPT_MV_Viewer_Review_20261227.md`); it has not read entries
  1504 to 1510, nor the new command. Its reading is an opportunity, not a gate.
- **Optional parts of MV, not decided:** a table in the manner of the Game of Life; the number and size of blobs;
  **bridges** (the reviewer's), the first named question to try if one is wanted.
- **Claude's slips, so that they are not repeated:** it claimed that diffusion and NL-means are one question (wrong
  for forecasting); it turned his exploration into a test of him; its first checks of the page never looked whether
  the movie stood still. Listen for what he wants to find.
- **Still open from 6ZP:** the release's name and QA's screen; plainer table descriptions; "blurb now" for the
  reviewer's reading of `260b5c58`, `bf7d52d3`, stage 6's parts B and C.

"""

HEADER = f"""# H-1 v143 - the Claude web chat's handover (H-1 v142 with section 6ZQ rewritten: the study MV played, DB_MOVIE)

Version v143, 27 December 2026, {CLOCK}: H-1 v142 with section 6ZQ written afresh (entries 1489 to 1510) and the lines
of sections 1, 6ZP, 7, 8 and 9 that it touches put right: **the owner has watched his movies and opened the reserve;
the movies are now the database command `DB_MOVIE.bat`, in DEV**. Nothing else changed. Read 6A to 6ZQ after section 6.
**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a session
that reported Opus 5.6.

H-1 v142's header, kept:
"""

MARK = 'Version v142, 27 December 2026, '
REPLACEMENTS = [
    ("(H-1 v142; H-2 v150 or later)", "(H-1 v143; H-2 v150 or later)"),
    ("""  files `6041faacccd5`, installer `f091bc185ed6`, database software `c887424d3181` (52 files; 53 with its flag).
""", """  files `6041faacccd5`, installer `f091bc185ed6`, database software `c887424d3181` (52 files; 53 with its flag).
  **Since entry 1509: root files `279eeabbea82`, database software `d4062bb29f7c` (55 files); the others the same.**
"""),
    ("""  `exchange/Future_Methods_Plan_And_Lists_v0_5_20261226.md` (v0.1 to v0.4 beside it show how it got there). Read its""",
     """  `exchange/Future_Methods_Plan_And_Lists_v0_6_20261227.md` (v0.1 to v0.5 beside it show how it got there). Read its"""),
    ("""**0. NEWEST (entry 1502): his draws-as-movies idea is a study with a joint paper; it waits for his decisions A to D,
the GO to build the viewer among them; section 6ZQ. Before""", """**0. NEWEST (entry 1510): his draws-as-movies study MV has been played: nothing spotted in the movement, one sighting
counted and closed, the reserve opened; the movies are now the command `DB_MOVIE.bat`, in DEV; section 6ZQ.
Before"""),
    ("""DECIDED BY THE OWNER (nine studies to perform, six methods to be
developed, twenty-two leads discarded with their reasons, two held for his word);""", """DECIDED BY THE OWNER (ten studies to perform, six methods to be
developed, twenty-three leads discarded with their reasons, one held for his word);"""),
    ("NEXT: his decisions on that paper; the viewer; then his GO", "NEXT: `DB_MOVIE.bat` seen on his PC, and a release when he wants it; then his GO"),
    ("""next decision log entry 1503 (1502 records this handover,
  v142);""", """next decision log entry 1511 (1510 records this handover,
  v143);"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v142:", "# Introductory blurb for H-1 v143:"),
    ("a handover, H-1 v142: doc/HANDOVER/Claude_Primary_Handover_H1_v142.md (H-1 v98,",
     "a handover, H-1 v143: doc/HANDOVER/Claude_Primary_Handover_H1_v143.md (H-1 v98,"),
    ("RESEARCH (H-1 v142 sections 6A to 6ZQ):", "RESEARCH (H-1 v143 sections 6A to 6ZQ):"),
    ("""exchange/Future_Methods_Plan_And_Lists_v0_5_20261226.md: nine STUDIES TO PERFORM (a look that is not a ranking method),
six methods TO BE DEVELOPED, twenty-two leads CONSIDERED BUT DISCARDED (each kept with its reason), and two lines HELD
for my word. Read it and H-1 v142 section 6ZP before telling me what is on a list. NOTHING OF IT IS DESIGNED OR RUN:
""", """exchange/Future_Methods_Plan_And_Lists_v0_6_20261227.md: ten STUDIES TO PERFORM (a look that is not a ranking method),
six methods TO BE DEVELOPED, twenty-three leads CONSIDERED BUT DISCARDED (each kept with its reason), and one line HELD
for my word. Read it and H-1 v143 section 6ZP before telling me what is on a list. ONLY THE STUDY MV HAS BEEN DONE:
"""),
    ("""the first step is my GO for the first study's short design note, and a study's statistical design is Fable's. I
have said that the two held lines stay. NEWEST:""", """the next step is my GO for the first study's short design note, and a study's statistical design is Fable's.
NEWEST:"""),
    ("""It is now a study, with a joint paper that both AIs agree:
exchange/Claude_Draws_As_Movies_Concept_Paper_v0_3_20261227.md. Read H-1 v142 section 6ZQ and that paper. I explore
freely, then the maths checks what I find; the held-back draws are a temporary reserve, opened after the first look is
discussed. Ask me whether I have answered its section 8 (A to D), the GO to build the viewer among them. My""",
     """I have watched it: nothing stood out in the movement; the one thing I noted, clumping, was counted and is what
chance gives. I have opened the held-back draws for good. The movies are now a command, DB_MOVIE.bat in each tree's DB
folder, which DB_BUILD.bat calls after a build: ask me whether I have run it on my PC, and whether it is released. Read
H-1 v143 section 6ZQ. My"""),
    ("H-1 v142 sections 6ZQ, 6ZP and 6ZO say where it all stands,", "H-1 v143 sections 6ZQ, 6ZP and 6ZO say where it all stands,"),
    ("then read H-1 v142 and the documents", "then read H-1 v143 and the documents"),
    ("HARD RULES, binding now (H-1 v142 section 2", "HARD RULES, binding now (H-1 v143 section 2"),
    ("(H-1 v142 section 9). Each code commit says", "(H-1 v143 section 9). Each code commit says"),
]


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v142.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = HEADER + old[old.index(MARK):]
    a = text.index('## 6ZQ. Since H-1 v140:'); b = text.index('## 7. Where everything is\n', a)
    text = text[:a] + SECTION + text[b:]
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v142_introductory_blurb.md').read_bytes().decode('ascii')
    was = blurb = was.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (27 December 2026, {CLOCK}')
    assert 'v142' not in blurb
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v143{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
