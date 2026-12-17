"""Make the ratified E_77 specification v0.3 from v0.2 by named replacements: the ratification's status lines and
the reviewer's wording points (focused recheck 4be55196, section 4); no change to an algorithm, a rule or a
variant. Run from the repository root.

    python exchange/CLAUDE_WEB_TOOLS/e77/make_e77_v0_3.py HH:MM
"""
import sys

SRC = 'exchange/Claude_E77_Method_Specification_v0_2_20261217.md'
OUT = 'doc/Predictive_Randomness_E77_Method_Specification_v0_3.md'
NOW = sys.argv[1]

s = open(SRC, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    s = s.replace(old, new)


swap('# Method specification v0.2: E_77 - Mobius Memory (does a number keep a rhythm in which events act on one another?)',
     '# Method specification v0.3 (RATIFIED, RAT-185): E_77 - Mobius Memory (a rhythm in which events act on one another)')
swap('Version v0.2, 17 December 2026, 15:22.',
     '**Status: RATIFIED by the project owner as RAT-185** (17 December 2026, 15:32, decision log entry 1263: "if you\n'
     'concur then go for build"), with the ten differences of section 0A, after the reviewer\'s FINAL SPECIFICATION\n'
     'PASS (`exchange/ChatGPT_E77_Specification_v0_2_Focused_Recheck_20261217.md`, commit `4be55196`, blob\n'
     '`3aab347f`). **v0.3 is v0.2 with these status lines and the reviewer\'s wording points** (its section 4: the\n'
     'factor of 2.2 item 1; "need not" in 2.6; what is fitted from the data, in 4; E_41 in 2.5; the second refusal of\n'
     'the fourth variant, in 7; "can", in 8; the extreme histories, in 5; the paired contrast\'s conditions, in 9), by\n'
     'Claude on Opus, with `exchange/CLAUDE_WEB_TOOLS/e77/make_e77_v0_3.py` at ' + NOW + '. No algorithm, rule or\n'
     'variant changed. The build GO was given with the ratification. v0.2 stays in `exchange/` as passed.\n\n'
     'Version v0.2, 17 December 2026, 15:22.')
swap("**Status: for the reviewer's focused recheck, then the owner's ratification. It authorises no code.** Built from",
     "(v0.2's status: for the reviewer's focused recheck, then the owner's ratification; superseded above.) Built from")
swap("- **For you to decide, after the reviewer's recheck:** ratification (RAT-185), with the ten differences of\n"
     "  section 0A. The build needs its own GO. The trees would then hold 104 methods in 38 families.",
     "- **Ratified** (RAT-185) with the ten differences of section 0A; the build GO was given with it. The trees would\n"
     "  then hold 104 methods in 38 families.")

# 2.2 item 1: the factor
swap('''   and the same identity says what happens next: the excess `|z|^2 - 1` is multiplied at each move by
   `(1 - a^2) / |1 + a w|^2`, which lies between `(1 - a) / (1 + a)` and `(1 + a) / (1 - a)`. So an excursion can
   grow at a move as well as shrink: by up to 5.53 at one move in the Powerball barrel at m = 26, when w is near
   -1 (the reviewer's figure, E77-B01). v0.1's claim that it does not grow is withdrawn; section 4 gives the
   guard. The denominator:''',
     '''   and the same identity says what happens next: the excess `|z|^2 - 1` is multiplied at each move by
   `(1 - a^2) / |1 + a w|^2`. On the rim (`|w| = 1`) that factor lies between `(1 - |a|) / (1 + |a|)` and
   `(1 + |a|) / (1 - |a|)`; a hair outside it is bounded through `|1 + a w| >= 1 - |a| |w|`. So an excursion can
   grow at a move as well as shrink: by about 5.53 at one move in the Powerball barrel at m = 26, when w is near
   -1 (the reviewer's figure, E77-B01; an approximate local expansion, not a strict global bound). v0.1's claim
   that it does not grow is withdrawn; section 4 gives the guard.
   The denominator:''')

# 2.5 E_41
swap('''**E_41** (context tree): only where
  the moves are strong (the Powerball barrel) is a Mobius state nearly fixed by a number's last dozen draws; it
  is not claimed at the main barrels' settings. **E_58, E_59**''',
     '''**E_41** (context tree): an analogy
  of typical sensitivity to recent history, strongest where the moves are strong (the Powerball barrel), not a
  claim that a number's last dozen draws determine its state; no E_41 work follows from it.
  **E_58, E_59**''')

# 2.6 need not
swap('''- **`E[G_b] = 0` does not hold exactly in a finite history, even under fair draws,** because B is estimated from
  the same history that G is summed over. The reviewer's exhaustive toy''',
     '''- **`E[G_b]` need not equal nought in a finite history, even under fair draws,** because B is estimated from
  the same history that G is summed over (not every setting must give a non-zero mean).
  The reviewer's exhaustive toy''')
swap('''every target, from that target's earlier draws only; it is never kept from one forecast to another.**''',
     '''every target, from that target's earlier draws only; it is never kept from one forecast to another.** Each
origin's raw states and features use only the draws before that origin; B, by contrast, is fitted once for the
target from all its permitted earlier origins, so it is not what could have been fitted at each historical
origin. Nothing of the target draw enters it.''')

# 4: what is fitted from the data
swap('- No randomness, no seed, no dates, no clock of the PC. No grid and nothing chosen from the data but beta.',
     '- No randomness, no seed, no dates, no clock of the PC. No grid. Nothing is chosen from the data but beta in the\n'
     '  first three variants, and B and beta_b in the fourth.')

# 5: extreme histories
swap('''but only to 0.40 at 2,000 and 0.66 at 3,000. No lottery history is like that, and at an ordinary history of
  3,000 draws the figure was 0.0005; it is the conditioning''',
     '''but only to 0.40 at 2,000 and 0.66 at 3,000. These are tested extreme hypothetical histories (no real draw
  was inspected), and at an ordinary invented history of 3,000 draws the figure was 0.0005;
  it is the conditioning''')

# 7: the second refusal
swap('''`V_b` (3A step 6). The second would mean that, over the earlier draws, Mobius 52's features were a
   straight-line function of the control's to within rounding: nothing beyond the control to score by.''',
     '''`V_b` (3A step 6). The second means that, over the earlier draws, no usable two-dimensional fit was
   detected under the rule beyond the control: the residual rows vanish, lie along one line (rank one), or are
   nearly singular. It is not proof that nothing beyond the control is there.''')

# 8: can
swap('''practical length shows it; but at some length an unscaled product must leave the floating range, so no''',
     '''practical length shows it; but at some length an unscaled product can leave the floating range, so no''')

# 9: paired contrast
swap('''`|A and the draw| - |B and the draw|`, whose mean under fair draws is nought and whose variance is `2 c r`,
with r the count of numbers in the one list and not the other.''',
     '''`|A and the draw| - |B and the draw|`, which for two lists of equal size in the same barrel, given the earlier
draws, has mean nought under fair draws and variance `2 c r`, with r the count of numbers in the one list and not
the other.''')

bad = [(n, len(line)) for n, line in enumerate(s.split('\n'), 1) if len(line) > 120]
if bad:
    print('\n'.join(s.split('\n')[n - 1] for n, _ in bad)); sys.exit('lines over 120: %s' % bad)
assert s.isascii()
open(OUT, 'wb').write(s.replace('\n', '\r\n').encode('ascii'))
print('written', OUT, len(s.split('\n')), 'lines')
