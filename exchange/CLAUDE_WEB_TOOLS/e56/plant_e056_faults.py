"""Plant one fault at a time in a copy of DEV's E_056 family files, run the E_056 tests, report which are caught.

Run from the root of a DEV tree (a copy, never the real one), with the family and its tests in place. Each planted
file is compiled first: a plant that does not compile is reported as BROKEN, never as caught (the lesson of
E_075's planted faults). INVENTED DRAWS ONLY: the tests read nothing real. Nothing here is project code.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

DEV = pathlib.Path('.').resolve()
CORE = 'src/methods/E_056/core_v1.py'
VARIANTS = 'src/methods/E_056/variants.py'
FAULTS = [
    ('a fortune updated before its draw is scored', CORE,
     "        feature = [sum(fortunes[m] * rules[m][place] for m in range(3)) for place in range(size)]\r\n"
     "        if t == len(places):\r\n            break\r\n"
     "        successes = [sum(rule[place] for place in places[t]) for rule in rules]\r\n",
     "        successes = [sum(rule[place] for place in places[t]) for rule in rules] if t < len(places) else [0] * 3\r\n"
     "        fortunes = [memory * fortunes[m] + successes[m] for m in range(3)]\r\n"
     "        feature = [sum(fortunes[m] * rules[m][place] for m in range(3)) for place in range(size)]\r\n"
     "        if t == len(places):\r\n            break\r\n"),
    ('the span one draw too long (13)', CORE, 'SPAN = 12', 'SPAN = 13'),
    ('route 1: RECENT and LONG sharing a draw', CORE,
     '            if t - 1 - SPAN >= 0:\r\n                for place in places[t - 1 - SPAN]:\r\n'
     '                    self.recent[place] -= 1\r\n',
     '            if t - 1 - SPAN >= 0:\r\n                for place in places[t - 1 - SPAN]:\r\n'),
    ('route 2: RECENT one draw short', CORE, '    upto = np.maximum(origins - 1, 0)', '    upto = np.maximum(origins - 2, 0)'),
    ('route 1: the scale without the factor c', CORE,
     'scale = math.sqrt(drawn * (size - drawn) * square / (size * (size - 1)))', 'scale = math.sqrt(square)'),
    ('route 2: the scale without the factor c', CORE,
     'scale = np.sqrt(fair * (centred ** 2).sum(axis=1, keepdims=True))', 'scale = np.sqrt((centred ** 2).sum(axis=1, keepdims=True))'),
    ('route 1: a silent rule dividing by nought', CORE, '    if square == 0:\r\n        return [0.0] * size\r\n', ''),
    ('route 1: the discount applied to the new success', CORE,
     'fortunes = [memory * fortunes[m] + successes[m] for m in range(3)]',
     'fortunes = [memory * (fortunes[m] + successes[m]) for m in range(3)]'),
    ('the full memory given memory 13\'s lambda', VARIANTS,
     "'FORTUNES_FULL_MEMORY_V1': VariantSettings(minimum_earlier_draws=104, form=FORTUNES, memory=1.0)",
     "'FORTUNES_FULL_MEMORY_V1': VariantSettings(minimum_earlier_draws=104, form=FORTUNES, memory=12 / 13)"),
    ('route 1: the sign of the strength lost', CORE, '    strength = evidence / spread', '    strength = abs(evidence) / spread'),
    ('route 1: V = 0 not refused', CORE,
     '    if not spread > 0.0:\r\n        raise MethodFailed(refusal)', '    if spread < 0.0:\r\n        raise MethodFailed(refusal)'),
    ('route 2: the identity not required', CORE,
     '        if abs(by_squares - evidence) > IDENTITY_TOLERANCE * max(1.0, squares):',
     '        if False and abs(by_squares - evidence) > IDENTITY_TOLERANCE * max(1.0, squares):'),
    ('verify: the tolerance widened to 1e-3', CORE, 'RELATIVE_TOLERANCE = 1e-9', 'RELATIVE_TOLERANCE = 1e-3'),
    ('the minimum read as 103', CORE, 'if len(rows) < settings.minimum_earlier_draws:\r\n        return MethodOutput(barrels={})',
     'if len(rows) < settings.minimum_earlier_draws - 1:\r\n        return MethodOutput(barrels={})'),
    ('verify: MethodFailed not turned into ValueError', CORE,
     "        except MethodFailed as failure:\r\n            raise ValueError(f'{METHOD_ID} check: the second route failed",
     "        except ZeroDivisionError as failure:\r\n            raise ValueError(f'{METHOD_ID} check: the second route failed"),
    ('direct: a silent origin counted', CORE,
     '            if any(rules[m]):                                   # a silent rule adds nothing and is not counted',
     '            if True:                                            # a silent rule adds nothing and is not counted'),
    ('direct: the current success taken into the weight before the feature', CORE,
     "        weights = [totals[m] / counts[m] if counts[m] else 0.0 for m in range(3)]\r\n",
     "        if t < len(places):\r\n            for m in range(3):\r\n                if any(rules[m]):\r\n"
     "                    totals[m] += sum(rules[m][place] for place in places[t])\r\n                    counts[m] += 1\r\n"
     "        weights = [totals[m] / counts[m] if counts[m] else 0.0 for m in range(3)]\r\n"),
    ('direct: the total not divided by the count', CORE,
     'weights = [totals[m] / counts[m] if counts[m] else 0.0 for m in range(3)]',
     'weights = [totals[m] if counts[m] else 0.0 for m in range(3)]'),
    ('direct route 2: the total not divided by the count', CORE,
     'means.append(float((table[:total] * incidence).sum()) / speaking if speaking else 0.0)',
     'means.append(float((table[:total] * incidence).sum()) if speaking else 0.0)'),
    ('direct: a fitted strength multiplied on (the variant scored as a fortune variant)', VARIANTS,
     "'FORTUNES_DIRECT_V1': VariantSettings(minimum_earlier_draws=104, form=DIRECT, memory=0.0)",
     "'FORTUNES_DIRECT_V1': VariantSettings(minimum_earlier_draws=104, form=FORTUNES, memory=1.0)"),
    ("route 2 shares route 1's fortune scoring", CORE,
     '_scores_by_strength(evidence, spread, feature,\r\n                                                                                      low)',
     "_strength_scores(evidence, spread, feature.tolist(),\r\n                                                                                      low, 'V = 0')"),
    ("route 2 shares route 1's direct scoring", CORE,
     '    scores = {}\r\n    for place, value in enumerate(feature.tolist()):\r\n'
     '        scores[low + place] = 0.0 if value == 0.0 else float(value)\r\n    return means, feature, scores',
     '    return means, feature, _direct_scores(feature.tolist(), low)'),
    ("route 2: a nought left as -0.0", CORE, 'scores[low + place] = 0.0 if score == 0.0 else score', 'scores[low + place] = score'),
    ('route 2: the discount matrix one lag late', CORE,
     '    lags = np.arange(total + 1)[:, None] - 1 - np.arange(total)[None, :]',
     '    lags = np.arange(total + 1)[:, None] - 2 - np.arange(total)[None, :]'),
    ('route 2: V without the cross-products', CORE,
     '        gram = np.array([[tables[a][t] @ tables[b][t] for b in range(3)] for a in range(3)])',
     '        gram = np.diag([tables[a][t] @ tables[a][t] for a in range(3)])'),
]
caught = broken = 0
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
        compiled = subprocess.run([sys.executable, '-B', '-c', f'compile(open({str(copy / path)!r}).read(), "x", "exec")'],
                                  capture_output=True, text=True)
        if compiled.returncode != 0:
            broken += 1
            print('BROKEN  ' + name + '  (the planted file does not compile)')
            continue
        run = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'tests.test_research_method_E_056'], cwd=copy,
                             capture_output=True, text=True, timeout=900)
        failed = run.returncode != 0
        caught += failed
        last = [line for line in run.stderr.splitlines() if line.startswith(('FAILED', 'OK'))]
        print(('CAUGHT  ' if failed else 'MISSED  ') + name + '  [' + (last[-1] if last else '?') + ']')
print(caught, 'of', len(FAULTS), 'caught;', broken, 'broken plants')
