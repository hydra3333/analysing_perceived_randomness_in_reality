"""Build H-1 v116 from H-1 v115 by named replacements (no other line changes). Run from the repository root.

    python build_h1v116.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v116.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v115.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v116.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v115_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v116_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v115, 16 December 2026, 19:30'):h.index("H-1 v114's header, kept:")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v115's header, kept (its time 19:30 and its \"H-2 v103\" were slips: it was written "
                               "at 17:49, when H-2 v104 was in force; entry 1237): " + flat, 120,
                               break_long_words=False, break_on_hyphens=False))
new_top = (
    "# H-1 v116 - the Claude web chat's handover (H-1 v115 with section 6R: E_56 released; the Smith chart; E_76 v0.1)\n\n"
    'Version v116, 16 December 2026, ' + NOW + ': H-1 v115 with a new section 6R (entries 1236 to 1244) and its stale\n'
    "lines put right: sections 0, 1, 5, 7, 8 and 9 now give **all four trees at 97 methods in 36 families (E_056\n"
    "released; idea 3 done)**, **the programme of ten ideas (RAT-183: the owner's Smith chart question added Mobius\n"
    "memory as idea 5)**, **idea 4, reflection memory, specified as E_76 v0.1 and with the reviewer**, and the\n"
    "reviewer's handover in force, H-2 v106. It also corrects v115's two slips (its time and its H-2). Nothing else\n"
    "changed. Read 6A to 6R after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude\n"
    'chat that took over at entry 1181, on Opus, at the owner\'s request (20:19, "yes please full update handover\n'
    'now").\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (all 93, with
   E_075), and **a guide before section 1 to the owner's helper BATs** (what to copy where; the order on the 3900X
   and on the i5). Every tree holds the copy its last install gave it (`RELEASE_3900X_20261216_154756`).''',
         '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (DEV's copy:
   all 97, with E_056), and **a guide before section 1 to the owner's helper BATs** (what to copy where; the order
   on the 3900X and on the i5). The trees hold the copy of 93 methods: E_056's release went out a minute before its
   manual and README lines (`2ebf90e`, `35be407`), which go with the next release (entry 1239).''')

h = swap(h, '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v103**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v103_20261216.md`, `9506d8c`, through entry 1230; recorded at
  1232), written by the reviewer chat that took over on 16 December; it has since reviewed E_56 v0.1 to v0.3
  (section 6Q) (H-2 v99, `a1d9c90`, was its full refresh through entry 1204);''',
         '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v106**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v106_20261216.md`, `f8ea71c`, blurb `0a4c172`; recorded at 1244),
  written by the reviewer chat that took over on 16 December; it has since reviewed E_56 and E_056 through release
  and worked the Smith chart discussion with Claude (sections 6Q, 6R). Its section 6CC.5 corrects its own evidence:
  two numerical tables it had called independently executed had no execution trace; a fresh executed table
  replaces them, and Claude's own run agrees (entry 1244). (H-2 v99, `a1d9c90`, was its full refresh through
  entry 1204);''')
h = swap(h, '''  E_73, E_40, E_74 and E_75 passed every stage; E_56's specification findings (E56-B01, C01 to C03) are closed
  (FINAL PASS, `f3ec5ef`) and its code review of `38405fc` is awaited (section 6Q). When Claude designs on Opus,
  tell the reviewer to be extra vigilant (the owner's rule).''',
         '''  E_73, E_40, E_74, E_75 and E_56 passed every stage (E_056's code review FINAL PASS, `86c9a71`; its native
  evidence and documentation PASS); the Smith chart recommendation passed (`d210017`). **E_76 v0.1 (reflection
  memory) is with the reviewer** (section 6R). When Claude designs on Opus, tell the reviewer to be extra vigilant
  (the owner's rule).''')

h = swap(h, '''established tree its own job without fetching; "INSTALL COMPLETED ... clean". **In force in QA and both PRODs:
  `RELEASE_3900X_20261216_154756`:** engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`, root
  files `4fe37c18191d`, installer `0db4dad36e62`; 93 methods in 35 families, 0 retired (section 6P has the
  evidence).''',
         '''established tree its own job without fetching; "INSTALL COMPLETED ... clean". **In force in QA and both PRODs:
  the E_056 release of 16 December** (flags commit `804dc8f`, 18:30; its name and logs not seen by Claude: the
  owner's word, "no logs it went ok", entry 1239), on `RELEASE_3900X_20261216_154756`'s software: engine
  `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`, root files `4fe37c18191d`, installer
  `0db4dad36e62`; **97 methods in 36 families**, 0 retired (sections 6P and 6R).''')

section_6r = '''## 6R. Since H-1 v115: E_56 released; the Smith chart question; RAT-183; E_76 v0.1 (entries 1236 to 1244)

- **Entry 1236:** H-1 v115 (it named H-2 v103 though v104 was in force, and gave a guessed time: Claude's slips,
  entry 1237; this handover corrects them).
- **Entry 1237:** the reviewer's code review of `38405fc` (`86c9a71`): **FINAL PASS**, rule 1119 PASS (12 files
  added, none changed); one non-blocking point accepted: two planted faults were described too narrowly ("fortune
  updated too early" plants an early AND a duplicated update; "a fitted strength multiplied on" plants wrong
  dispatch). H-2 v104 recorded. **Lesson: read the clock for every time; look for a newer H-2 before naming one.**
- **Entry 1238: DEV's native run** (the owner, 18:16 to 18:24, on his own word): 97 methods, no REBUILD, E_056's
  four variants "not in the last record: worked as usual", Powerball 1396 forecasts and 1392 scores, Oz Lotto 548
  and 544, exactly as predicted. Speed: Powerball 0.039 to 0.041 s a call (direct 0.024), Oz Lotto 0.017 to 0.018
  (0.012): about twice the cloud's figure, as E_075. The manual's Appendix B (97 in 36, item 36; the catalogue's
  E_56 out of "catalogued, not built"; the R-040 line) and DEV's README (`2ebf90e`; tool
  `exchange/CLAUDE_WEB_TOOLS/e56/e56_doc_edits.py`).
- **Entry 1239: E_056 released into all four trees** (the owner's word; his flags commit `804dc8f` came a minute
  before `2ebf90e`, so the manual's lines go with the next release). The reviewer passed the native evidence and
  `2ebf90e`, asking that the catalogue's wider E_56 (a time-varying mixture of the installed methods' stored
  forecasts) stay a lead: Appendix B item 36 says so (`35be407`, tool `e56_doc_edits_2.py`). The owner's own
  `doc/rollout_cheat_sheet.txt` (his release steps; his commits). **Idea 3 done.**
- **Entries 1240 to 1242: the owner's Smith chart question (R-045)**, "do any of the concepts applied in the smith
  chart realistically lend itself to re-use in this project (eg i space) ?", worked by turns, discussion only:
  - turn 1, the reviewer (`exchange/ChatGPT_Smith_Chart_Complex_Hyperbolic_Memory_Joint_Discussion_v0_1_20261216.md`,
    `95dea49`): candidate A, a Mobius memory (each number a point in the unit disk; rotate, then a disk-preserving
    move for drawn or not drawn); candidate B, relative hyperbolic geometry;
  - turn 2, Claude on Fable (`exchange/Claude_Smith_Chart_Joint_Discussion_Turn_2_20261216.md`, `f72e194`; scratch
    `exchange/CLAUDE_WEB_TOOLS/smith/`): the mathematics confirmed; the state drifts to the rim (Furstenberg), the
    barrier `-log(1 - |z|^2)` growing at about `eta^2 p (1 - p)` a draw, so the coordinates read typically fade;
    its edges are a count, the linear oscillator (kin E_33), a clock on the rim (kin E_040) and nearly a function
    of the last dozen draws (E_41); in between a good part of its variation is carried by none of them; the
    response and modulus readouts dropped; the real and imaginary parts one two-number fit; B declined (E_21's
    question); seven other uses examined, none proposed;
  - turn 3, the reviewer (`8c1e935`): agreement, with **four corrections of Claude's turn 2, accepted**: the
    numerics not "settled" until specification; fading typical, not guaranteed draw by draw (single moves can
    stretch); the "40%" a share of variation against chosen references, not of information; the ordered-product
    "area" remark only an analogy (the first possible order term is quadratic, commutators);
  - turn 4, Claude's draft; the reviewer's PASS with wording (`d210017`, quoting the owner's request for the
    no-interaction control); **the final joint recommendation v0.2**
    (`exchange/Smith_Chart_Joint_Recommendation_v0_2_20261216.md`, `6f2ca5a`; its first push `135ee5c` went out
    without three corrections because its tool stopped on a long line and the commit went on: **check the exit
    code before committing**).
- **Entry 1243, RAT-183** (the owner, 19:55, "yes to your recommendations. yes to idea 4 reflection memory GO
  now"): **A(i)** Mobius memory is **idea 5** of a programme now of ten; **B(i)** three variants at its
  specification: memories 26 and 52 (`theta = 2 pi p`, `eta = 1 / sqrt(m p (1 - p))`) and a linear fading control
  at 52 (`rho = 1 - 1/52`); **C** every other idea kept as a note (section 4 of v0.2). No E number assigned (the
  reviewer's numbers in chat were illustrative). **GO for idea 4's specification.** R-045 done.
- **Entry 1244: E_76 v0.1, reflection memory** (`exchange/Claude_E76_Method_Specification_v0_1_20261216.md`,
  `a3c53e0`; scratch `exchange/CLAUDE_WEB_TOOLS/e76/`), on Fable, for the reviewer's review; no code authorised:
  - each earlier draw a reflection `H = I - (2/q) d d^T` (`q = k (n - k) / n`); `R = H_m ... H_1`, oldest first;
    the probe the last earlier draw, not in the product; field `f = (R - R^T) d`; score `(G / V) f`, either sign;
  - variants `REFLECT_LAST2_V1`, `REFLECT_LAST8_V1`, `REFLECT_WHOLE_V1`, each needs 104; folder `E_076`; 100
    methods in 37 families once installed;
  - **route 1 exact** (whole numbers, one correctly rounded division; LAST2 has at most four values a draw and
    its ties must not depend on rounding); **route 2 new**: the compact draw-space form
    `R = I - (2/q) A^T W A`, `W = (I + (2/q) L)^-1`, so the field is a signed weighting of the older draws set by
    their overlaps alone; routes within 1.8e-13;
  - found: a field is nought whenever the older draws read the same both ways; **the last-2 form is the newest
    term of E_75's arrow times the pair's own overlap excess** (disclosed); cost in the cloud for the whole
    history 0.31 s a Powerball main forecast (perhaps twice natively, near E_033); six differences in its 0A;
  - **the reviewer's correction (H-2 v106, 6CC.5), recorded:** its turn 3 and confirmation tables (seeds 1241,
    1242) had no execution trace; a fresh executed table replaces them; **Claude ran the same check with its own
    code** (`exchange/CLAUDE_WEB_TOOLS/smith/check_mobius_memories_26_52.py`), in agreement. RAT-183 unaffected.
    H-2 v105 and v106 recorded (v106 in force).
- **How the process went (Claude):** a long, productive day: E_56 from specification to release, the Smith chart
  from a question to a ratified addition, and idea 4 specified. The reviewer's honesty about its untraced tables
  is the process working; so was the owner's question at 17:09 earlier (the E_56 control). Claude's own slips
  today were all of one kind, records committed past a failed step or a guessed fact: command chains now stop at
  the first error, times are read from the clock, and the newest H-2 is looked for before one is named.

'''
h = swap(h, '## 7. Where everything is\n', section_6r + '## 7. Where everything is\n')

h = swap(h, '`src/methods/` (97 methods in 36 families in the source since `38405fc`, E_056 not yet run; 93 in 35 installed '
            'in QA and both PRODs)',
         '`src/methods/` (97 methods in 36 families; the same in QA and both PRODs since 16 December)')
h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v115; H-2 v103 or later); earlier ones in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v116; H-2 v106 or later); earlier ones in Git |')
h = swap(h, "its scratches and planted-fault tool in `exchange/CLAUDE_WEB_TOOLS/e56/`**;",
         "its scratches and planted-fault tool in `exchange/CLAUDE_WEB_TOOLS/e56/`; the Smith chart discussion "
         "(R-045): its four papers in `exchange/` and the final joint recommendation "
         "`exchange/Smith_Chart_Joint_Recommendation_v0_2_20261216.md` (RAT-183), scratch in "
         "`exchange/CLAUDE_WEB_TOOLS/smith/`; E_76's candidate `exchange/Claude_E76_Method_Specification_v0_1_20261216.md`, "
         "its scratch in `exchange/CLAUDE_WEB_TOOLS/e76/`**;")

i = h.index('**0. Now (entry 1235):')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1244): the programme of ten ideas (RAT-179 amended by RAT-183; R-044), idea 4 specified.** All
four trees hold 97 methods in 36 families (the E_056 release of 16 December), results through Powerball 1595 and
Oz Lotto 1713. The programme is worked one idea at a time ahead of the earlier selections, every gate kept, each
step on its own GO:

1. Avalanche susceptibility, E_74: **done**. 2. Time's arrow, E_75: **done**. 3. The fortunes of simple
predictors, E_56: **done** (sections 6N to 6R).
4. **Reflection memory, E_76 (in hand): v0.1 with the reviewer** (section 6R). Next, in order: the reviewer's
   review (findings answered on Fable if they touch the design, on Opus if wording only); the owner's
   ratification with section 0A's differences; **on his separate GO** the build on Opus (folder `E_076`; route 1
   whole numbers, route 2 the draw-space compact form; planted faults compiled first and shown to bite); his DEV
   run (expect 100 methods, E_076's three variants first used, no REBUILD, Powerball 3 x 349 = 1047 forecasts and
   3 x 348 = 1044 scores, Oz Lotto 3 x 137 = 411 and 3 x 136 = 408); the release, with Appendix B and README lines
   for E_076 (100 in 37) **and E_056's lines already in DEV** (`2ebf90e`, `35be407`).
5. **Mobius memory** (RAT-183; R-045's joint recommendation v0.2 is its starting paper: memories 26 and 52, the
   linear control at 52, the four corrections and the reviewer's numerical caveats). 6. Record envelope (per
   number). 7. Growing surface (squared slope with the curvature reference). 8. Barrel echo (realising E_67; the
   cross-barrel reading permitted at RAT-179 B). 9. Ink and mass. 10. Binary syndromes.

Each idea's turn 1 page and its turn 2 challenge hold what both AIs agreed about its form; read them, and the joint
list (section 6M), before specifying it. **Model:** specifications and reviews of them on Fable; builds, records and
handovers on Opus. Then, when the owner calls it, the priorities reconsidered (with R-042 and every earlier
candidate). **Due on Thursday 17 December (Powerball 1596):** on both PCs' ordinary PROD runs, "97 methods in the
tree" and the first prevailing Powerball OV-1 line equal on both (this also confirms the E_056 release, whose logs
Claude did not see). Kept as history: E_73, E_40, E_74, E_75 and E_56 specified, ratified, built and released (6J
to 6R); R-040's turns (6M); the Smith chart discussion (6R); R-041, R-043 and R-045 done. Kept: the deferred
consolidated tests and R-035 (postponed). The text of item 1 below is H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

h = swap(h, "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1237 (1236 records this handover,\n"
            "  v115); the next free RAT is RAT-183; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
            "  (postponed by the owner), R-037, R-042 and R-044 (the programme; R-043 is done), with the older carried items.",
         "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1246 (1245 records this handover,\n"
         "  v116); the next free RAT is RAT-184; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
         "  (postponed by the owner), R-037, R-042 and R-044 (the programme; R-043 and R-045 are done), with the older carried\n"
         "  items.")

src_long = {line for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and line not in src_long and not line.startswith('|'):
        sys.exit('new long line %d (%d)' % (n, len(line)))
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('H-1 v115', 'H-1 v116').replace('H-2 v103 or later', 'H-2 v106 or later')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v115.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v116.md')
b = swap(b, '6A to 6Q added on 13 to 16 December', '6A to 6R added on 13 to 16 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6Q are current;', 'Its sections 0 to 10 and 6A to 6R are current;')
i = b.index('WHERE THINGS STAND (16 December 2026, 19:30):')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (16 December 2026, ''' + NOW + '''): QA and PROD on the 3900X, and the i5's PROD, run Python
3.15.3 and hold 97 methods in 36 families (the E_056 release of 16 December), results through Powerball 1595 and
Oz Lotto 1713. At my ordinary runs after Powerball 1596 on Thursday 17 December: "97 methods in the tree" and the
first prevailing Powerball line equal on both PCs. I flag, release and install with my helper BATs
(exchange/OWNER_SCRIPTS; the manual's guide before section 1 says how; my own steps in doc/rollout_cheat_sheet.txt).
The operations manual (edition 4) is a_p_r_i_r_DEV/OPERATIONS_MANUAL.md; DEV's copy has lines for E_056 that go
with the next release.

RESEARCH (H-1 v116 sections 6A to 6R): I want imaginative, far-out hypotheses, rigorously tested. Both AIs conceived
new hypotheses by turns (R-040) and I adopted their joint ordered list as the programme (RAT-179;
exchange/OWNER_REMINDERS.md R-044), one at a time, every gate kept, each step on its own GO. My Smith chart
question added a tenth idea, Mobius memory, as idea 5 (RAT-183). Ideas 1 to 3 (E_74, E_75, E_56) are released. IN
HAND: idea 4, reflection memory, specified as E_76 v0.1
(exchange/Claude_E76_Method_Specification_v0_1_20261216.md) and with the reviewer. NEXT: answer its review; my
ratification; then, on my separate GO, the build, my DEV run and the release. The reviewer's handover is H-2 v106.
Ideas 5 to 10, repulsive clocks (R-042) and every earlier candidate wait. Nothing else is authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        sys.exit('blurb long line %d (%d)' % (n, len(line)))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
