"""Make H-1 v154 and its introductory blurb from v153: a new section 6ZZ (entries 1630 to 1656: PCF's baseline ratified, its preview made
and approved; next the whole design), the rest by named replacements, each found exactly once (line breaks apart).
Nothing is written before every check has passed.   Run:  python3 -B make_h1_v154.py "<day month year>" <HH:MM>"""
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

HEADER = f"""# H-1 v154 - the Claude web chat's handover (H-1 v153 with a new section 6ZZ: PCF's baseline and preview)

Version v154, {DAY}, {CLOCK}: H-1 v153 with a new section 6ZZ (entries 1630 to 1656) and the lines of sections 0,
6ZY, 7, 8 and 9 that it touches put right: **PCF (R-062) is two experiments, A and B; its baseline is ratified
(RAT-204, RAT-205, now v0.9); its preview of A is made, and the owner likes its report. IN HAND: the whole design
(step 5), then the reviewer, then his ratification. Nothing is built**. Nothing else changed. Read 6A to 6ZZ after
section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in
a session that reported Opus 5.6.

H-1 v153's header, kept:
"""
MARK = 'Version v153, 1 January 2027, '

NEW = flow("""## 6ZZ. Since H-1 v153: PCF'S BASELINE RATIFIED, ITS PREVIEW MADE; NEXT, THE WHOLE DESIGN (1630 to 1656)

**This is the latest. Read it first, then 6ZY, 6ZX, 6ZW, 6ZV, 6ZU and 6ZT.**

- **PCF IS TWO EXPERIMENTS SINCE 1 JANUARY (entry 1638), separate and run independently, both on the real draws
  only.** A, R-062A, the single prediction: each combination of the loops makes ONE prediction for a draw, TOP (the
  seven caught first) and WORST (the same particles go on until seven numbers are left). B, R-062B, the aggregated
  one: 10,000 repeats added up. A is made first. It is an EXPERIMENT, not a method: out of the rankings and of Mode H.
- **TWO LIVING PAPERS ARE ALL OF IT,** in `exchange/PCF/`: `PCF_BASELINE.md` (what it is and must do; every
  requirement with its source) and `PCF_OPEN_ITEMS.md` (the roadmap, points for the design, checks, ideas kept, what
  is settled). Ratified at v0.8 (RAT-204, 2 January, 00:03); v0.9 takes in two decisions since. **Read both whole
  before you design or say what was decided.** Joint turns 18 to 30 are the record.
- **THE ROADMAP NOW:** 1 the baseline, done; 2 the preview, done ("I like that report", 2 January, 13:07); 3 and 4,
  the rough trial, left out (RAT-205), its checks moved to 7b and 8; **5 the whole design, IN HAND on his yes of
  13:09;** 6 the review and his ratification, with every difference in plain words; 7a build A and test it in the
  cloud (his GO); 7b shake the bottle on his PC, invented draws (his GO); 7c the first real run (his GO); 7d the
  report read by all three; 7e A joins the weekly job (his GO); 8 B, a taste first.
- **WHAT HE ASKED OF THE DESIGN at 13:09:** "also outlining opportunities for speed up (eg think the main preference
  was the existing multiprocessing design reuse - is that in the design initially ? I'd hope for yes) , C where
  reasonable etc)". So the project's own worker scheme (`src/research/work_pool.py`, with `workers` and `spread` in
  `ENVIRONMENT.ini`) is in the design from the START, one draw of one game a task, the main program alone writing; C
  comes after it, for B's flying above all. His earlier words: a "modular design ... conducive to the speedup options
  having a good chance of working as hoped".
- **THE DESIGN CORRECTIONS the reviewer's turn 29 brought are T-19 of the open items;** the report's addition he asked
  for is T-20 (the leaders' favourite numbers and the ticket they make); T-3a says why 1,000 boxes stays (closed
  loops).
- **THE PREVIEW,** `exchange/PCF/PREVIEW/`, begin with `PCF_PREVIEW.md`: draft tables (`pcf_definition.sql`), their
  diagrams and field report (`PCF_DATABASE.md`, made by `pcf_documents.py`), the sample report he likes
  (`PCF_SAMPLE_REPORT_A_INVENTED.html`, from `pcf_report.py` and `pcf_page.txt`), one prediction told by SQL. All on
  fair invented draws. **The sample databases (1.27 GB) are not in Git:** `pcf_preview.py <folder>` makes them again
  in about 8 minutes, the same to the last ticket.
- **THE REPORT'S FORM IS THE PATTERN FOR THE REAL ONE:** every section a question; What we did, What we found, What it
  means; the words change with the choices; blind luck in the tables; "Is that a lot?" answered "no, ordinary",
  "unusual" or "very unusual"; for the best of many, how many entries as good luck gives on average. He had found the
  first version "rather obscure". PLAIN ENGLISH IS AN OBJECTIVE OF HIS for what he reads.
- **MEASURED IN THE CLOUD:** A whole, 8 minutes and 1.27 GB for both games, 2.4 seconds for a new draw, a quarter of
  it storing and scoring; B's flying 75 minutes on one core in NumPy, 27 in C, 15 in C with two threads, the same
  numbers each time (`exchange/CLAUDE_WEB_TOOLS/pcf_r062/b_in_c.py`, `b_fly.c`). He finds A's speed satisfactory, and
  one to two hours for B, run seldom, acceptable.
- **HIS HUNCH, written down before any real run (entry 1655):** that the reversed vector may do better. Look at it as
  a question named beforehand.
- **R-065, his thought (entries 1651 to 1653):** each draw's reports of each game in one ZIP, made at once, which
  Windows 11 opens like a folder; for the next change of the reports, with R-053; PCF's own reports may take the form
  from the start. Tried: a ZIP comes out of a backup as the same ZIP.
- **ALSO DONE:** helpers 3 and 4 take PROD's newest backup, on-demand ones too (entry 1644); QA was copied from PROD,
  clean, through draws 1598 and 1715, and its OV-1 values equal the i5's to the last digit (entry 1645). The
  operations manual's guide still says "newest after-job backup" there: for its next change.
- **LESSONS OF THESE TWO DAYS:** (1) the two AIs had agreed that a number never drawn gets no circle without asking
  him, and he objected: what touches his idea is put to him. (2) A check that sorts both lists before comparing them
  does not prove an order: compare as it happened, and plant a fault. (3) A limit capped at 100% says nothing; say
  what luck gives on average. (4) He pauses blocks for the reviewer until he asks for one ("lets pause blurbs etc
  until we agree to generate one upon my request"). (5) A record that fails its check stays unrecorded while the
  commit beside it goes ahead: write, look, then commit; `record_keeping/wrap_entry.py` and `flow.py` now do the
  wrapping.

""")

REPLACEMENTS = [
    ('section 6ZY first, then 6ZX, 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,',
     'section 6ZZ first, then 6ZY, 6ZX, 6ZW, 6ZV, 6ZU, 6ZT, 6ZS, 6ZR, 6ZQ and 6ZP,'),
    ('**This is the latest. Read it first, then 6ZX, 6ZW, 6ZV, 6ZU (PCF) and 6ZT.**',
     '**What came after it is section 6ZZ: PCF\'s baseline and preview.**'),
    ('**NEXT, PCF (R-062), in seven steps (entry 1626):**', '**WHAT WAS NEXT THEN, PCF (R-062), in seven steps (entry 1626; the roadmap '
     'now is in 6ZZ):**'),
    ('(H-1 v153; H-2 v167 or later)', '(H-1 v154; H-2 v168 or later)'),
    ('3 copy PROD into QA (3900X), 3 update the i5\'s PROD, **4 copy PROD\'s data into DEV** (entry 1294);',
     '3 copy PROD into QA (3900X), 3 update the i5\'s PROD, **4 copy PROD\'s data into DEV** (entry 1294; 3 and 4 take PROD\'s newest '
     'backup of either kind since entry 1644);'),
    ('| R-052, the results database |', '| PCF (R-062), his experiment | `exchange/PCF/` (section 6ZZ): `PCF_BASELINE.md`, '
     '`PCF_OPEN_ITEMS.md`, `PREVIEW/`; the trials `exchange/CLAUDE_WEB_TOOLS/pcf_r062/`; the turns `exchange/*R062_PCF_Joint_Turn_*` |\n'
     '| R-052, the results database |'),
    ('**0. NEWEST (entry 1629): infrastructure has its home apart from research, R-064 with it (RAT-202): in all four trees, accepted by '
     'the reviewer; section 6ZY. NEXT: his experiment PCF (R-062), agreed by all three: step 1 of seven, the one consolidated '
     'specification; then the one lottery (R-063); sections 6ZY and 6ZU.',
     '**0. NEWEST (entry 1656): his experiment PCF (R-062): baseline ratified, preview made and liked; IN HAND, the whole design, then '
     'the review and his ratification; nothing is built; section 6ZZ. The one lottery (R-063) is parked. Before it: infrastructure apart '
     'from research, R-064 with it (RAT-202), in all four trees; section 6ZY.'),
    ('next decision log entry 1630 (1629 records this handover, v153); the next free RAT is RAT-204; the next local-runner task is T058;',
     'next decision log entry 1658 (1657 records this handover,\n  v154); the next free RAT is RAT-206; '
     'the next local-runner task is T058;'),
    ('R-061 (parked) and R-062 (PCF, agreed, paused), R-063 (the one lottery, after it),',
     'R-061 (parked) and R-062 (PCF, its design in hand), R-063 (the one lottery, parked), R-065 (reports in ZIPs),'),
]
BLURB = [
    ('# Introductory blurb for H-1 v153:', '# Introductory blurb for H-1 v154:'),
    ('H-2 v167 or later)', 'H-2 v168 or later)'),
    ('a handover, H-1 v153: doc/HANDOVER/Claude_Primary_Handover_H1_v153.md',
     'a handover, H-1 v154: doc/HANDOVER/Claude_Primary_Handover_H1_v154.md'),
    ('with sections 6A to 6ZY added since 13 December)', 'with sections 6A to 6ZZ added since 13 December)'),
    ('Its sections 0 to 10 and 6A to 6ZY are current', 'Its sections 0 to 10 and 6A to 6ZZ are current'),
    ('results through Powerball 1597 and Oz Lotto 1714 when last looked at (the i5: 1598 and 1715).',
     'results through Powerball 1597 and Oz Lotto 1714 when last looked at (QA and both PRODs: 1598 and 1715).'),
    ('RESEARCH (H-1 v153 sections 6A to 6ZY):', 'RESEARCH (H-1 v154 sections 6A to 6ZZ):'),
    ('Read it and H-1 v153 section 6ZP', 'Read it and H-1 v154 section 6ZP'),
    ('NEWEST: READ H-1 v153 SECTION 6ZY FIRST. Infrastructure files', 'NEWEST: READ H-1 v154 SECTION 6ZZ FIRST. Infrastructure files'),
    ('NEXT (sections 6ZY and 6ZU) MY OWN EXPERIMENT,', 'IN HAND (section 6ZZ) MY OWN EXPERIMENT,'),
    ('over the last 200 draws and every new one; and the two AIs\' form of it, the one lottery (R-063). All three of us agree on what they '
     'are (joint turns 14 to 17 in exchange/, my own words in R-062). NOTHING IS BUILT AND NO REAL DRAW IS READ. STEP 1 OF SEVEN IS NEXT: '
     'one consolidated specification with the five corrections and how I want to see the results; read R-062 and R-063 in '
     'exchange/OWNER_REMINDERS.md WHOLE first. The small trial on my PC needs a GO of its own. I want its database documented as well as '
     'R-052\'s, from the first draft on. Ask me where it stands.',
     'over the last 200 draws and every new one. It is TWO experiments: A, one prediction for each combination of the loops, made first; '
     'and B, 10,000 added up. Its two living papers are exchange/PCF/PCF_BASELINE.md (ratified: RAT-204, RAT-205) and '
     'exchange/PCF/PCF_OPEN_ITEMS.md (the roadmap): read both whole. I have seen the preview of A and like its report. NOW: THE WHOLE '
     'DESIGN (step 5), with the project\'s own worker scheme in it from the start and the chances for more speed set out, C among them '
     'where reasonable; then the reviewer; then I ratify, or not. NOTHING IS BUILT, NO REAL DRAW IS READ, and every build and run needs a '
     'GO of its own. What I read must be in PLAIN ENGLISH. Ask me where it stands.'),
    ('Read H-1 v153 sections 6ZS and 6ZR. I ran it', 'Read H-1 v154 sections 6ZS and 6ZR. I ran it'),
    ('Read H-1 v153 section 6ZQ. Fable', 'Read H-1 v154 section 6ZQ. Fable'),
    ('H-1 v153 sections 6ZY, 6ZX, 6ZW, 6ZV, 6ZU,', 'H-1 v154 sections 6ZZ, 6ZY, 6ZX, 6ZW, 6ZV, 6ZU,'),
    ('then read H-1 v153 and the documents', 'then read H-1 v154 and the documents'),
    ('HARD RULES, binding now (H-1 v153 section 2', 'HARD RULES, binding now (H-1 v154 section 2'),
    ('(H-1 v153 section 9). Each code commit says', '(H-1 v154 section 9). Each code commit says'),
    ('paste-ready blocks for the reviewer chat, but not after every reply while I am still querying.',
     'paste-ready blocks for the reviewer chat only when I ask for one.'),
]


def main() -> int:
    old, was = read('Claude_Primary_Handover_H1_v153.md'), read('Claude_Primary_Handover_H1_v153_introductory_blurb.md')
    assert old.count(MARK) == 1 and old.count('\n## 7. Where everything is\n') == 1
    text = (HEADER + old[old.index(MARK):]).replace('\n## 7. Where everything is\n', f'\n{NEW}\n## 7. Where everything is\n')
    text = narrowed(replaced(text, REPLACEMENTS), set(old.split('\n')))
    blurb = narrowed(replaced(was, BLURB), set(was.split('\n')))
    blurb, many = re.subn(r'WHERE THINGS STAND \([^)]*', f'WHERE THINGS STAND ({DAY}, {CLOCK}', blurb)
    assert many == 1 and 'v153' not in blurb
    for made, before in ((text, old), (blurb, was)):
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert made.isascii() and not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v154{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
