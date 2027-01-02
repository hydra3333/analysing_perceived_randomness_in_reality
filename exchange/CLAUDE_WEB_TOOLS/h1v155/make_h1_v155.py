"""Make H-1 v155 and its introductory blurb from v154: a new section 6ZZA (entries 1657 to 1665: PCF's whole design written, reviewed
and ratified, and the GO for step 7a), the rest by named replacements, each found exactly once (line breaks apart).
Nothing is written before every check has passed.   Run:  python3 -B make_h1_v155.py "<day month year>" <HH:MM>"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / 'doc/HANDOVER'
sys.path.insert(0, str(ROOT / 'exchange/CLAUDE_WEB_TOOLS/h1v147'))
sys.path.insert(0, str(ROOT / 'exchange/CLAUDE_WEB_TOOLS/h1v148'))
sys.path.insert(0, str(ROOT / 'exchange/CLAUDE_WEB_TOOLS/record_keeping'))
DAY, CLOCK = sys.argv[1:3]
from flow import flow  # noqa: E402
from make_h1_v147 import narrowed  # noqa: E402  (both read the same two words)
from make_h1_v148 import read, replaced  # noqa: E402

HEADER = f"""# H-1 v155 - the Claude web chat's handover (H-1 v154 with a new section 6ZZA: PCF's design ratified, 7a begun)

Version v155, {DAY}, {CLOCK}: H-1 v154 with a new section 6ZZA (entries 1657 to 1665) and the lines of sections 0,
6ZZ, 7, 8 and 9 that it touches put right: **PCF's whole design, v0.4, is written, reviewed twice and RATIFIED
(RAT-206), its baseline is v1.0, and the owner has given the GO to build A's programs in the cloud (step 7a), in four
parts, the reviewer reading each. Nothing runs on his PC before a GO of its own (7b)**. Nothing else changed. Read 6A
to 6ZZA after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at
entry 1417, in a session that reported Opus 5.6.

H-1 v154's header, kept:
"""
MARK = 'Version v154, 2 January 2027, '

NEW = flow("""## 6ZZA. Since H-1 v154: PCF'S WHOLE DESIGN RATIFIED (RAT-206), AND THE GO FOR STEP 7a (1657 to 1665)

**This is the latest. Read it first, then 6ZZ, 6ZY, 6ZX, 6ZW, 6ZV, 6ZU and 6ZT.**

- **HIS WORDS, 2 January, 16:00: "Ratified, and GO for 7a".** Ratified: `exchange/PCF/DESIGN/PCF_DESIGN.md` v0.4 with the eleven differences of its section 2 and the reviewer's notes of turn 33. The GO is for building A in the cloud and for nothing else.
- **READ WHOLE, IN THIS ORDER,** before a line of code: `exchange/PCF/PCF_BASELINE.md` (v1.0: what PCF is and must do, every requirement with its source), `exchange/PCF/DESIGN/PCF_DESIGN.md` (sections 1 to 6 in plain words, 7 to 15 exact, 16 what was tried), `exchange/PCF/PCF_OPEN_ITEMS.md` (the roadmap; **turn 33's notes for the build stand under T-19**; T-1 to T-20 and I-1 to I-10), then `DESIGN/pcf_definition.sql`, `pcf_checks.sql` and `PCF_DATABASE.md`. Joint turns 31 to 33 are the record of the review.
- **STEP 7a IN FOUR PARTS,** each pushed whole, with targeted tests, then read by the reviewer: 1 the rules, the paths and the flight in C, with the plain Python reference; 2 the database, one draw's work, the workers, the command, the checks; 3 the page, its text, the ZIP, the documents and the README; 4 the whole tried in the cloud (200 draws of both games, one worker and two; I-1, I-2, I-3; the invented worlds of T-4, the strong ones first). Where it stands: `exchange/CONTINUITY_NOW.md` and the last entries.
- **WHERE THE CODE GOES:** `a_p_r_i_r_DEV/DB/PCF/` and `a_p_r_i_r_DEV/tests/test_pcf_*.py`; on no install list; no engine file and no installer file changes. At the end of 7a one small change in the DB part, with an approval of its own, lets his DB commands open PCF's files, on the disk only.
- **WHAT HE DECIDED ON THE WAY** (all in the baseline v1.0): several workers from the start, with the project's own `work_pool.py`; the flight in C from the first day, ONE routine for A and B ("keeping a common code base is a good thing of itself"), plain Python for the tests alone; the number of repeats of B a line in the lists, 10,000 if it is missing, each number a database of its own; PCF stops if the results database is behind the tree's results, and names his existing `DB_BUILD.bat`; after a corrected draw a new database, no old ticket copied; "furthest from luck" as the page's name for it; B's taste at step 7b.
- **BEFORE 7b, TO BE TALKED OVER WITH HIM:** how he compiles the C file (entry 1661). He has Visual Studio 2026 and wants VS Code and a command line, no project or solution files, no Visual Studio window; the reviewer's paper of 31 December, section 4. `PCF_COMPILE.bat` is only a proposal. **B by itself on the i5** (Windows 10, two workers) is his leaning, decided at step 8 (I-10). He was told that PCF needs no Microsoft runtime.
- **THE TRIALS, all on invented draws in the cloud,** with their outputs: `exchange/CLAUDE_WEB_TOOLS/pcf_r062/` (`pcf_fly.c` and `one_routine.py`, the one C routine tried for A and B; `a_with_workers.py`; `b_repeats.py`, `b_memory.py`, `b_against_python.py`, `fly_for_windows.py`) and `exchange/PCF/DESIGN/` (`pcf_design_trial.py`, the whole of it in small, with 33 planted faults; `pcf_random_example.py`, the worked example of the named random numbers; `pcf_design_check.py`, which holds the design to the baseline: run it after any change of either). `PREVIEW/pcf_preview.py` is where the flying was first written.
- **MEASURED,** one cloud core, both games, 201 draws: A about 10 minutes and 1.3 GB with everything; B 52 minutes and 1.1 GB with the C routine, 110 without.
- **LESSONS:** (1) a check must begin from what should be there: twelve checks that looked only at what was there let eleven of the reviewer's twelve examples pass, because every planted fault had been of the kind they were written for. (2) Say what a time covers: 75 minutes for B had been its flying alone. (3) He thought A and B shared one code, and he was right that they should: when something is split in two, say so and ask. (4) Give kept things their own numbers, never the order they arrived in. (5) Compare the thing itself, not one form's index of it: 149 "differences" were none. (6) In C, keep a list of work and hand over whole tables once: a call for each piece made A five times slower.

""")

REPLACEMENTS = [
    ('section 6ZZ first, then 6ZY, 6ZX, 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,',
     'section 6ZZA first, then 6ZZ, 6ZY, 6ZX, 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZY, 6ZX, 6ZW, 6ZV, 6ZU and 6ZT.**',
     '**What came after it is section 6ZZA: PCF\'s whole design, ratified, and the GO for step 7a.**'),
    ('- **THE ROADMAP NOW:** 1 the baseline, done;', '- **THE ROADMAP AS IT STOOD THEN** (since: 5 and 6 done, 7a begun)**:** 1 the baseline, done;'),
    ('(H-1 v154; H-2 v168 or later)', '(H-1 v155; H-2 v169 or later)'),
    ('| `exchange/PCF/` (section 6ZZ): `PCF_BASELINE.md`, `PCF_OPEN_ITEMS.md`, `PREVIEW/`; the trials',
     '| `exchange/PCF/` (section 6ZZA): `PCF_BASELINE.md`, `PCF_OPEN_ITEMS.md`, `DESIGN/`, `PREVIEW/`; its programs '
     '`a_p_r_i_r_DEV/DB/PCF/`; the trials'),
    ('**0. NEWEST (entry 1656): his experiment PCF (R-062): baseline ratified, preview made and liked; IN HAND, the whole design, then '
     'the review and his ratification; nothing is built; section 6ZZ.',
     '**0. NEWEST (entry 1665): his experiment PCF (R-062): the whole design ratified (RAT-206); IN HAND, step 7a, A built in the cloud in '
     'four parts; nothing runs on his PC before his GO for 7b; section 6ZZA.'),
    ('next decision log entry 1658 (1657 records this handover, v154); the next free RAT is RAT-206; '
     'the next local-runner task is T058;',
     'next decision log entry 1667 (1666 records this handover, v155); the next free RAT is RAT-207; the next local-runner task is T058;'),
    ('R-062 (PCF, its design in hand),', 'R-062 (PCF, being built),'),
]
BLURB = [
    ('# Introductory blurb for H-1 v154:', '# Introductory blurb for H-1 v155:'),
    ('H-2 v168 or later)', 'H-2 v169 or later)'),
    ('a handover, H-1 v154: doc/HANDOVER/Claude_Primary_Handover_H1_v154.md',
     'a handover, H-1 v155: doc/HANDOVER/Claude_Primary_Handover_H1_v155.md'),
    ('with sections 6A to 6ZZ added since 13 December)', 'with sections 6A to 6ZZA added since 13 December)'),
    ('Its sections 0 to 10 and 6A to 6ZZ are current', 'Its sections 0 to 10 and 6A to 6ZZA are current'),
    ('RESEARCH (H-1 v154 sections 6A to 6ZZ):', 'RESEARCH (H-1 v155 sections 6A to 6ZZA):'),
    ('Read it and H-1 v154 section 6ZP', 'Read it and H-1 v155 section 6ZP'),
    ('NEWEST: READ H-1 v154 SECTION 6ZZ FIRST. Infrastructure files', 'NEWEST: READ H-1 v155 SECTION 6ZZA FIRST. Infrastructure files'),
    ('IN HAND (section 6ZZ) MY OWN EXPERIMENT,', 'IN HAND (sections 6ZZA and 6ZZ) MY OWN EXPERIMENT,'),
    ('exchange/PCF/PCF_BASELINE.md (ratified: RAT-204, RAT-205) and exchange/PCF/PCF_OPEN_ITEMS.md (the roadmap): read both whole. I have '
     'seen the preview of A and like its report. NOW: THE WHOLE DESIGN (step 5), with the project\'s own worker scheme in it from the '
     'start and the chances for more speed set out, C among them where reasonable; then the reviewer; then I ratify, or not. NOTHING IS '
     'BUILT, NO REAL DRAW IS READ, and every build and run needs a GO of its own.',
     'exchange/PCF/PCF_BASELINE.md (v1.0) and exchange/PCF/PCF_OPEN_ITEMS.md (the roadmap), and its design is '
     'exchange/PCF/DESIGN/PCF_DESIGN.md: read all three whole. On 2 January I RATIFIED THE DESIGN (RAT-206) AND GAVE THE GO FOR STEP 7a: '
     'A\'s programs are built in the cloud, in four parts, the reviewer reading each. NOTHING RUNS ON MY PC AND NO REAL DRAW IS READ: '
     'steps 7b, 7c and 7e each need a GO of their own, and before 7b we talk over how I compile the C file.'),
    ('Read H-1 v154 sections 6ZS and 6ZR. I ran it', 'Read H-1 v155 sections 6ZS and 6ZR. I ran it'),
    ('Read H-1 v154 section 6ZQ. Fable', 'Read H-1 v155 section 6ZQ. Fable'),
    ('H-1 v154 sections 6ZZ, 6ZY, 6ZX, 6ZW, 6ZV, 6ZU,', 'H-1 v155 sections 6ZZA, 6ZZ, 6ZY, 6ZX, 6ZW, 6ZV, 6ZU,'),
    ('then read H-1 v154 and the documents', 'then read H-1 v155 and the documents'),
    ('HARD RULES, binding now (H-1 v154 section 2', 'HARD RULES, binding now (H-1 v155 section 2'),
    ('(H-1 v154 section 9). Each code commit says', '(H-1 v155 section 9). Each code commit says'),
]


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v154.md'), read('Claude_Primary_Handover_H1_v154_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}\n## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY}, {CLOCK}', blurb)
    assert many == 1 and 'v154' not in blurb
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v155{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
