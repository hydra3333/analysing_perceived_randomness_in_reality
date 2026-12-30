"""Make H-1 v151 and its introductory blurb from v150: a new section 6ZW (entries 1601 to 1604: the plan approved, written into
DEV's code, waiting for the reviewer), the rest by named replacements, each found exactly once (line breaks apart).
Nothing is written before every check has passed.   Run:  python3 -B make_h1_v151.py <DAY> <HH:MM>"""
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

HEADER = f"""# H-1 v151 - the Claude web chat's handover (H-1 v150 with a new section 6ZW: the regrouping is in DEV's code)

Version v151, {DAY} December 2026, {CLOCK}: H-1 v150 with a new section 6ZW (entries 1601 to 1604) and the lines of
sections 0, 1, 6ZV, 7, 8 and 9 that it touches put right: **the owner approved the plan (RAT-202), and it is written into
DEV's code on main, R-064 in it; the reviewer now reads the code. NO PULL OF DEV and NO HELPER 1 until the owner says so**.
Nothing else changed. Read 6A to 6ZW after section 6.
**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a
session that reported Opus 5.6.

H-1 v150's header, kept:
"""
MARK = 'Version v150, 30 December 2026, '

NEW = """## 6ZW. Since H-1 v150: THE PLAN APPROVED AND WRITTEN: INFRASTRUCTURE APART FROM RESEARCH (1601 to 1604)

**This is the latest. Read it first, then 6ZV, 6ZU, 6ZT, 6ZS and 6ZR.**

- **THE TWO HOLDS STAND: nothing is pulled on the owner's PC, and helper 1 is not run,** until he says so. His yes covers
  the writing and the reviewer's reading only; every pull, run, rehearsal, approval, release and install is a word of its own.
- **RAT-202 (30 December, 23:42; entry 1603):** "1. yes 2. per your recommendation." The plan is
  `exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md`: its section 3 lists thirteen differences from what he
  had decided, its section 10 is the order of work. DEV is pulled BEFORE the rehearsal, straight after a `Backup.bat` in DEV.
- **THE CODE: `e13fd2d4` on main** (`git show -M`), with what was run in `exchange/CLAUDE_WEB_TOOLS/infra_build/` (its README
  first). **WHERE THINGS ARE NOW, wherever an older section of this handover, a ratified design or a paper gives the old
  place:** `src/research/` settings, tree_lock, package_list, installed_record and db_record, and `DB/system/db_times.py`
  (now `command_times.py`): `infrastructure/shared/`; `src/research/` backup and backup_exclude: `infrastructure/backup/`;
  `installer/` and `deploy/`: under `infrastructure/`. New: `shared/parts.py` (the one list of the two folders every tree
  is given and of the launchers, and their one fingerprint) and `shared/name_patterns.py` (the one matcher of `*`, `?`).
- **IT COSTS one full recalculation in every tree and DEV's SAME proof,** whose command is now
  `infrastructure\\deploy\\compare_science_with_backup.py`. The backup for it:
  `T:\\a_p_r_i_r_backups\\DEV\\DEV_3900X_20261230_100516_on_demand.zip`, good if nothing has run in DEV since. It is some
  400 MB smaller than the one of 28 December; he was asked whether databases were taken out of DEV's `DB` (not answered).
- **NEXT:** the reviewer's reading, corrections; the owner's word on the runner's rulebook v0.14
  (`exchange/Claude_Runner_Rulebook_v0_14_Candidate_20261231.md`; v0.13 is in force until then); a step sheet for the pull
  (first a look, in each tree, for a folder already called `infrastructure`); the runner's rehearsal, TASK_T056, rows A to J
  in short with the BATs and stand-ins of helpers 2a, 3 and 4; his live copies of the helpers compared with the masters.
  Then the plan's steps 5 to 7. The release must say that it carries DB. Helpers 3 and 4 only once PROD has it.
- **NOT PROVED:** Windows and the BATs, real results, DEV's whole suite (assess it before starting it; for R-064 he
  accepted the tests of the changed parts in its place, entry 1593).
- **WHAT DECEIVED CLAUDE HERE:** the trial's check that a change in `shared` recalculates nothing had watched no file (the
  reviewer found it; done again by the job's own count and by every forecast and score file). The tests had been started
  with more folders on the path than the manual gives: started as the manual says, each file by itself, two of them failed.
  Test the way it will be run.

"""

REPLACEMENTS = [
    ('then the code in `a_p_r_i_r_DEV/src/research/`, `installer/` and `deploy/`.',
     'then the code in `a_p_r_i_r_DEV/src/research/` and `a_p_r_i_r_DEV/infrastructure/`.'),
    ('section 6ZV first, then 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,', 'section 6ZW first, then 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZU, 6ZT, 6ZS and 6ZR.** - **THE TWO HOLDS.',
     '**What came of it is section 6ZW: approved, and written into DEV\'s code.**\n\n- **THE TWO HOLDS.'),
    ('- **NEXT:** the reviewer reads the paper (its section 12 has three questions); then THE OWNER DECIDES;',
     '- **NEXT, as it stood then:** the reviewer reads the paper (its section 12 has three questions); then THE OWNER DECIDES;'),
    ('`installer/` (the receiver, planner, copying, checks, start programs), `deploy/` (DEV\'s tools:',
     '`infrastructure/shared/` and `infrastructure/backup/` (what runs a tree; RAT-202, section 6ZW), `infrastructure/installer/` '
     '(the receiver, planner, copying, checks, start programs), `infrastructure/deploy/` (DEV\'s tools:'),
    ('| The proof tool | `a_p_r_i_r_DEV/deploy/compare', '| The proof tool | `a_p_r_i_r_DEV/infrastructure/deploy/compare'),
    ('(H-1 v150; H-2 v165 or later)', '(H-1 v151; H-2 v165 or later)'),
    ('**0. NEWEST (entry 1600): R-064 (what backups leave out, wildcards in the install lists) is built and PAUSED until infrastructure '
     'has a home apart from research; the plan paper is with the reviewer, then the owner\'s to decide; NO PULL OF DEV and NO HELPER 1 '
     'until then; section 6ZV.',
     '**0. NEWEST (entry 1604): infrastructure has its home apart from research, R-064 with it (RAT-202): written into DEV\'s code on '
     'main and with the reviewer; NO PULL OF DEV and NO HELPER 1 until the owner says so; section 6ZW.'),
    ('next decision log entry 1602 (1601 records this handover, v150); the next free RAT is RAT-200;',
     'next decision log entry 1606 (1605 records this handover,\n  v151); the next free RAT is RAT-203;'),
    ('R-054 and R-064 (backups and lists, in hand);', 'R-054 and R-064 (backups and lists, in the code of RAT-202);'),
]
BLURB = [
    ('# Introductory blurb for H-1 v150:', '# Introductory blurb for H-1 v151:'),
    ('a handover, H-1 v150: doc/HANDOVER/Claude_Primary_Handover_H1_v150.md',
     'a handover, H-1 v151: doc/HANDOVER/Claude_Primary_Handover_H1_v151.md'),
    ('with sections 6A to 6ZV added on 13 to 29 December', 'with sections 6A to 6ZW added on 13 to 31 December'),
    ('Its sections 0 to 10 and 6A to 6ZV are current', 'Its sections 0 to 10 and 6A to 6ZW are current'),
    ('RESEARCH (H-1 v150 sections 6A to 6ZV):', 'RESEARCH (H-1 v151 sections 6A to 6ZW):'),
    ('Read it and H-1 v150 section 6ZP', 'Read it and H-1 v151 section 6ZP'),
    ('NEWEST: READ H-1 v150 SECTION 6ZV FIRST. R-064 (a list in each tree of what its backups leave out; wildcards in the install lists) '
     'is built on main and I HAVE PAUSED IT, because infrastructure files were spread into the research folder. Both of you agree with my '
     'grouping, the move has been tried in the cloud and works, and one plan paper is with the reviewer, then MINE TO DECIDE. UNTIL THEN I '
     'PULL NOTHING AND DO NOT RUN HELPER 1. Ask me where it stands.',
     'NEWEST: READ H-1 v151 SECTION 6ZW FIRST. I had paused R-064 (a list in each tree of what its backups leave out; wildcards in the '
     'install lists), because infrastructure files were spread into the research folder. I have APPROVED THE PLAN that gives them a folder '
     'of their own (RAT-202); Claude has written it into DEV\'s code on main, and the reviewer reads it. I PULL NOTHING AND DO NOT RUN '
     'HELPER 1 until I say so; my yes covers no run, release or install. Ask me where it stands.'),
    ('Read H-1 v150 sections 6ZS and 6ZR. I ran it', 'Read H-1 v151 sections 6ZS and 6ZR. I ran it'),
    ('Read H-1 v150 section 6ZQ. Fable', 'Read H-1 v151 section 6ZQ. Fable'),
    ('H-1 v150 sections 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say',
     'H-1 v151 sections 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ, 6ZP and 6ZO say'),
    ('then read H-1 v150 and the documents', 'then read H-1 v151 and the documents'),
    ('HARD RULES, binding now (H-1 v150 section 2', 'HARD RULES, binding now (H-1 v151 section 2'),
    ('(H-1 v150 section 9). Each code commit says', '(H-1 v151 section 9). Each code commit says'),
]


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v150.md'), read('Claude_Primary_Handover_H1_v150_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY} December 2026, {CLOCK}', blurb)
    assert many == 1 and 'v150' not in blurb
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v151{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
