"""Make H-1 v152 and its introductory blurb from v151: a new section 6ZX (entries 1605 to 1615: read, corrected, pulled into DEV,
rehearsed on Windows; next DEV's job and the proof), the rest by named replacements, each found exactly once (line breaks apart).
Nothing is written before every check has passed.   Run:  python3 -B make_h1_v152.py <DAY> <HH:MM>"""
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

HEADER = f"""# H-1 v152 - the Claude web chat's handover (H-1 v151 with a new section 6ZX: pulled into DEV and rehearsed)

Version v152, {DAY} December 2026, {CLOCK}: H-1 v151 with a new section 6ZX (entries 1605 to 1615) and the lines of
sections 0, 6ZW, 8 and 9 that it touches put right: **RAT-202 is read, corrected and passed by the reviewer, pulled into the
real DEV, and rehearsed on Windows (TASK_T057, PASS). Next: DEV's own job and the SAME proof, on the owner's go. Until
then nothing runs in DEV, and neither helper 1 nor helper 4**. Nothing else changed. Read 6A to 6ZX after section 6.
**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a
session that reported Opus 5.6.

H-1 v151's header, kept:
"""
MARK = 'Version v151, 31 December 2026, '

NEW = """## 6ZX. Since H-1 v151: PASSED BY THE REVIEWER, PULLED INTO DEV, REHEARSED ON WINDOWS (1605 to 1615)

**This is the latest. Read it first, then 6ZW, 6ZV, 6ZU, 6ZT, 6ZS and 6ZR.**

- **WHERE IT STANDS:** the real DEV has the new software (pulled 31 December at `bf1526be`; DEV's last code commit is
  `908a3f99`). It has NOT run it. QA and both PRODs have the release of 28 December (`RELEASE_3900X_20261228_182022`) and go
  on as always. **NEXT: `exchange/Claude_RAT202_Step_Sheet_2_DEV_Job_And_Proof_20261231.txt`** (E_68's reports aside, the job
  with `--no-update`, E_68 compared, the proof), after the reviewer has read REPORT_T057 and the sheet, on the owner's go.
- **THE PROOF'S BACKUP:** `T:\\a_p_r_i_r_backups\\DEV\\DEV_3900X_20261231_141404_on_demand.zip`, made just before the pull. It
  takes the place of the one of 30 December in section 6ZW. Kept until every tree has the new release.
- **B2 TOOK THREE TURNS** (entries 1606, 1607, 1609): each time Claude closed only the routes the reviewer had named. Now one
  rule: every folder in `src`, `infrastructure/shared` and `infrastructure/backup` must be a real folder of the tree, or an
  install and a copy of software refuse by name (`receiver.check_replaced_folders`). A game's folder under
  `results/research` is not checked: his step sheets look for one; a refusal there is a small matter for him later.
- **THE STUDY E_68 (entries 1607, 1609; accepted by him, RAT-203):** the move changed its program's import lines, and its
  identity is that file's SHA-256, so it stops (CONTINUITY UNCERTAIN) until its earlier reports are moved aside, kept, ONCE IN
  EVERY TREE, before that tree's next job: `results\\studies\\E_068_before_RAT_202` (the manual, 6.3). It then makes a report to
  the last draw only. A test now holds the two fingerprints. Neither AI had seen it; the rehearsal's output showed it, as a
  warning under an exit code of 0.
- **RAT-203 (entry 1610):** the runner's rulebook v0.14 is in force; one item is added to the coding practices, section 6
  (before changing, moving or renaming a file ask what records its contents, name or place; try new software on old
  records; a warning is a finding).
- **THE REHEARSAL:** TASK_T056 stopped at the rehearsal's own fault (Git Bash's `tar` before Windows' own); TASK_T057 is it
  again, PASS: 37 cases by the real BATs, nine real junctions, 318 tests, none skipped. It uses invented results only.
- **HIS LISTS:** `DB_INSTALL_OWNER.ini` is his and changed on his PC (Git names it: leave it so). He had taken a remark out of
  `DB_INSTALL_PROJECT.ini` in QA and PROD, where DB_BUILD refuses a changed file; he put the installed file back.
- **THEN, EACH ON HIS GO:** step sheet 3: the approvals INFRA and DB, the release, which must say that it carries DB (and it
  reads his own list: look at it with him first); QA, the 3900X's PROD, the i5's PROD, E_68's reports aside in each;
  helpers 3 and 4 only once PROD has it; his `BACKUP_EXCLUDE.ini` files and `experiment_db_root` lines; then PCF (R-062).
- **HIS WORDS TO KEEP:** "do you really need to rerun the whole thing ?" (after a change of a test or a document run only
  what it touches). For the runner: Sonnet, medium effort, Ultracode off.

"""

REPLACEMENTS = [
    ('section 6ZW first, then 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,', 'section 6ZX first, then 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZV, 6ZU, 6ZT, 6ZS and 6ZR.** - **THE TWO HOLDS STAND: nothing',
     '**What came of it is section 6ZX: read, corrected, pulled and rehearsed.**\n\n- **THE TWO HOLDS, AS THEY STOOD THEN: nothing'),
    ('- **NEXT:** the reviewer\'s reading, corrections;', '- **NEXT, as it stood then:** the reviewer\'s reading, corrections;'),
    ('under its rulebook **v0.13** (RAT-199;', 'under its rulebook **v0.14** (RAT-203;'),
    ('(rulebook v0.13, RAT-199)', '(rulebook v0.14, RAT-203)'),
    ('(H-1 v151; H-2 v165 or later)', '(H-1 v152; H-2 v165 or later)'),
    ('**0. NEWEST (entry 1604): infrastructure has its home apart from research, R-064 with it (RAT-202): written into DEV\'s code on '
     'main and with the reviewer; NO PULL OF DEV and NO HELPER 1 until the owner says so; section 6ZW.',
     '**0. NEWEST (entry 1615): infrastructure has its home apart from research, R-064 with it (RAT-202): in the real DEV, passed by the '
     'reviewer, rehearsed on Windows; next DEV\'s job and the SAME proof on the owner\'s go; until then nothing runs in DEV, and no '
     'helper 1 or 4; section 6ZX.'),
    ('next decision log entry 1606 (1605 records this handover, v151); the next free RAT is RAT-203;',
     'next decision log entry 1617 (1616 records this handover,\n  v152); the next free RAT is RAT-204;'),
]
BLURB = [
    ('# Introductory blurb for H-1 v151:', '# Introductory blurb for H-1 v152:'),
    ('a handover, H-1 v151: doc/HANDOVER/Claude_Primary_Handover_H1_v151.md',
     'a handover, H-1 v152: doc/HANDOVER/Claude_Primary_Handover_H1_v152.md'),
    ('with sections 6A to 6ZW added on 13 to 31 December', 'with sections 6A to 6ZX added on 13 to 31 December'),
    ('Its sections 0 to 10 and 6A to 6ZW are current', 'Its sections 0 to 10 and 6A to 6ZX are current'),
    ('RESEARCH (H-1 v151 sections 6A to 6ZW):', 'RESEARCH (H-1 v152 sections 6A to 6ZX):'),
    ('Read it and H-1 v151 section 6ZP', 'Read it and H-1 v152 section 6ZP'),
    ('NEWEST: READ H-1 v151 SECTION 6ZW FIRST. I had paused R-064 (a list in each tree of what its backups leave out; wildcards in the '
     'install lists), because infrastructure files were spread into the research folder. I have APPROVED THE PLAN that gives them a folder '
     'of their own (RAT-202); Claude has written it into DEV\'s code on main, and the reviewer reads it. I PULL NOTHING AND DO NOT RUN '
     'HELPER 1 until I say so; my yes covers no run, release or install. Ask me where it stands.',
     'NEWEST: READ H-1 v152 SECTION 6ZX FIRST. Infrastructure files have a folder of their own (RAT-202), with R-064 in it (a list in each '
     'tree of what its backups leave out; wildcards in the install lists). The reviewer has passed it, I have pulled it into DEV, and the '
     'rehearsal on Windows passes. NEXT IS STEP SHEET 2, DEV\'s job and the SAME proof, on my go. UNTIL THEN NOTHING RUNS IN DEV, AND I DO '
     'NOT RUN HELPER 1 OR 4. No release or install without a go of its own. Ask me where it stands.'),
    ('Read H-1 v151 sections 6ZS and 6ZR. I ran it', 'Read H-1 v152 sections 6ZS and 6ZR. I ran it'),
    ('Read H-1 v151 section 6ZQ. Fable', 'Read H-1 v152 section 6ZQ. Fable'),
    ('H-1 v151 sections 6ZW, 6ZV, 6ZU,', 'H-1 v152 sections 6ZX, 6ZW, 6ZV, 6ZU,'),
    ('then read H-1 v151 and the documents', 'then read H-1 v152 and the documents'),
    ('HARD RULES, binding now (H-1 v151 section 2', 'HARD RULES, binding now (H-1 v152 section 2'),
    ('(H-1 v151 section 9). Each code commit says', '(H-1 v152 section 9). Each code commit says'),
]


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v151.md'), read('Claude_Primary_Handover_H1_v151_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY} December 2026, {CLOCK}', blurb)
    assert many == 1 and 'v151' not in blurb
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v152{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
