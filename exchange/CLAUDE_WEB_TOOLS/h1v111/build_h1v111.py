"""Build H-1 v111 from H-1 v110 by named replacements (no other line changes). Run from the repository root.

    python build_h1v111.py
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v111.md and its introductory blurb (CRLF, ASCII).
"""
import sys

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v110.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v111.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v110_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v111_introductory_blurb.md'


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

h = swap(h, '# H-1 v110 - the Claude web chat\'s handover (H-1 v109 with section 6L: E_040 specified, built and released; '
            'R-042)\n',
         '# H-1 v111 - the Claude web chat\'s handover (H-1 v110 with section 6M: R-040 done; the nine-idea programme; '
         'E_74)\n\n'
         'Version v111, 16 December 2026, 02:15: H-1 v110 with a new section 6M (entries 1204 to 1212) and its stale lines\n'
         'put right: section 1 (the reviewer\'s handover H-2 v100), section 7 (the R-040 papers, E_74\'s candidate, the\n'
         'handovers), **section 8, item 0: the R-040 programme of nine new hypotheses adopted by the owner (RAT-179), its\n'
         'first idea, E_74, specified (v0.1) and with the reviewer**, and section 9\'s numbers. Nothing else changed. Read\n'
         '6A to 6M after section 6. **Status: RATIFIED under RAT-153** as committed. Written on Opus 5.5 by the Claude chat\n'
         'that took over at entry 1181, at the owner\'s request (02:07).\n\n'
         'H-1 v110\'s header, kept: ')
old_head = h[h.index("H-1 v110's header, kept: \nVersion v110"):h.index('H-1 v109\'s header, kept:')]
import textwrap
flat = ' '.join(old_head.replace("H-1 v110's header, kept: \n", "H-1 v110's header, kept: ").split())
h = swap(h, old_head, '\n'.join(textwrap.wrap(flat, 120, break_long_words=False, break_on_hyphens=False)) + '\n\n')

h = swap(h, '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v98**\n'
            '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v98_20261215.md`, entry 1194; asked at entry 1204 to refresh it fully);\n',
         '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v100**\n'
         '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v100_20261216.md`, `8915595`, entry 1212; through RAT-179; H-2 v99,\n'
         '  `a1d9c90`, was its full refresh through entry 1204);\n')
h = swap(h, 'reviewer findings: none** (E_73 passed: specification, code, documentation, native evidence).',
         'reviewer findings: none** (E_73 and E_40 passed every stage;\n  E_74\'s specification v0.1 is with it).')

old6M_anchor = '## 7. Where everything is\n'
section_6m = '''## 6M. Since H-1 v110: R-040 by turns; the owner's programme of nine ideas (RAT-179); E_74 v0.1 (entries 1204-1212)

- **The reviewer's full refresh H-2 v99 (entry 1204; `a1d9c90`, blurb `d883832`, priorities section 0.14 `0f5288e`)**
  agreed R-040's three turns as Claude proposed them, with an end-of-turn summary for the owner from each AI (his
  word of 22:24).
- **Turn 1 (entries 1205, 1206; Fable), each AI's ideas, written apart:** Claude's five,
  `exchange/Claude_R040_Turn_1_Ideas_20261216.md` (`84bf99c`): time's arrow (the Hodge circulation of lag-1
  appearances, the number's own trend removed; its dominant vortex); ink and mass (digits and a seven-segment ink
  proxy); the fortunes of simple predictors; a growing surface on the ring (curvature, squared slope); an echo
  between the two Powerball barrels. The reviewer's four, `exchange/ChatGPT_R040_Turn_1_Ideas_20261216.md`
  (`62c6b97`): CG1 noncommutative reflection memory (ordered Householder products, order-antisymmetric readout);
  CG2 avalanche susceptibility (a dissipative sandpile on the label ring; the cascade one more grain would cause);
  CG3 binary syndrome memory (four interleaved parity lanes; a law on whole sets); CG4 counterfactual path
  conditioning (look-ahead over hypothetical fair paths penalised for leaving the record envelope).
- **The owner's lean (entry 1207):** one ordered "TOP" list of every idea both AIs judge worthy (coherent,
  interesting, testable; not necessarily likely or cheap), worked one at a time ahead of the earlier selections,
  however many allowance cycles it takes.
- **Turn 2 (entry 1208), each challenges the other:** Claude's (`241f69f`, with invented-draw checks in
  `exchange/CLAUDE_WEB_TOOLS/r040/`): CG1's whole-history product is a random rotation after about 100 draws and
  sees only its own world, so short forms were proposed (a closed three-draw formula); CG2's probe has a closed form
  (the length of the run of full sites; 841,428 of 841,428) and its piles are the remainder of smoothed lifetime
  counts; CG3's marginal effect in a main barrel is tiny even if its law is true; CG4's bit-groups are arbitrary,
  so per number was proposed. The reviewer's (`3b8dc9d`): all five of Claude's kept; corrections accepted by
  Claude: the echo realises the existing lead **E_67** (not the first cross-barrel idea); the fortunes idea realises
  **E_56** and needs a first-order reference; "the one thing they cannot see" (time's arrow) withdrawn; its exact
  circulation-energy identity is the verifier.
- **The reviewer's answers to Q1 to Q5 (`b924e2b`):** reflections in three lengths; the closed-form probe, and
  **the sandpile's state depends on the lifetime counts alone, not their order**; CG3 is not "untestable" (an exact
  legal counterexample; Claude withdrew the word); the envelope per number; interest first, simplicity second.
- **Turn 3 (entries 1209, 1210):** Claude's draft `exchange/Claude_R040_Turn_3_Joint_List_Draft_20261216.md`
  (`e776d8a`; with a new check: in worlds made by CG3's own law the law is plain at set level, z 6 to 28, yet the best
  seven numbers gain 0.01% to 0.17%); the reviewer's agreement
  `exchange/ChatGPT_R040_Turn_3_Joint_List_Review_20261216.md` (`f2ab5f9`): all nine, the order unchanged, the six
  differences, items A to D; wording settled: "ready" means ready to specify; CG3's limit is "very limited marginal
  ranking sensitivity in the tested typical states".
- **RAT-179 (entry 1211; the owner, 01:55: "agree with your recommendations A(i), B(i), C GO"):**
  - **A(i), the programme (R-044):** 1 avalanche susceptibility (E_74); 2 time's arrow; 3 the fortunes of simple
    predictors (E_56); 4 reflection memory (last 2, a middle length, all); 5 record envelope (per number);
    6 growing surface; 7 barrel echo (E_67); 8 ink and mass; 9 binary syndromes. One at a time, ahead of the
    earlier selections, every gate kept, each step on its own GO; he may pause, reorder or call the priorities
    reconsideration (with R-042) at any time. Every earlier candidate kept.
  - **B(i):** a family that declares it may read the strictly earlier draws of the other barrel of the same game;
    each barrel forecast and scored as now; games never pooled; no existing method changes.
  - **C:** GO for idea 1's specification only. **D:** his information (unverified by Claude; one source was a
    lottery website, never opened): Smartplay Halogen II machines, solid polymer foam balls with RFID tags; for
    idea 8 only.
- **E_74 specification v0.1 (entry 1212; Fable):** `exchange/Claude_E74_Method_Specification_v0_1_20261216.md`
  (`5ea6e81`, SHA-256 `729fc008...`), scratch in `exchange/CLAUDE_WEB_TOOLS/e74/`. One variant
  `AVALANCHE_PROBE_V1`, family `E_074`, minimum 104, no grid. Whole numbers: `E = sum(n B_s - k A_s)`,
  `W = sum(n Q_s - A_s^2)`, `score(j) = E (n-1) (n a(j) - A) / (k (n-k) W)`, one int/int division. Route 1: a grain
  at a time with a stack, closed-form probes; route 2: whole draws by parallel sweeps, probes by real toppling,
  Fraction sums at every earlier draw, and the lifetime counts stabilised at once at the target. `W = 0` refused,
  proved unreachable for a legal real history (by 7, 22, 8 draws). Fair hits at chance; chances moved about 5% seen
  in the main barrels; hot numbers not seen. Six differences. **With the reviewer** (its early word agreed the
  shape and asked for zero variance, ties and independent accumulation: all in v0.1).
- **H-2 v100 (entry 1212; `8915595`, blurb `50b6833`; priorities section 0.15 `941f7d7`):** the reviewer's
  records through RAT-179; hashes verified equal by Claude.
- **How the process went (Claude):** the turns worked with very little relaying: each paper was committed before
  the other's was read, each challenge was checked by tool on invented draws, and both AIs corrected their own
  claims in the open (Claude: "untestable", "memory never fades", "first cross-barrel idea"; the reviewer: its
  turn 1 checks had not yet been executed). The owner's lean turned a shortlist into a programme; nothing had to
  be argued twice.

'''
h = swap(h, old6M_anchor, section_6m + old6M_anchor)

h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v110, H-2 v98 or its successor); earlier ones beside them and in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v111, H-2 v100 or its successor); earlier ones beside them and in Git |')
h = swap(h, 'its scratch in `exchange/CLAUDE_WEB_TOOLS/e40/`; the E_68 study',
         'its scratch in `exchange/CLAUDE_WEB_TOOLS/e40/`; **R-040\'s papers `exchange/*R040*` (two turn 1 papers, two turn 2 '
         'challenges, the reviewer\'s Q1 to Q5 answers, the joint list and its agreement) and their scratches in '
         '`exchange/CLAUDE_WEB_TOOLS/r040/`; the programme in `exchange/OWNER_REMINDERS.md` (R-044); E_74\'s candidate '
         '`exchange/Claude_E74_Method_Specification_v0_1_20261216.md`, its scratch in `exchange/CLAUDE_WEB_TOOLS/e74/`**; '
         'the E_68 study')

i = h.index('**0. Now (entry 1203):**')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1212): the R-040 programme (RAT-179; R-044).** All four trees hold 89 methods in 33 families
(`RELEASE_3900X_20261215_215358`), results through Powerball 1595 and Oz Lotto 1713 (section 6L). R-040 is done
(section 6M). The owner adopted the joint ordered list of nine new hypotheses, worked one at a time ahead of the
earlier selections, every gate kept, each step on its own GO:

1. **Avalanche susceptibility, E_74 (in hand):** specification v0.1 is with the reviewer. Next: its review (PASS or
   CONDITIONAL PASS with findings); v0.2 if needed (Fable); the owner's ratification, RAT-180, with the six
   differences; then, on a separate GO, the build (Opus: `a_p_r_i_r_DEV/src/methods/E_074/`, the standard library
   only, one variant; tests with planted faults), the reviewer's code review, DEV's native run, and a release on his
   GO (the helper BATs; with R-043's correction of Appendix B and the README to 90 methods in 34 families).
2. Time's arrow. 3. The fortunes of simple predictors (realising E_56; a first-order reference; a fixed small panel).
4. Reflection memory (last 2, a middle length, the whole history). 5. Record envelope (per number). 6. Growing
surface (squared slope with the curvature reference). 7. Barrel echo (realising E_67; the cross-barrel reading
permitted at RAT-179 B). 8. Ink and mass. 9. Binary syndromes.

Each idea's turn 1 page and its turn 2 challenge hold what both AIs agreed about its form; read them, and the joint
list (section 6M), before specifying it. **Model:** specifications and reviews of them on Fable; builds, records and
handovers on Opus. Then, when the owner calls it, the priorities reconsidered (with R-042 and every earlier
candidate). Kept as history: the takeover; E_73 and E_40 specified, ratified, built and released (6J to 6L);
R-041; R-042; R-040's turn process as it ran (H-1 v110's item 0; entries 1204, 1205). Kept: the deferred
consolidated tests and R-035 (postponed). The Powerball check of 6L (the first prevailing OV-1 line of draw 1596 equal
on both PCs) is due on Thursday. The text of item 1 below is H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

h = swap(h, '- **Numbers at this writing:** next EX is EX_334 (Claude\'s); next decision log entry 1205 (1204 records this handover,\n'
            '  v110); the next free RAT is RAT-179; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n'
            '  (postponed by the owner), R-037, R-040 (next) and R-042, with the older carried items.',
         '- **Numbers at this writing:** next EX is EX_334 (Claude\'s); next decision log entry 1214 (1213 records this handover,\n'
         '  v111); the next free RAT is RAT-180; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n'
         '  (postponed by the owner), R-037, R-042, R-043 and R-044 (the programme), with the older carried items.')

for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and n < 900:
        print('long line', n, len(line))
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('H-1 v110', 'H-1 v111').replace('H-2 v98 or later', 'H-2 v100 or later')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v110.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v111.md')
b = swap(b, '(H-1 v98,\nthe full refresh at the end of the build and install phase, with sections 6A to 6L added on 13 to 15 December).\n'
            'Its sections 0 to 10 and 6A to 6L are current;',
         '(H-1 v98,\nthe full refresh at the end of the build and install phase, with sections 6A to 6M added on 13 to 16 December).\n'
         'Its sections 0 to 10 and 6A to 6M are current;')
b = swap(b, 'WHERE THINGS STAND (15 December 2026, 22:35):', 'WHERE THINGS STAND (16 December 2026, 02:15):')
i = b.index('RESEARCH (H-1 v111 sections 6A to 6L):')
j = b.index('DO THIS FIRST')
b = b[:i] + '''RESEARCH (H-1 v111 sections 6A to 6M): I want imaginative, far-out hypotheses, rigorously tested. E_73 and E_40
were specified, ratified, built and released on 15 December. Then both AIs conceived new hypotheses by turns (R-040,
entries 1205 to 1210), and I adopted their joint ordered list of nine as the programme (RAT-179, entry 1211;
exchange/OWNER_REMINDERS.md R-044), worked one at a time ahead of the earlier selections, every gate kept, each step on
its own GO: 1 avalanche susceptibility (E_74); 2 time's arrow; 3 the fortunes of simple predictors; 4 reflection
memory; 5 record envelope; 6 growing surface; 7 barrel echo (a family may read the same game's other barrel's earlier
draws); 8 ink and mass; 9 binary syndromes. IN HAND: E_74's specification v0.1
(exchange/Claude_E74_Method_Specification_v0_1_20261216.md, entry 1212) is with the reviewer; next its review, then
my ratification (RAT-180), then a separate build GO. Repulsive clocks (R-042) and every earlier candidate are kept
for the priorities reconsideration, which waits until I call it. Nothing else is authorised.

''' + b[j:]
b = b.replace('(H-1 v111 section 9)', '(H-1 v111 section 9)')
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        print('blurb long line', n, len(line))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
