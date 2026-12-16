"""Plant one fault at a time in a copy of DEV's E_075 family files, run the E_075 tests, report which are caught.

Run from the root of a DEV tree (a copy, never the real one), with the family and its tests in place.
INVENTED DRAWS ONLY: the tests read nothing real. Nothing here is project code.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

DEV = pathlib.Path('.').resolve()
CORE = 'src/methods/E_075/core_v1.py'
VARIANTS = 'src/methods/E_075/variants.py'
FAULTS = [
    ('the hand-on into the probe included in the first variant', VARIANTS,
     "'ARROW_CIRCULATION_V1': VariantSettings(minimum_earlier_draws=104, flow=CIRCULATION, latest_hand_on=False)",
     "'ARROW_CIRCULATION_V1': VariantSettings(minimum_earlier_draws=104, flow=CIRCULATION, latest_hand_on=True)"),
    ('the hand-on into the probe left out of the third variant', VARIANTS,
     "flow=CIRCULATION, latest_hand_on=True)", "flow=CIRCULATION, latest_hand_on=False)"),
    ("the third's own-trend term taken at the draw before the probe", CORE,
     'ended = set(probe) if latest else set(places[t - 1])', 'ended = set(places[t - 1])'),
    ('route 1: the own-trend term dropped', CORE,
     "flows.append([size * sums[j] - drawn * drawn * ((j in ended) - (j in first))\r\n"
     "                      + drawn * (overlap_ended - overlap_first) for j in range(size)])",
     "flows.append([size * sums[j] for j in range(size)])"),
    ('route 1: the sign of a hand-on reversed', CORE,
     '            table[i][j] += 1\r\n            table[j][i] -= 1', '            table[i][j] -= 1\r\n            table[j][i] += 1'),
    ('route 2: the sign of a hand-on reversed', CORE,
     'return np.outer(before, after) - np.outer(after, before)', 'return np.outer(after, before) - np.outer(before, after)'),
    ('route 1: a hand-on counted across a gap of two draws', CORE,
     '# the hand-on into the probe draw, counted afterwards\r\n            _count_hand_on(current, places[t - 1], probe)',
     '# the hand-on into the probe draw, counted afterwards\r\n            _count_hand_on(current, places[max(t - 2, 0)], probe)'),
    ('route 1: the second plane taken for the first', CORE, 'return vectors[:, -2:], weight_of_plane', 'return vectors[:, -4:-2], weight_of_plane'),
    ('route 2: the second plane taken for the first', CORE, 'plane = left[:, :2]', 'plane = left[:, 2:4]'),
    ('route 1: the weight an all-or-nothing cutoff', CORE, '    return (separation - SEPARATION) / SEPARATION', '    return 1.0'),
    ('route 2: the weight an all-or-nothing cutoff', CORE,
     'weight = 1.0 if separation >= 2 * SEPARATION else (separation - SEPARATION) / SEPARATION', 'weight = 1.0'),
    ('route 1: the equal-rows guard removed', CORE,
     '        if len(members) > 1:\r\n            vortex[members] = sum(', '        if False:\r\n            vortex[members] = sum('),
    ('route 2: the equal-rows guard removed', CORE,
     '        if len(members) > 1:\r\n            vortex[members] = vortex[members].sum()', '        if False:\r\n            vortex[members] = vortex[members].sum()'),
    ('route 1: the snap removed', CORE,
     '    vortex[np.abs(vortex) <= SNAP * whole] = 0.0            # guard 3: rounding-sized components set to nought',
     '    pass'),
    ('route 2: the snap removed', CORE, '    vortex[np.abs(vortex) <= SNAP * whole] = 0.0\r\n    return vortex', '    return vortex'),
    ("route 1: the vortex's moments taken without the mean", CORE, '    mean = float(vortex.sum()) / len(vortex)', '    mean = 0.0'),
    ("route 2: the vortex's moments taken without the mean", CORE, '    centre = vortex.sum() / len(vortex)', '    centre = 0.0'),
    ('route 1: the evidence summed over the probe draw, not the next', CORE,
     'evidence += sum(flows[t][j] for j in places[t + 1])', 'evidence += sum(flows[t][j] for j in places[t])'),
    ("route 2: the identity's extra term dropped", CORE,
     'wanted = energy - singles if latest else energy - singles - 2 * adjacent', 'wanted = energy - singles'),
    ('the circulations: the sign of the strength lost', CORE,
     'return {low + place: evidence * size * (size - 1) * value / denominator',
     'return {low + place: abs(evidence) * size * (size - 1) * value / denominator'),
    ('the vortex: the sign of the strength lost', CORE, 'factor = evidence * size', 'factor = abs(evidence) * size'),
    ('route 1: W = 0 not refused', CORE, '    if spread == 0:\r\n        raise MethodFailed(refusal)', '    if spread < 0:\r\n        raise MethodFailed(refusal)'),
    ('verify: MethodFailed not turned into ValueError', CORE,
     "        except MethodFailed as failure:\r\n            raise ValueError(f'{METHOD_ID} check: the second route failed",
     "        except ZeroDivisionError as failure:\r\n            raise ValueError(f'{METHOD_ID} check: the second route failed"),
    ('verify: the tolerance widened to 1e-3', CORE, 'RELATIVE_TOLERANCE = 1e-9', 'RELATIVE_TOLERANCE = 1e-3'),
    ('the minimum read as 103', CORE, 'if len(rows) < settings.minimum_earlier_draws:\r\n        return MethodOutput(barrels={})',
     'if len(rows) < settings.minimum_earlier_draws - 1:\r\n        return MethodOutput(barrels={})'),
    ('route 2: the flow from the next draw (a look ahead)', CORE,
     '        flow = [int(value) for value in table[places[t], :].sum(axis=0)]',
     '        flow = [int(value) for value in table[places[min(t + 1, len(places) - 1)], :].sum(axis=0)]'),
    ('the vortex: a score of nought left as -0.0', CORE, 'factor * float(value) + 0.0 for', 'factor * float(value) for'),
    ("route 2 shares route 1's circulation scoring (E75-B01)", CORE,
     'return evidence, spread, last, _scores_by_fractions(evidence, spread, last, size, drawn, low)',
     "return evidence, spread, last, _exact_scores(evidence, spread, last, size, drawn, low, 'W = 0')"),
    ("route 2 shares route 1's vortex scoring (E75-B01)", CORE,
     'return evidence, spread, last, _vortex_scores_by_strength(evidence, spread, last, size, drawn, low)',
     "return evidence, spread, last, _vortex_scores(evidence, spread, last, size, drawn, low, 'W_v = 0')"),
    ("route 2: the circulations' fair variance with n in place of n - 1", CORE,
     'fair_variance = Fraction(drawn * (size - drawn), size * (size - 1))',
     'fair_variance = Fraction(drawn * (size - drawn), size * size)'),
    ("route 2: the vortex's strength with its sign lost", CORE,
     'strength = evidence / (spread * drawn', 'strength = abs(evidence) / (spread * drawn'),
    ("route 2: the vortex's nought left as -0.0", CORE,
     'scores[low + place] = 0.0 if score == 0.0 else score', 'scores[low + place] = score'),
    ('the circulations: evidence of nought refused', CORE,
     '    if spread == 0:\r\n        raise MethodFailed(refusal)', '    if spread == 0 or evidence == 0:\r\n        raise MethodFailed(refusal)'),
]
caught = 0
for name, path, old, new in FAULTS:
    original = (DEV / path).read_bytes().decode('ascii')
    if original.count(old) != 1:
        print('NOT PLANTED (text not found exactly once):', name)
        continue
    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp) / 'DEV'
        shutil.copytree(DEV, copy, ignore=shutil.ignore_patterns('.venv', 'results', 'source_data', '__pycache__',
                                                                 'transitory_data'))
        (copy / path).write_bytes(original.replace(old, new).encode('ascii'))
        run = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'tests.test_research_method_E_075'], cwd=copy,
                             capture_output=True, text=True, timeout=900)
        failed = run.returncode != 0
        caught += failed
        last = [line for line in run.stderr.splitlines() if line.startswith(('FAILED', 'OK'))]
        print(('CAUGHT  ' if failed else 'MISSED  ') + name + '  [' + (last[-1] if last else '?') + ']')
print(caught, 'of', len(FAULTS), 'caught')
