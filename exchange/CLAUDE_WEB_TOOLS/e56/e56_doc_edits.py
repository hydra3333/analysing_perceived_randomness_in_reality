"""E_056's lines in the manual's Appendix B and DEV's README: 97 methods in 36 families (as e75_doc_edits.py did for
E_075). Named replacements only. Run from the repository root."""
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
m = swap(m, '''and the R-040 programme among the leads; then 93 methods with E_075). Written by the Claude web chat from the
code of build stages B1 and B2 (DEV, the integrated design RAT-163 with RAT-164 to RAT-166). It replaces edition 3,''',
         '''and the R-040 programme among the leads; then 93 methods with E_075, and 97 with E_056). Written by the Claude
web chat from the code of build stages B1 and B2 (DEV, the integrated design RAT-163 with RAT-164 to RAT-166). It
replaces edition 3,''')
m = swap(m, '**Implemented in DEV: 93 variants in 35 families.**', '**Implemented in DEV: 97 variants in 36 families.**')
m = swap(m, '''    3. `E_075/ARROW_CIRCULATION_LATEST_V1` - the whole circulation with the hand-on into the last earlier draw
       included (an exact ratio of whole numbers). Needs 104.

''', '''    3. `E_075/ARROW_CIRCULATION_LATEST_V1` - the whole circulation with the hand-on into the last earlier draw
       included (an exact ratio of whole numbers). Needs 104.

36. **E_56 The Fortunes of Simple Predictors (realising the catalogue's E_56; RAT-182):** three simple rules, each
    scaled to mean nought and variance one under fair draws: LAST (in the last earlier draw), RECENT (how often in
    the 12 draws before that) and LONG (how often in all the earlier draws before those); a rule's success at a
    draw is the sum of its scaled values over the numbers drawn.
    1. `E_056/FORTUNES_MEMORY1_V1` - each rule weighted by its success at the last earlier draw alone; the weighted
       sum times one strength fitted to the earlier draws, of either sign (floating point). Needs 104.
    2. `E_056/FORTUNES_MEMORY13_V1` - the same with fading fortunes (each earlier success counted down by 12/13 a
       draw). Needs 104.
    3. `E_056/FORTUNES_FULL_MEMORY_V1` - the same with every earlier success counted in full (a non-fading
       comparator, not a first-order reference). Needs 104.
    4. `E_056/FORTUNES_DIRECT_V1` - the first-order control: each rule weighted by its mean success over the
       earlier draws at which it spoke, the weighted sum ranked as it stands, with no strength fitted. Needs 104.

''')
m = swap(m, '''   Complementarity-Aware Multi-Method Combination; E_56 Adaptive Temporal Method Mixtures.''',
         '''   Complementarity-Aware Multi-Method Combination.''')
m = swap(m, '''susceptibility (built: E_74); 2 time's arrow (built: E_75); 3 the fortunes of simple predictors (realising
E_56); 4 reflection memory; 5 record envelope; 6 growing surface; 7 barrel echo (realising E_67); 8 ink and mass;
9 binary syndromes.''', '''susceptibility (built: E_74); 2 time's arrow (built: E_75); 3 the fortunes of simple predictors (built: E_56);
4 reflection memory; 5 record envelope; 6 growing surface; 7 barrel echo (realising E_67); 8 ink and mass; 9 binary
syndromes.''')
for n, line in enumerate(m.split('\n'), 1):
    if len(line) > 120:
        print('manual long', n, len(line))
open(MANUAL, 'wb').write(m.replace('\n', '\r\n').encode('ascii'))

r = load(README)
r = swap(r, '''- **E_075, time's arrow (RAT-181, 16 December 2026):** the second idea of the R-040 programme, three variants (the
  circulation of appearances between consecutive draws with the last hand-on left out, its strongest whirl, and
  the circulation with the last hand-on in), built and reviewed in DEV (code review PASS). DEV holds 93 methods in
  35 families.''', '''- **E_075, time's arrow (RAT-181, 16 December 2026):** the second idea of the R-040 programme, three variants (the
  circulation of appearances between consecutive draws with the last hand-on left out, its strongest whirl, and
  the circulation with the last hand-on in), released on 16 December 2026.
- **E_056, the fortunes of simple predictors (RAT-182, 16 December 2026):** the third idea of the R-040 programme,
  four variants (three simple rules weighted by their fortunes over a memory of 1 draw, of 13 draws and of every
  draw, and the direct first-order control), built and reviewed in DEV (code review PASS). DEV holds 97 methods in
  36 families.''')
for n, line in enumerate(r.split('\n'), 1):
    if len(line) > 120:
        print('readme long', n, len(line))
open(README, 'wb').write(r.replace('\n', '\r\n').encode('ascii'))
print('written')
