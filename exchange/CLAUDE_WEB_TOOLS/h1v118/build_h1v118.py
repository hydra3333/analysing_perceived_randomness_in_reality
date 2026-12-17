"""Build H-1 v118 from H-1 v117 by named replacements (no other line changes). Run from the repository root.

    python build_h1v118.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v118.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v117.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v118.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v117_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v118_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

# --- the title and header (v117's header kept, flattened)
old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v117, 17 December 2026, 00:30'):h.index("H-1 v116's header, kept")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v117's header, kept: " + flat, 120, break_long_words=False, break_on_hyphens=False))
new_top = (
    "# H-1 v118 - the Claude web chat's handover (H-1 v117 with section 6T: E_77 Mobius memory specified to DEV run)\n\n"
    'Version v118, 17 December 2026, ' + NOW + ': H-1 v117 with a new section 6T (entries 1255 to 1266) and its stale\n'
    "lines put right: sections 0, 1, 7, 8 and 9 now give **idea 5, Mobius memory, as E_077: ratified (RAT-185), built,\n"
    "reviewed and run in DEV (104 methods in 38 families there), its release on the owner's word**; QA and both PRODs\n"
    "still at 100 in 37; **the reviewer on H-2 v109**; **the owner's standing evidence rule (entry 1257)**; R-046\n"
    "widened to pattern matching over snapshots (entry 1259), raised after E_077's release; and **the owner's testing\n"
    "point (entry 1264): assess before running the whole DEV suite.** Nothing else changed. Read 6A to 6T after\n"
    "section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry\n"
    "1181, on Opus, at the owner's word (16:26, \"H-1 v118 after dev run\").\n\n")
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

# --- section 0: the manual
h = swap(h, '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (all 100,
   with E_076), and **a guide before section 1 to the owner's helper BATs** (what to copy where; the order on the
   3900X and on the i5). Every tree holds that copy since E_076's release (entry 1254), which carried E_056's and
   E_076's lines.''',
         '''   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (DEV's copy:
   all 104, with E_077, item 38), and **a guide before section 1 to the owner's helper BATs** (what to copy where;
   the order on the 3900X and on the i5). QA and both PRODs hold the copy with 100 methods (E_076's release, entry
   1254) until E_077's release, which carries its lines (`a60d160`, entry 1266).''')

# --- section 1: the reviewer
i = h.index("- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v106 with Claude's addendum**")
j = h.index('(H-2 v99, `a1d9c90`, was its full refresh through entry 1204);\n')
h = h[:i] + '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v109**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v109_20261217.md`, `3999741`, blob `62514bbe`, SHA-256
  `e1b98ef98580d6f111d9e1b11bf5fce2b2ec5b140189f60598872d7c558a3986`; blurb `990b397`, blob `54fdd10e`, SHA-256
  `e019312db9f3559ee47719e071cf28d774a3eac0747f8d72b54bdc587ed5410c`; section 6CF covers entries to 1264 and its
  E_077 code review; recorded at 1265). The chat ("chat 28") that took over on H-2 v106 with Claude's addendum on
  16 December is still the reviewer. **The owner's standing evidence rule (entry 1257), for both AIs:** any check
  either AI calls executed has its script and printed output committed to `exchange/` (Claude's under
  `exchange/CLAUDE_WEB_TOOLS/`, the reviewer's under `exchange/CHATGPT_WEB_TOOLS/`); a figure without them is read
  as unverified. It followed three withdrawn "executed" figure sets of the reviewer's on 16 and 17 December (the
  Smith chart tables; E_76 v0.2 recheck; E_076 code review). Since the rule, both of the reviewer's committed
  checks (E_76 seed 1253; E_77 review, entry 1262) were rerun by Claude with identical output.
''' + h[j:]
h = swap(h, '''  E_73, E_40, E_74, E_75, E_56 and E_76 passed every stage (E_076: specification FINAL PASS `7318907c`, code
  review FINAL PASS `372c7edb`, E76-B01 and C01 to C04 closed); the Smith chart recommendation passed (`d210017`).
  The reviewer has not yet answered on E_076's documentation commit `dc5a220` (released with it). When Claude
  designs on Opus, tell the reviewer to be extra vigilant (the owner's rule).''',
         '''  E_73, E_40, E_74, E_75, E_56 and E_76 passed every stage (E_076's documentation and native acceptance PASS,
  entry 1256); the Smith chart recommendation passed (`d210017`). **E_77 passed its specification (FINAL PASS
  `4be5519`, after the CONDITIONAL PASS of v0.1, `968c42a`, with findings E77-B01, B02, C01, C02) and its code
  review (FINAL CODE REVIEW PASS `70f1efa`, nonblocking C03 settled at entry 1265).** When Claude designs on Opus,
  tell the reviewer to be extra vigilant (the owner's rule).''')

# --- section 6T
section_6t = '''## 6T. Since H-1 v117: the evidence rule; R-046 widened; E_77 Mobius memory to its DEV run (entries 1255 to 1266)

- **Entry 1255:** H-1 v117.
- **Entry 1256:** the reviewer's FINAL DOCUMENTATION AND NATIVE ACCEPTANCE PASS of E_076 (`e4d88e8`, `dc5a220`);
  H-2 v107; **a third evidence correction**: its code review's "75 of 75 cases, 5,150 fields" could not be traced
  to an execution and was withdrawn, with a fresh executed check (an exact JavaScript transcription, seed 1253).
- **Entry 1257: the owner's standing evidence rule** ("yes", 00:39): any check either AI calls executed comes with
  its script and printed output committed to `exchange/`; a figure without them is read as unverified.
- **Entry 1258:** H-2 v108 takes the rule in; the reviewer's first committed check
  (`exchange/CHATGPT_WEB_TOOLS/e76/check_e76_exact_seed1253.js` and its output) **rerun by Claude in the cloud
  (Node 22, `/opt/node22/bin/node`): identical output.**
- **Entry 1259: R-046 widened** (the owner, 14:19 to 14:21): pattern matching over snapshots of the draws. Already
  installed: E_45 (nearest analogue of the last 2 or 3 draws), E_27, E_41, E_48, E_46; catalogued: E_44
  (recurrence-plot analogue prediction), E_71 (non-local means), R-001 (forbidden ordinal patterns). Cautions:
  under fair draws matches are chance resemblances; whole draws recur only rarely (the reviewer's qualification:
  rare, not impossible), so per-number patterns have more grip. Raised with R-046 after E_077's release.
- **Entry 1260: E_77 v0.1** (on Fable, the owner's GO 14:22): every number a point in the disk, turned each draw by
  `R = exp(2 pi i k / n)` and moved by the disk's own Mobius move `z <- (w + a) / (1 + a w)`, boosts
  `tanh(eta (1 - p))` drawn and `tanh(-eta p)` not, `eta = 1 / sqrt(m p (1 - p))`, m = 26 and 52; the control a
  fading linear wave `l <- rho w + d`, rho = 51/52; readout `w = R * state` as the next draw meets it, centred; G,
  V (c times the sums), `beta = V^-1 G`, score `beta . f`; E_040's V rule; minimum 104. Two routes: scalar
  recurrence with fsum and closed 2 by 2 fit; the rescaled ordered matrix product `[[R, a], [a R, 1]]` and the
  control's convolution, with numpy. Evidence in `exchange/CLAUDE_WEB_TOOLS/e77/scratch_e77_mobius.py`.
- **Entry 1261: the owner's comparison question** (14:40, "how do we compare the results?"): options (a) a fourth
  variant whose forecast is the comparison, (b) side by side, (c) a reporting comparison, (d) later; the candidate
  `MOBIUS_BEYOND_LINEAR52_V1` (`exchange/Claude_E77_Comparison_Question_Turn_1_20261217.md`).
- **Entry 1262:** the reviewer's CONDITIONAL PASS of v0.1 and strong recommendation of (a) (`968c42a`):
  **E77-B01** (v0.1's "an excursion outside the disk does not grow" was false, local factor about 5.53; section 5
  claimed too much for the floor; the scratch's helper caught both routes in one `try`), **E77-B02** (the fourth
  variant's meaning: not "blind"; `E[G_b]` need not be nought in a finite history; two refusals), C01 wording, C02
  planted faults; option (d), a paired hit-count contrast, kept as a later reporting lead. Its check script rerun
  by Claude: identical output. **The owner approved (a) (15:02).** **E_77 v0.2** (on Fable): four variants; a
  guard (a state not finite, a denominator zero or not finite, a Mobius modulus above `1 + 1e-9`: MethodFailed);
  the fourth variant by residual rows in both routes (`B = S_ML S_LL^-1` over the earlier origins, refitted per
  target; `r = f_M - B f_L`), not the Schur subtraction, which near the floor gave a negative trace; each route's
  outcome taken on its own; evidence `exchange/CLAUDE_WEB_TOOLS/e77/scratch_e77_v0_2.py` and its output.
- **Entry 1263: RAT-185** (the owner, 15:32, "if you concur then go for build"), after the reviewer's FINAL
  SPECIFICATION PASS (`4be5519`): v0.2 ratified with its ten differences, the build GO with it. Ratified edition
  `doc/Predictive_Randomness_E77_Method_Specification_v0_3.md` (`f394aed`), v0.2 with the reviewer's wording points.
- **Entry 1264: E_077 built on Opus** (`02a2b3d`): `a_p_r_i_r_DEV/src/methods/E_077/` (`core_v1.py`: route 1
  `readouts_by_recurrence`, `sums_plain`, `fit_plain`, `residual_rows_plain`, `_fit_and_score_1`,
  `scores_by_route_1`; route 2 `readouts_by_product`, `evidence_arrays`, `_solve_2`, `residual_rows_arrays`,
  `_fit_and_score_2`, `scores_by_route_2`; shared only `_check_draws`, `variance_constant`, `variant_values`;
  `variants.py` with the kinds MOBIUS, LINEAR, BEYOND); four variant folders; 28 tests; 37 planted faults caught
  (`plant_e077_faults.py` and its output). The whole DEV suite was run twice in the cloud (12 minutes each): **the
  owner asked (16:01, 16:13) whether it was needed. It was not: a family that changes nothing shared needs its own
  tests, its planted faults and the engine's discovery check (method count, none refused); the whole suite only
  when shared code or test fixtures change, preferably on the owner's PC's local runner.** (Its 13 import errors
  here came from running without the PYTHONPATH the manual sets, `src;src\\methods;tests`: entry 1266.)
- **Entry 1265:** the reviewer's FINAL CODE REVIEW PASS (`70f1efa`); C03 settled before the run: the VARIANT.json
  guard wording (the control's state is not a disk state; fingerprinted, so done before the run), four small test
  assertions (29 tests); H-2 v109. **GO for the DEV run.**
- **Entry 1266: DEV's native run as predicted** (16:46 to 16:54): 104 methods; Powerball 1,396 forecasts and
  1,392 scores, Oz Lotto 548 and 544; prevailing OV-1 lines Powerball 1.100754792892 (draws 1592 to 1595), Oz
  Lotto 1.000262468747 (1709 to 1713). Native means: the fourth variant 0.081 s a Powerball forecast (longest
  0.14), the Mobius variants 0.047 and 0.048, the control 0.026. The manual's Appendix B (104 in 38, item 38) and
  the README (`a60d160`, by `exchange/CLAUDE_WEB_TOOLS/e77/e77_doc_edits.py`). **Release on the owner's word.**
- **How the process went (Claude):** idea 5 went from GO to a native DEV run in under three hours. The owner's
  question about comparison produced a better design (the fourth variant) than the three adopted variants alone.
  The reviewer's review caught one real error of reasoning in v0.1 (the rim) and over-claims in Claude's wording;
  numerical evidence then changed one design choice (residual rows over subtraction) without adding complexity.
  The evidence rule worked: both reviewer checks were rerun. Claude ran the whole DEV suite where it was not
  needed; the owner's point is now practice.

'''
h = swap(h, '## 7. Where everything is\n', section_6t + '## 7. Where everything is\n')

# --- section 7
h = swap(h, '`src/methods/` (100 methods in 37 families; the same in QA and both PRODs since 17 December)',
         '`src/methods/` (104 methods in 38 families in DEV; QA and both PRODs hold 100 in 37 until E_077 is released)')
h = swap(h, "| Handovers | in force in `doc/HANDOVER/` (H-1 v117; H-2 v106 with Claude's addendum, or later); earlier ones in "
            "Git |",
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v118; H-2 v109 or later); earlier ones in Git |')
h = swap(h, "its scratches, builders, planted-fault tool and documentation tool in `exchange/CLAUDE_WEB_TOOLS/e76/`**;",
         "its scratches, builders, planted-fault tool and documentation tool in `exchange/CLAUDE_WEB_TOOLS/e76/`; "
         "E_77's ratified `doc/Predictive_Randomness_E77_Method_Specification_v0_3.md` (RAT-185; v0.1, v0.2, the "
         "comparison question and the reviewer's review, recheck and code review in `exchange/`), its scratches, "
         "builders, planted-fault tool, test outputs and documentation tool in `exchange/CLAUDE_WEB_TOOLS/e77/`; the "
         "reviewer's committed checks in `exchange/CHATGPT_WEB_TOOLS/`**;")

# --- section 8, item 0
i = h.index('**0. Now (entry 1254):')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1266): the programme of ten ideas (RAT-179 amended by RAT-183; R-044), idea 5 built.** QA and
both PRODs hold 100 methods in 37 families (E_076's release of 17 December); DEV holds 104 in 38 with E_077 run
there as predicted (entry 1266); results through Powerball 1595 and Oz Lotto 1713. The programme is worked one idea
at a time ahead of the earlier selections, every gate kept, each step on its own GO:

1. Avalanche susceptibility, E_74: **done**. 2. Time's arrow, E_75: **done**. 3. The fortunes of simple
predictors, E_56: **done**. 4. Reflection memory, E_76: **done** (sections 6N to 6S).
5. **Mobius memory, E_77: ratified (RAT-185), built, reviewed, run in DEV (section 6T). Next: its release into QA
   and both PRODs on the owner's word** (his helper BATs in `exchange/OWNER_SCRIPTS`; the documentation commit
   `a60d160` must be in the release). Then record it and bring the continuity page, R-044 and the roadmap up to date.
6. Record envelope (per number). 7. Growing surface (squared slope with the curvature reference). 8. Barrel echo
(realising E_67; the cross-barrel reading permitted at RAT-179 B). 9. Ink and mass. 10. Binary syndromes.

**After E_077's release: raise R-046** (phase space and Hilbert space, widened at entry 1259 to pattern matching
over snapshots: E_45, E_27, E_41, E_48, E_46 installed; E_44, E_71, R-001 catalogued) with the reviewer as a joint
discussion by turns, discussion only. Then idea 6 on the owner's GO. Each idea's turn 1 page and its turn 2
challenge hold what both AIs agreed about its form; read them, and the joint list (section 6M), before specifying
it. **Model:** specifications and reviews of them on Fable; builds, records and handovers on Opus. **Testing:**
assess before running the whole DEV suite (section 6T, entry 1264). **Evidence:** every executed check committed
with its script and output (entry 1257). Then, when the owner calls it, the priorities reconsidered (with R-042
and every earlier candidate). **Due on Thursday 17 December (Powerball 1596), not yet reported:** on both PCs'
ordinary PROD runs, "100 methods in the tree" (104 if E_077 is released first) and the first prevailing Powerball
OV-1 line equal on both. Kept as history: E_73, E_40, E_74, E_75, E_56 and E_76 specified, ratified, built and
released (6J to 6S); R-040's turns (6M); the Smith chart discussion (6R); R-041, R-043 and R-045 done. Kept: the
deferred consolidated tests and R-035 (postponed). The text of item 1 below is H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

# --- section 9: the numbers
h = swap(h, "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1256 (1255 records this handover,\n"
            "  v117); the next free RAT is RAT-185; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
            "  (postponed by the owner), R-037, R-042, R-044 (the programme) and R-046 (after Mobius memory; R-043 and R-045 are\n"
            "  done), with the older carried items.",
         "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1268 (1267 records this handover,\n"
         "  v118); the next free RAT is RAT-186; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
         "  (postponed by the owner), R-037, R-042, R-044 (the programme) and R-046 (after E_077's release; R-043 and R-045\n"
         "  are done), with the older carried items.")

src_long = {line for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and line not in src_long and not line.startswith('|'):
        sys.exit('new long line %d (%d)' % (n, len(line)))
h.encode('ascii')
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

# --- the blurb
b = read(BLURB_SRC)
b = b.replace('H-1 v117', 'H-1 v118')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v117.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v118.md')
b = swap(b, '''independent reviewer (its handover is the newest H-2 in doc/HANDOVER: H-2 v106, read with your predecessor's
addendum exchange/Claude_Addendum_To_H2_v106_20261216.md, or a later H-2). I relay between you, and I alone
decide, ratify and authorise.''', '''independent reviewer (its handover is the newest H-2 in doc/HANDOVER: H-2 v109 or later). I relay between you,
and I alone decide, ratify and authorise.''')
b = swap(b, '6A to 6S added on 13 to 17 December', '6A to 6T added on 13 to 17 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6S are current;', 'Its sections 0 to 10 and 6A to 6T are current;')
i = b.index('WHERE THINGS STAND (17 December 2026,')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (17 December 2026, ''' + NOW + '''): QA and PROD on the 3900X, and the i5's PROD, run Python
3.15.3 and hold 100 methods in 37 families (E_076's release of 17 December), results through Powerball 1595 and
Oz Lotto 1713. DEV holds 104 in 38: E_077 (Mobius memory) is built, reviewed and run there as predicted, awaiting
its release on my word. At my ordinary runs after Powerball 1596: the method count and the first prevailing
Powerball line equal on both PCs. I flag, release and install with my helper BATs (exchange/OWNER_SCRIPTS; the
manual's guide before section 1 says how; my own steps in doc/rollout_cheat_sheet.txt). The operations manual
(edition 4) is a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.

RESEARCH (H-1 v118 sections 6A to 6T): I want imaginative, far-out hypotheses, rigorously tested. Both AIs conceived
new hypotheses by turns (R-040) and I adopted their joint ordered list as the programme (RAT-179;
exchange/OWNER_REMINDERS.md R-044), one at a time, every gate kept, each step on its own GO. Ideas 1 to 4 (E_74,
E_75, E_56, E_76) are released; idea 5, Mobius memory (E_077, four variants including what Mobius 52 holds beyond
the linear control), awaits release. NEXT after it: raise R-046 (phase space and Hilbert space, and pattern
matching over snapshots) with the reviewer as a joint discussion; then idea 6 on my GO. Standing rules: any check
either AI calls executed comes with its script and printed output committed to exchange/; assess before running
the whole DEV suite (not for a family that changes nothing shared). Ideas 6 to 10, repulsive clocks (R-042) and
every earlier candidate wait. Nothing else is authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        sys.exit('blurb long line %d (%d)' % (n, len(line)))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
