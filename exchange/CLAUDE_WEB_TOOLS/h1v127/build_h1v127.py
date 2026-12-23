"""Build H-1 v127 from H-1 v126 by named replacements (no other line changes). Run from the repository root.

    python build_h1v127.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v127.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v126.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v127.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v126_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v127_introductory_blurb.md'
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
old_header = h[h.index('Version v126, 23 December 2026'):h.index("H-1 v125's header, kept")]
kept = fill("H-1 v126's header, kept: " + old_header)
new_top = (
    '# H-1 v127 - the Claude web chat\'s handover (H-1 v126 with section 6ZC: R-052 stage 3, v0.3 reviewed; the '
    'owner\'s leans)\n\n'
    + fill('Version v127, 23 December 2026, ' + NOW + ': H-1 v126 with a new section 6ZC (entries 1386 to 1399) and '
           'its stale lines put right: sections 1, 7, 8 and 9 now give **R-052 stage 3: both papers at v0.3, '
           'reviewed twice (conditional pass each time); the owner\'s leans on every open question gathered; the '
           'reviewer\'s reply, addendum and the owner\'s clarification in; NEXT, both papers to v0.4, with a '
           'reconciliation against his earlier decisions**; and **the reviewer on H-2 v135**. Nothing else '
           'changed. Read 6A to 6ZC after section 6. **Status: RATIFIED under RAT-153** as committed. Written by '
           'the Claude chat that took over at entry 1181.')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = span(h, '**Its handover in force: H-2 v133**', 'The chat ("chat 28") that took over', '''**Its handover in force: H-2 v135**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v135_20261223.md`, `40df2bed`,
  SHA-256 `6ae4580fc01ef892c62e6ad9951f2e524edc2a819fedd9a3c06a83615a2eb834`;
  its blurb SHA-256 `b476e6913a058a2b783c0ca92b6b81df172daf3fa10248d1aae310e974206441`;
  recorded at entry 1397). ''')

new_section = '''## 6ZC. Since H-1 v126: stage 3 reviewed twice; the owner's leans; what v0.4 must hold (1386 to 1399)

**Read this section whole before touching the papers. The state of play is in four places:** the two v0.3 papers;
the reviewer's two reviews; the owner's leans in his own words; and decision log entries 1386 to 1398.

- **Where the papers stand.** Both at v0.3 (entry 1389):
  `exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_3_20261223.md` (paper A) and
  `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_3_20261223.md` (paper B), with Claude's response to the
  first review (`exchange/Claude_R052_Stage_3_Response_To_Joint_Review_20261223.md`), the generated diagrams and field
  report (`..._DMD_v0_2_...`, `..._Field_Report_v0_2_...`) and, under `exchange/CLAUDE_WEB_TOOLS/r052/`, the sketch
  `model_sketch_v0_2.sql` (38 STRICT tables, 8 views, 378 fields), its dictionary seed, reader, check and
  generators. **Nothing is ratified; nothing is built.**
- **The reviewer's two reviews, both CONDITIONAL PASS, architecture supported:**
  - `exchange/ChatGPT_R052_Stage_3_Joint_Design_Review_20261223.md` (`d5dec404`; B1 to B8), answered in v0.3;
  - `exchange/ChatGPT_R052_Stage_3_Leans_Recheck_And_Reconciliation_20261223.md` (`ae0a1842`): its view of every lean
    (part A), a recheck of v0.3 that still finds blocking defects in B2, B4 and B6 (part B), and its side of the
    wider reconciliation (part C). **Entry 1397 lists the defects; each is to be answered in v0.4.** Three were
    spot-checked in the code and are right: a hit-rate row can hold "not attainable at this n" and an unscored
    track has no fair rate; the draws that can have a report are the SET of scored draws below any cutoff;
    `tests_in_scope` adds the methods' tests to the tracks'.
  - Its addendum and the owner's clarification (entries 1397, 1398), from their direct discussion:
    `exchange/Owner_Relayed_R052_Reviewer_Addendum_20261223.md`.
- **THE OWNER'S LEANS (not ratified; do not ask them again; entry 1395 gathers them, 1396 to 1398 add):** his words
  are in `exchange/Owner_R052_Stage_3_Leans_20261223.md` and `..._Leans_Second_Part_20261223.md`.
  - **As v0.3 recommends:** D1 (the slash kept), D2, D4, D6, D8, E1, E4, E9, F1 (said loudly), F2, F3 (the saved
    file takes a new stamp in its name). D7 is decided.
  - **Additions:** D3 a drawn-order field, `is_supplementary` and `is_powerball` flags in the one table, a one-line
    view fitted to each game (`as_drawn_ball_1` ..., `powerball_ball`, `as_drawn_supp_ball_1` ...); D5 `_FRACTION`;
    D9 the dictionary as text file and table, with tables and views described too.
  - **E2: an approval of DB's own, `Make_Installable.bat DB`, apart from INFRA's** (the joint recommendation, entries
    1391 and 1392; the reviewer's table of consequences accepted).
  - **E3:** ship `sqlite3.exe` and `sqldiff.exe` (he downloads the official x64 tools ZIP once into DEV; version,
    source and hashes recorded); not `sqlite3_rsync.exe`, not DB Browser. **E5:** a copy of software carries the
    installable `DB` files too. **E6:** with no database named, the latest of the game, named aloud; none is an
    error (the reviewer: for anything that writes, an explicit file or the word LATEST; his to weigh). **E7:** the
    i5 is installed as any PROD after QA and PROD on the 3900X; no scratch trial. **E8:** no new read access for
    the local runner; DEV by copy into a scratch tree as the rulebook allows; QA and PROD by a backup ZIP he
    places under `D:\\DELETE_ME\\`.
  - **What is installable, and Git (entries 1394 to 1398):**
    - **two lists directly in `DB`** (his idea; for example `DB_INSTALL_PROJECT.ini` and `DB_INSTALL_OWNER.ini`).
      PROJECT: `system\\` and `examples\\` recursively and the supplied BATs and guide by name; part of `DB`'s
      approval. OWNER: his own files and folders at any depth, by explicit selection; no approval; touches
      neither approval; ships as it stands whatever Git says;
    - **a file of his that he nominates is installed or replaced, always;** taken off the list, the copies in
      other trees are left untouched; listed again, replaced. No register, no special collision rule, no prompt.
      (Claude's narrower rule of entry 1397 is withdrawn.) The project's own files keep B7's collision rule;
    - **Git:** everything in DEV's `DB` is eligible by default, his research too, except SQLite databases
      (`*.sqlite` and its journal, wal and shm) in DEV's own `.gitignore`. Git work is his. Git, distribution and
      approval are three independent matters;
    - `DB` software changed and not approved does NOT stop a release: it is left out, as a method is; no
      "approved" folder; **the archive of predecessor definitions restored** (his words of 20 December: current
      definition and check SQL under fixed names with the version inside; predecessors in `system\\archive` with
      game and version in the name; installable);
    - `system` holds the Python programs, the current definitions, the archive, the dictionary's source, the
      shell's start-up file, the tools (the reviewer: `system\\tools`) and `DB`'s approval flag.
  - **His earlier decisions of this stage stand:** one database for each game with his research in it; each build
    a new file, never overwritten, named by game, last draw and time to the millisecond; the 75% of RAM check;
    a header block in every project `.sql` file and the four SQL practices (entries 1381 to 1388).
- **TWO THINGS HE HAD ASKED FOR WERE LOST BY v0.3 AND FOUND ONLY BY HIM (entries 1391, 1393).** The approval of DB's
  own, which paper B folded into INFRA's without listing it as a difference; and the archive of predecessor
  definitions. When he asked about the first, Claude answered "no decision found" after searching for the
  command's name and not for the substance; his own recorded words of 22 December were there. **The lessons, to
  be kept:** before answering "was X decided", read his words in the notes and the position, not a string search;
  an option his words lean on is never dropped without a line in the list of differences; a recommendation of
  either AI is not his decision.
- **WHAT v0.4 OF BOTH PAPERS MUST DO (on Fable, on his go):**
  1. take in every lean above, each as a lean for his ratification, with the list of differences;
  2. answer every finding of `ae0a1842` part B and the addendum's section 7;
  3. Claude's own reconciliation, as the reviewer has done its side: every objective, requirement, decision, lean
     and option kept open (his (a) to (g); the notes 0.4, 0.6, 0.8 to 0.12, 3 and 3A; position v0.4; RAT-192;
     entries 1381 to 1398) marked preserved, omitted, narrowed, superseded by his decision, or a proposed
     departure with its reason, gain and cost. A review step in the paper; no register;
  4. the sketch to v0.3 with its generated documents; the eight views still unwritten given their contracts;
  5. put to him plainly: the reviewer's departures from his leans (E6 for writes; his listed files in a copy of
     software and when the project's `DB` is left out), and that Git eligibility exposes his research in the
     repository.
- **Entry 1399:** this handover.
- **How the process went (Claude):** the owner's plain questions ("what means ...", "what was in system?") and his
  memory of his own decisions found more than either AI's review of the other. The pattern of Claude's errors
  this stage is one pattern: a sentence that claims a little more than the code or the record says. Generating
  documents from the SQL and reading his words before answering are the two habits that answer it.

## 7. Where everything is'''
h = swap(h, '\n## 7. Where everything is', '\n' + new_section)
h = swap(h, '(H-1 v126; H-2 v133 or later)', '(H-1 v127; H-2 v135 or later)')
h = swap(h, "**0. Now (entry 1385): R-052, stage 3: the reviewer's review of the two design papers.**",
         "**0. Now (entry 1399): R-052, stage 3: both papers to v0.4; see section 6ZC.**")
h = span(h, '1. **R-052 (sections 6ZA and 6ZB).**', '2. **R-051: CLOSED** (entry 1361).',
         '''1. **R-052 (sections 6ZA, 6ZB and 6ZC).** Stages 1 and 2 are done. **Stage 3:** both papers are at v0.3, reviewed
   twice; the owner's leans on every open question are gathered (section 6ZC). **Next: both papers to v0.4 on
   Fable, on his go,** with every lean, the answers to the reviewer's second review and addendum, and Claude's own
   reconciliation against his earlier decisions; then the reviewer's focused check; then he ratifies the two
   together, with his formal decision on the installer change (shared software) and on each lean. Only then, on
   his separate GO, **stage 4, the build.** Nothing is authorised yet. The standing cautions: simplicity first;
   no administrative controls on his own analyses; no unintended narrowing; read his own words before saying
   what was or was not decided.
''')
h = swap(h, '''next decision log entry 1386 (1385 records this handover,
  v126); the next free RAT is RAT-193;''', '''next decision log entry 1400 (1399 records this handover,
  v127); the next free RAT is RAT-193;''')
h = swap(h, '''database; stage 3, the two design papers with the reviewer; R-051 is closed),''',
         '''database; stage 3, both papers to go to v0.4; R-051 is closed),''')
assert h.isascii()
old_long = {l for l in read(SRC).split('\n') if len(l) > 120}
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|') and l not in old_long]
assert not new_long, new_long
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v133 or later', 'H-2 v135 or later')
b = b.replace('v126', 'v127').replace('6A to 6ZB', '6A to 6ZC')
b = swap(b, 'WHERE THINGS STAND (23 December 2026, 03:10)', 'WHERE THINGS STAND (23 December 2026, ' + NOW + ')')
b = span(b, 'NOW: R-052, a relational database of the results', 'Standing rules: any check either AI calls executed',
         '''NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Its seven-stage
roadmap is jointly agreed; stages 1 and 2 are done. STAGE 3, THE DESIGN: two linked papers at v0.3 in exchange/
(Claude_R052_Stage_3_Model_And_Loader_Design_v0_3_20261223.md and
Claude_R052_Stage_3_Delivery_And_Working_Design_v0_3_20261223.md), reviewed twice by the reviewer. I have given my
LEANS on every open question (not yet ratified): they are in H-1 v127 section 6ZC and decision log entries 1390 to
1398. DO NOT ASK THEM AGAIN. YOUR NEXT JOB, on my go: both papers to v0.4, as section 6ZC sets out. Above all: ONE
DATABASE FOR EACH GAME WITH MY RESEARCH IN IT, a new file at every build; DB IS A SEPARATE PART WITH AN APPROVAL OF
ITS OWN, APART FROM INFRA (Make_Installable.bat DB); two install lists, the project's and mine; my nominated files
ship as they stand. Twice on 23 December something I had asked for was dropped from a paper and I found it myself:
READ MY OWN WORDS in the notes and the record before telling me what was or was not decided, and list every
difference from them. Guard against unintended narrowing, both ways. Keep it simple: no over-engineering, and no
administrative controls on my own analyses.
''')
assert b.isascii() and 'v126' not in b
for line in b.split('\n'):
    assert len(line) <= 120, line
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
