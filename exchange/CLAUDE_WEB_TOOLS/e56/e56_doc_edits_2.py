"""The reviewer's non-blocking point on 2ebf90e: Appendix B keeps the catalogue's wider E_56 (a time-varying
mixture of the installed methods' stored forecasts) as a lead for later, as the ratified E_56 v0.4 sections 2.6
and 9 say. Named replacements only. Run from the repository root."""
import sys

MANUAL = 'a_p_r_i_r_DEV/OPERATIONS_MANUAL.md'


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    return text.replace(old, new)


m = open(MANUAL, 'rb').read().decode('ascii').replace('\r\n', '\n')
m = swap(m, '''36. **E_56 The Fortunes of Simple Predictors (realising the catalogue's E_56; RAT-182):** three simple rules, each
    scaled to mean nought and variance one under fair draws: LAST (in the last earlier draw), RECENT (how often in
    the 12 draws before that) and LONG (how often in all the earlier draws before those); a rule's success at a
    draw is the sum of its scaled values over the numbers drawn.''',
         '''36. **E_56 The Fortunes of Simple Predictors (a concrete form of the catalogue's E_56; RAT-182):** three simple
    rules, each scaled to mean nought and variance one under fair draws: LAST (in the last earlier draw), RECENT
    (how often in the 12 draws before that) and LONG (how often in all the earlier draws before those); a rule's
    success at a draw is the sum of its scaled values over the numbers drawn. The catalogue's wider E_56 (Adaptive
    Temporal Method Mixtures: a time-varying mixture of the installed methods' stored forecasts) is kept as a lead
    for later; it would need the engine's help and a decision of its own (E_56 v0.4, sections 2.6 and 9).''')
for n, line in enumerate(m.split('\n'), 1):
    if len(line) > 120 and ('E_56' in line or 'E_056' in line):
        print('manual long', n, len(line))
open(MANUAL, 'wb').write(m.replace('\n', '\r\n').encode('ascii'))
print('written')
