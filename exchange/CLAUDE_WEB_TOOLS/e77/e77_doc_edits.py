"""E_077's lines in the manual's Appendix B and DEV's README: 104 methods in 38 families; Mobius memory built (idea 5
of the R-040 programme). Named replacements only. Run from the repository root."""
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
m = swap(m, '''reviewer's two wording points), **and 16 December 2026** (R-043: Appendix B to 90 methods with E_040 and E_074,
and the R-040 programme among the leads; then 93 methods with E_075, 97 with E_056, and 100 with E_076).''',
         '''reviewer's two wording points), **and 16 December 2026** (R-043: Appendix B to 90 methods with E_040 and E_074,
and the R-040 programme among the leads; then 93 methods with E_075, 97 with E_056, and 100 with E_076), **and 17
December 2026** (104 methods with E_077).''')
m = swap(m, '**Implemented in DEV: 100 variants in 37 families.**', '**Implemented in DEV: 104 variants in 38 families.**')
m = swap(m, '''    3. `E_076/REFLECT_WHOLE_V1` - the product of every draw before it (strongly mixed); the costliest method
       installed. Needs 104.
''', '''    3. `E_076/REFLECT_WHOLE_V1` - the product of every draw before it (strongly mixed); the costliest method
       installed. Needs 104.

38. **E_77 Mobius Memory (RAT-185; idea 5 of the R-040 programme, from the owner's Smith chart question):** every
    number carries a point in a disk, starting at the centre, turned after each draw by one rotation (one turn for
    every average wait of a number) and then moved one way if drawn and the other if not; where it stands depends
    on the order of the number's appearances. Its two coordinates, read as the next draw meets them, are fitted to
    the earlier draws with two strengths (a strength and a phase of the rhythm). Both routes floating point,
    within max(1e-9 relative, 1e-12); a guard refuses a forecast whose state is not finite, or whose Mobius state
    leaves the disk by more than 1e-9.
    1. `E_077/MOBIUS_MEMORY26_V1` - the disk's own (Mobius) moves at a memory scale of 26 draws. Needs 104.
    2. `E_077/MOBIUS_MEMORY52_V1` - the same at a memory scale of 52 draws. Needs 104.
    3. `E_077/LINEAR_MEMORY52_V1` - the control: a fading linear wave of the same rhythm at 52 draws, with no
       interaction between events. Needs 104.
    4. `E_077/MOBIUS_BEYOND_LINEAR52_V1` - what Mobius 52 holds beyond the control: its readouts less the part a
       straight-line fit on the control's readouts gives over the earlier draws (refitted for every target). The
       comparison of the Mobius form with the control, made as a forecast. Needs 104.
''')
m = swap(m, '''(built: E_56); 4 reflection memory (built: E_76); 5 Mobius memory (from the owner's Smith chart question, R-045);''',
         '''(built: E_56); 4 reflection memory (built: E_76); 5 Mobius memory (built: E_77; from the Smith chart, R-045);''')
r = load(README)
r = swap(r, '''  every older draw, read against the last earlier draw; both routes exact), built and reviewed in DEV (code review
  PASS). DEV holds 100 methods in 37 families.''', '''  every older draw, read against the last earlier draw; both routes exact), released on 17 December 2026.
- **E_077, Mobius memory (RAT-185, 17 December 2026):** the fifth idea of the R-040 programme, from the owner's Smith
  chart question; four variants (each number a point in a disk, turned each draw by one rotation and moved by the
  disk's own moves, at memory scales 26 and 52; the fading linear control at 52; and what Mobius 52 holds beyond
  the control), built and reviewed in DEV (code review PASS) and run there. DEV holds 104 methods in 38 families.''')
for name, text in ((MANUAL, m), (README, r)):              # no line over 120 added (the manual has tables)
    before = sum(len(line) > 120 for line in load(name).split('\n'))
    if sum(len(line) > 120 for line in text.split('\n')) != before:
        sys.exit(f'{name}: a line over 120 characters was added')
    text.encode('ascii')
for name, text in ((MANUAL, m), (README, r)):
    open(name, 'wb').write(text.replace('\n', '\r\n').encode('ascii'))
print('written')
