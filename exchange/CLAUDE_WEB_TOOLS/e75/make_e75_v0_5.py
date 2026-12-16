"""Make the ratified E_75 specification v0.5 from v0.4 by named replacements (the ratification's status lines only;
no other change). Run from the repository root."""
import sys

SRC = 'exchange/Claude_E75_Method_Specification_v0_4_20261216.md'
OUT = 'doc/Predictive_Randomness_E75_Method_Specification_v0_5.md'

s = open(SRC, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    s = s.replace(old, new)


swap('# Method specification v0.4 (candidate, for brief confirmation): E_75',
     '# Method specification v0.5 (RATIFIED, RAT-181): E_75')
swap('Version v0.4, 16 December 2026.',
     '**Status: RATIFIED by the project owner as RAT-181** (16 December 2026, 14:11, decision log entry 1224: "If you\n'
     'concur then it is now ratified, and GO to build"), with the six differences of section 0A, after the reviewer\'s\n'
     'FINAL PASS (`exchange/ChatGPT_E75_Specification_v0_4_Confirmation_20261216.md`, commit `841c1a9`). **v0.5 is\n'
     'v0.4 with these status lines alone changed.** The build GO was given with the ratification. v0.4 stays in\n'
     '`exchange/` as confirmed.\n\nVersion v0.4, 16 December 2026.')
swap('**It authorises no code:** the build needs the\nreviewer\'s recheck, the owner\'s ratification with the differences '
     'of section 0A, and then a separate build GO.',
     '(v0.4 authorised no\ncode; the build GO came with the ratification above.)')
swap('- **What I ask of you** (after the reviewer\'s recheck): ratify with the six differences of section 0A.',
     '- **Ratified** (RAT-181) with the six differences of section 0A.')
open(OUT, 'wb').write(s.replace('\n', '\r\n').encode('ascii'))
print('written', OUT, len(s.split('\n')), 'lines; longest', max(len(line) for line in s.split('\n')))
