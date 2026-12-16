"""Make the ratified E_76 specification v0.3 from v0.2 by named replacements: the ratification's status lines and
the reviewer's non-blocking points (recheck 7318907c, section 4); no change to an algorithm. Run from the
repository root."""
import sys

SRC = 'exchange/Claude_E76_Method_Specification_v0_2_20261216.md'
OUT = 'doc/Predictive_Randomness_E76_Method_Specification_v0_3.md'

s = open(SRC, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    s = s.replace(old, new)


swap('# Method specification v0.2: E_76 - Reflection Memory (does the order of the draws leave a direction?)',
     '# Method specification v0.3 (RATIFIED, RAT-184): E_76 - Reflection Memory (does draw order leave a direction?)')
swap('Version v0.2, 16 December 2026, 22:52.',
     '**Status: RATIFIED by the project owner as RAT-184** (16 December 2026, 23:05, decision log entry 1250: "yes to\n'
     'your joint recommendation and go to build now"), **with option 8(a), both routes exact**, and the eight\n'
     'differences of section 0A, after the reviewer\'s FINAL SPECIFICATION PASS\n'
     '(`exchange/ChatGPT_E76_Specification_v0_2_Focused_Recheck_20261216.md`, commit `7318907c`). **v0.3 is v0.2 with\n'
     'these status lines and the reviewer\'s non-blocking points** (its section 4: the E_75 wording in 2.5; the scope\n'
     'of the two exact facts in 2.4; two planted faults that are equivalent mutants dropped, and the tests\' per-origin\n'
     'and exact G and V checks named, in 8; the time a tree marked approximate), by Claude on Opus, with\n'
     '`exchange/CLAUDE_WEB_TOOLS/e76/make_e76_v0_3.py`. No algorithm changed. The build GO was given with the\n'
     'ratification. v0.2 stays in `exchange/` as passed.\n\nVersion v0.2, 16 December 2026, 22:52.')
swap('**Status: for the reviewer\'s recheck, then the owner\'s ratification. It authorises no code.** Built from',
     '(v0.2\'s status: for the reviewer\'s recheck, then the owner\'s ratification; superseded above.) Built from')
swap('- **For you to decide, after the reviewer\'s recheck:** ratification, with the eight differences of section 0A,\n'
     '  and within them the one choice about cost (difference 8). The build needs its own GO.',
     '- **Ratified** (RAT-184) with the eight differences of section 0A and option 8(a); the build GO was given with\n'
     '  it.')
swap('''  older draws are exchangeable, a reversal flips f, and so `E[G] = 0` exactly: a fixed preference for some
  numbers gives this family nothing to find. And under a pure "repeat (or avoid) the last draw" law the expected
  gain at each origin is nought, because f is at right angles to the probe. Neither rules out every other
  dependence.''',
     '''  older draws are exchangeable, a reversal flips f, and so `E[G] = 0` exactly: a statement about the expected
  evidence, not a guarantee that no finite sample can show an association. And under a pure "repeat (or avoid)
  the last draw" law, one whose weights depend only on a set's overlap with the probe, the expected gain at each
  origin is nought, because f is at right angles to the probe. Neither rules out every other dependence.''')
swap('''  origin to origin. It is not a term of `ARROW_CIRCULATION_LATEST_V1` (which also holds the hand-on into the
  probe), and the vortex variant reads a projected plane, not the sum.''',
     '''  origin to origin. The same older-to-older term is also present in `ARROW_CIRCULATION_LATEST_V1`, but it is not
  that variant's newest term (its newest is the hand-on into the probe); the vortex variant reads a projected
  plane, not the sum.''')
swap('''- **Planted faults,** each compiled first and each shown to bite on a substantive assertion (the lessons of E_075
  and E_056): among them the product taken in the opposite order in one route only, and in both (caught at the
  raw field, since the scores cannot show it); the probe taken into the product; a window one draw long or
  short; the newest older draw left out; a wrong scale (a power of den or of K one too many or too few); c left
  out; the growing scale of 3B dropped from G or from V; the final division by den dropped; the sign of the
  strength lost; route 2 sharing route 1's scoring; P or Q of 5A built from the wrong triangle; S multiplied on
  the wrong side in 5B; the identity for row sums used where the actual sums belong.''',
     '''- **Per-origin and exact checks,** beside the score equality: the fields at every origin of both routes compared
  exactly (each over its own scale), and G and V of both routes compared as exact fractions of their true size;
  useful above all where a fit is nought.
- **Planted faults,** each compiled first and each shown to bite on a substantive assertion (the lessons of E_075
  and E_056): among them the product taken in the opposite order in one route only, and in both (caught at the
  raw field, since the scores cannot show it); the probe taken into the product; a window one draw long or
  short; the newest older draw left out; a genuine wrong scale (the final den alone dropped or doubled; a wrong
  rescaling at one origin); c left out; the growing scale of 3B dropped from G or from V; the sign of the
  strength lost; route 2 sharing route 1's scoring; P or Q of 5A built from the wrong triangle; S multiplied on
  the wrong side in 5B. **Not planted, being equivalent mutants** (the reviewer's point): `den^e` used for S's
  row sums (mathematically equal on a correct S; that route 2 forms the actual sums is shown by reading the
  source, or by an isolated test on a deliberately perturbed S) and any common scaling of every field (it
  cancels in the scores).''')
swap('''our slowest method (E_033: 1.15 to 1.47). For the stored history that is about 14 minutes of computing a tree,
once, shared among the workers; then about 2 seconds a new draw.''',
     '''our slowest method (E_033: 1.15 to 1.47). For the stored history that is roughly 14 minutes of computing a tree
(approximate work, not a measured wall-clock time: the spread over the workers, the prefix lengths and overhead
decide the elapsed time), once; then about 2 seconds a new draw.''')
bad = [(n, len(line)) for n, line in enumerate(s.split('\n'), 1) if len(line) > 120 and not line.lstrip().startswith('|')]
if bad:
    sys.exit(f'lines over 120: {bad}')
assert s.isascii()
open(OUT, 'wb').write(s.replace('\n', '\r\n').encode('ascii'))
print('written', OUT, len(s.split('\n')), 'lines')
