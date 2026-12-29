"""Make H-1 v148 and its introductory blurb from v147: a new section 6ZT (entries 1552 to 1565: the yardstick,
R-061 closed by its small batch, PCF), the rest by named replacements, each found exactly once (line breaks
apart). Nothing is written before every check has passed.
Run:  python3 -B make_h1_v148.py <DAY> <HH:MM>"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / 'doc/HANDOVER'
sys.path.insert(0, str(ROOT / 'exchange/CLAUDE_WEB_TOOLS/h1v147'))
DAY, CLOCK = sys.argv[1:3]
from make_h1_v147 import narrowed  # noqa: E402  (it reads the same two words)

REVIEWER = 'ChatGPT_Reviewer_Handover_H2_v165_20261229'
HEADER = f"""# H-1 v148 - the Claude web chat's handover (H-1 v147 with a new section 6ZT: the yardstick, the small batch, PCF)

Version v148, {DAY} December 2026, {CLOCK}: H-1 v147 with a new section 6ZT (entries 1552 to 1565) and the lines of
sections 0, 1, 6ZS, 8 and 9 that it touches put right: **an average vector adds nothing to LAST that can be told from
luck, so no method is built on it; surfaces, balls and moving blobs are parked after one small batch; NEXT, by turns, the
owner's new experiment, Probabilistic Capture Fields (R-062), over the last 200 draws**. Nothing else changed. Read 6A to
6ZT after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry
1417, in a session that reported Opus 5.6.

H-1 v147's header, kept:
"""
MARK = 'Version v147, 28 December 2026, '

NEW = """## 6ZT. Since H-1 v147: THE YARDSTICK, R-061's SMALL BATCH, AND HIS NEW EXPERIMENT PCF (1552 to 1565)

**This is the latest. Read it first, then 6ZS, 6ZR, 6ZQ and 6ZP.** All of it is SUGGESTIVE: entry 1529 stays the only test.

- **THE YARDSTICK (entries 1552 to 1554):** does an average vector choose better than LAST? One look, on his GO: no sign of
  it in either game. The best single one in Powerball, `7x5_TOGETHER_X3_STOPS`, came near its mark (0.031 against .025)
  and did not pass; not looked into, by the rule agreed. `exchange/CLAUDE_WEB_TOOLS/av_yardstick/`, joint turn 6.
  **His decision (06:07, entry 1556): no forecasting method on the average vector.** R-059 is closed on the practical
  question (entry 1553).
- **R-061, SURFACES, BALLS AND MOVING BLOBS: PARKED (entry 1565).** His circles, bending surface, gravity wells and rolling
  sphere were talked through as one landscape (turns 7 to 10, entries 1555 to 1563; every idea and his words are in R-061).
  He began to doubt it; both AIs advised two cheap questions first. One small batch, frozen first, run once on his GO:
  moved blobs do not go on more than luck; the places of recent draws say nothing of the next. Nothing passed, so the
  family is parked by the rule all three had agreed. No ball page was built.
  `exchange/CLAUDE_WEB_TOOLS/av_r061/small_batch.py` and its outputs. R-050 stands apart and keeps its place.
- **NEXT, AND IN HAND: PCF, PROBABILISTIC CAPTURE FIELDS (R-062), HIS IDEA.** Seven particles, one after another in exit
  order, each caught by chance by a number's field; a number that has caught is taken. Two capture rules are to be compared:
  exposure added up along the path, and the field at the closest approach. Walk forward over **the LAST 200 draws** of each
  game (his "lets do last 200", entry 1565), earlier draws only. A sweep of 5 to 10 variables is a later thought of his. Read
  R-062, the reviewer's four papers it names, and
  `exchange/Claude_R061_Result_And_R062_PCF_First_Turn_Joint_Turn_11_20261229.md` (part B). Found on invented draws: the
  width of a field decides how much PCF only repeats the last draw. **Waiting: the reviewer's answer to turn 11; then a
  design the three agree on; then his GO.** Nothing of it is built or run on real draws. To fix its rule is statistical
  design: say "Suggest switching to Fable" first, if it is to be had.
- **HIS PREFERENCE (entries 1556 and 1557):** a small proving experiment, on his PC where practical, before a large
  simulation: "more of a thought to consider each time rather than a requirement". Linux on his PC (WSL): advised against
  for now; it would need the runner's rulebook and settings changed first.
- **HE ANSWERED NEITHER YET:** whether by "even powerball itself" he meant the Powerball number (1 to 20); whether hills and
  wells on one map were what he pictured. Both are parked with R-061; do not press him.
- **WHAT DECEIVED CLAUDE HERE:** saying "one landscape" of three things that differ unless the edges are divided out; he
  doubted it and was right. Counting pairs of draws as draws (453 for 454); the reviewer found it. Test a sweeping
  statement on invented draws BEFORE saying it to him.

"""

REPLACEMENTS = [
    ('section 6ZS first, then 6ZR, 6ZQ and 6ZP,', 'section 6ZT first, then 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZR, 6ZQ and 6ZP.**', '**What came of its NEXT is section 6ZT.**'),
    ('**Its handover in force: H-2 v162, or a later one** (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v162_20261228.md`, `136e4e87`, '
     'SHA-256 `35b004c58d69d9fdc092855dfad58ce7f24e800b9b2cfeebc29bc8f0ee111e90`; its blurb SHA-256 '
     '`02470b1bc7897ab3a376f53b2249cdb79b0de81d26e771d83d04ea763b21dcfd`; recorded at entry 1544).',
     f'**Its handover in force: H-2 v165, or a later one**\n  (`doc/HANDOVER/{REVIEWER}.md`, `b21e62d6`,\n  SHA-256 `@@H2@@`;\n'
     '  its blurb SHA-256 `@@H2B@@`;\n  recorded at entry 1566).'),
    ('BEFORE the real draws are looked at in that way: **they have not been.** Waiting: the reviewer\'s turn 4, his word.',
     'BEFORE the real draws are looked at in that way. **Done since: section 6ZT.**'),
    ('(H-1 v147; H-2 v162 or later)', '(H-1 v148; H-2 v165 or later)'),
    ('**0. NEWEST (entry 1550): his study AV has had its first real run, not beyond luck in either game, and is in all four '
     'trees, where the research job runs it when needed; R-059 is answered; NEXT, by turns, the yardstick '
     '"does it add anything to LAST?", then other predictors and his moving blobs (R-061), then R-058; section 6ZS. Before',
     '**0. NEWEST (entry 1565): NEXT, by turns, his new experiment, Probabilistic Capture Fields (R-062), over the last 200 draws; '
     'section\n6ZT. An average vector adds nothing to LAST that can be told from luck: no method on it. Surfaces, balls and moving blobs (R-061)\n'
     'are parked. Then R-058. His study AV is in all four trees and runs when needed (section 6ZS). Before'),
    ('next decision log entry 1552 (1551 records this handover, v147);',
     'next decision log entry 1567 (1566 records this handover,\n  v148);'),
    ('R-059 (answered; closing it is his word) and R-061 (other predictors, moving blobs);',
     'R-059 (closed), R-061 (parked) and\n  R-062 (PCF, in hand);'),
]
BLURB = [
    ('# Introductory blurb for H-1 v147:', '# Introductory blurb for H-1 v148:'),
    ('H-2 v162 or later', 'H-2 v165 or later'),
    ('a handover, H-1 v147: doc/HANDOVER/Claude_Primary_Handover_H1_v147.md',
     'a handover, H-1 v148: doc/HANDOVER/Claude_Primary_Handover_H1_v148.md'),
    ('with sections 6A to 6ZS added', 'with sections 6A to 6ZT added'),
    ('Its sections 0 to 10 and 6A to 6ZS are current', 'Its sections 0 to 10 and 6A to 6ZT are current'),
    ('RESEARCH (H-1 v147 sections 6A to 6ZS):', 'RESEARCH (H-1 v148 sections 6A to 6ZT):'),
    ('Read it and H-1 v147 section 6ZP', 'Read it and H-1 v148 section 6ZP'),
    ('NEWEST, AND IN HAND: THE STUDY AV,', """NEWEST, AND IN HAND: MY OWN NEW EXPERIMENT, PROBABILISTIC CAPTURE FIELDS (PCF, R-062).
READ H-1 v148 SECTION 6ZT FIRST. Seven particles, one after another in exit order, each caught by chance by a number's field; two capture rules compared; a
walk forward over the LAST 200 DRAWS of each game. By turns with the reviewer; nothing of it is built or run on real draws.
Ask me where the turns stand, and read the newest of them in exchange/.
BEFORE IT, THE STUDY AV,"""),
    ('READ H-1 v147 SECTION 6ZS FIRST, then 6ZR. I ran it', 'Read H-1 v148 sections 6ZS and 6ZR. I ran it'),
    ("""NEXT, by turns with the reviewer: does an average vector choose better than simply repeating the last draw? Then other predictors
than the average, and my blobs that move as a bunch (R-061); then how few combinations would do (R-058). The rule is agreed by the three
of us BEFORE the real draws are looked at in that way. Ask me where the turns stand, and read the newest of them in exchange/.""",
     """An average vector chose no better than repeating the last draw, beyond luck, so I decided that no forecasting method is built on
it. My surfaces, rolling balls and moving blobs (R-061) had one small batch: nothing passed, and they are parked, every idea kept. How few
combinations would do (R-058) comes later. Any rule is agreed by the three of us BEFORE the real draws are looked at."""),
    ('Read H-1 v147 section 6ZQ. My', 'Read H-1 v148 section 6ZQ. My'),
    ('H-1 v147 sections 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say', 'H-1 v148 sections 6ZT, 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say'),
    ('then read H-1 v147 and the documents', 'then read H-1 v148 and the documents'),
    ('HARD RULES, binding now (H-1 v147 section 2', 'HARD RULES, binding now (H-1 v148 section 2'),
    ('(H-1 v147 section 9). Each code commit says', '(H-1 v148 section 9). Each code commit says'),
]


def replaced(text: str, pairs: list) -> str:
    """Each pair's first put for its second; there exactly once, however its lines are broken."""
    for before, after in pairs:
        text, many = re.subn(r'\s+'.join(map(re.escape, before.split())), lambda _, new=after: new, text)
        assert many == 1, (many, before[:90])
    return text


def read(name: str) -> str:
    """A handover file, with plain line ends."""
    return (FOLDER / name).read_bytes().decode('ascii').replace('\r\n', '\n')


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v147.md'), read('Claude_Primary_Handover_H1_v147_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    for mark, name in (('@@H2@@', f'{REVIEWER}.md'), ('@@H2B@@', f'{REVIEWER}_introductory_blurb.md')):
        text = text.replace(mark, hashlib.sha256((FOLDER / name).read_bytes()).hexdigest())
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY} December 2026, {CLOCK}', blurb)
    assert many == 1 and 'v147' not in blurb and '@@' not in text
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v148{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
