"""Make H-1 v149 and its introductory blurb from v148: a new section 6ZU (entries 1567 to 1585: PCF talked through to
consensus and paused, R-064 in hand), the rest by named replacements, each found exactly once (line breaks apart).
Nothing is written before every check has passed.   Run:  python3 -B make_h1_v149.py <DAY> <HH:MM>"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / 'doc/HANDOVER'
sys.path.insert(0, str(ROOT / 'exchange/CLAUDE_WEB_TOOLS/h1v147'))
sys.path.insert(0, str(ROOT / 'exchange/CLAUDE_WEB_TOOLS/h1v148'))
DAY, CLOCK = sys.argv[1:3]
from make_h1_v147 import narrowed  # noqa: E402  (both read the same two words)
from make_h1_v148 import read, replaced  # noqa: E402

HEADER = f"""# H-1 v149 - the Claude web chat's handover (H-1 v148 with a new section 6ZU: PCF agreed and paused, R-064 in hand)

Version v149, {DAY} December 2026, {CLOCK}: H-1 v148 with a new section 6ZU (entries 1567 to 1585) and the lines of
sections 0, 1, 6ZT, 8 and 9 that it touches put right: **the owner's experiment PCF (R-062) and the one lottery (R-063) are
agreed by all three and PAUSED; IN HAND: R-064, what backups leave out and wildcards in the install lists, whose
outline is with the reviewer; then PCF's design note**. Nothing else changed. Read 6A to 6ZU after section 6.
**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a
session that reported Opus 5.6.

H-1 v148's header, kept:
"""
MARK = 'Version v148, 29 December 2026, '

NEW = """## 6ZU. Since H-1 v148: PCF AGREED BY ALL THREE AND PAUSED; R-064 IN HAND (1567 to 1585)

**This is the latest. Read it first, then 6ZT, 6ZS and 6ZR.** Nothing here is built, and no real draw was read for it.

- **TWO EXPERIMENTS, NOT ONE (entries 1568 and 1569).** What the two AIs had written was a lottery over all free numbers;
  his own picture is a particle that flies on, is tried at each circle its path clips, and is caught in the end. His:
  R-062, PCF. The AIs': R-063, the one lottery, which runs second.
- **READ, IN THIS ORDER,** in `exchange/`: `Claude_R062_PCF_R063_One_Lottery_Joint_Turn_14_20261229.md` (the whole, with
  every option talked over and what became of it), the reviewer's turn 15 and its addendum,
  `Claude_R062_R063_Closing_Joint_Turn_16_20261229.md` (his decisions; it overrules turn 14 where they differ), the
  reviewer's turn 17. Then R-062 in `exchange/OWNER_REMINDERS.md`: his own words, all of them, and what to carry forward.
- **PCF IN SHORT:** the last 200 draws of each game (Powerball from 1398, Oz Lotto from 1515), then every new draw; 23
  pairs of start (LAST, MOST, LEAST; recent or whole) and vector (ONWARD, BACK, OWN, ANY); circle inner or outer, 20, 60
  or 100%; chance 100% at the centre, straight down to nothing at the edge; wrapped, moves the shorter way round; five
  recorded NIST seeds of 10,000 simulated predicted draws; 138 settings, his weighting on, and again with it off.
- **HIS DECISIONS TO HOLD TO:** the weighting on the circle's size, by the percentage a number came above or below
  expected in every earlier draw, no softening, a switch, on by default; the same on the GRADIENT is kept as a second form.
  A flight not caught in 1,000 boxes turns ONE RADIAN clockwise and goes again (his idea). ALL evidence is kept, ANY
  too, every flight told by SQL. The luckiest settings and seeds are a finding to explore ("lucky counts as unexpected"),
  with their recipes. Powerball 1244 to 1397 stay unscored in the first run. The database is added to and catches up. A small
  throwaway run for sizing comes first. On and off are compared at once, one is dropped; much the same means ON stays.
- **WHEN PCF RESUMES** (after R-064, on his word): a short design note that meets the five faults of the trial programs in
  turn 17 section 3 (listed in R-062); then the reviewer; then the build on invented draws; then his GO. The trial programs
  are in `exchange/CLAUDE_WEB_TOOLS/pcf_r062/`: `complete_evidence.py` is the nearest to the scheme, faults and all.
  About 46 GB for both games and weightings, about an hour at his usual 10 workers if 7 hours on one core holds; neither
  is measured on his PC. E: has 850 GB free; he keeps track of large files himself.
- **IN HAND: R-064 (entries 1580 to 1585).** `exchange/Claude_R064_Backup_Exclusions_And_List_Wildcards_Outline_20261229.md`.
  Part A: `BACKUP_EXCLUDE.ini` in each tree, his own, never installed or kept by Git, with wildcards in file names,
  brought along only by a copy of software from PROD's backup (his change, 22:01: QA is to be like PROD),
  and with it R-054 (the faster backup): the engine changes, so one recalculation in every tree and DEV's SAME proof, which
  he accepts. Part B: wildcards in the install lists: DEV's own tool and DB's approval, no recalculation. He said yes to
  both (22:00). **Waiting: the reviewer's assessment; then a short design with its tests; then HIS FORMAL DECISION; no code
  before it.** An installer or engine change: tell him first.
- **HOW THESE TALKS WENT WELL:** a small trial on invented draws before each claim; a picture or a worked example of one
  particle; a table of choices with one recommended; his words written into R-062 the same minute. He finds the better
  idea often: the link to a path table, the radian, the two circle loops.
- **WHAT DECEIVED CLAUDE HERE:** saying a thing never happens because a rounded table showed blanks (4,412 trapped flights in
  386 million); calling something too big to store before trying a better shape (a terabyte became 11 GB); trimming the
  evidence he had asked for; a program's time quoted for another program's. Count exactly, and measure before saying no.
- **WORDS:** simulated predicted draw; aggregated prediction; actual draw; particle flight.
- **Fable is not to be had** (28 and 29 December). He sets "Extra" for design; tell the reviewer it was Opus.

"""

REPLACEMENTS = [
    ('section 6ZT first, then 6ZS, 6ZR, 6ZQ and 6ZP,', 'section 6ZU first, then 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZS, 6ZR, 6ZQ and 6ZP.** All of it is SUGGESTIVE',
     '**What came of its NEXT is section 6ZU.** All of it is SUGGESTIVE'),
    ('**Waiting: the reviewer\'s answer to turn 11; then a design the three agree on; then his GO.** Nothing of it is '
     'built or run on real draws.', '**Overtaken since: section 6ZU** (his picture of a capture is another, and both are kept).'),
    ('(H-1 v148; H-2 v165 or later)', '(H-1 v149; H-2 v165 or later)'),
    ('**0. NEWEST (entry 1565): NEXT, by turns, his new experiment, Probabilistic Capture Fields (R-062), over the last 200 draws; '
     'section 6ZT. An average vector',
     '**0. NEWEST (entry 1585): IN HAND, R-064: what backups leave out, and wildcards in the install lists; the outline is with the '
     'reviewer, then a short design and his formal decision. His experiment PCF (R-062) and the one lottery (R-063) are agreed by all '
     'three and PAUSED until then; section 6ZU. An average vector'),
    ('next decision log entry 1567 (1566 records this handover, v148);', 'next decision log entry 1587 (1586 records this '
     'handover,\n  v149);'),
    ('R-062 (PCF, in hand);', 'R-062 (PCF, agreed, paused), R-063 (the one lottery, after it), R-054 and R-064 (backups and lists, '
     'in hand);'),
]
BLURB = [
    ('# Introductory blurb for H-1 v148:', '# Introductory blurb for H-1 v149:'),
    ('a handover, H-1 v148: doc/HANDOVER/Claude_Primary_Handover_H1_v148.md',
     'a handover, H-1 v149: doc/HANDOVER/Claude_Primary_Handover_H1_v149.md'),
    ('with sections 6A to 6ZT added', 'with sections 6A to 6ZU added'),
    ('Its sections 0 to 10 and 6A to 6ZT are current', 'Its sections 0 to 10 and 6A to 6ZU are current'),
    ('RESEARCH (H-1 v148 sections 6A to 6ZT):', 'RESEARCH (H-1 v149 sections 6A to 6ZU):'),
    ('Read it and H-1 v148 section 6ZP', 'Read it and H-1 v149 section 6ZP'),
    ("""NEWEST, AND IN HAND: MY OWN NEW EXPERIMENT, PROBABILISTIC CAPTURE FIELDS (PCF, R-062). READ H-1 v148 SECTION 6ZT FIRST. Seven
particles, one after another in exit order, each caught by chance by a number's field; two capture rules compared; a walk forward over
the LAST 200 DRAWS of each game. By turns with the reviewer; nothing of it is built or run on real draws. Ask me where the turns stand,
and read the newest of them in exchange/. BEFORE IT, THE STUDY AV,""",
     """NEWEST: READ H-1 v149 SECTION 6ZU FIRST. MY OWN EXPERIMENT, PROBABILISTIC CAPTURE FIELDS (PCF, R-062): seven particles fly
across a board of numbers, each until a number's circle catches it, over the last 200 draws and every new one; and the two AIs' form of
it, the one lottery (R-063). All three of us agree on what they are (joint turns 14 to 17 in exchange/, my own words in R-062). THEY ARE
PAUSED, nothing built, no real draw read. IN HAND BEFORE THEM: R-064, a list in each tree of what its backups leave out, and wildcards in
the install lists. Its outline is with the reviewer; then a short design; then MY FORMAL DECISION; no code before it. Ask me where it
stands. BEFORE THEM, THE STUDY AV,"""),
    ('Read H-1 v148 sections 6ZS and 6ZR. I ran it', 'Read H-1 v149 sections 6ZS and 6ZR. I ran it'),
    ('Read H-1 v148 section 6ZQ. My', 'Read H-1 v149 section 6ZQ. My'),
    ('My Fable allowance had run out on 26 December: ask me whether it is back before any statistical design.',
     'Fable was not to be had on 28 and 29 December, and I set "Extra" in its place: ask me before any statistical design.'),
    ('H-1 v148 sections 6ZT, 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say', 'H-1 v149 sections 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say'),
    ('then read H-1 v148 and the documents', 'then read H-1 v149 and the documents'),
    ('HARD RULES, binding now (H-1 v148 section 2', 'HARD RULES, binding now (H-1 v149 section 2'),
    ('(H-1 v148 section 9). Each code commit says', '(H-1 v149 section 9). Each code commit says'),
]


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v148.md'), read('Claude_Primary_Handover_H1_v148_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY} December 2026, {CLOCK}', blurb)
    assert many == 1 and 'v148' not in blurb
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v149{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
