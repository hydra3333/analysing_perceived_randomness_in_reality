"""Build H-1 v117 from H-1 v116 by named replacements (no other line changes). Run from the repository root.

    python build_h1v117.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v117.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v116.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v117.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v116_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v117_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v116, 16 December 2026, 20:20'):h.index("H-1 v115's header, kept")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v116's header, kept: " + flat, 120, break_long_words=False, break_on_hyphens=False))
new_top = (
    "# H-1 v117 - the Claude web chat's handover (H-1 v116 with section 6S: E_76 reviewed, ratified, built, released)\n\n"
    'Version v117, 17 December 2026, ' + NOW + ': H-1 v116 with a new section 6S (entries 1245 to 1254) and its stale\n'
    "lines put right: sections 0, 1, 5, 7, 8 and 9 now give **all four trees at 100 methods in 37 families (E_076\n"
    "released; idea 4 of the programme done)**, the manual's lines of E_056 and E_076 installed with it, **a new\n"
    "reviewer chat on H-2 v106 with Claude's addendum**, R-046 (phase space and Hilbert space, to be raised after\n"
    "Mobius memory is built), and **idea 5, Mobius memory, next on the owner's GO**. Nothing else changed. Read 6A to\n"
    "6S after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over\n"
    'at entry 1181, on Opus, at the owner\'s request (00:28, "please update your handover and all related docs").\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (DEV's copy:
   all 97, with E_056), and **a guide before section 1 to the owner's helper BATs** (what to copy where; the order
   on the 3900X and on the i5). The trees hold the copy of 93 methods: E_056's release went out a minute before its
   manual and README lines (`2ebf90e`, `35be407`), which go with the next release (entry 1239).''',
         '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (all 100,
   with E_076), and **a guide before section 1 to the owner's helper BATs** (what to copy where; the order on the
   3900X and on the i5). Every tree holds that copy since E_076's release (entry 1254), which carried E_056's and
   E_076's lines.''')

i = h.index('- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v106**')
j = h.index('  its last full refresh was H-2 v89 (at RAT-171\'s acceptance)')
h = h[:i] + '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v106 with Claude's addendum**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v106_20261216.md`, `f8ea71c`, blurb `0a4c172`; recorded at 1244;
  `exchange/Claude_Addendum_To_H2_v106_20261216.md`, `a56db95`, entry 1247). The chat that wrote H-2 v106 ended
  while working (20:33, 16 December); **a new reviewer chat ("chat 28") took over on them** and has since rechecked
  E_76 v0.2 and reviewed E_076's code (section 6S). **Its evidence practice:** twice on 16 December a reviewer chat
  reported that numerical tables it had called executed had no execution trace (H-2 v106 6CC.5; the E_76 code
  review's section 3) and replaced them with fresh executed checks; read its figures as it labels them (static
  review, executed check, author's report). (H-2 v99, `a1d9c90`, was its full refresh through entry 1204);
''' + h[j:]
h = swap(h, '''  E_73, E_40, E_74, E_75 and E_56 passed every stage (E_056's code review FINAL PASS, `86c9a71`; its native
  evidence and documentation PASS); the Smith chart recommendation passed (`d210017`). **E_76 v0.1 (reflection
  memory) is with the reviewer** (section 6R). When Claude designs on Opus, tell the reviewer to be extra vigilant
  (the owner's rule).''',
         '''  E_73, E_40, E_74, E_75, E_56 and E_76 passed every stage (E_076: specification FINAL PASS `7318907c`, code
  review FINAL PASS `372c7edb`, E76-B01 and C01 to C04 closed); the Smith chart recommendation passed (`d210017`).
  The reviewer has not yet answered on E_076's documentation commit `dc5a220` (released with it). When Claude
  designs on Opus, tell the reviewer to be extra vigilant (the owner's rule).''')

h = swap(h, '''established tree its own job without fetching; "INSTALL COMPLETED ... clean". **In force in QA and both PRODs:
  the E_056 release of 16 December** (flags commit `804dc8f`, 18:30; its name and logs not seen by Claude: the
  owner's word, "no logs it went ok", entry 1239), on `RELEASE_3900X_20261216_154756`'s software: engine
  `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`, root files `4fe37c18191d`, installer
  `0db4dad36e62`; **97 methods in 36 families**, 0 retired (sections 6P and 6R).''',
         '''established tree its own job without fetching; "INSTALL COMPLETED ... clean". **In force in QA and both PRODs:
  E_076's release of 17 December** (flags commit `1f86772`, 00:10, after the documentation commit `dc5a220`; its
  name and logs not seen by Claude: the owner's word, "all of the PROD and QA install etc worked as did the
  i4670", entry 1254). Engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476` and installer
  `0db4dad36e62` as in `RELEASE_3900X_20261216_154756`; **the root files' fingerprint changed** with the manual's
  and README's lines (its new value not seen by Claude); **100 methods in 37 families**, 0 retired (sections 6P,
  6R and 6S). (E_056's release of 16 December, entry 1239, likewise on the owner's word.)''')

section_6s = '''## 6S. Since H-1 v116: E_76 reviewed, ratified (RAT-184), built and released; R-046 (entries 1245 to 1254)

- **Entry 1245:** H-1 v116.
- **Entry 1246: R-046.** The owner asked (20:23) whether the project's work relates to phase-space operations and
  whether operations in Hilbert space could apply ("I suspect concepts too far apart"). Claude's first answer:
  partly, in one place exactly (Mobius memory's moves, SU(1,1), the same group as SL(2,R) = Sp(2,R), are linear
  canonical maps of a two-dimensional phase space; the set law `exp(beta * sum f)` is a Boltzmann law; reflection
  memory acts by orthogonal maps on the number space, a finite real Hilbert space); two unused leads, the Koopman
  operator and a quantum walk on the numbers. **His direction (20:29): a joint discussion by turns, as for the
  Smith chart, discussion only, raised after Mobius memory has been built.** Claude raises it then.
- **Entry 1247:** the reviewer's review of E_76 v0.1 (`973fe88`), committed before its chat ended: **CONDITIONAL
  PASS, one blocker, E76-B01**: the floating second route's refusal `V <= 0` could not tell an exact nought from
  rounding (104 identical draws gave finite scores in all nine cases); C01 to C03 wording. A new reviewer chat took
  over on H-2 v106 with **Claude's addendum** (`exchange/Claude_Addendum_To_H2_v106_20261216.md`, `a56db95`).
- **Entry 1248: E_76 v0.2** (`exchange/Claude_E76_Method_Specification_v0_2_20261216.md`, `db89f4c`; on Fable):
  **the second route exact too**; windows by the compact form in whole numbers over `n K^m` (integer recursions P,
  Q, w); the whole history by the transposed product `S = den^e (H_1 ... H_e)` on the right with actual row and
  column sums, G and V as fractions; `verify` demands equal floats; the floating form a test only. Evidence in
  `exchange/CLAUDE_WEB_TOOLS/e76/scratch_e76_b01.py`. Difference 8: (a) both routes exact, or (b) the floating
  form as everyday verifier with an exact fallback.
- **Entry 1249:** the reviewer's FINAL SPECIFICATION PASS (`7318907c`), 8(a) strongly recommended; non-blocking
  points (LATEST wording; the scope of two exact facts; two planted faults were equivalent mutants).
- **Entry 1250: RAT-184** (the owner, 23:05, "yes to your joint recommendation and go to build now"): E_76 v0.2
  ratified with option 8(a) and its eight differences; the build GO with it. Ratified edition
  `doc/Predictive_Randomness_E76_Method_Specification_v0_3.md` (`754ddb3`).
- **Entry 1251: E_076 built on Opus** (`2a08ac8`): `a_p_r_i_r_DEV/src/methods/E_076/` (`core_v1.py`, `variants.py`,
  `__init__.py`; `REFLECT_LAST2_V1`, `REFLECT_LAST8_V1`, `REFLECT_WHOLE_V1`); 28 tests; route 1
  `window_by_reflections`, `whole_by_reflections`, `_scores_route_1`; route 2 `window_by_overlaps`,
  `whole_by_transpose`, its own scoring. Known answers A to J exactly; routes equal at every prefix; 24 planted
  faults caught; 100 variants in 37 families; suite 1,540 OK, 5 skipped. Claude's own slip before the commit:
  `reflection_scale(35, 7)` first written as (1, 980); it is (1, 3430).
- **Entry 1252:** the reviewer's FINAL CODE REVIEW PASS (`372c7edb`; 11 files added, none changed). **E76-C04,
  accepted:** the plant called "both routes reversed" changed route 1 only; renamed, and a true both-route reversal
  added, caught only by the raw-field tests (`e4d88e8`); the core's header now names `reflection_scale` and `_u` as
  shared. The reviewer's second evidence correction recorded (its v0.2 recheck's "54 cases, 5,436 fields" not
  substantiated; its fresh 75 / 5,150 check replaces them).
- **Entry 1253: DEV's native run** (the owner, 23:58 to 00:06): 100 methods, no REBUILD, Powerball 1047 forecasts
  and 1044 scores, Oz Lotto 411 and 408, exactly as predicted. **Speed: the whole-history variant 0.593 s a
  Powerball forecast (longest 1.30), 0.355 Oz Lotto: the slowest method, but the PC ran it faster than the cloud
  (1.0 s)**, unlike E_075 and E_056; the job took 8 minutes. Appendix B and the README (`dc5a220`; item 37; the
  programme of ten).
- **Entry 1254: E_076 released** into all four trees (the owner's word); his flags commit `1f86772` came after
  `dc5a220`, so the release carried E_056's and E_076's documentation. **Idea 4 done.**
- **How the process went (Claude):** E_76 went from GO to release in under five hours, with the one real defect
  (a floating route that could not see an exact nought) found by the reviewer and answered by making the check
  exact rather than by a threshold. The reviewer twice reported, unprompted, that figures it had called executed
  were not traceable, and replaced them: the right behaviour, and a reason to read every figure as labelled.
  Claude's own slips were small and caught before review (a wrong scale in a docstring, a mislabelled plant
  caught by review); in-chat records twice failed a length check and were redone before committing.

'''
h = swap(h, '## 7. Where everything is\n', section_6s + '## 7. Where everything is\n')

h = swap(h, '`src/methods/` (97 methods in 36 families; the same in QA and both PRODs since 16 December)',
         '`src/methods/` (100 methods in 37 families; the same in QA and both PRODs since 17 December)')
h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v116; H-2 v106 or later); earlier ones in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v117; H-2 v106 with Claude\'s addendum, or later); earlier ones in '
         'Git |')
h = swap(h, "E_76's candidate `exchange/Claude_E76_Method_Specification_v0_1_20261216.md`, its scratch in "
            "`exchange/CLAUDE_WEB_TOOLS/e76/`**;",
         "E_76's ratified `doc/Predictive_Randomness_E76_Method_Specification_v0_3.md` (RAT-184; v0.1 and v0.2 and "
         "the reviewer's review, recheck and code review in `exchange/`), its scratches, builders, planted-fault tool "
         "and documentation tool in `exchange/CLAUDE_WEB_TOOLS/e76/`**;")

i = h.index('**0. Now (entry 1244):')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1254): the programme of ten ideas (RAT-179 amended by RAT-183; R-044), idea 4 done.** All four
trees hold 100 methods in 37 families (E_076's release of 17 December), results through Powerball 1595 and Oz
Lotto 1713. The programme is worked one idea at a time ahead of the earlier selections, every gate kept, each step
on its own GO:

1. Avalanche susceptibility, E_74: **done**. 2. Time's arrow, E_75: **done**. 3. The fortunes of simple
predictors, E_56: **done**. 4. Reflection memory, E_76: **done** (sections 6N to 6S).
5. **Mobius memory (next; no E number yet): its specification on the owner's GO, on Fable.** The starting paper
   is the joint recommendation v0.2 (`exchange/Smith_Chart_Joint_Recommendation_v0_2_20261216.md`, RAT-183):
   rotation `theta = 2 pi p`; strength `eta = 1 / sqrt(m p (1 - p))`, memories m = 26 and 52; one two-number fit
   of the centred real and imaginary parts, both signs; a linear fading control at 52 (`rho = 1 - 1/52`); three
   variants; the four corrections and the reviewer's numerical caveats (fading typical, not guaranteed; a rule
   for points a hair outside the disk; independent scalar and rescaled-matrix routes). Read section 6R's account
   of the Smith chart turns and the reviewer's turn 3 before writing it. E_76's lesson applies: decide early
   whether a floating second route can see the method's exact noughts and refusals.
6. Record envelope (per number). 7. Growing surface (squared slope with the curvature reference). 8. Barrel echo
(realising E_67; the cross-barrel reading permitted at RAT-179 B). 9. Ink and mass. 10. Binary syndromes.

**After Mobius memory is built: raise R-046** (phase space and Hilbert space) with the reviewer as a joint
discussion by turns, discussion only (section 6S). Each idea's turn 1 page and its turn 2 challenge hold what both
AIs agreed about its form; read them, and the joint list (section 6M), before specifying it. **Model:**
specifications and reviews of them on Fable; builds, records and handovers on Opus. Then, when the owner calls it,
the priorities reconsidered (with R-042 and every earlier candidate). **Due on Thursday 17 December (Powerball
1596):** on both PCs' ordinary PROD runs, "100 methods in the tree" and the first prevailing Powerball OV-1 line
equal on both (this also confirms the E_056 and E_076 releases, whose logs Claude did not see). Kept as history:
E_73, E_40, E_74, E_75, E_56 and E_76 specified, ratified, built and released (6J to 6S); R-040's turns (6M); the
Smith chart discussion (6R); R-041, R-043 and R-045 done. Kept: the deferred consolidated tests and R-035
(postponed). The text of item 1 below is H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

h = swap(h, "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1246 (1245 records this handover,\n"
            "  v116); the next free RAT is RAT-184; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
            "  (postponed by the owner), R-037, R-042 and R-044 (the programme; R-043 and R-045 are done), with the older carried\n"
            "  items.",
         "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1256 (1255 records this handover,\n"
         "  v117); the next free RAT is RAT-185; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
         "  (postponed by the owner), R-037, R-042, R-044 (the programme) and R-046 (after Mobius memory; R-043 and R-045 are\n"
         "  done), with the older carried items.")

src_long = {line for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and line not in src_long and not line.startswith('|'):
        sys.exit('new long line %d (%d)' % (n, len(line)))
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('H-1 v116', 'H-1 v117')
b = swap(b, '''independent reviewer (its handover is the newest H-2 in doc/HANDOVER, H-2 v106 or later). I relay between you, and I
alone decide, ratify and authorise.''', '''independent reviewer (its handover is the newest H-2 in doc/HANDOVER: H-2 v106, read with your predecessor's
addendum exchange/Claude_Addendum_To_H2_v106_20261216.md, or a later H-2). I relay between you, and I alone
decide, ratify and authorise.''')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v116.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v117.md')
b = swap(b, '6A to 6R added on 13 to 16 December', '6A to 6S added on 13 to 17 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6R are current;', 'Its sections 0 to 10 and 6A to 6S are current;')
i = b.index('WHERE THINGS STAND (16 December 2026,')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (17 December 2026, ''' + NOW + '''): QA and PROD on the 3900X, and the i5's PROD, run Python
3.15.3 and hold 100 methods in 37 families (E_076's release of 17 December), results through Powerball 1595 and
Oz Lotto 1713. At my ordinary runs after Powerball 1596 on Thursday 17 December: "100 methods in the tree" and the
first prevailing Powerball line equal on both PCs. I flag, release and install with my helper BATs
(exchange/OWNER_SCRIPTS; the manual's guide before section 1 says how; my own steps in doc/rollout_cheat_sheet.txt).
The operations manual (edition 4) is a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.

RESEARCH (H-1 v117 sections 6A to 6S): I want imaginative, far-out hypotheses, rigorously tested. Both AIs conceived
new hypotheses by turns (R-040) and I adopted their joint ordered list as the programme (RAT-179;
exchange/OWNER_REMINDERS.md R-044), one at a time, every gate kept, each step on its own GO. My Smith chart
question added a tenth idea, Mobius memory, as idea 5 (RAT-183). Ideas 1 to 4 (E_74, E_75, E_56, E_76) are
released. NEXT: idea 5, Mobius memory, its specification on my GO (on Fable), from the joint recommendation
exchange/Smith_Chart_Joint_Recommendation_v0_2_20261216.md. After it is built, raise R-046 (phase space and
Hilbert space) with the reviewer as a joint discussion. The reviewer's handover is H-2 v106 with your
predecessor's addendum. Ideas 6 to 10, repulsive clocks (R-042) and every earlier candidate wait. Nothing else is
authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        sys.exit('blurb long line %d (%d)' % (n, len(line)))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
