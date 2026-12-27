"""Make H-1 v145 and its introductory blurb from v144: section 6ZR brought up to entry 1524 (the study AV reviewed and
corrected, the owner's preview next), the rest by named replacements, each found exactly once. Every check is made
before anything is written. Run:  python3 -B make_h1_v145.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

HEADER = f"""# H-1 v145 - the Claude web chat's handover (H-1 v144 with section 6ZR brought up to entry 1524: AV reviewed)

Version v145, 28 December 2026, {CLOCK}: H-1 v144 with section 6ZR brought up to date (entries 1522 to 1524) and the
lines of sections 1, 6ZO, 7, 8 and 9 that it touches put right: **the first step of the study AV, average vectors, has
been read whole by the reviewer and its seven findings are met; the owner's preview is next, then his GO, or not, for
the real run**. Nothing else changed. Read 6A to 6ZR after section 6. **Status: RATIFIED under RAT-153** as committed.
Written by the Claude chat that took over at entry 1417, in a session that reported Opus 5.6.

H-1 v144's header, kept:
"""
MARK = 'Version v144, 27 December 2026, '

REPLACEMENTS = [
    ("""**Its handover in force: H-2 v152, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v152_20261227.md`, `615a07a8`,
  SHA-256 `9ea3fae496a0d6222d39d095f45b23f8a0c8c05f199b5500264ff3dd9cb85f86`;
  its blurb SHA-256 `5eb0f55d8b593eaf5f2c150c106a6e275b4f3cf080ad22d77055effa0d176da3`;
  recorded at entry 1502). The chat ("chat 28") that took over on H-2 v106 ended on 21 December at 00:49 (entry
  1336);""", """**Its handover in force: H-2 v154, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v154_20261227.md`, `b9f70bd6`,
  SHA-256 `0a7120a2d5ba0d3019ada01088ef173f256cb491e7da4984dad465101e60dbfe`;
  its blurb SHA-256 `01219071cacdf3b855e92fa3bb477bc4a348fa5f436b5dbe2b35904e23f5e77c`;
  recorded at entry 1523). From 25 to 27 December the owner used a second reviewer chat; that one has paused and the
  earlier one has resumed (its account: `exchange/ChatGPT_Reviewer_Continuity_Reconciliation_20261227.md`).
  The chat ("chat 28") that took over on H-2 v106 ended on 21 December at 00:49 (entry
  1336);"""),
    ('  **Since entry 1521: root files `b154292f24c1`, database software `f6c117b2d5bf` (70 files); the others the same.**',
     '  **Since entry 1522: root files `@@ROOT@@`, database software `@@DB@@` (@@FILES@@ files); the others the same.**'),
    ('(1511 to 1521; new in H-1 v144)', '(1511 to 1524; new in H-1 v144)'),
    ("""- **STEP 1 IS BUILT (entries 1520 and 1521).** `a_p_r_i_r_DEV/DB/AV/`: `AV_RUN.bat INVENTED` or `REAL`; its guide is
  `AV_README.md`. The commits: `50e71f89`, `60b919e2`, `7c0cc812`. The evidence:
""", """- **STEP 1 IS BUILT, REVIEWED AND CORRECTED (entries 1520 to 1523).** `a_p_r_i_r_DEV/DB/AV/`: `AV_RUN.bat INVENTED` or
  `REAL`; its guide is `AV_README.md`. The commits: `50e71f89`, `60b919e2`, `7c0cc812`, and `971e09e2`, which meets the
  reviewer's seven findings, AV1-1 to AV1-7 (`exchange/ChatGPT_AV_Step_1_Whole_Build_Review_20261227.md`: a pass with
  corrections; no second reading of the whole is asked for). No result moved. The evidence:
"""),
    ("""- **THE ORDER FROM HERE:** the reviewer reads the whole build; its findings are met; the owner runs
  `AV_RUN.bat INVENTED` in DEV and reads the report (the preview: "If he cannot tell what was known, what was chosen and
  what was earned, the page is put right first"); then his GO, or not, for step 2; then the findings are discussed; then
  AV-EDGE.
""", """- **NEXT, HIS: THE PREVIEW.** He pulls and runs `AV_RUN.bat INVENTED` in DEV (steps given at the end of 27 December),
  one to two minutes. NOTHING OF THIS HAS RUN ON WINDOWS YET. Ask him for the printed window: "this PC and the cloud
  agree" must be there once for each game, and the times are to be told to him before step 2. And ask what he makes of
  the report: "If he cannot tell what was known, what was chosen and what was earned, the page is put right first".
  The two invented databases and the report can then be deleted. Then his GO, or not, for step 2; then the findings are
  discussed; then AV-EDGE.
- **ASKED, NOT YET ANSWERED (entries 1523, 1524): is he happy that the study stops at draws 1597 and 1714?** He told
  the reviewer he was "not expecting limits like agreed draws in this experiment". Nothing is held back: they were the
  latest there were when he approved it (decision G), and the movies' former reserve is in. Later draws are out because
  the chance files are made for exactly that many. Claude recommends keeping them. Have his answer before any GO.
- **TO CHECK A CHANGE TO AV, in the cloud** (all in `exchange/CLAUDE_WEB_TOOLS/av_step_1/`; each says how it is run):
  the tests `test_av_*.py` (two minutes); `whole_command.py`, the command both ways on invented draws at full length;
  `av_page_facts.py` with `check_av_page.js`, what the page holds AND what it draws (Playwright and Chrome);
  `same_results.py`, whether any table moved; `compare_with_python.py` with `av_fair.c` (built by `gcc -O3
  -march=native -o av_fair av_fair.c -lm`), if the calculation is touched (eight minutes). The chance files are made
  again only if the rules or the ranges change: `make_chance.py` RUN (over an hour, goes on from where it stopped),
  then JOIN, then the two SHA-256s in `av_chance.py`. Any change in `DB/AV` moves the database software's fingerprint.
- **RECORD-KEEPING HELPERS,** kept for a successor: `exchange/CLAUDE_WEB_TOOLS/record_keeping/` (`record.py` adds a log
  entry and brings the continuity page's numbers to it; `wrap.py`, `crlf.py`).
"""),
    ("""  compared. It gave a mark for a low total that luck nearly always reaches (the reviewer found it): a value is a mark
  only if luck reaches it 1 time in 20 or less, equals counted.
""", """  compared. It gave a mark for a low total that luck nearly always reaches (the reviewer found it): a value is a mark
  only if luck reaches it 1 time in 20 or less, equals counted. Its browser check compared what the page HELD and not
  what it DREW, so bent arrows passed; and each SQL check was tried only against its own fault, so others got by.
"""),
    ('(H-1 v144; H-2 v152 or later)', '(H-1 v145; H-2 v154 or later)'),
    ("""**0. NEWEST (entry 1521): his study AV, average vectors, is approved and its first step is built, on invented draws
only; NEXT the reviewer's reading, then his preview, then his GO or not for the real run; section 6ZR. Before
""", """**0. NEWEST (entry 1524): his study AV, average vectors, is approved; its first step is built on invented draws only,
reviewed and corrected; NEXT his preview, then his GO or not for the real run; section 6ZR. Before
"""),
    ('next decision log entry 1522 (1521 records this handover,\n  v144);',
     'next decision log entry 1525 (1524 records this handover,\n  v145);'),
    ('  file; for the next reporting change), R-054 (before the next engine change is approved); R-055 and R-056 are\n  closed;',
     '  file; for the next reporting change), R-054 (before the next engine change is approved), R-057 (statistics in SQL,\n'
     '  after AV-EDGE\'s findings); R-055 and R-056 are closed;'),
]

BLURB = [
    ('# Introductory blurb for H-1 v144:', '# Introductory blurb for H-1 v145:'),
    ('H-2 v152 or later', 'H-2 v154 or later'),
    ('a handover, H-1 v144: doc/HANDOVER/Claude_Primary_Handover_H1_v144.md (H-1 v98,',
     'a handover, H-1 v145: doc/HANDOVER/Claude_Primary_Handover_H1_v145.md (H-1 v98,'),
    ('with sections 6A to 6ZR added on 13 to 27 December)', 'with sections 6A to 6ZR added on 13 to 28 December)'),
    ('RESEARCH (H-1 v144 sections 6A to 6ZR):', 'RESEARCH (H-1 v145 sections 6A to 6ZR):'),
    ('Read it and H-1 v144 section 6ZP', 'Read it and H-1 v145 section 6ZP'),
    ("""ONLY; step 1 is built (a_p_r_i_r_DEV/DB/AV). READ H-1 v144 SECTION 6ZR FIRST. Then ask me: has the reviewer read the
build, have I run the preview (AV_RUN.bat INVENTED), and have I given a GO for the run on real draws? You never run it.
""", """ONLY; step 1 is built, reviewed and corrected (a_p_r_i_r_DEV/DB/AV). READ H-1 v145 SECTION 6ZR FIRST. Then ask me: have
I run the preview (AV_RUN.bat INVENTED), what did it print, and could I follow the report; am I happy that the study
stops at draws 1597 and 1714; and have I given a GO for the run on real draws? You never run it.
"""),
    ('H-1 v144 section 6ZQ. My', 'H-1 v145 section 6ZQ. My'),
    ('H-1 v144 sections 6ZR, 6ZQ, 6ZP and 6ZO say', 'H-1 v145 sections 6ZR, 6ZQ, 6ZP and 6ZO say'),
    ('then read H-1 v144 and the documents', 'then read H-1 v145 and the documents'),
    ('HARD RULES, binding now (H-1 v144 section 2', 'HARD RULES, binding now (H-1 v145 section 2'),
    ('(H-1 v144 section 9). Each code commit says', '(H-1 v145 section 9). Each code commit says'),
]


def fingerprints() -> dict:
    """The fingerprints that have moved, worked out from DEV as it is."""
    tree = ROOT / 'a_p_r_i_r_DEV'
    sys.path[:0] = [str(tree / part) for part in ('src', 'src/methods', 'DB/system', 'deploy', 'installer')]
    import db_software
    import layout
    software = db_software.in_dev(tree, tree)
    return {'@@ROOT@@': layout.root_fingerprint(tree)[:12],
            '@@DB@@': software.fingerprint[:12], '@@FILES@@': str(len(software.files))}


def replaced(text: str, pairs: list) -> str:
    """The text with each pair's first put for its second. Each must be there exactly once."""
    for before, after in pairs:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    return text


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v144.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = replaced(HEADER + old[old.index(MARK):], REPLACEMENTS)
    for mark, value in fingerprints().items():
        text = text.replace(mark, value)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v144_introductory_blurb.md').read_bytes().decode('ascii')
    was = was.replace('\r\n', '\n')
    blurb = replaced(was, BLURB)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (28 December 2026, {CLOCK}')
    assert 'v144' not in blurb and '@@' not in text
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v145{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
