"""Make H-1 v150 and its introductory blurb from v149: a new section 6ZV (entries 1586 to 1600: R-064 built and paused, infrastructure
apart from research, the trial), the rest by named replacements, each found exactly once (line breaks apart).
Nothing is written before every check has passed.   Run:  python3 -B make_h1_v150.py <DAY> <HH:MM>"""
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

HEADER = f"""# H-1 v150 - the Claude web chat's handover (H-1 v149 with a new section 6ZV: R-064 built and paused, the regrouping)

Version v150, {DAY} December 2026, {CLOCK}: H-1 v149 with a new section 6ZV (entries 1586 to 1600) and the lines of
sections 0, 1, 6ZU, 8 and 9 that it touches put right: **R-064 is built on main and PAUSED BY THE OWNER, because its files lay
in the research folder; both AIs agree with his grouping (infrastructure, research, DB); the move has been tried in the
cloud and works; the one plan paper is with the reviewer, then the owner's to decide. NO PULL OF DEV and NO HELPER 1
until then**. Nothing else changed. Read 6A to 6ZV after section 6.
**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a
session that reported Opus 5.6.

H-1 v149's header, kept:
"""
MARK = 'Version v149, 29 December 2026, '

NEW = """## 6ZV. Since H-1 v149: R-064 BUILT AND PAUSED; INFRASTRUCTURE APART FROM RESEARCH (1586 to 1600)

**This is the latest. Read it first, then 6ZU, 6ZT, 6ZS and 6ZR.**

- **THE TWO HOLDS. While R-064 is paused NOTHING IS PULLED on the owner's PC,** papers included, because DEV lies inside the
  repository; **and helper 1 (`1_Flag_And_Release_3900X.bat`) is not run,** because it begins with a pull. The trees are
  sound as they are: all four hold `RELEASE_3900X_20261228_182022` (its software: `db9820c4`).
- **R-064, APPROVED AND BUILT.** RAT-200: `BACKUP_EXCLUDE.ini` in each tree, the faster backups (ZIP level 6),
  `experiment_db_root` in the settings. RAT-201: wildcards in the install lists. Design:
  `exchange/Claude_R064_Short_Design_v0_2_20261230.md`. Code on main: `21b3e625`, `a4380b62`, `29f75342`, `2a1a9028`; the
  reviewer has passed it. Evidence: `exchange/CLAUDE_WEB_TOOLS/r064/`. He accepted the tests of the changed parts in place
  of the whole suite (entry 1593).
- **WHY HE PAUSED IT (30 December, 17:09 and 19:50):** "we need to examine what we have done by spreading infrastructure type
  files all over the place"; "a backuper is a backuper. an installer is an installer. it seems both share some code.
  none are specifically research. we need to take a very hard look at what we have done. I am unwilling to do go ahead
  with what we have in place." Claude had put the new files into `src/research`. R-064 goes in only with the regrouping.
- **THE JOINT TURNS,** all in `exchange/`, `..._Infrastructure_And_Research_Joint_Turn_N_20261230.md`: ChatGPT's 1, 3 and 5,
  Claude's 2 (with its addendum) and 4. **They are superseded by THE ONE PAPER,**
  `exchange/Claude_Infrastructure_And_Research_Plan_v0_1_20261230.md`: read that; its section 3 is the list of differences
  from what he decided, its section 6 the transitions, its section 10 the order of work.
- **THE GROUPING:** a new top folder `infrastructure` with `shared`, `backup`, `installer` and `deploy`; `src` keeps its name and is
  Research; `DB` as now. What makes a database of its own belongs in `DB` (PCF: `DB/experiments/PCF`, never `src`).
- **THE TRIAL (his "yes please", 20:23; entry 1600):** `exchange/CLAUDE_WEB_TOOLS/infra_trial/`. `move.py`, `wire.py` and
  `tests_fix.py` make the move on a throwaway copy of `d2f7a1c4`; `transitions.py` then runs today's released software and
  the moved software against each other, each by its own commands: 69 of 69 checks. Linux only, invented draws, no BAT.
- **THREE THINGS NOT TO LOSE FROM IT:** (1) the installed record's "launchers" fingerprint also covers the files of the two new
  folders: that alone makes today's copier refuse a new backup, and leaves today's trees and backups sound; no extra line
  in the record. (2) The import names are written in full (`infrastructure.shared.settings`): with short ones a file
  of the owner's called `backup.py` beside his own DB script was hidden by ours. (3) The release that brings the move must
  carry DB, or the old DB programs do not start.
- **NEXT:** the reviewer reads the paper (its section 12 has three questions); then THE OWNER DECIDES; then the code, by hand,
  two commits pushed together; the reviewer's reading; the runner's rulebook (it forbids programs by their path); a
  rehearsal on his PC, with his word; the real trees, each step with his word. Then his own `BACKUP_EXCLUDE.ini` files and
  `experiment_db_root` lines, and PCF resumes (section 6ZU).
- **WHAT DECEIVED CLAUDE HERE:** putting files where the code was easiest to reach, not where they belong; starting DEV's whole
  test suite without assessing it (he asked "do you REALLy need to run the full test suite ?"); a count or a claim written
  before its check had run (one row of the trial had only one real method working in it; found on rereading, and
  put right before the commit). A static reading by two AIs missed what one afternoon's trial showed: try it.

"""

REPLACEMENTS = [
    ('section 6ZU first, then 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,', 'section 6ZV first, then 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZT, 6ZS and 6ZR.** Nothing here is built, and no real draw was read for it.',
     '**What came of R-064 is section 6ZV; PCF stands as written here.** Nothing here is built, and no real draw was read for it.'),
    ('**Waiting: the reviewer\'s assessment; then a short design with its tests; then HIS FORMAL DECISION; no code before it.** An '
     'installer or engine change: tell him first.', '**Overtaken since: section 6ZV** (approved, built, paused).'),
    ('(H-1 v149; H-2 v165 or later)', '(H-1 v150; H-2 v165 or later)'),
    ('**0. NEWEST (entry 1585): IN HAND, R-064: what backups leave out, and wildcards in the install lists; the outline is with the '
     'reviewer, then a short design and his formal decision. His experiment PCF (R-062) and the one lottery (R-063) are agreed by all '
     'three and PAUSED until then; section 6ZU. An average vector',
     '**0. NEWEST (entry 1600): R-064 (what backups leave out, wildcards in the install lists) is built and PAUSED until infrastructure '
     'has a home apart from research; the plan paper is with the reviewer, then the owner\'s to decide; NO PULL OF DEV and NO HELPER 1 '
     'until then; section 6ZV. His experiment PCF (R-062) and the one lottery (R-063) are agreed by all three and PAUSED until that is '
     'in; section 6ZU. An average vector'),
    ('next decision log entry 1587 (1586 records this handover, v149);', 'next decision log entry 1602 (1601 records this '
     'handover,\n  v150);'),
]
BLURB = [
    ('# Introductory blurb for H-1 v149:', '# Introductory blurb for H-1 v150:'),
    ('a handover, H-1 v149: doc/HANDOVER/Claude_Primary_Handover_H1_v149.md',
     'a handover, H-1 v150: doc/HANDOVER/Claude_Primary_Handover_H1_v150.md'),
    ('with sections 6A to 6ZU added', 'with sections 6A to 6ZV added'),
    ('Its sections 0 to 10 and 6A to 6ZU are current', 'Its sections 0 to 10 and 6A to 6ZV are current'),
    ('RESEARCH (H-1 v149 sections 6A to 6ZU):', 'RESEARCH (H-1 v150 sections 6A to 6ZV):'),
    ('Read it and H-1 v149 section 6ZP', 'Read it and H-1 v150 section 6ZP'),
    ('NEWEST: READ H-1 v149 SECTION 6ZU FIRST. MY OWN EXPERIMENT,',
     'NEWEST: READ H-1 v150 SECTION 6ZV FIRST. R-064 (a list in each tree of what its backups leave out; wildcards in the install lists) '
     'is built on main and I HAVE PAUSED IT, because infrastructure files were spread into the research folder. Both of you agree with my '
     'grouping, the move has been tried in the cloud and works, and one plan paper is with the reviewer, then MINE TO DECIDE. UNTIL THEN I '
     'PULL NOTHING AND DO NOT RUN HELPER 1. Ask me where it stands. THEN (section 6ZU) MY OWN EXPERIMENT,'),
    ('IN HAND BEFORE THEM: R-064, a list in each tree of what its backups leave out, and wildcards in the install lists. Its outline is '
     'with the reviewer; then a short design; then MY FORMAL DECISION; no code before it. Ask me where it stands. BEFORE THEM, THE STUDY',
     'BEFORE THEM, THE STUDY'),
    ('Read H-1 v149 sections 6ZS and 6ZR. I ran it', 'Read H-1 v150 sections 6ZS and 6ZR. I ran it'),
    ('Read H-1 v149 section 6ZQ. Fable', 'Read H-1 v150 section 6ZQ. Fable'),
    ('H-1 v149 sections 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say', 'H-1 v150 sections 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say'),
    ('then read H-1 v149 and the documents', 'then read H-1 v150 and the documents'),
    ('HARD RULES, binding now (H-1 v149 section 2', 'HARD RULES, binding now (H-1 v150 section 2'),
    ('(H-1 v149 section 9). Each code commit says', '(H-1 v150 section 9). Each code commit says'),
]


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v149.md'), read('Claude_Primary_Handover_H1_v149_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY} December 2026, {CLOCK}', blurb)
    assert many == 1 and 'v149' not in blurb
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v150{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
