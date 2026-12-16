"""Make the ratified E_56 specification v0.4 from v0.3 by named replacements: the ratification's status lines and
the reviewer's four points of wording polish (confirmation f3ec5ef, section 4); no other change. Run from the
repository root."""
import sys

SRC = 'exchange/Claude_E56_Method_Specification_v0_3_20261216.md'
OUT = 'doc/Predictive_Randomness_E56_Method_Specification_v0_4.md'

s = open(SRC, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    s = s.replace(old, new)


swap('# Method specification v0.3 (candidate, for focused recheck): E_56',
     '# Method specification v0.4 (RATIFIED, RAT-182): E_56')
swap('Version v0.3, 16 December 2026.',
     '**Status: RATIFIED by the project owner as RAT-182** (16 December 2026, 17:27, decision log entry 1235: "if you\n'
     'concur then go for build"), with the five differences of section 0A, after the reviewer\'s FINAL PASS\n'
     '(`exchange/ChatGPT_E56_Specification_v0_3_Confirmation_20261216.md`, commit `f3ec5ef`). **v0.4 is v0.3 with these\n'
     'status lines and the reviewer\'s four points of wording polish** (its section 4: what is fitted in section 3; the\n'
     'direct variant\'s "none" in section 1; the turn-about sentence of section 0 qualified; no change to an algorithm\n'
     'or test), by Claude on Opus. The build GO was given with the ratification. v0.3 stays in `exchange/` as\n'
     'confirmed.\n\nVersion v0.3, 16 December 2026.')
swap('**It authorises no code:** the build needs the\nreviewer\'s review, the owner\'s ratification with the differences '
     'of section 0A, and then a separate build GO.',
     '(v0.3 authorised no\ncode; the build GO came with the ratification above.)')
swap('- **What I ask of you** (after the reviewer\'s review): ratify with the five differences of section 0A.',
     '- **Ratified** (RAT-182) with the five differences of section 0A.')
swap('Only the shortest memory saw a rule that turns\n  about at every draw.',
     'In the main barrels, in the settings tried, only the\n  shortest memory saw a rule that turns about at every '
     'draw (the one-ball barrel answered otherwise: section 8).')
swap('| E_056 | `FORTUNES_DIRECT_V1` | none: each rule by its mean earlier success (the control) | floating point | 104 |',
     '| E_056 | `FORTUNES_DIRECT_V1` | no fortune tally: each rule by its mean earlier success | floating point | 104 |')
swap('nothing is selected again at a forecast. The one thing fitted from the draws is the strength, as stated.',
     'nothing is selected again at a forecast. What is fitted from the draws is, in the three fortune variants, the\n'
     'one shared strength, and, in the direct variant, the three rules\' weights, as stated.')
bad = [(n, len(line)) for n, line in enumerate(s.split('\n'), 1) if len(line) > 120]
if bad:
    sys.exit(f'lines over 120: {bad}')
open(OUT, 'wb').write(s.replace('\n', '\r\n').encode('ascii'))
print('written', OUT, len(s.split('\n')), 'lines')
