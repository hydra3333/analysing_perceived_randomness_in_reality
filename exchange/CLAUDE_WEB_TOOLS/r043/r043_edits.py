"""R-043: the manual's Appendix B and the README brought to 90 methods in 34 families (E_040 and E_074).
Named replacements only. Run from the repository root."""
import re
import sys

MANUAL = 'a_p_r_i_r_DEV/OPERATIONS_MANUAL.md'
README = 'a_p_r_i_r_DEV/README.md'


def load(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    return text.replace(old, new)


m = load(MANUAL)
m = swap(m, '''reviewer's two wording points). Written by the Claude web chat from the''',
         '''reviewer's two wording points), **and 16 December 2026** (R-043: Appendix B to 90 methods with E_040 and E_074,
and the R-040 programme among the leads). Written by the Claude web chat from the''')
m = swap(m, '**Implemented in DEV: 86 variants in 32 families.**', '**Implemented in DEV: 90 variants in 34 families.**')

head = m.index('## Appendix B. Families and methods')
tail = m.index('**Catalogued, not built**', head)
block = m[head:tail]
e40 = '''23. **E_40 Nonlinear Phase and Periodicity Maps (pulse-coupled clocks; RAT-178):** every number carries a clock on an
    exact dial of 2^20 whole steps that turns once round in a fixed period (1/2, 1 or 2 times n/k draws: one
    choice a forecast); a drawn clock is sent back toward the top, and in the coupled variants first tugs the
    undrawn clocks toward its phase (tug 1/8, 1/4 or 1/2); the score reads each clock's phase at the target by a
    two-number fit to the earlier draws.
    1. `E_040/PCO_OWN_CLOCK_V1` - each clock on its own (no tug); a drawn clock keeps half its distance from the
       top. Needs 104.
    2. `E_040/PCO_COUPLED_IDENTICAL_RESET_V1` - coupled clocks; a drawn clock goes right back to the top. Needs 104.
    3. `E_040/PCO_COUPLED_HALF_RESET_V1` - coupled clocks; a drawn clock keeps half its distance from the top.
       Needs 104.
'''
e74 = '''34. **E_74 Avalanche Susceptibility (a sandpile on the ring of the numbers; RAT-180):** the numbers round a ring (the
    highest next to 1); each earlier draw drops a grain on each drawn number; a place of three grains topples, one
    to each neighbour and one lost; a number's probe is the cascade one more grain there would cause (the run of
    full places that holds it), and its score that probe less the mean, times one strength fitted to the earlier
    draws (an exact ratio of whole numbers).
    1. `E_074/AVALANCHE_PROBE_V1` - the one variant. Needs 104.

'''
anchor = block.index('23. **E_41 ')
block = block[:anchor] + e40 + block[anchor:]


def renumber(match):
    number = int(match.group(1))
    return f'{number + 1}. **E_' if number >= 23 and not match.group(0).startswith('23. **E_40') else match.group(0)


lines = block.split('\n')
seen_e40 = False
for i, line in enumerate(lines):
    found = re.match(r'^(\d+)\. \*\*E_(\d+) ', line)
    if not found:
        continue
    if found.group(2) == '40':
        seen_e40 = True
        continue
    if seen_e40:
        lines[i] = f'{int(found.group(1)) + 1}' + line[len(found.group(1)):]
block = '\n'.join(lines)
block = block.rstrip('\n') + '\n\n' + e74
m = m[:head] + block + m[tail:]
m = swap(m, '''   E_38 Empirical Mode Decomposition; E_39 Detrended Fluctuation and Long-Memory Features; E_40 Nonlinear Phase and
   Periodicity Maps.''', '''   E_38 Empirical Mode Decomposition; E_39 Detrended Fluctuation and Long-Memory Features.''')
m = swap(m, '''9. E_71 Pattern-spotting by non-local means (NL-means) (deferred, R-002; last, by the owner's direction).
''', '''9. E_71 Pattern-spotting by non-local means (NL-means) (deferred, R-002; last, by the owner's direction).

**The R-040 programme** (RAT-179, 16 December 2026; `exchange\\OWNER_REMINDERS.md`, R-044): nine new hypotheses
from both AIs, worked through one at a time ahead of the earlier selections, each on its own GO: 1 avalanche
susceptibility (built: E_74); 2 time's arrow; 3 the fortunes of simple predictors (realising E_56); 4 reflection
memory; 5 record envelope; 6 growing surface; 7 barrel echo (realising E_67); 8 ink and mass; 9 binary syndromes.
''')
for n, line in enumerate(m.split('\n'), 1):
    if len(line) > 120:
        print('manual long', n, len(line))
open(MANUAL, 'wb').write(m.replace('\n', '\r\n').encode('ascii'))

r = load(README)
r = swap(r, '''- **E_073, the path-memory field on the ring of the numbers (RAT-177, 15 December 2026):** three variants, built and
  reviewed in DEV (code review PASS). DEV holds 86 methods in 32 families; `OPERATIONS_MANUAL.md` Appendix B lists
  them, and its guide before section 1 gives the order of the helper BATs (`exchange\\OWNER_SCRIPTS\\`) that put a
  release into the trees.''', '''- **E_073, the path-memory field on the ring of the numbers (RAT-177, 15 December 2026):** three variants, built,
  reviewed and released on 15 December 2026. `OPERATIONS_MANUAL.md` Appendix B lists every method, and its guide
  before section 1 gives the order of the helper BATs (`exchange\\OWNER_SCRIPTS\\`) that put a release into the trees.
- **E_040, pulse-coupled clocks (RAT-178, 15 December 2026):** three variants, released on 15 December 2026.
- **E_074, avalanche susceptibility (RAT-180, 16 December 2026):** the first idea of the R-040 programme (RAT-179),
  one variant, built and reviewed in DEV (code review PASS). DEV holds 90 methods in 34 families.''')
for n, line in enumerate(r.split('\n'), 1):
    if len(line) > 120:
        print('readme long', n, len(line))
open(README, 'wb').write(r.replace('\n', '\r\n').encode('ascii'))
print('written')
