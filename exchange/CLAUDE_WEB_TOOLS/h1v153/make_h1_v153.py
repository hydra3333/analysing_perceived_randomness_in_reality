"""Make H-1 v153 and its introductory blurb from v152: a new section 6ZY (entries 1616 to 1628: RAT-202 proved, released and in all
four trees; next PCF), the rest by named replacements, each found exactly once (line breaks apart).
Nothing is written before every check has passed.   Run:  python3 -B make_h1_v153.py "<day month year>" <HH:MM>"""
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

HEADER = f"""# H-1 v153 - the Claude web chat's handover (H-1 v152 with a new section 6ZY: RAT-202 in all four trees)

Version v153, {DAY}, {CLOCK}: H-1 v152 with a new section 6ZY (entries 1616 to 1628) and the lines of sections 0,
5, 6ZX, 7, 8 and 9 that it touches put right: **RAT-202 is proved (SAME), released and in all four trees, accepted by
the reviewer, with no hold left. Next: PCF (R-062), step 1, the one consolidated specification**. Nothing else changed.
Read 6A to 6ZY after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry
1417, in a session that reported Opus 5.6.

H-1 v152's header, kept:
"""
MARK = 'Version v152, 31 December 2026, '

NEW = """## 6ZY. Since H-1 v152: RAT-202 PROVED, RELEASED, IN ALL FOUR TREES (1616 to 1628); NEXT, PCF

**This is the latest. Read it first, then 6ZX, 6ZW, 6ZV, 6ZU (PCF) and 6ZT.**

- **WHERE IT STANDS:** all four trees hold `RELEASE_3900X_20261231_213055`: engine `ea1f36c533b7`, updater `ea004e48e522`, reporting
  `889e42ed1512`, root files `04c0346402be`, shared and backup `31ab8b37d4ea`, installer `e73224012d30`; the database software
  `0af1d4bfc628`; 106 methods. The reviewer's final PASS is entry 1629. **He has no hold left, and nothing is owed before PCF** but
  the small things below.
- **THE PROOF (entry 1619):** DEV's own job, then RESULT: SAME against the backup made before the pull, every criterion of the
  manual's 6.3 met; E_68's reports the same, byte for byte, in DEV, QA and the 3900X's PROD. On the i5 he deleted the old ones and so
  did not compare: left so, both AIs agree.
- **HIS LIST (entry 1620):** he had written the project's own files into `DB_INSTALL_OWNER.ini`; the release would have
  refused. The two lists are added together, and a name on both is a STOP. He likes that ("so no silent issue arises"): keep it.
- **THE SETTINGS EXAMPLE (entry 1624):** `ENVIRONMENT.example.ini` is in his layout: every setting switched off by a `;` with no
  space after it. It cost a second release and a second QA. `BACKUP_EXCLUDE.ini` in a tree is a plain copy of the supplied
  example: it leaves nothing out until he takes a `;` away. No install writes either.
- **HIS COMMITS:** he uses `git add -A`, helper 1 suggests it, and more than once it has taken in a tidy-up of DEV's `DB`. Look at each of
  his commits. The first real AV run's report pair, the only test, is kept in `exchange/AV_FIRST_REAL_RUN_20261228/`.
- **SMALL THINGS LEFT:** `BACKUP_EXCLUDE.ini` in both PRODs (and DEV's, not seen); the i5's `experiment_db_root` line
  (`E:\\a_p_r_i_r\\EXPERIMENT_DB\\PROD`; its folder is made); the 3900X's lines are written and right
  (`D:\\a_p_r_i_r\\EXPERIMENT_DB\\DEV`, `\\QA`, `\\PROD`). **A free check of the two PCs:** at draws 1598 and 1715
  the 3900X's PROD should give the i5's OV-1 scores to the last digit,
  0.989797861376 and 0.986955321394, and E_68's forward test -0.269 and -0.186 bits. `DB_INSTALL_OWNER.ini` still says "No
  wildcards": his to change. For him later: whether a copy of data should refuse a game's results folder that is a link.
- **NEXT, PCF (R-062), in seven steps (entry 1626):** 1. ONE consolidated specification with the five corrections; 2. a preliminary
  architecture WITH a first draft of the database's tables and its crow's-foot diagram, for him to look at; 3. a small disposable trial on
  his 3900X, size and speed together, its own GO, the corrected NumPy timed first, a compiler only if it is too slow; 4. both AIs
  recommend, he decides; 5. the detailed design; 6. review and his ratification; 7. build, test, trial.
- **READ BEFORE STEP 1:** R-062 and R-063 in the reminders, WHOLE (his own words); joint turns 14 to 17;
  `exchange/ChatGPT_R062_PCF_Reporting_And_Parameter_Sweep_Addendum_20261231.md` (how he wants to see and rank the results);
  `exchange/ChatGPT_R062_PCF_Windows_Acceleration_Discussion_20261231.md`. SQL Server is parked.
- **PCF'S DOCUMENTS (his words):** "good db documentation (ERD with crows feet, table/view/field descriptions etc) which I reckon should
  also be done here and updated as it evolves": made by a program from the database's own definitions, with a test, as in R-052.

"""

REPLACEMENTS = [
    ('section 6ZX first, then 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,',
     'section 6ZY first, then 6ZX, 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZW, 6ZV, 6ZU, 6ZT, 6ZS and 6ZR.** - **WHERE IT STANDS:** the real DEV has',
     '**What came of it is section 6ZY: proved, released, in all four trees.**\n\n- **WHERE IT STOOD THEN:** the real DEV has'),
    ('both PRODs `RELEASE_3900X_20261226_002644`, the same software (section 6ZO).**',
     'both PRODs `RELEASE_3900X_20261226_002644`, the same software (section 6ZO).** **Since 31 December, all four trees: '
     '`RELEASE_3900X_20261231_213055` (RAT-202, section 6ZY).**'),
    ('(manual 6.3, `deploy\\compare_science_with_backup.py` against',
     '(manual 6.3, `infrastructure\\deploy\\compare_science_with_backup.py` against'),
    ('Lotto 1714** (entries 1462, 1467, 1470 and 1472), with 106 methods in every tree.',
     'Lotto 1714** (entries 1462, 1467, 1470 and 1472), with 106 methods in every tree; the i5\'s PROD through 1598 and 1715 since 31 '
     'December (entry 1628).'),
    ('(H-1 v152; H-2 v165 or later)', '(H-1 v153; H-2 v167 or later)'),
    ('**0. NEWEST (entry 1615): infrastructure has its home apart from research, R-064 with it (RAT-202): in the real DEV, passed by the '
     'reviewer, rehearsed on Windows; next DEV\'s job and the SAME proof on the owner\'s go; until then nothing runs in DEV, and no '
     'helper 1 or 4; section 6ZX. His experiment PCF (R-062) and the one lottery (R-063) are agreed by all three and PAUSED until that is '
     'in; section 6ZU.',
     '**0. NEWEST (entry 1629): infrastructure has its home apart from research, R-064 with it (RAT-202): in all four trees, accepted by '
     'the reviewer; section 6ZY. NEXT: his experiment PCF (R-062), agreed by all three: step 1 of seven, the one consolidated '
     'specification; then the one lottery (R-063); sections 6ZY and 6ZU.'),
    ('next decision log entry 1617 (1616 records this handover, v152); the next free RAT is RAT-204; the next local-runner task is T056;',
     'next decision log entry 1630 (1629 records this handover,\n  v153); the next free RAT is RAT-204; '
     'the next local-runner task is T058;'),
]
BLURB = [
    ('# Introductory blurb for H-1 v152:', '# Introductory blurb for H-1 v153:'),
    ('H-2 v165 or later)', 'H-2 v167 or later)'),
    ('a handover, H-1 v152: doc/HANDOVER/Claude_Primary_Handover_H1_v152.md',
     'a handover, H-1 v153: doc/HANDOVER/Claude_Primary_Handover_H1_v153.md'),
    ('with sections 6A to 6ZX added on 13 to 31 December)', 'with sections 6A to 6ZY added since 13 December)'),
    ('Its sections 0 to 10 and 6A to 6ZX are current', 'Its sections 0 to 10 and 6A to 6ZY are current'),
    ('results through Powerball 1597 and Oz Lotto 1714 in every tree when last looked at.',
     'results through Powerball 1597 and Oz Lotto 1714 when last looked at (the i5: 1598 and 1715).'),
    ('RESEARCH (H-1 v152 sections 6A to 6ZX):', 'RESEARCH (H-1 v153 sections 6A to 6ZY):'),
    ('Read it and H-1 v152 section 6ZP', 'Read it and H-1 v153 section 6ZP'),
    ('NEWEST: READ H-1 v152 SECTION 6ZX FIRST. Infrastructure files have a folder of their own (RAT-202), with R-064 in it (a list in each '
     'tree of what its backups leave out; wildcards in the install lists). The reviewer has passed it, I have pulled it into DEV, and the '
     'rehearsal on Windows passes. NEXT IS STEP SHEET 2, DEV\'s job and the SAME proof, on my go. UNTIL THEN NOTHING RUNS IN DEV, AND I DO '
     'NOT RUN HELPER 1 OR 4. No release or install without a go of its own. Ask me where it stands. THEN (section 6ZU) MY OWN EXPERIMENT,',
     'NEWEST: READ H-1 v153 SECTION 6ZY FIRST. Infrastructure files have a folder of their own (RAT-202), with R-064 in it (a list in each '
     'tree of what its backups leave out; wildcards in the install lists): proved, released and IN ALL FOUR TREES, accepted by the '
     'reviewer. No release or install without a go of its own. NEXT (sections 6ZY and 6ZU) MY OWN EXPERIMENT,'),
    ('THEY ARE PAUSED, nothing built, no real draw read.', 'NOTHING IS BUILT AND NO REAL DRAW IS READ. STEP 1 OF SEVEN IS NEXT: one '
     'consolidated specification with the five corrections and how I want to see the results; read R-062 and R-063 in '
     'exchange/OWNER_REMINDERS.md WHOLE first. The small trial on my PC needs a GO of its own. I want its database documented as '
     'well as R-052\'s, from the first draft on. Ask me where it stands.'),
    ('Read H-1 v152 sections 6ZS and 6ZR. I ran it', 'Read H-1 v153 sections 6ZS and 6ZR. I ran it'),
    ('Read H-1 v152 section 6ZQ. Fable', 'Read H-1 v153 section 6ZQ. Fable'),
    ('The newest release is RELEASE_3900X_20261228_182022, in every tree.',
     'The newest release is RELEASE_3900X_20261231_213055, in every tree.'),
    ('(its rulebook v0.13)', '(its rulebook v0.14)'),
    ('H-1 v152 sections 6ZX, 6ZW, 6ZV, 6ZU,', 'H-1 v153 sections 6ZY, 6ZX, 6ZW, 6ZV, 6ZU,'),
    ('then read H-1 v152 and the documents', 'then read H-1 v153 and the documents'),
    ('HARD RULES, binding now (H-1 v152 section 2', 'HARD RULES, binding now (H-1 v153 section 2'),
    ('(H-1 v152 section 9). Each code commit says', '(H-1 v153 section 9). Each code commit says'),
]


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v152.md'), read('Claude_Primary_Handover_H1_v152_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY}, {CLOCK}', blurb)
    assert many == 1 and 'v152' not in blurb
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v153{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
