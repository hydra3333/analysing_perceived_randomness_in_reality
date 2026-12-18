"""Build H-1 v119 from H-1 v118 by named replacements (no other line changes). Run from the repository root.

    python build_h1v119.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v119.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v118.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v119.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v118_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v119_introductory_blurb.md'
NOW = sys.argv[1]
H2 = ('doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v116_20261218.md', 'c7fea03',
      '8243e4fcb6ff8af577de7e36cbc0857a71776924dd210007ed18bf21c72dd4c3', 'd768c89',
      '825d58840a8feb25713f7424657606621998dbd1c94dc398a3de7931e029365c')


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


def cut(text, start, end, new):
    """Replace text from the first occurrence of start up to (not including) end."""
    if text.count(start) != 1:
        sys.exit('start not found exactly once: ' + start[:80])
    i = text.index(start)
    j = text.index(end, i)
    return text[:i] + new + text[j:]


h = read(SRC)

# --- the title and header (v118's header kept, flattened)
old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v118, 17 December 2026, 17:03'):h.index("H-1 v117's header, kept")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v118's header, kept: " + flat, 120, break_long_words=False, break_on_hyphens=False))
new_top = (
    "# H-1 v119 - the Claude web chat's handover (H-1 v118 with section 6U: E_077 released; priorities; morph; E_68)\n\n"
    'Version v119, 18 December 2026, ' + NOW + ': H-1 v118 with a new section 6U (entries 1267 to 1287) and its stale\n'
    "lines put right: sections 0, 1, 5, 7, 8 and 9 now give **all four trees at 104 methods in 38 families (E_077\n"
    "released)**, **the R-040 programme closed** (five ideas built, five parked), R-046 closed (RAT-186), **the\n"
    "priorities decided (RAT-187: A, build E_68's study; B, one exit-order specification; C closed)**, the owner's\n"
    "morph spacetime exploration (two within-chance nulls; halted), **the reviewer on H-2 v116**, and **E_68's\n"
    "compatibility check passed (entry 1286) with its build next**. Nothing else changed. Read 6A to 6U after\n"
    "section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry\n"
    "1181, on Opus, at the owner's word (23:00, \"go for 1\").\n\n")
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

# --- section 0: the manual
h = swap(h, '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (DEV's copy:
   all 104, with E_077, item 38), and **a guide before section 1 to the owner's helper BATs** (what to copy where;
   the order on the 3900X and on the i5). QA and both PRODs hold the copy with 100 methods (E_076's release, entry
   1254) until E_077's release, which carries its lines (`a60d160`, entry 1266).''',
         '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (all 104,
   with E_077, item 38), and **a guide before section 1 to the owner's helper BATs** (what to copy where; the order
   on the 3900X and on the i5). Every tree holds that copy since E_077's release (entry 1268). **Stale words to
   correct with the next manual change:** Appendix B's R-040 programme paragraph still lists ideas 6 to 10 as
   waiting (parked, entries 1273 and 1274), and the catalogue line of E_68 still reads "to specify".''')

# --- section 1: the reviewer
h = cut(h, "- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v109**",
        "  as unverified.",
        "- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v116**\n"
        "  (`" + H2[0] + "`, `" + H2[1] + "`,\n"
        "  SHA-256 `" + H2[2] + "`;\n"
        "  blurb `" + H2[3] + "`, SHA-256 `" + H2[4] + "`;\n"
        "  recorded at entry 1283). The chat (\"chat 28\") that took over on\n"
        "  H-2 v106 with Claude's addendum on 16 December is still the reviewer. **The owner's standing evidence rule\n"
        "  (entry 1257), for both AIs:** any check either AI calls executed has its script and printed output committed\n"
        "  to `exchange/` (Claude's under `exchange/CLAUDE_WEB_TOOLS/`, the reviewer's under `exchange/CHATGPT_WEB_TOOLS/`);\n"
        "  a figure without them is read\n")
h = swap(h, '''  E_73, E_40, E_74, E_75, E_56 and E_76 passed every stage (E_076's documentation and native acceptance PASS,
  entry 1256); the Smith chart recommendation passed (`d210017`). **E_77 passed its specification (FINAL PASS
  `4be5519`, after the CONDITIONAL PASS of v0.1, `968c42a`, with findings E77-B01, B02, C01, C02) and its code
  review (FINAL CODE REVIEW PASS `70f1efa`, nonblocking C03 settled at entry 1265).**''',
         '''  E_73, E_40, E_74, E_75, E_56, E_76 and E_77 passed every stage (E_77: FINAL PASS `4be5519`, FINAL CODE
  REVIEW PASS `70f1efa`). Since: R-046's turns (RAT-186), its priorities turn 1 and review of the joint draft
  (`7f18f66`), its morph spacetime papers (the evolving discussion, the MATRIX_A groundwork reply `81df7e6`, the
  physical-analogue research `74e982c`) and its invented-draw verifier of Claude's MATRIX_A prover (`7ba76e8`:
  passed, the planted worlds' figures equal). **Not yet reviewed by it:** Claude's MORPH provers of entry 1280
  (suggestive, on the owner's files) and E_68's compatibility check (entry 1286).''')

# --- section 5: the release in force and the state of the results
h = swap(h, '''  E_076's release of 17 December** (flags commit `1f86772`, 00:10, after the documentation commit `dc5a220`; its
  name and logs not seen by Claude: the owner's word, "all of the PROD and QA install etc worked as did the
  i4670", entry 1254). Engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476` and installer
  `0db4dad36e62` as in `RELEASE_3900X_20261216_154756`; **the root files' fingerprint changed** with the manual's''',
         '''  E_077's release of 17 December** (flags commit `f8b7f6c`, 17:07, after the documentation commit `a60d160`; its
  name and logs not seen by Claude: the owner's word, "yes it is installed everywhere", entry 1268; before it,
  E_076's of the same day, entry 1254). Engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`
  and installer `0db4dad36e62` as in `RELEASE_3900X_20261216_154756`; **the root files' fingerprint changed**
  with the manual's''')
h = swap(h, '''  and README's lines (its new value not seen by Claude); **100 methods in 37 families**, 0 retired (sections 6P,
  6R and 6S).''', '''  and README's lines (its new value not seen by Claude); **104 methods in 38 families**, 0 retired (sections 6P,
  6R, 6S and 6U).''')
h = swap(h, '''- **State of the results:** all four trees through **Powerball 1595 and Oz Lotto 1712** (before the draw of 15
  December); 86 forecasts per game await the next draw. (At 13 December''',
         '''- **State of the results:** at this writing the owner's ordinary runs have results through **Powerball 1596 and
  Oz Lotto 1713** (the owner's file copies of 18 December); 104 forecasts per game await the next draw. (At 13
  December''')

# --- section 6U, after 6T
SIX_U = '''## 6U. Since H-1 v118: E_077 released; R-046 closed; the programme closed; priorities; morph; E_68 (1267 to 1287)

- **Entry 1267:** H-1 v118.
- **Entry 1268: E_077 released into all four trees** (the owner, 17:48, "yes it is installed everywhere"; flags
  `f8b7f6c` after `a60d160`): **104 methods in 38 families everywhere. Idea 5 done.** His questions on the PROD
  Powerball ranking workbook (shading at Z 2, 2.5 and 3; the sign of TOP and WORST; `powerball_above_luck_so_far`;
  prize totals in `prizes` and `MR0.W1` to `MR0.W9`; no running count by draw exists: a shared reporting change
  if ever wanted) answered in chat; no decision.
- **Entries 1269 to 1271: R-046 by turns, closed (RAT-186).** The reviewer's turn 1 (candidate A, Orthogonal Pair
  Memory), Claude's turn 2 (`d382502`; the ladder of overlap degrees: degree 0 frequency, 1 single-number transfer,
  2 the pair memory; E_27's fixed cut holds 27 to 40 per cent of degree 2; low expected yield), the reviewer's turn
  3, the joint recommendation `exchange/R046_Joint_Recommendation_20261217.md` (`ba79a92`). **RAT-186:** adopted;
  Orthogonal Pair Memory a named lead (**R-047**); the quantum walk withdrawn; R-046 closed.
- **Entries 1272 to 1274: ideas 6 to 10 parked; the R-040 programme (R-044) closed.** E_78 v0.1 (record envelope;
  `34ab95a`; not sent to the reviewer; no E number held) parked by the owner as not novel enough (**R-048**);
  ideas 7 (growing surface), 8 (barrel echo; RAT-179 B's permission unused), 9 (ink and mass) and 10 (binary
  syndromes) parked unspecified. Five ideas built and released (E_74, E_75, E_56, E_76, E_77), five parked.
- **Entries 1275 to 1278: the priorities reconsideration.** Each AI's independent turn 1 (the reviewer's
  `ba3662d`; Claude's `exchange/Claude_Priorities_Reconsideration_Turn_1_20261217.md`, `1cd3ea1`, novelty first;
  script and output in `exchange/CLAUDE_WEB_TOOLS/priorities/`); Claude's joint draft
  `exchange/Priorities_Reconsideration_Joint_Recommendation_20261217.md` (Claude withdrew its first pick, barrel
  echo, and adopted the reviewer's E_68 first); the owner's lean (section 8 of the draft): A, B and a new C (the
  NL-means space-time block). H-2 v110 recorded.
- **Entries 1279 to 1284: the morph spacetime exploration (the owner's own ideas; a separate experiment; no E
  number).** The owner paused the programme to explore MORPH_SPACETIME_POLAR_A and MATRIX_A (his name:
  MORPHED_SPACETIME_GEOMETRY_PROBABILITY_MAPS): each draw a timeslice; its numbers points on a plane; points linked
  draw to draw; curves fitted through actual points read one draw ahead; the intersection named as a number.
  Claude's independent assessment (`exchange/Claude_MORPHED_SPACETIME_GEOMETRY_PROBABILITY_MAPS_Assessment_20261218.md`:
  the near/far plane is blind to a draw's place). The owner then clarified step by step and attached his own copies
  of both results files (never committed; everything from them SUGGESTIVE; the latest ten draws left unread).
  Provers in `exchange/CLAUDE_WEB_TOOLS/morph_spacetime/` with outputs: re-seeding the maps does not train them;
  maps alone name about 1.1 to 1.2 of 7 at the true positions; the whole chain is within chance. **The owner's NO
  to POLAR_A (entry 1281).** MATRIX_A (13 smallest rectangles, 12 distinct layouts; 99 arms: curves, a diffusing
  heat map, the learned local rule with 4 and 8 neighbours, a centroid shift, whole-frame analogues; 200 fair
  histories; two planted worlds the arms do see): best of 99 at +2.96 spreads, reached by the best of 99 in 12 per
  cent of fair histories. **Recorded as a null and the morph lines HALTED (entry 1284).** The whole sub-project is
  described in `exchange/MORPH_SPACETIME_Subproject_Status_Paper_20261218.md`. The reviewer's papers: the evolving
  discussion, the groundwork reply `81df7e6`, the physical-analogue research `74e982c` (park parameter transfer),
  its verifier `7ba76e8`. **Learned relational geometry** (the owner's favoured idea) is on the leads list as
  **R-050**; R-049 (the morph work) is HALTED. H-2 v114 and v116 recorded (entries 1279, 1283).
- **Entry 1285: RAT-187, the owner's decision on the priorities** (19:56, "A yes B yes C closed as answered by
  MATRIX_A"): **A,** E_68's ratified study (RAT-127) built after a compatibility check; **B,** one short
  specification of a small exit-order family comparing E_29 (first out) and E_30 (order-conditioned cross-number),
  at most two variants, parked at the specification unless it gives a forecast of next-draw inclusion E_31 and E_22
  do not; **C,** the NL-means block closed as answered by MATRIX_A. The draft's pause is not adopted. Order: A, then B.
- **Entry 1286: E_68's compatibility check** (`exchange/Claude_E68_Compatibility_Check_20261218.md`): compatible,
  no substantive change. The engine calls exist as specified; `studies\\` lies outside every fingerprint and
  release; one retired name translated (`Copy_From_PROD.bat data DEV` read as `Copy_From_Backup.bat ... DEV data`);
  two build notes (check `results/studies` with `check_real_folder`; the study's own tests apply the text-form
  checks to `studies\\E_068\\`).
- **Entry 1287: the owner kept E_68's forward start draws** (Powerball 1594, Oz Lotto 1712) after asking whether
  they were a hangover. The answer recorded: freedom from look-ahead concerns a forecast's inputs; the forward start
  guards the choice of the rule itself (the "garden of forking paths"); the rule was frozen before those draws and
  nothing has been computed since. The law, the bands and the small text-form test also kept. **Build GO (23:00,
  "go for 2").**
- **How the process went (Claude):** the priorities exercise worked as designed, and each AI corrected the other
  (Claude adopted E_68; the reviewer's E_30 point refined). The owner's morph ideas were examined honestly and
  quickly: small provers on his own files answered each question within minutes, with fair invented histories
  beside every real figure; two nulls were recorded and the lines halted cleanly. One recurring lesson: with many
  arms, only the best-of-many reading means anything.

'''
h = swap(h, '## 7. Where everything is\n', SIX_U + '## 7. Where everything is\n')

# --- section 7
h = swap(h, '(104 methods in 38 families in DEV; QA and both PRODs hold 100 in 37 until E_077 is released)',
         '(104 methods in 38 families in all four trees since E_077\'s release, entry 1268)')
h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v118; H-2 v109 or later); earlier ones in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v119; H-2 v116 or later); earlier ones in Git |\n'
         '| The morph sub-project (halted) | `exchange/MORPH_SPACETIME_Subproject_Status_Paper_20261218.md`; provers '
         'and outputs `exchange/CLAUDE_WEB_TOOLS/morph_spacetime/` |\n'
         '| The priorities (RAT-187) | `exchange/Priorities_Reconsideration_Joint_Recommendation_20261217.md`; both '
         'turn 1 papers; the reviewer\'s review `7f18f66` |\n'
         '| E_68\'s study | ratified `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127); the '
         'compatibility check `exchange/Claude_E68_Compatibility_Check_20261218.md` |')

# --- section 8, item 0
NOW_ITEM = '''**0. Now (entry 1287): RAT-187's work, A then B.** All four trees hold 104 methods in 38 families (E_077's release,
entry 1268); results through Powerball 1596 and Oz Lotto 1713. The R-040 programme is closed (five ideas built and
released, five parked; section 6U); R-046 is closed (RAT-186); the morph spacetime lines are halted (entry 1284).

1. **A: E_68's study, the build (GO, entry 1287).** From the ratified specification
   `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127) as checked at entry 1286: the pure module
   (both routes, closed-form counts, the frozen table checked against `wave_fit_v1.py`), the program
   `studies/E_068/study_e68.py` with its continuity guard, reports and log, the launcher `Run_Study_E68.bat`, the
   README (naming `Copy_From_Backup.bat ... DEV data`), and `tests/test_research_study_E_068.py` (with the
   text-form check of `studies\\E_068\\`). Forward start Powerball 1594, Oz Lotto 1712, kept by the owner. Then the
   reviewer's code review; **running it in DEV needs the owner's separate GO.** Builds on Opus.
2. **B: one exit-order specification** (E_29 first-out against E_30 order-conditioned; at most two variants; the
   reviewer's novelty condition; parked at the specification if it fails). On Fable.
3. **The leads list, for the owner's later review:** R-042 (repulsive clocks), R-047 (Orthogonal Pair Memory),
   R-048 (record envelope; the owner kept it parked on 18 December), R-050 (learned relational geometry), ideas
   7 to 10 of R-040, the unbuilt catalogue families. **Still owed by the owner:** the two PROD lines after Powerball
   1596 ("104 methods in the tree" and the first prevailing Powerball OV-1 line equal on both PCs).

**Model:** specifications and reviews of them on Fable; builds, records and handovers on Opus. **Testing:** assess
before running the whole DEV suite (entry 1264). **Evidence:** every executed check committed with its script and
output (entry 1257). Kept as history: E_73, E_40, E_74, E_75, E_56, E_76 and E_77 specified, ratified, built and
released (6J to 6U); R-040's turns (6M); the Smith chart discussion (6R); R-041, R-043, R-045 and R-046 done. Kept:
the deferred consolidated tests and R-035 (postponed). The text of item 1 below is H-1 v98's, kept.
'''
h = cut(h, '**0. Now (entry 1266): the programme of ten ideas', '\n**1. Stage 6, now', NOW_ITEM)

# --- section 8, item 2: E_68 and NL-means
h = swap(h, '''are not built. **The E_68 study** (RAT-127) waits for the owner's GO to build; its forward test was to begin at
Powerball 1594 and Oz Lotto 1712, now past: settle that with the owner before any build.''',
         '''are not built. **The E_68 study** (RAT-127): build GO at entry 1287, forward start kept at Powerball 1594 and
Oz Lotto 1712 (item 0). E_29 and E_30: item 0, B.''')
h = swap(h, '''provisional E_63 to E_71 (entry 405); **NL-means (E_71) last** (R-002). **The owner's standing word (entry 607):** if
an idea cannot usefully be measured, record that and move on. **The owner's Methods A and B** (R-001): A is E_17,''',
         '''provisional E_63 to E_71 (entry 405); **NL-means (E_71): closed as answered by MATRIX_A** (RAT-187 C). **The
owner's standing word (entry 607):** if an idea cannot usefully be measured, record that and move on. **The
owner's Methods A and B** (R-001): A is E_17,''')

# --- section 9: the numbers
h = swap(h, '''- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1268 (1267 records this handover,
  v118); the next free RAT is RAT-186; the next local-runner task is T052; the open reminders are R-031, R-032, R-035
  (postponed by the owner), R-037, R-042, R-044 (the programme) and R-046 (after E_077's release; R-043 and R-045
  are done), with the older carried items.''',
         '''- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1289 (1288 records this handover,
  v119); the next free RAT is RAT-188; the next local-runner task is T052; the open reminders are R-031, R-032, R-035
  (postponed by the owner), R-037, R-042, R-047, R-048 and R-050 (the leads), with the older carried items; R-044
  (the programme) and R-046 are closed and R-049 (the morph work) is halted.''')

src_long = {line for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and line not in src_long and not line.startswith('|'):
        sys.exit('new long line %d (%d): %s' % (n, len(line), line[:60]))
h.encode('ascii')
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

# --- the blurb
b = read(BLURB_SRC)
b = b.replace('H-1 v118', 'H-1 v119')
b = swap(b, 'H-2 v109 or later', 'H-2 v116 or later')
b = swap(b, '6A to 6T added on 13 to 17 December', '6A to 6U added on 13 to 18 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6T are current;', 'Its sections 0 to 10 and 6A to 6U are current;')
i = b.index('WHERE THINGS STAND (17 December 2026,')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (18 December 2026, ''' + NOW + '''): QA and PROD on the 3900X, and the i5's PROD, run Python
3.15.3 and hold 104 methods in 38 families (E_077's release of 17 December), results through Powerball 1596 and
Oz Lotto 1713. At my next ordinary runs: the method count and the first prevailing Powerball line equal on both
PCs. I flag, release and install with my helper BATs (exchange/OWNER_SCRIPTS; the manual's guide before section 1
says how; my own steps in doc/rollout_cheat_sheet.txt). The operations manual (edition 4) is
a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.

RESEARCH (H-1 v119 sections 6A to 6U): I want imaginative, far-out hypotheses, rigorously tested. The R-040
programme of ten ideas is closed (five built: E_74, E_75, E_56, E_76, E_77; five parked as leads). My morph
spacetime exploration (a separate experiment) gave two within-chance nulls and is halted. I decided the priorities
(RAT-187): A, build E_68's ratified study (its compatibility check passed; forward start Powerball 1594 and Oz
Lotto 1712 kept; build GO given); B, one short exit-order specification (E_29 against E_30), parked if it adds
nothing E_31 and E_22 do not; C closed. NEXT: E_68's build, then the reviewer's code review; running it needs my
separate GO; then B. Standing rules: any check either AI calls executed comes with its script and printed output
committed to exchange/; assess before running the whole DEV suite. The leads (R-042, R-047, R-048, R-050 and the
rest) wait for my review of the list. Nothing else is authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        sys.exit('blurb long line %d (%d)' % (n, len(line)))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
