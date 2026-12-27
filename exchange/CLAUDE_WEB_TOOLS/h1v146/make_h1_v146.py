"""Make H-1 v146 and its introductory blurb from v145: section 6ZR brought up to entry 1527 (the study AV uses every draw
there is, the preview seen on the owner's PC, TOP and WORST ranked), the rest by named replacements, each found exactly once. Every check is made
before anything is written. Run:  python3 -B make_h1_v146.py <HH:MM> <commit>"""
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK, COMMIT = sys.argv[1:3]

HEADER = f"""# H-1 v146 - the Claude web chat's handover (H-1 v145 with section 6ZR brought up to entry 1527: every draw)

Version v146, 28 December 2026, {CLOCK}: H-1 v145 with section 6ZR brought up to date (entries 1525 to 1527) and the
lines of sections 1, 6ZO, 7, 8 and 9 that it touches put right: **the owner has run the preview on his PC and it agrees
with the cloud; the study AV now uses every draw there is whenever he runs it, and its report ranks TOP and WORST; the
reviewer's reading of that is next, then his GO, or not, for the real run**. Nothing else changed. Read 6A to 6ZR after section 6.
**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a session
that reported Opus 5.6.

H-1 v145's header, kept:
"""
MARK = 'Version v145, 28 December 2026, '

REPLACEMENTS = [
    ('(1511 to 1524; new in H-1 v144)', '(1511 to 1527; new in H-1 v144)'),
    ("""**Its handover in force: H-2 v154, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v154_20261227.md`, `b9f70bd6`,
  SHA-256 `0a7120a2d5ba0d3019ada01088ef173f256cb491e7da4984dad465101e60dbfe`;
  its blurb SHA-256 `01219071cacdf3b855e92fa3bb477bc4a348fa5f436b5dbe2b35904e23f5e77c`;
  recorded at entry 1523).""", """**Its handover in force: H-2 v157, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v157_20261228.md`, `823851b9`,
  SHA-256 `f8df54fb3726309b002c58e3dccd33636b0855047fc6484308dc20c2c9e623c7`;
  its blurb SHA-256 `1e535ea43a0149e438bd1bd39aabc682c33da53e4512eb25684888487c7c9c09`;
  recorded at entry 1527)."""),
    ("""- **NEXT, HIS: THE PREVIEW.** He pulls and runs `AV_RUN.bat INVENTED` in DEV (steps given at the end of 27 December),
  one to two minutes. NOTHING OF THIS HAS RUN ON WINDOWS YET. Ask him for the printed window: "this PC and the cloud
  agree" must be there once for each game, and the times are to be told to him before step 2. And ask what he makes of
  the report: "If he cannot tell what was known, what was chosen and what was earned, the page is put right first".
  The two invented databases and the report can then be deleted. Then his GO, or not, for step 2; then the findings are
  discussed; then AV-EDGE.
""", """- **HE HAS RUN THE PREVIEW ON HIS 3900X (entry 1527), in the version of `971e09e2`:** every check passed, all 20 totals
  of each game agreed with the cloud, 114.772 seconds. That is native Windows evidence, his. What came after it has run
  in the cloud alone.
- **HE ASKED FOR A RANKING OF TOP AND WORST TOGETHER,** by points and by hits, the first 50, as a standing part of the
  report: it is part 11, in `@@COMMIT@@`. It describes and raises no claim; the comparison with luck is for the best TOP
  alone.
- **NEXT:** the reviewer reads `@@COMMIT@@`, that part alone; its findings are met; he pulls, and may look at the preview
  again; then his GO, or not, for step 2; then the findings are discussed; then AV-EDGE. **WHEN THE FIRST REAL RUN IS IN,
  REMIND HIM of R-058 (how few combinations would do, in turns with both AIs) and R-059 (why the WORSTs fill the first
  places; to be understood before any AV method is built).** Neither is to be begun before.
"""),
    ('  **Since entry 1522: root files `b154292f24c1`, database software `ae18d69916fc` (70 files); the others the same.**',
     '  **Since entry 1527: root files `@@ROOT@@`, database software `@@DB@@` (@@FILES@@ files); the others the same.**'),
    ("""reviewer's seven findings, AV1-1 to AV1-7 (`exchange/ChatGPT_AV_Step_1_Whole_Build_Review_20261227.md`: a pass with
  corrections; no second reading of the whole is asked for). No result moved. The evidence:
""", """reviewer's seven findings, AV1-1 to AV1-7 (`exchange/ChatGPT_AV_Step_1_Whole_Build_Review_20261227.md`: a pass with
  corrections; no second reading of the whole is asked for). No result moved. Then `@@COMMIT@@`, every draw there is
  and the rankings (below), which the reviewer has been asked to read before the real run. The evidence:
"""),
    ("""- **ASKED, NOT YET ANSWERED (entries 1523, 1524): is he happy that the study stops at draws 1597 and 1714?** He told
  the reviewer he was "not expecting limits like agreed draws in this experiment". Nothing is held back: they were the
  latest there were when he approved it (decision G), and the movies' former reserve is in. Later draws are out because
  the chance files are made for exactly that many. Claude recommends keeping them. Have his answer before any GO.
""", """- **EVERY DRAW THERE IS, WHENEVER HE RUNS IT (entries 1525 and 1526).** His words, 28 December, 00:03: "I am happy for the
  study to use all available draws in each game whenever I run it." So decision G, the fixed last draws 1597 and 1714,
  is gone. `AV_RUN.bat REAL` takes every draw in the results database that goes furthest (and makes nothing, but says to run
  `DB_BUILD.bat`, if the tree's results go further still), and lays it beside luck over just as many draws: `chance_<GAME>_by_length.csv` holds what the same 9,999 fair histories gave after each last draw from there to
  104 further (1701 and 1818, about two years); past that they must be gone on with (`make_chance.py` RUN_LATER, then
  JOIN_LATER, then their SHA-256s in `av_chance.py`). `INVENTED` stays at 1597 and 1714.
- **ASKED, NOT YET ANSWERED: that only the FIRST real run of both games is the test,** and later runs are updates. The
  report is written so; it is words alone, and easy to change if he wants it otherwise.
"""),
    ("""`make_chance.py` RUN (over an hour, goes on from where it stopped),
  then JOIN, then the two SHA-256s in `av_chance.py`.""", """`make_chance.py` RUN (over an hour, goes on from where it stopped),
  then JOIN, then the two SHA-256s in `av_chance.py`; `compare_later.py` holds the two programs together at every length."""),
    ('(H-1 v145; H-2 v154 or later)', '(H-1 v146; H-2 v157 or later)'),
    ('**0. NEWEST (entry 1524): his study AV,', '**0. NEWEST (entry 1527): his study AV,'),
    ('reviewed and corrected; NEXT his preview, then his GO or not for the real run; section 6ZR. Before\n',
     'reviewed and corrected, and previewed on his PC; it now uses every draw there is; NEXT the reviewer reads that change,\n'
     'then his GO or not for the real run; section 6ZR. Before\n'),
    ('R-057 (statistics in SQL,\n  after AV-EDGE\'s findings);', 'R-057 (statistics in SQL,\n  after AV-EDGE\'s findings), R-058 and R-059 (both when the first real AV run is in);'),
    ('next decision log entry 1525 (1524 records this handover,\n  v145);',
     'next decision log entry 1528 (1527 records this handover,\n  v146);'),
]

BLURB = [
    ('# Introductory blurb for H-1 v145:', '# Introductory blurb for H-1 v146:'),
    ('H-2 v154 or later', 'H-2 v157 or later'),
    ('a handover, H-1 v145: doc/HANDOVER/Claude_Primary_Handover_H1_v145.md (H-1 v98,',
     'a handover, H-1 v146: doc/HANDOVER/Claude_Primary_Handover_H1_v146.md (H-1 v98,'),
    ('RESEARCH (H-1 v145 sections 6A to 6ZR):', 'RESEARCH (H-1 v146 sections 6A to 6ZR):'),
    ('Read it and H-1 v145 section 6ZP', 'Read it and H-1 v146 section 6ZP'),
    ("""READ H-1 v145 SECTION 6ZR FIRST. Then ask me: have
I run the preview (AV_RUN.bat INVENTED), what did it print, and could I follow the report; am I happy that the study
stops at draws 1597 and 1714; and have I given a GO for the run on real draws? You never run it.
""", """READ H-1 v146 SECTION 6ZR FIRST. The
study uses every draw there is whenever I run it: that is my wish. I have run the preview on my PC and it
agreed with the cloud. Then ask me: has the reviewer read the newest change; do I agree that only the first real run is
the test; and have I given a GO for the run on real draws? You never run it. When that run is in, remind me of R-058 and
R-059 (exchange/OWNER_REMINDERS.md).
"""),
    ('H-1 v145 section 6ZQ. My', 'H-1 v146 section 6ZQ. My'),
    ('H-1 v145 sections 6ZR, 6ZQ, 6ZP and 6ZO say', 'H-1 v146 sections 6ZR, 6ZQ, 6ZP and 6ZO say'),
    ('then read H-1 v145 and the documents', 'then read H-1 v146 and the documents'),
    ('HARD RULES, binding now (H-1 v145 section 2', 'HARD RULES, binding now (H-1 v146 section 2'),
    ('(H-1 v145 section 9). Each code commit says', '(H-1 v146 section 9). Each code commit says'),
]


def fingerprints() -> dict:
    """The fingerprints that have moved, worked out from DEV as it is."""
    tree = ROOT / 'a_p_r_i_r_DEV'
    sys.path[:0] = [str(tree / part) for part in ('src', 'src/methods', 'DB/system', 'deploy', 'installer')]
    import db_software
    import layout
    software = db_software.in_dev(tree, tree)
    return {'@@COMMIT@@': COMMIT, '@@ROOT@@': layout.root_fingerprint(tree)[:12],
            '@@DB@@': software.fingerprint[:12], '@@FILES@@': str(len(software.files))}


def replaced(text: str, pairs: list) -> str:
    """The text with each pair's first put for its second. Each must be there exactly once."""
    for before, after in pairs:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    return text


def narrowed(text: str, known: set) -> str:
    """The text with each paragraph or list item that a replacement made too wide broken again at 118."""
    lines, made = text.split('\n'), []
    while lines:
        block = [lines.pop(0)]
        while block[0] and lines and lines[0] and not re.match(r'(- |\d+\. |#|\||\*\*\d)', lines[0]):
            block.append(lines.pop(0))
        if any(len(line) > 120 and line[:1] != '|' and line not in known for line in block):
            indent = '  ' if block[0][:2] in ('- ', '  ') else ''
            block = textwrap.wrap(' '.join(line.strip() for line in block), 118, initial_indent='  ' if block[0][:2] == '  '
                                  else '', subsequent_indent=indent, break_long_words=False, break_on_hyphens=False)
        made += block
    return '\n'.join(made)


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v145.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = narrowed(replaced(HEADER + old[old.index(MARK):], REPLACEMENTS), set(old.split('\n')))
    for mark, value in fingerprints().items():
        text = text.replace(mark, value)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v145_introductory_blurb.md').read_bytes().decode('ascii')
    was = was.replace('\r\n', '\n')
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (28 December 2026, {CLOCK}')
    assert 'v145' not in blurb and '@@' not in text
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v146{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
