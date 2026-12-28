"""Make H-1 v147 and its introductory blurb from v146: section 6ZR closed at entry 1527, a new section 6ZS (entries 1528 to 1550: the
study AV run on the real draws, released everywhere, and R-059), the rest by named replacements, each found exactly once.
Every check is made before anything is written. Run:  python3 -B make_h1_v147.py <DAY> <HH:MM>"""
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / 'doc/HANDOVER'
DAY, CLOCK = sys.argv[1:3]

HEADER = f"""# H-1 v147 - the Claude web chat's handover (H-1 v146 with a new section 6ZS: the study AV run, released, R-059)

Version v147, {DAY} December 2026, {CLOCK}: H-1 v146 with a new section 6ZS (entries 1528 to 1550) and the lines of
sections 0, 1, 6ZO, 6ZR, 7, 8 and 9 that it touches put right: **the study AV has had its first real run, not beyond luck in
either game; it is in all four trees and runs by itself where needed; why one side fills the first places is answered;
NEXT, the yardstick "does it add anything to LAST?", by turns**. Nothing else changed. Read 6A to 6ZS after section 6.
**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a session
that reported Opus 5.6.

H-1 v146's header, kept:
"""
MARK = 'Version v146, 28 December 2026, '

NEW = """## 6ZS. Since H-1 v146: AV RUN ON THE REAL DRAWS, RELEASED EVERYWHERE, AND WHAT IT RAISED (1528 to 1550)

**This is the latest. Read it first, then 6ZR, 6ZQ and 6ZP.**

- **THE FIRST REAL RUN (28 December, his GO 12:18; entry 1534): NOT BEYOND LUCK, IN EITHER GAME.** Powerball's best
  combination 697 hits, a chance of 0.1032 where 0.0250 was needed; Oz Lotto's 280, 0.7459, so not tested. **It is the
  only test** (his decision, entry 1529); every later run describes. Its report pair (`132947793` in the name) is in Git
  in DEV's `DB`, the names begun with 20261228-: never alter it. He once deleted it in a clean-up; Git gave it back.
- **THE REPORT NOW (R-060, entries 1536 to 1540):** the first 100 places by points and by hits, TOP and WORST together,
  with how many draws reached each division (`8x54 9x155`) and a legend; every entry's seven for the next undrawn
  draw; the same in the text. The rules are still AV-1.
- **THE JOB DOES IT ALL (entries 1536 to 1543).** After a clean `Run_Research.bat`: the studies, then
  `DB\\DB_BUILD_AND_RUN_AV.bat --if-needed`: a database is built only if the newest does not match the tree in five
  comparisons, and AV runs only if `DB` holds no finished report with the same MARK (the draws of both games, the rules,
  WORST, `REPORT_FORM`). Raise `REPORT_FORM` in `av_report.py` by hand when a report gains something. He renames the
  reports he keeps, putting 20261228- before the name: that is allowed for.
- **ALL FOUR TREES HAVE IT (entries 1543 to 1547):** `RELEASE_3900X_20261228_182022`; DEV, QA and the 3900X's PROD seen on
  his consoles, with the same mark; the i5's PROD on his word. The release before it was
  `RELEASE_3900X_20261226_142208`. Every draw's ordinary job now makes the new report.
  **Fingerprints: root files `@@ROOT@@`, database software `@@DB@@` (@@FILES@@ files); engine `821891e4459b`,
  updater `643fb965d5b3`, reporting `570792214c17`, installer `f091bc185ed6`.**
- **R-059, WHY ONE SIDE FILLS THE FIRST PLACES: ANSWERED (entries 1548 to 1550), by turns.** Claude's turns 1 and 3,
  `exchange/Claude_AV_R059_First_Look_Joint_Turn_1_20261228.md` and
  `exchange/Claude_AV_R059_R058_R061_Joint_Turn_3_20261228.md`; the reviewer's turn 2,
  `exchange/ChatGPT_AV_R059_Joint_Turn_2_20261228.md`. TOP's sevens lean on the last draw's own numbers, WORST's avoid
  them, so each side rises and falls as one; no fault, and no sign of forecasting. Evidence:
  `exchange/CLAUDE_WEB_TOOLS/av_r059/`.
- **WHAT CAME OF IT.** One TOP forecast in eight IS the last draw again: the pairing TOGETHER with several arrows hardly
  moves. The plain average uses only the first and the last place of a path.
- **NEXT, his "ok i concur. go." of 23:29:** first the yardstick, does an average vector choose better than LAST? (the
  reviewer's choice score, with Claude's changes in turn 3); THEN other predictors than the average, by the same
  yardstick, their list fixed first; and his blobs that move as a bunch (**R-061**). The rule is to be agreed by all three
  BEFORE the real draws are looked at in that way: **they have not been.** Waiting: the reviewer's turn 4, his word.
  R-058, the cut, comes after. No AV method, and no cut, is authorised.
- **HE OFFERED HIS PC FOR REAL QUERIES (entry 1547):** the local runner may be given a task on his databases. Its rulebook
  v0.13 names neither the study's databases (`AV_*.sqlite`) nor `AV_RUN.bat`, `DB_MOVIE.bat` and
  `DB_BUILD_AND_RUN_AV.bat`: v0.14 must, before the first such task, and only he ratifies it.
- **HIS OWN INSTALL LIST** `DB/DB_INSTALL_OWNER.ini` is in Git, with no entries (`1038648a`).
- **WHAT DECEIVED CLAUDE HERE, so that it is not repeated:** assumptions about his side. That a database means a finished
  report (the reviewer found it); that he leaves names alone; which release QA held; that a text report was still owed
  when it was in Git. Ask, or look in Git, first. A fingerprint taken before the last edit was recorded wrongly: take it
  last. A commit's number changes on a rebase: look again before writing it down. A stand-in in a test (the step that
  reads the real results) hid nothing this time, but had to be ruled out: test the real path once.

"""

REPLACEMENTS = [
    ('**For where the project stands now, section 6ZR first, then 6ZQ and 6ZP,', '**For where the project stands now, section 6ZS first, then 6ZR, 6ZQ and 6ZP,'),
    ("""**Its handover in force: H-2 v157, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v157_20261228.md`, `823851b9`,
  SHA-256 `f8df54fb3726309b002c58e3dccd33636b0855047fc6484308dc20c2c9e623c7`;
  its blurb SHA-256 `1e535ea43a0149e438bd1bd39aabc682c33da53e4512eb25684888487c7c9c09`;
  recorded at entry 1527).""", """**Its handover in force: H-2 v162, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v162_20261228.md`, `136e4e87`,
  SHA-256 `35b004c58d69d9fdc092855dfad58ce7f24e800b9b2cfeebc29bc8f0ee111e90`;
  its blurb SHA-256 `02470b1bc7897ab3a376f53b2249cdb79b0de81d26e771d83d04ea763b21dcfd`;
  recorded at entry 1544)."""),
    ("""  **HE BEGAN A RELEASE ("i'll release now", flags `7ca343ab`): its name and QA's install screen have NOT been seen.**
  Ask him. Expected at install:""", """  **HE BEGAN A RELEASE ("i'll release now", flags `7ca343ab`): it was `RELEASE_3900X_20261226_142208`, and QA and the
  3900X's PROD had it when the next came (entries 1545, 1546).** Expected at install then:"""),
    ('(1511 to 1527; new in H-1 v144)\n\n**This is the latest. Read it first, then 6ZQ and 6ZP.**\n',
     '(1511 to 1527; new in H-1 v144)\n\n**How it came to its first real run; what followed is section 6ZS.**\n'),
    ("""- **NOT AUTHORISED: `AV_RUN.bat REAL`, the run on real draws.** It is step 2, with a GO of its own. Neither AI nor the
  runner runs it. No install, approval, release or method family is authorised either.
""", """- **THE REAL RUNS ARE HIS:** `AV_RUN.bat REAL`, by hand or by his research job. Neither AI nor the runner runs it in a
  tree of his. (The first was run on 28 December: section 6ZS.)
"""),
    ("""- **NEXT:** the reviewer reads `e074ab9a`, that part alone; its findings are met; he pulls, and may look at the
  preview again; then his GO, or not, for step 2; then the findings are discussed; then AV-EDGE. **WHEN THE FIRST REAL
  RUN IS IN, REMIND HIM of R-058 (how few combinations would do, in turns with both AIs) and R-059 (why the WORSTs
  fill the first places; to be understood before any AV method is built).** Neither is to be begun before.
""", """- **AFTER THE FINDINGS ARE DISCUSSED:** AV-EDGE. R-058 (how few combinations would do) and R-059 (why the WORSTs fill the
  first places) were kept for after the first real run: section 6ZS.
"""),
    ("""- **ASKED, NOT YET ANSWERED: that only the FIRST real run of both games is the test,** and later runs are updates. The
  report is written so; it is words alone, and easy to change if he wants it otherwise.
""", """- **ONLY THE FIRST REAL RUN of both games is the test,** and later runs describe: his decision (entry 1529).
"""),
    ("""reviewer's corrections MV-4 to MV-6 and pairs exactly as the study does. `DB_BUILD.bat` says at its end if the page
  failed. The database software's part has changed, so it needs his approval (`Make_Installable.bat DB`) before a
  release carries it; so does INFRA, for the operations manual.
""", """reviewer's corrections MV-4 to MV-6 and pairs exactly as the study does. `DB_BUILD.bat` says at its end if the page
  failed. Any change in `DB` needs his approval (`Make_Installable.bat DB`) before a release carries it; one in the root
  files, the manual among them, needs INFRA.
"""),
    ('(H-1 v146; H-2 v157 or later)', '(H-1 v147; H-2 v162 or later)'),
    ('**0. NEWEST (entry 1527): his study AV, average vectors, is approved; its first step is built on invented draws only,\nreviewed and corrected, and previewed on his PC; it now uses every draw there is; NEXT the reviewer reads that change,\nthen his GO or not for the real run; section 6ZR. Before\n',
     '**0. NEWEST (entry 1550): his study AV has had its first real run, not beyond luck in either game, and is in all four\ntrees, where the research job runs it when needed; R-059 is answered; NEXT, by turns, the yardstick "does it add anything\nto LAST?", then other predictors and his moving blobs (R-061), then R-058; section 6ZS. Before\n'),
    ("""NEXT: `DB_MOVIE.bat` seen on his PC, and a release when he wants it; then his GO for the first study's design note. The
release he began on 26 December (R-056, R-055) has not been seen installed. See section 6ZP.**""",
     """The first study on the lists, S1, waits for his GO for its design note. See section 6ZP.**"""),
    ('next decision log entry 1528 (1527 records this handover,\n  v146);', 'next decision log entry 1552 (1551 records this handover,\n  v147);'),
    ('R-058 and R-059 (both when the first real AV run is in);', 'R-058 (the cut, after the yardstick), R-059 (answered; closing it is\n  his word) and R-061 (other predictors, moving blobs);'),
]

BLURB = [
    ('# Introductory blurb for H-1 v146:', '# Introductory blurb for H-1 v147:'),
    ('H-2 v157 or later', 'H-2 v162 or later'),
    ('a handover, H-1 v146: doc/HANDOVER/Claude_Primary_Handover_H1_v146.md (H-1 v98,', 'a handover, H-1 v147: doc/HANDOVER/Claude_Primary_Handover_H1_v147.md (H-1 v98,'),
    ('with sections 6A to 6ZR added on 13 to 28 December', 'with sections 6A to 6ZS added on 13 to 29 December'),
    ('Its sections 0 to 10 and 6A to 6ZR are current', 'Its sections 0 to 10 and 6A to 6ZS are current'),
    ('RESEARCH (H-1 v146 sections 6A to 6ZR):', 'RESEARCH (H-1 v147 sections 6A to 6ZS):'),
    ('Read it and H-1 v146 section 6ZP', 'Read it and H-1 v147 section 6ZP'),
    ("""I approved it on 27 December and gave GO for step 1, on INVENTED DRAWS
ONLY; step 1 is built, reviewed and corrected (a_p_r_i_r_DEV/DB/AV). READ H-1 v146 SECTION 6ZR FIRST. The
study uses every draw there is whenever I run it: that is my wish. I have run the preview on my PC and it
agreed with the cloud. Then ask me: has the reviewer read the newest change; do I agree that only the first real run is
the test; and have I given a GO for the run on real draws? You never run it. When that run is in, remind me of R-058 and
R-059 (exchange/OWNER_REMINDERS.md).
""", """READ H-1 v147 SECTION 6ZS FIRST, then 6ZR. I ran it on
the real draws on 28 December: not beyond luck in either game. That first run is the only test; later runs describe. It
is in all four trees (a_p_r_i_r_DEV/DB/AV is DEV's) and my research job runs it when it is needed; you never run it
there. We then found why TOP or WORST fills the first places (R-059): TOP leans on the last draw's own numbers, WORST
avoids them. NEXT, by turns with the reviewer: does an average vector choose better than simply repeating the last draw?
Then other predictors than the average, and my blobs that move as a bunch (R-061); then how few combinations would do
(R-058). The rule is agreed by the three of us BEFORE the real draws are looked at in that way. Ask me where the turns
stand, and read the newest of them in exchange/.
"""),
    ("""chance gives. I have opened the held-back draws for good. The movies are now a command, DB_MOVIE.bat in each tree's DB
folder, which DB_BUILD.bat calls after a build: ask me whether I have run it on my PC, and whether it is released. Read
H-1 v146 section 6ZQ. My
""", """chance gives. I have opened the held-back draws for good. The movies are a command, DB_MOVIE.bat in each tree's DB
folder, which DB_BUILD.bat calls after a build; released everywhere. Read H-1 v147 section 6ZQ. My
"""),
    (""" I began a release on 26
December (every command now shows when it started and ended, and how long it took): ask me whether it is installed.
""", """ The newest
release is RELEASE_3900X_20261228_182022, in every tree.
"""),
    ('H-1 v146 sections 6ZR, 6ZQ, 6ZP and 6ZO say', 'H-1 v147 sections 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say'),
    ('then read H-1 v146 and the documents', 'then read H-1 v147 and the documents'),
    ('HARD RULES, binding now (H-1 v146 section 2', 'HARD RULES, binding now (H-1 v147 section 2'),
    ('(H-1 v146 section 9). Each code commit says', '(H-1 v147 section 9). Each code commit says'),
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
    old = (FOLDER / 'Claude_Primary_Handover_H1_v146.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = replaced(HEADER + old[old.index(MARK):], [('\n## 7. Where everything is\n', f'\n{NEW}## 7. Where everything is\n')])
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    for mark, value in fingerprints().items():
        text = text.replace(mark, value)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v146_introductory_blurb.md').read_bytes().decode('ascii')
    was = was.replace('\r\n', '\n')
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND ({DAY} December 2026, {CLOCK}')
    assert 'v146' not in blurb and '@@' not in text
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v147{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
