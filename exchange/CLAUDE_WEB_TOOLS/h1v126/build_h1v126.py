"""Build H-1 v126 from H-1 v125 by named replacements (no other line changes). Run from the repository root.

    python build_h1v126.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v126.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v125.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v126.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v125_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v126_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


def span(text, first, last, new):
    if text.count(first) != 1:
        sys.exit('not found exactly once: ' + first[:80])
    start = text.index(first)
    return text[:start] + new + text[text.index(last, start):]


def fill(text):
    return '\n'.join(textwrap.wrap(' '.join(text.split()), 120, break_long_words=False, break_on_hyphens=False))


h = read(SRC)
old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v125, 22 December 2026'):h.index("H-1 v124's header, kept")]
kept = fill("H-1 v125's header, kept: " + old_header)
new_top = (
    '# H-1 v126 - the Claude web chat\'s handover (H-1 v125 with section 6ZB: R-052 stages 1 and 2 done; stage 3 '
    'written)\n\n'
    + fill('Version v126, 23 December 2026, ' + NOW + ': H-1 v125 with a new section 6ZB (entries 1373 to 1385) and '
           'its stale lines put right: sections 1, 7, 8 and 9 now give **R-052 stage 1 decided (RAT-192) and stage 2, '
           'the count, done**; **stage 3: both design papers written and revised to v0.2 on the owner\'s directions '
           '(one database for each game with his research in it; each build a new file, never overwritten), and '
           'waiting for the reviewer\'s review**; and **the reviewer on H-2 v133**. Nothing else changed. Read 6A '
           'to 6ZB after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that '
           'took over at entry 1181, on Fable 5.2.')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = span(h, '**Its handover in force: H-2 v131**', 'The chat ("chat 28") that took over', '''**Its handover in force: H-2 v133**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v133_20261222.md`, `29d7065c`,
  SHA-256 `488ab0ccff15e1be9a0ed7aaddd8df6be26141860e078b3c12aeae2017ec3502`;
  blurb `aa1d5e22`, SHA-256 `4dd0fec120bd566d8519fbb154b447635469abdbdddf81515bf497a15db0c699`;
  recorded at entry 1376). ''')

new_section = '''## 6ZB. Since H-1 v125: R-052's coverage decided, the count done, the two design papers written (1373 to 1385)

- **Entry 1373, RAT-192: the owner said yes to all seven joint recommendations,** "clarifying yes to 6 on the basis
  ... meaning the data got into the db". The coverage list v0.5 is the coverage to design for; Oz Lotto's three
  supplementary numbers are in for looking, prizes and pattern research, never for forecasts; the method figures
  draw by draw are stored values (M-1, calling the reviewed reporting code); a report-only failure does not stop a
  game's science loading. **Stage 1 done.**
- **Entries 1374 to 1378: stage 2, the count, done.** `exchange/CLAUDE_WEB_TOOLS/r052/count_ranking_csvs.py`, with its
  tests and planted faults; the reviewer's conditional pass (C1 to C3, all Claude's overclaims or silent
  miscounts), then PASS. **The owner ran it himself:** DEV holds all three kinds of ranking CSV for every draw held
  (Powerball 1145 to 1596, Oz Lotto 1475 to 1714; about 1.5 GB of source files), with no gap; the 3900X PROD holds
  only the latest (Powerball 1595 and 1596, Oz Lotto 1712 to 1714), because it has only ever been asked for `LAST`.
  Filling PROD (`Run_Reports.bat ALL`) is his later decision; Claude recommended waiting until stage 6.
- **Entries 1379 and 1380: stage 3, both papers written (v0.1), on Fable, on his "go".** The model was written as
  SQL and run in SQLite before it was written about; the installer was read before a route was chosen.
- **Entries 1381 to 1384: the owner's directions on reading the summary (do not ask again):**
  - **one database for each game with everything in it, his research included:** "I save my research within the
    data DB that the research was created from. If I cannot manage that DB and not lose it then I deserve what I
    get." The separate research database Claude had recommended is not wanted (he disliked its two limits and
    loading two databases into memory);
  - **each build makes a new file and never overwrites one,** named
    `DB_<GAME>_d<last draw>_<yyyymmdd>_<hhmmssmmm>.sqlite` (milliseconds at his request);
  - he was glad that the tools tell his own objects from the supplied ones with no naming rule;
  - **the tools check a database's size against 75% of physical RAM before loading it into memory,** and refuse
    plainly if it will not fit (to be written into paper B at its next revision);
  - **an in-memory route for the SQLite shell is tabled until after the trial,** not rejected.
- **Entry 1382: both papers revised to v0.2** (the v0.1 files stay, superseded):
  - **paper A,** `exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_2_20261223.md`: 33 STRICT tables in seven
    groups, mostly 3NF, with three Crow's Foot diagrams; his draw, method and type row there twice (`ticket_result`
    and the wide `track_result`); `drw_has_drawn_results` stored; names as a proposal (acronym first; rankings as
    acronym, `_RANKING_`, the full sort); seven stated departures from 3NF; the loader's seven steps and its checks;
    his draft data model answered in fifteen points; **questions D1 to D9, D7 decided by him;**
  - **paper B,** `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_2_20261223.md`: **route B recommended:**
    the facility is a part of its own in `DB`, outside `src`, with a record of its own; the installer and DEV's
    tools change and **no engine file does,** so nothing is made again in any tree and today's installed records
    and backups stay valid. Five supplied commands (`DB_BUILD`, `DB_QUERY`, `DB_SAVE`, `DB_OPEN`, `DB_PYTHON`);
    commands take the database he names; backups carry `DB` whole; the SQLite shell not shipped in the first
    version; the i5 joins the trial through a scratch copy. **Questions E1 to E9.**
  - **The installer change is a change to shared software:** by his rule of 14 December it needs a joint
    assessment and his formal decision. Paper B's section 6 is Claude's side.
  - The field report is `exchange/Claude_R052_Stage_3_Field_Report_v0_1_20261223.md`, made from the sketch
    `exchange/CLAUDE_WEB_TOOLS/r052/model_sketch_v0_1.sql` (both still v0.1; the build's stamp field is not in yet).
- **Executed, with scripts and outputs under `exchange/CLAUDE_WEB_TOOLS/r052/`, all on invented rows on Linux:**
  `check_model_sketch.py`, `check_single_database.py` (his work inside the data database, and each way of backing
  up), `check_gitignore_pattern.py`, and `check_working_arrangement.py` (the two-file arrangement he declined, kept
  as the record of its limits). **Read, not executed:** everything about the installer, releases, backups and
  copies. **Not executed:** anything on Windows or in a tree but the owner's two counts; any timing, size or memory.
- **This changes the reviewer's position at A-4** (no supplied tool writes to a checked database after it has
  passed): by the owner's direction the tools write his work into the database he names. Both papers say so.
- **Entry 1385:** this handover, and the paste for the reviewer asking for its review of both v0.2 papers.
- **How the process went (Claude):** running each idea before recommending it paid three times: the model's keys,
  the installer route, and the two-file arrangement, whose limits only running it showed. Stating those limits
  plainly let the owner choose in minutes, and his choice made the design simpler than the one recommended. One
  check of Claude's own was wrong (it compared the order in which SQLite lists objects); it was found because it
  failed, and corrected.

## 7. Where everything is'''
h = swap(h, '\n## 7. Where everything is', '\n' + new_section)

h = swap(h, '(H-1 v125; H-2 v131 or later)', '(H-1 v126; H-2 v133 or later)')

h = span(h, "**0. Now (entry 1372): R-052, the end of stage 1: the owner's six choices.** All four trees",
         'lines are halted (entry 1284).',
         fill("**0. Now (entry 1385): R-052, stage 3: the reviewer's review of the two design papers.** All four "
              "trees hold 106 methods in 40 families (RAT-191's release, entries 1340 and 1343); results through "
              "Powerball 1596 and Oz Lotto 1714 in DEV and the 3900X PROD (entries 1377 and 1378; QA and the i5's "
              "PROD not looked at since). The R-040 programme is closed (section 6U); R-046 is closed (RAT-186); the "
              "morph spacetime ") + '\n')
h = span(h, '1. **R-052 (section 6ZA).** The coverage list v0.5 has passed review;', '2. **R-051: CLOSED** (entry 1361).',
         '''1. **R-052 (sections 6ZA and 6ZB).** Stages 1 and 2 are done. **Stage 3:** both design papers are at v0.2 and
   with the reviewer. Answer its findings point by point, checking each against the owner's decisions and for
   over-engineering creeping back; revise both papers (paper B also gains the 75% of RAM check, entry 1384); then
   the owner ratifies the two together, with his formal decision on the installer change and his answers to D1 to
   D9 and E1 to E9. Only then, on his separate GO, **stage 4, the build.** Design work is on Fable, on his go.
   Nothing is authorised yet. The standing cautions: simplicity first; no administrative controls on his own
   analyses; no unintended narrowing; the care of a database he works in is his.
''')
h = swap(h, '''next decision log entry 1373 (1372 records this handover,
  v125, and H-2 v131); the next free RAT is RAT-192;''', '''next decision log entry 1386 (1385 records this handover,
  v126); the next free RAT is RAT-193;''')
h = swap(h, '''R-052 (a results
  database; stage 1, the owner's six choices next; R-051 is closed),''', '''R-052 (a results
  database; stage 3, the two design papers with the reviewer; R-051 is closed),''')

assert h.isascii()
old_long = {l for l in read(SRC).split('\n') if len(l) > 120}
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|') and l not in old_long]
assert not new_long, new_long
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v131 or later', 'H-2 v133 or later')
b = b.replace('v125', 'v126').replace('6A to 6ZA', '6A to 6ZB').replace('on 13 to 22 December', 'on 13 to 23 December')
b = swap(b, 'WHERE THINGS STAND (22 December 2026, 22:20)', 'WHERE THINGS STAND (23 December 2026, ' + NOW + ')')
b = swap(b, 'results through Powerball 1596\nand Oz Lotto 1713.',
         'results through Powerball 1596\nand Oz Lotto 1714 in DEV and the 3900X PROD when last looked at.')
b = span(b, 'NOW: R-052, a relational database of the results', 'Standing rules: any check either AI calls executed',
         '''NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Its seven-stage
roadmap is jointly agreed. Stage 1 (what is in and out) is decided (RAT-192) and stage 2 (a count of the ranking CSVs
held) is done. STAGE 3, THE DESIGN, IS WITH THE REVIEWER: two linked papers at v0.2 in exchange/,
Claude_R052_Stage_3_Model_And_Loader_Design_v0_2_20261223.md and
Claude_R052_Stage_3_Delivery_And_Working_Design_v0_2_20261223.md. Look in the decision log after entry 1385 for the
review and my answers. What I have already decided is in H-1 v126 sections 6ZA and 6ZB: do not ask it again. Above
all: ONE DATABASE FOR EACH GAME WITH EVERYTHING IN IT, MY RESEARCH INCLUDED; each build makes a new file and never
overwrites one; the care of a database I work in is mine. The delivery proposes a change to the installer (no engine
change): shared software, so it needs a joint assessment and my formal decision. Guard against unintended narrowing
of aims, options or information, both ways. Keep it simple: no over-engineering, and no administrative controls on
my own analyses.
''')
assert 'v125' not in b
assert b.isascii()
for line in b.split('\n'):
    assert len(line) <= 120, line
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
