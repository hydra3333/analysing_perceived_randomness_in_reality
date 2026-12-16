"""E_076's lines in the manual's Appendix B and DEV's README: 100 methods in 37 families; the R-040 programme as
amended by RAT-183 (ten ideas, Mobius memory idea 5). Named replacements only. Run from the repository root."""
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
m = swap(m, '''and the R-040 programme among the leads; then 93 methods with E_075, and 97 with E_056). Written by the Claude
web chat from the code of build stages B1 and B2 (DEV, the integrated design RAT-163 with RAT-164 to RAT-166). It
replaces edition 3,''', '''and the R-040 programme among the leads; then 93 methods with E_075, 97 with E_056, and 100 with E_076).
Written by the Claude web chat from the code of build stages B1 and B2 (DEV, the integrated design RAT-163 with
RAT-164 to RAT-166). It replaces edition 3,''')
m = swap(m, '**Implemented in DEV: 97 variants in 36 families.**', '**Implemented in DEV: 100 variants in 37 families.**')
m = swap(m, '''    4. `E_056/FORTUNES_DIRECT_V1` - the first-order control: each rule weighted by its mean success over the
       earlier draws at which it spoke, the weighted sum ranked as it stands, with no strength fitted. Needs 104.

''', '''    4. `E_056/FORTUNES_DIRECT_V1` - the first-order control: each rule weighted by its mean success over the
       earlier draws at which it spoke, the weighted sum ranked as it stands, with no strength fitted. Needs 104.

37. **E_76 Reflection Memory (RAT-184; idea 4 of the R-040 programme):** each earlier draw is a mirror (a
    reflection) in the space of the numbers; the mirrors applied in the order the draws came, less the same mirrors
    applied in the opposite order, read against the last earlier draw, give a field over the numbers (reversing
    the older draws turns it upside down); one strength of either sign, fitted to the earlier draws. Both routes
    exact (whole numbers, one correctly rounded division a score); verify requires the same floats.
    1. `E_076/REFLECT_LAST2_V1` - the product of the 2 draws before the last earlier draw (at most four different
       scores a draw). Needs 104.
    2. `E_076/REFLECT_LAST8_V1` - the product of the 8 draws before it (partly mixed). Needs 104.
    3. `E_076/REFLECT_WHOLE_V1` - the product of every draw before it (strongly mixed); the costliest method
       installed. Needs 104.

''')
m = swap(m, '''**The R-040 programme** (RAT-179, 16 December 2026; `exchange\\OWNER_REMINDERS.md`, R-044): nine new hypotheses
from both AIs, worked through one at a time ahead of the earlier selections, each on its own GO: 1 avalanche
susceptibility (built: E_74); 2 time's arrow (built: E_75); 3 the fortunes of simple predictors (built: E_56);
4 reflection memory; 5 record envelope; 6 growing surface; 7 barrel echo (realising E_67); 8 ink and mass; 9 binary
syndromes.''', '''**The R-040 programme** (RAT-179, amended by RAT-183, 16 December 2026; `exchange\\OWNER_REMINDERS.md`, R-044):
ten new hypotheses from both AIs, worked through one at a time ahead of the earlier selections, each on its own
GO: 1 avalanche susceptibility (built: E_74); 2 time's arrow (built: E_75); 3 the fortunes of simple predictors
(built: E_56); 4 reflection memory (built: E_76); 5 Mobius memory (from the owner's Smith chart question, R-045);
6 record envelope; 7 growing surface; 8 barrel echo (realising E_67); 9 ink and mass; 10 binary syndromes.''')
open(MANUAL, 'wb').write(m.replace('\n', '\r\n').encode('ascii'))

r = load(README)
r = swap(r, '''- **E_056, the fortunes of simple predictors (RAT-182, 16 December 2026):** the third idea of the R-040 programme,
  four variants (three simple rules weighted by their fortunes over a memory of 1 draw, of 13 draws and of every
  draw, and the direct first-order control), built and reviewed in DEV (code review PASS). DEV holds 97 methods in
  36 families.''', '''- **E_056, the fortunes of simple predictors (RAT-182, 16 December 2026):** the third idea of the R-040 programme,
  four variants (three simple rules weighted by their fortunes over a memory of 1 draw, of 13 draws and of every
  draw, and the direct first-order control), released on 16 December 2026.
- **E_076, reflection memory (RAT-184, 16 December 2026):** the fourth idea of the R-040 programme, three variants
  (each earlier draw a reflection of the space of the numbers; the product of the last 2, of the last 8 and of
  every older draw, read against the last earlier draw; both routes exact), built and reviewed in DEV (code review
  PASS). DEV holds 100 methods in 37 families.''')
open(README, 'wb').write(r.replace('\n', '\r\n').encode('ascii'))
print('written')
