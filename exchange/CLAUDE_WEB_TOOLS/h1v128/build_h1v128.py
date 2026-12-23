"""Build H-1 v128 from H-1 v127 by named replacements (no other line changes). Run from the repository root.

    python build_h1v128.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v128.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v127.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v128.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v127_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v128_introductory_blurb.md'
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
old_header = h[h.index('Version v127, 23 December 2026'):h.index("H-1 v126's header, kept")]
kept = fill("H-1 v127's header, kept: " + old_header)
new_top = (
    '# H-1 v128 - the Claude web chat\'s handover (H-1 v127 with section 6ZD: R-052 stage 3, both papers at v0.5)\n\n'
    + fill('Version v128, 23 December 2026, ' + NOW + ': H-1 v127 with a new section 6ZD (entries 1400 to 1405) '
           'and its stale lines put right: sections 1, 6ZC (its opening and its list for v0.4, both now history), 7, 8 '
           'and 9 now give **R-052 stage 3: both papers at v0.5 with the reviewer\'s PASS; NEXT, the owner\'s '
           'ratification of the two together, with nine points, each with an example**'
           '; and **the reviewer on H-2 v137**. Nothing else changed. Read 6A to 6ZD '
           'after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took '
           'over at entry 1181, on Opus 5.6.')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

# section 1
h = span(h, '**Its handover in force: H-2 v135**', 'The chat ("chat 28") that took over', '''\
**Its handover in force: H-2 v137**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v137_20261223.md`, `737034ae`,
  SHA-256 `67476c5839f849e5c4f31c4338533034c84c0bb1c9804f6e8d3ad34808a1022e`;
  its blurb SHA-256 `2ba965291d9bb3130fea0f659c63170c61b9da7b7982a1c8612ad9b261b12305`;
  recorded at entry 1404). ''')
h = swap(h, """**Still owed to it:** the news of RAT-191's ratification, the build GO and this handover (the next
  blurb); then the code review of E_029 and E_030.
""", """Its code review of E_029 and E_030 passed and both are released (section 6Z).
  **R-052 stage 3:** three CONDITIONAL PASSES (`d5dec404`, `ae0a1842`, `6f7f44dd`), each answered; then **PASS** on
  both v0.5 papers (`e8b32e89`, section 6ZD).
""")
h = swap(h, '''Its last task was **TASK_T051 (B2 on Windows), PASSED** (entry 1066); the next number is T052.''',
         '''Its last task was **TASK_T052, PASSED** (entry 1312); the next number is T053.''')

# section 6ZC: what is now history says so
h = swap(h, '**Read this section whole before touching the papers. The state of play is in four places:** '
         'the two v0.3 papers;',
         '''\
**(History since entry 1400: v0.4 did what this section asks, and v0.5 followed. Section 6ZD has where things
stand. The owner's leans gathered here still hold, and are not to be asked again.)** The state of play then was in
four places: the two v0.3 papers;''')
h = swap(h, '- **WHAT v0.4 OF BOTH PAPERS MUST DO (on Fable, on his go):**',
         '- **WHAT v0.4 OF BOTH PAPERS HAD TO DO (DONE, entry 1400):**')

new_section = '''## 6ZD. Since H-1 v127: both papers to v0.4, then v0.5; the reviewer's PASS; nine points (1400 to 1405)

**Read this section whole before touching the papers.**

- **WHERE THINGS STAND.** Both design papers are at **v0.5** (`bc1e047d`, entry 1402) and have **the reviewer's PASS for
  joint presentation to the owner** (`exchange/ChatGPT_R052_Stage_3_Final_Confirmation_v0_5_20261223.md`, `e8b32e89`,
  entry 1404); it asks for no further design round. **NEXT: his ratification. Nothing is ratified yet; nothing is
  built, installed or run; no name is settled.**
  - paper A, the model and the loader: `exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_5_20261223.md`;
  - paper B, delivery and working in `DB`: `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_5_20261223.md`;
  - the answers: `exchange/Claude_R052_Stage_3_Response_To_Focused_Check_20261223.md` (v0.4 to v0.5; **section 5 has the
    nine points with an example each**) and `exchange/Claude_R052_Stage_3_Response_To_Second_Review_20261223.md`;
  - Claude's reconciliation against his earlier decisions:
    `exchange/Claude_R052_Stage_3_Reconciliation_v0_4_20261223.md`;
  - generated, still at v0.3 because no SQL changed since: `exchange/Claude_R052_Stage_3_DMD_v0_3_20261223.md` and
    `exchange/Claude_R052_Stage_3_Field_Report_v0_3_20261223.md`;
  - under `exchange/CLAUDE_WEB_TOOLS/r052/`: the sketch `model_sketch_v0_3.sql` and its two game forms (38 STRICT
    tables, 17 views), the dictionary seed, reader, checks and generators; `check_query_route.py`,
    `check_save_indicators.py`, `check_gitignore_v0_5.py`; each check with its printed output.
- **Entry 1400: v0.4,** on Fable, on his go: every lean taken in, the second review answered, and the
  reconciliation, which found ten smaller losses beside the two he had found.
- **Entry 1401: the owner's words on v0.4:** "really nice work. thanks. At future ratification time please clarify the
  seven points perhaps with an example each." He confirmed that a file he lists is replaced, always, in the other
  trees; his unlisted files keep the full protection.
- **Entry 1402: the reviewer's focused check** (`6f7f44dd`), CONDITIONAL PASS, four findings. Claude checked each in the
  code or by execution; all four hold; both papers amended briefly, the architecture unchanged. It also agreed both
  roadmap changes (the i5 measured at stage 6, not stage 5) and the fourth proposed rulebook line, and gave its side
  of the joint assessment of shared software in support of paper B's 6.5, `installer/copying.py` included.
- **THE NINE POINTS FOR HIM AT RATIFICATION, each with its example (entry 1401). Both AIs recommend all nine:**
  - **N1** columns that disagree with the definition stop the build; one damaged CSV is left out and said;
  - **N2** no CSV of a draw the inventory marks pending is loaded until the reports are run again;
  - **N3 (new in v0.5)** what "current" cannot see: (a) accept the small stated risk, with `Run_Reports.bat ALL` where
    it is known or suspected (recommended), or (b) make that refresh a standing step before a build to be relied on;
  - **P1** with no database named, the latest of the game for every command, writing ones too, named first;
  - **P2** his listed files travel in a copy of software from a backup;
  - **P3** his listed files ship when the project's `DB` software is left out as unapproved;
  - **P4** a save from memory goes over the original only for an ordinary closed database shown unchanged, else at once
    to a new stamped file (the simpler alternative: always a new file);
  - **P5** one more Git ignore line, `/DB/*.build_report.txt`;
  - **P6 (new in v0.5)** a file already in place with exactly the release's bytes is taken as the project's, so a later
    release may change or remove it.
- **Entry 1404: the reviewer's PASS.** It accepts the four places where Claude went beyond its review ("current" under
  four conditions with the limit stated; check 7; the two rules that hold his set back; the `--csv` rule), and gives
  plain versions of the nine examples, which are the ones to use with him. It also gives:
  - **wording to put right in the ratified text** (no change of design): "current by the inventory and settings"; a
    left-behind file "can survive", and only if all three CSVs of the draw did (one missing, and that kind is made
    again: `report_job.py`, `RankingPlan`); check 7 "catches differences in the checked counts", not "a file made
    from other science"; the reviewer traced N3's sequence in the code, neither AI ran it; the cure is complete only
    when the database is built again after the refresh;
  - **notes for stage 4** (its sections 1 to 4), not conditions of ratification, each to be checked when it is taken in:
    which columns each file has for check 7, walked once; a path that was his, taken as the project's under P6 while
    his selection failed, must not stay in both sections; `--csv` must also refuse the input database and script
    under any name; a CSV written first to a temporary file; a live WAL change present in the copy test.
- **WHAT TO DO NEXT:**
  1. put to the owner in one message: the two papers; the lists of differences (A 13, B 15); the nine points, each in
     plain words with its example and recommendation; the wording above; the leans he is ratifying (paper A 2, paper B
     2); **his formal decision on the change to shared software, the installer** (B 6.5; both sides of the joint
     assessment support it); the rulebook's four lines (B 10.3); the two roadmap lines (B 12);
  2. on his ratification (the next number is RAT-193): the ratified papers, with the wording put right, into `doc/`; the
     log, the roadmap, the notes;
  3. **stage 4, the build, only on his separate GO.** Before its first line, read again in full
     `doc/CODING_PRACTICES_v0_1.md` and the file-form standard (his reminder). Its tests are listed in A 12 and B 13;
     N3's sequence, everything on Windows and the installer design have NOT been executed.
- **Entry 1403: R-053, a gap in the reports themselves,** found while checking the reviewer's first finding.
  `report_job.make_rankings` writes the report inventory before it removes the files it no longer wants, and files only
  to be removed are not marked pending; so a run that ends in between while a format is switched off can leave an old
  file that is later taken for current. **The owner: "leave it".** It is shared code; raise R-053 when the reporting
  part next changes for another reason. It settles nothing about N3.
- **Entry 1405:** this handover.
- **How the process went (Claude):** the reviewer traced Claude's rule on N2, withdrew its own exception, and found the
  neighbouring case that rule had missed; checking that in the code found two things more. Three
  sentences of Claude's (finding 4) claimed "nothing", "always" and the like, and were untrue in a case not tried.
  **The habit to keep: such a sentence in a design paper is executed or weakened before it is sent.**

## 7. Where everything is'''
h = swap(h, '\n## 7. Where everything is', '\n' + new_section)
h = swap(h, '(H-1 v127; H-2 v135 or later)', '(H-1 v128; H-2 v137 or later)')
h = swap(h, '`tools/cc_clone.py`; next task T052 |', '`tools/cc_clone.py`; next task T053 |')
h = swap(h, "**0. Now (entry 1399): R-052, stage 3: both papers to v0.4; see section 6ZC.**",
         "**0. Now (entry 1405): R-052, stage 3: his ratification; see section 6ZD.**")
h = span(h, '1. **R-052 (sections 6ZA, 6ZB and 6ZC).**', '2. **R-051: CLOSED** (entry 1361).',
         '''\
1. **R-052 (sections 6ZA to 6ZD).** Stages 1 and 2 are done. **Stage 3:** both papers are at v0.5, reviewed four
   times, with the reviewer's PASS. **Next: the owner ratifies the two together,** with his formal decision on the
   installer change (shared software), the nine points each explained with an example, and his leans. Only then, on his
   separate GO, **stage 4, the build.** Nothing is authorised yet. The standing cautions: simplicity first; no
   administrative controls on his own analyses; no
   unintended narrowing; read his own words before saying what was or was not decided.
''')
h = swap(h, '''next decision log entry 1400 (1399 records this handover,
  v127); the next free RAT is RAT-193;''', '''next decision log entry 1406 (1405 records this handover,
  v128); the next free RAT is RAT-193;''')
h = swap(h, '''database; stage 3, both papers to go to v0.4; R-051 is closed),''',
         '''database; stage 3, for ratification; R-051 is closed), R-053 (the reports' left-behind file; for
  the next reporting change),''')
assert h.isascii()
old_long = {l for l in read(SRC).split('\n') if len(l) > 120}
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|') and l not in old_long]
assert not new_long, new_long
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v135 or later', 'H-2 v137 or later')
b = b.replace('v127', 'v128').replace('6A to 6ZC', '6A to 6ZD')
b = swap(b, 'WHERE THINGS STAND (23 December 2026, 19:20)', 'WHERE THINGS STAND (23 December 2026, ' + NOW + ')')
b = span(b, 'NOW: R-052, a relational database of the results', 'Standing rules: any check either AI calls executed',
         '''\
NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Its seven-stage
roadmap is jointly agreed; stages 1 and 2 are done. STAGE 3, THE DESIGN: two linked papers at v0.5 in exchange/
(Claude_R052_Stage_3_Model_And_Loader_Design_v0_5_20261223.md and
Claude_R052_Stage_3_Delivery_And_Working_Design_v0_5_20261223.md), which have the reviewer's PASS. NEXT: you put the
two papers to me together for ratification, with my formal decision on the installer change and nine points (N1 to
N3, P1 to P6), EACH IN PLAIN WORDS WITH AN EXAMPLE. H-1 v128 section 6ZD has them, and what to do next. The build
(stage 4) needs my separate GO. My LEANS on the open questions are in section 6ZC and decision log entries 1390 to
1398: DO NOT ASK THEM AGAIN. Above all: ONE DATABASE FOR EACH GAME WITH MY RESEARCH IN IT, a new file at every build;
DB IS A SEPARATE PART WITH AN APPROVAL OF ITS OWN, APART FROM INFRA (Make_Installable.bat DB); two install lists,
the project's and mine; my nominated files ship as they stand. Twice on 23 December something I had asked for was
dropped from a paper and I found it myself: READ MY OWN WORDS in the notes and the record before telling me what was
or was not decided, and list every difference from them. Guard against unintended narrowing, both ways. Keep it
simple: no over-engineering, and no administrative controls on my own analyses.
''')
assert b.isascii() and 'v127' not in b
for line in b.split('\n'):
    assert len(line) <= 120, line
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
