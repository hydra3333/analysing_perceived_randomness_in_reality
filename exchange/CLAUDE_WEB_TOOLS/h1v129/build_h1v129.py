"""Build H-1 v129 from H-1 v128 by named replacements (no other line changes). Run from the repository root.

    python build_h1v129.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v129.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v128.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v129.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v128_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v129_introductory_blurb.md'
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
old_header = h[h.index('Version v128, 23 December 2026'):h.index("H-1 v127's header, kept")]
kept = fill("H-1 v128's header, kept: " + old_header)
new_top = (
    '# H-1 v129 - the Claude web chat\'s handover (H-1 v128 with section 6ZE: R-052\'s design RATIFIED, RAT-193)\n\n'
    + fill('Version v129, 24 December 2026, ' + NOW + ': H-1 v128 with a new section 6ZE (entries 1406 to 1412) '
           'and its stale lines put right: sections 1, 6ZD (its opening and its list of what to do, both now '
           'history), 7, 8 and 9 now give **R-052 stage 3 DONE: the design ratified as RAT-193, both papers '
           'together, v0.8 in `doc/`, with the owner\'s formal decision on the installer change; NEXT, stage 4, '
           'the build, only on his separate GO**; and **the reviewer on H-2 v139**. Nothing else changed. Read 6A '
           'to 6ZE after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat '
           'that took over at entry 1181, on Opus 5.6.')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = span(h, '**Its handover in force: H-2 v137**', 'The chat ("chat 28") that took over', '''\
**Its handover in force: H-2 v139**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v139_20261224.md`, `ab83c2ae`,
  SHA-256 `c8f87a1f73b0acdcfdd4bf19ba3a9b8d4a50b39c308a38a0512f3389cd52f5de`;
  its blurb SHA-256 `1a365dd486d82b51bbb1141f68b8684233617b18c34318cfc96a83bf73a0dc12`;
  recorded at entry 1410). ''')
h = swap(h, '''each answered; then **PASS** on
  both v0.5 papers (`e8b32e89`, section 6ZD).''', '''each answered; then PASS on v0.5
  (`e8b32e89`), a CONDITIONAL PASS on v0.6 (`b714ef7e`) and **PASS on both v0.7 papers (`ff1cb2f5`), which the owner
  ratified** (section 6ZE). Owed to it next: the code of stage 4, when it is built.''')
h = swap(h, '\n**Read this section whole before touching the papers.**\n\n'
         '- **WHERE THINGS STAND.** Both design papers',
         '''
**(History since entry 1406: the owner then gave directions that changed paper B, P6 was withdrawn, and the design
was ratified at v0.8. Section 6ZE has where things stand.)**

- **THEN (entry 1405).** Both design papers''')
h = swap(h, '- **WHAT TO DO NEXT:**', '- **WHAT WAS TO BE DONE NEXT (DONE: section 6ZE):**')

new_section = '''\
## 6ZE. Since H-1 v128: the owner's directions; v0.6 and v0.7; R-052's design RATIFIED, RAT-193 (1406 to 1412)

**Read this section whole before stage 4.**

- **WHERE THINGS STAND. R-052's design is RATIFIED (RAT-193, entry 1411; the owner's "yes to all", 00:43 on 24
  December). Stage 3 is DONE. NEXT: stage 4, the build and its review, ONLY ON HIS SEPARATE GO. Nothing is
  authorised.** The ratified text, v0.8:
  - `doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md` (paper A),
    SHA-256 `c3578dfd363241fcf5631a17a51690c6f626a85739fed1d74495a0bad1509208`;
  - `doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md` (paper B),
    SHA-256 `4c480abfe0d0976ef4f8bfecaef79a9f909e78a6c06fa8d5ee847be246b9cb6d`.
  - With them he ratified: **his formal decision on the change to shared software, the installer** (B 6.5); the four
    lines for the local runner's rulebook (B 10.3); and R-052's two roadmap lines (stage 5's trial in DEV on the
    3900X; the i5 measured at stage 6). The sketch, its seed, the diagrams and the field report are still v0.3
    under `exchange/` (section 6ZD lists them): no SQL changed after v0.4.
- **How it got there (entries 1406 to 1411).** Asked to ratify v0.5 with nine points, the owner asked about two of
  them, and **gave four directions, in his words in
  `exchange/Owner_R052_Stage_3_Install_Release_And_Copy_Directions_20261223.md`.** Paper B went to v0.6; the reviewer
  found two places where the new rules met (`exchange/ChatGPT_R052_Stage_3_v0_6_Change_Check_20261224.md`), v0.7
  answered them, and the reviewer passed v0.7 (`exchange/ChatGPT_R052_Stage_3_v0_7_Confirmation_20261224.md`).
  Claude's papers on the way: `exchange/Claude_R052_Stage_3_Owner_Directions_And_v0_6_20261223.md` and
  `exchange/Claude_R052_Stage_3_Response_To_v0_6_Check_20261224.md`.
- **THE RULES HE DIRECTED, which must not be lost or hedged at the build (paper B 3.2, 6.3, 6.4, 7, 9):**
  - **one rule for a file that arrives in another tree, from either list: it is put in place and replaces whatever
    is at that path,** recorded there or not, identical or not. The plan names it; no prompt. His words: "the user
    knows that the installer replaces whatever may be there in the target already". The only stop left is a folder
    where a file must go, or the reverse. **P6 was withdrawn;**
  - **a list at fault stops the release** (either list: unreadable, a bad entry, an overlap, a named file or folder
    not there): "I prefer a good known release without potential issues in it". Not a fault: his list absent or
    empty (a selection of none); project `DB` files unapproved under a sound list (left out, the release made);
  - **each path has one owner in the tree's record, the list that last delivered it.** The record is the installer's
    own, `records\\INSTALLED_DB.json`, outside `DB`. A file of his over a project file replaces it and takes the path;
  - **if that happens with no project set in the release, the tree no longer holds the approved set:** `DB_BUILD.bat`
    refuses there, and its project set does not travel in a copy, until a release brings the project's set. His
    word: "whatever is in the release (if "safe: to do) goes into the target and whatever admin needs to happen does
    happen";
  - **a copy of software from a backup is expected to make a clone, and says so loudly where it cannot** (the boxed
    "NOT A COMPLETE CLONE" message): a file of his missing from the backup is skipped and left wholly alone at the
    target, the others are carried; the project's `DB` set is all or none;
  - only a path that a list names is ever written, through a fresh temporary file (not the installer's fixed
    `<name>.writing`); his databases can be on no list.
- **The eight points, all decided as recommended:** N1; N2; N3, option (a); P1 to P5 (paper A, section 2; paper B,
  section 2). R-053 stays deferred, as he decided (entry 1403).
- **BEFORE THE FIRST LINE OF STAGE 4, on his GO:**
  1. read both ratified papers in full, and `doc/CODING_PRACTICES_v0_1.md` and the file-form standard in full (his
     reminder: "please be aware of our coding standards");
  2. read the reviewer's stage 4 notes where they stand: its four reviews of 23 and 24 December
     (`exchange/ChatGPT_R052_Stage_3_Focused_Check_v0_4_20261223.md`,
     `exchange/ChatGPT_R052_Stage_3_Final_Confirmation_v0_5_20261223.md` and the two named above). Each note is
     checked when it is taken in; none is a ratified rule by itself;
  3. the tests are the model paper's section 12 and the delivery paper's section 13. **Nothing of the installer
     design, and nothing on Windows, has been run in any version;** N3's sequence was traced in the code and never
     run;
  4. owed under the ratification, to be written and reviewed with the build: the rulebook's next version with the
     four lines; the file-form standard's amendment for `.sql`; the manual's lines;
  5. the owner downloads the SQLite tools ZIP once into DEV (his lean E3; B section 11), and it is his GO, and his
     choice, whether the build goes slice by slice or as "code only" while he is away;
  6. a build is Opus work by his rule; a design question that the build raises is Fable work, flagged and held.
- **Three habits this stage taught, each from an error of Claude's:** walk one file through every rule, from the
  release to the record to the build to a copy, before sending a set of rules; set a rule out as a table of cases
  for the person it protects, and see whether he wants it; a sentence that says "always", "never" or "nothing" is
  executed or weakened before it is sent.
- **Entry 1412:** this handover.

## 7. Where everything is'''
h = swap(h, '\n## 7. Where everything is', '\n' + new_section)
h = swap(h, '\n| Everything older |', (
    '\n| R-052, the results database | the ratified design (RAT-193): '
    '`doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md` and '
    '`doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md`; the owner\'s words in '
    '`exchange/Owner_R052_*`; the living notes `exchange/R052_Results_Database_Notes.md`; the sketch and every '
    'check under `exchange/CLAUDE_WEB_TOOLS/r052/`; the reviewer\'s reviews `exchange/ChatGPT_R052_*` |'
    '\n| Everything older |'))
h = swap(h, '(H-1 v128; H-2 v137 or later)', '(H-1 v129; H-2 v139 or later)')
h = swap(h, "**0. Now (entry 1405): R-052, stage 3: his ratification; see section 6ZD.**",
         "**0. Now (entry 1412): R-052's design is ratified; stage 4 waits for his GO; see 6ZE.**")
h = span(h, '1. **R-052 (sections 6ZA to 6ZD).**', '2. **R-051: CLOSED** (entry 1361).', '''\
1. **R-052 (sections 6ZA to 6ZE).** Stages 1, 2 and 3 are done: **the design is ratified (RAT-193), with his formal
   decision on the installer change.** **Next: stage 4, the build and its review, only on his separate GO;** then
   stage 5, the trial in DEV; stage 6, the release (QA, the 3900X's PROD, the i5's PROD); stage 7, the first
   investigations. Section 6ZE says what to read and do before the first line. Nothing is authorised yet. The
   standing cautions: simplicity first; no administrative controls on his own analyses; no unintended narrowing;
   read his own words before saying what was or was not decided.
''')
h = swap(h, '''next decision log entry 1406 (1405 records this handover,
  v128); the next free RAT is RAT-193;''', '''next decision log entry 1413 (1412 records this handover,
  v129); the next free RAT is RAT-194;''')
h = swap(h, 'stage 3, for ratification; R-051 is closed),',
         'design ratified, RAT-193; stage 4 on his GO; R-051 is closed),')
assert h.isascii()
old_long = {l for l in read(SRC).split('\n') if len(l) > 120}
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|') and l not in old_long]
assert not new_long, new_long
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v137 or later', 'H-2 v139 or later')
b = b.replace('v128', 'v129').replace('6A to 6ZD', '6A to 6ZE').replace('13 to 23 December', '13 to 24 December')
b = span(b, 'WHERE THINGS STAND (23 December 2026, ', '): QA and PROD', 'WHERE THINGS STAND (24 December 2026, ' + NOW)
b = span(b, 'NOW: R-052, a relational database of the results',
         'Standing rules: any check either AI calls executed', '''\
NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Its seven-stage
roadmap is jointly agreed; stages 1 to 3 are done. THE DESIGN IS RATIFIED (RAT-193, 24 December 2026): two linked
papers in doc/ (Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md and
Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md), with my formal decision on the installer change.
NEXT: STAGE 4, THE BUILD AND ITS REVIEW, ONLY ON MY SEPARATE GO. H-1 v129 section 6ZE says what to read first and
what must not be lost. Above all: ONE DATABASE FOR EACH GAME WITH MY RESEARCH IN IT, a new file at every build; DB
IS A SEPARATE PART WITH AN APPROVAL OF ITS OWN, APART FROM INFRA (Make_Installable.bat DB); two install lists, the
project's and mine; A FILE THAT A LIST NAMES IS INSTALLED AND REPLACES WHATEVER IS THERE; a faulty list stops the
release; a copy from a backup says loudly when it is not a clone. Do not add stops, prompts or checks that I did
not ask for. More than once in this stage something I had asked for was dropped from a paper or a rule I had not
asked for was added, and I found it myself: READ MY OWN WORDS in the notes and the record before telling me what
was or was not decided, and list every difference from them. Guard against unintended narrowing, both ways. Keep
it simple: no over-engineering, and no administrative controls on my own analyses.
''')
assert b.isascii() and 'v128' not in b
for line in b.split('\n'):
    assert len(line) <= 120, line
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
