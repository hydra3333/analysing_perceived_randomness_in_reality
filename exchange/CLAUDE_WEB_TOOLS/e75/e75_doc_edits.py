"""E_075's lines in the manual's Appendix B and DEV's README: 93 methods in 35 families (as R-043 did for E_074).
Named replacements only. Run from the repository root."""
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
m = swap(m, '''(R-043: Appendix B to 90 methods with E_040 and E_074,
and the R-040 programme among the leads).''', '''(R-043: Appendix B to 90 methods with E_040 and E_074,
and the R-040 programme among the leads; then 93 methods with E_075).''')
m = swap(m, '**Implemented in DEV: 90 variants in 34 families.**', '**Implemented in DEV: 93 variants in 35 families.**')
m = swap(m, '''    1. `E_074/AVALANCHE_PROBE_V1` - the one variant. Needs 104.

''', '''    1. `E_074/AVALANCHE_PROBE_V1` - the one variant. Needs 104.

35. **E_75 Time's Arrow (the circulation of appearances; RAT-181):** for every pair of numbers, the net count over
    the earlier pairs of consecutive draws of "i, then j" less "j, then i", with the part explained by levels alone
    taken out exactly (the circulation); before each draw a number's flow is the circulation out of the numbers
    just drawn, and its score that flow times one strength fitted to the earlier draws, of either sign.
    1. `E_075/ARROW_CIRCULATION_V1` - the whole circulation, the hand-on into the last earlier draw left out (an
       exact ratio of whole numbers). Needs 104.
    2. `E_075/ARROW_VORTEX_V1` - only the strongest plane (whirl) of that circulation, weighted by how clearly it
       stands clear of the next (floating point). Needs 104.
    3. `E_075/ARROW_CIRCULATION_LATEST_V1` - the whole circulation with the hand-on into the last earlier draw
       included (an exact ratio of whole numbers). Needs 104.

''')
m = swap(m, '''susceptibility (built: E_74); 2 time's arrow; 3 the fortunes of simple predictors (realising E_56); 4 reflection
memory; 5 record envelope; 6 growing surface; 7 barrel echo (realising E_67); 8 ink and mass; 9 binary syndromes.''',
         '''susceptibility (built: E_74); 2 time's arrow (built: E_75); 3 the fortunes of simple predictors (realising
E_56); 4 reflection memory; 5 record envelope; 6 growing surface; 7 barrel echo (realising E_67); 8 ink and mass;
9 binary syndromes.''')
for n, line in enumerate(m.split('\n'), 1):
    if len(line) > 120:
        print('manual long', n, len(line))
open(MANUAL, 'wb').write(m.replace('\n', '\r\n').encode('ascii'))

r = load(README)
r = swap(r, '''- **E_074, avalanche susceptibility (RAT-180, 16 December 2026):** the first idea of the R-040 programme (RAT-179),
  one variant, built and reviewed in DEV (code review PASS). DEV holds 90 methods in 34 families.''',
         '''- **E_074, avalanche susceptibility (RAT-180, 16 December 2026):** the first idea of the R-040 programme (RAT-179),
  one variant, released on 16 December 2026.
- **E_075, time's arrow (RAT-181, 16 December 2026):** the second idea of the R-040 programme, three variants (the
  circulation of appearances between consecutive draws with the last hand-on left out, its strongest whirl, and
  the circulation with the last hand-on in), built and reviewed in DEV (code review PASS). DEV holds 93 methods in
  35 families.''')
for n, line in enumerate(r.split('\n'), 1):
    if len(line) > 120:
        print('readme long', n, len(line))
open(README, 'wb').write(r.replace('\n', '\r\n').encode('ascii'))
print('written')
