"""Plant one fault at a time in a copy of DEV's E_076 family files, run the E_076 tests, report which are caught.

Run from the root of a DEV tree (a copy, never the real one), with the family and its tests in place. Each planted
file is compiled first: a plant that does not compile is reported as BROKEN, never as caught (the lesson of
E_075's planted faults). Equivalent mutants are not planted (the reviewer's recheck of E_76 v0.2, section 4): S's
row sums replaced by den^e, and any common scaling of every field. INVENTED DRAWS ONLY. Nothing here is project
code. The texts are matched with the files' line endings taken out and put back.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

DEV = pathlib.Path('.').resolve()
CORE = 'src/methods/E_076/core_v1.py'
VARIANTS = 'src/methods/E_076/variants.py'
FAULTS = [
    ('route 1 windows: the forward pass taken newest first (both passes then the same)', CORE,
     '        for u in older:                                    # R d: the oldest reflection first',
     '        for u in reversed(older):                          # R d: the oldest reflection first'),
    ('route 1 windows: the field\'s sign flipped (route 1 only)', CORE,
     '        field = [a - b for a, b in zip(forward, backward)]\n',
     '        field = [b - a for a, b in zip(forward, backward)]\n'),
    ('both routes, windows: the product in the opposite order (scores unchanged; caught at the raw field only)',
     CORE,
     '        field = [a - b for a, b in zip(forward, backward)]\n',
     '        field = [b - a for a, b in zip(forward, backward)]\n',
     '        weights = [-2 * (powers[length - 1 - i] * lower[i] - powers[i] * upper[i]) for i in range(length)]',
     '        weights = [2 * (powers[length - 1 - i] * lower[i] - powers[i] * upper[i]) for i in range(length)]'),
    ('route 1 whole: the product in the opposite order', CORE,
     '        field = [size * sum(matrix[i][j] - matrix[j][i] for j in probe) for i in range(size)]',
     '        field = [size * sum(matrix[j][i] - matrix[i][j] for j in probe) for i in range(size)]'),
    ('route 1 windows: the probe taken into the product', CORE,
     '        older = us[index - 1 - length:index - 1]', '        older = us[index - length:index]'),
    ('route 1 windows: one draw short', CORE,
     '        older = us[index - 1 - length:index - 1]', '        older = us[index - length:index - 1]'),
    ('route 1 windows: one draw long', CORE,
     '        older = us[index - 1 - length:index - 1]', '        older = us[max(index - 2 - length, 0):index - 1]'),
    ('route 1 whole: the newest older draw left out', CORE,
     '        if index >= 2:\n            newest = places[index - 2]\n            tu = [two * value for value in _u(newest, size, drawn)]\n            rows',
     '        if index >= 3:\n            newest = places[index - 3]\n            tu = [two * value for value in _u(newest, size, drawn)]\n            rows'),
    ('route 1 whole: the final den dropped', CORE,
     '        return _scores_route_1(evidence, spread, fields[-1][1], den, size, drawn, low)',
     '        return _scores_route_1(evidence, spread, fields[-1][1], 1, size, drawn, low)'),
    ('route 1 whole: the growing scale dropped from G', CORE,
     '            evidence = evidence * den + sum(field[place] for place in places[index])',
     '            evidence = evidence + sum(field[place] for place in places[index])'),
    ('route 1 whole: the growing scale dropped from V', CORE,
     '            spread = spread * den * den + sum(value * value for value in field)',
     '            spread = spread * den + sum(value * value for value in field)'),
    ('route 1 windows: the gain scored on the probe, not the next draw', CORE,
     '            evidence += sum(field[place] for place in places[index])\n            spread += sum(value * value for value in field)\n    return evidence, spread, fields, size * den ** length',
     '            evidence += sum(field[place] for place in places[index - 1])\n            spread += sum(value * value for value in field)\n    return evidence, spread, fields, size * den ** length'),
    ('route 1: the sign of the strength lost', CORE,
     '    top = size * (size - 1) * evidence\n    bottom = drawn * (size - drawn) * spread * extra',
     '    top = size * (size - 1) * abs(evidence)\n    bottom = drawn * (size - drawn) * spread * extra'),
    ('route 2 whole: c left out', CORE,
     '        strength = evidence / (Fraction(drawn * (size - drawn), size * (size - 1)) * spread)',
     '        strength = evidence / spread'),
    ('route 2 windows: sharing route 1\'s final scoring', CORE,
     '    target = fields[-1][1]\n    top = size * (size - 1) * evidence\n    bottom = drawn * (size - drawn) * spread\n'
     '    return {low + place: float(Fraction(top * value, bottom)) + 0.0 for place, value in enumerate(target)}',
     '    return _scores_route_1(evidence, spread, fields[-1][1], 1, size, drawn, low)'),
    ('route 2 windows: P built from the wrong triangle', CORE,
     '2 * sum(gam[i][l] * powers[i - 1 - l] * lower[l] for l in range(i))',
     '2 * sum(gam[i][l] * powers[max(l - 1 - i, 0)] * lower[l] for l in range(i + 1, length))'),
    ('route 2 windows: a wrong power of K', CORE,
     '        weights = [-2 * (powers[length - 1 - i] * lower[i] - powers[i] * upper[i]) for i in range(length)]',
     '        weights = [-2 * (powers[length - 1 - i] * lower[i] - powers[length - 1 - i] * upper[i]) for i in range(length)]'),
    ('route 2 whole: S multiplied on the wrong side', CORE,
     '            transpose = [[den * a - s * b for a, b in zip(line, tu)] for line, s in zip(transpose, su)]',
     '            transpose = [[den * a - t * s for a, s in zip(line, su)] for line, t in zip(transpose, tu)]'),
    ('route 2 windows: V = 0 not refused', CORE,
     '    if not fields or spread == 0:\n        raise MethodFailed(f\'{METHOD_ID} route 2: no earlier field (V = 0).\')\n    target',
     '    if not fields:\n        raise MethodFailed(f\'{METHOD_ID} route 2: no earlier field (V = 0).\')\n    target'),
    ('route 1: V = 0 not refused', CORE,
     '    if spread == 0:\n        raise MethodFailed(f\'{METHOD_ID}: no earlier field (V = 0): nothing to fit a strength to.\')\n',
     ''),
    ('verify: a tolerance in place of equality', CORE,
     '            if score != expected or math.copysign(1.0, score) != math.copysign(1.0, expected):',
     '            if abs(score - expected) > 1e-9 * abs(expected):'),
    ('verify: the second route\'s MethodFailed not converted', CORE,
     '        except MethodFailed as failure:\n            raise ValueError(f\'{METHOD_ID} check: the second route failed: {failure}\') from failure',
     '        except ZeroDivisionError as failure:\n            raise ValueError(f\'{METHOD_ID} check: the second route failed: {failure}\') from failure'),
    ('the minimum 103', VARIANTS,
     "'REFLECT_LAST2_V1': VariantSettings(minimum_earlier_draws=104, length=2)",
     "'REFLECT_LAST2_V1': VariantSettings(minimum_earlier_draws=103, length=2)"),
    ('the middle length 7', VARIANTS,
     "'REFLECT_LAST8_V1': VariantSettings(minimum_earlier_draws=104, length=8)",
     "'REFLECT_LAST8_V1': VariantSettings(minimum_earlier_draws=104, length=7)"),
    ('route 1 windows: the first origin one too late', CORE,
     '    for index in range(length + 1, total + 1):\n        probe = us[index - 1]',
     '    for index in range(length + 2, total + 1):\n        probe = us[index - 1]'),
]
caught = broken = 0
only = sys.argv[1:]                                        # optional: plant only the faults whose names hold this text
for name, path, *pairs in FAULTS:
    if only and not any(word in name for word in only):
        continue
    original = (DEV / path).read_bytes().decode('ascii').replace('\r\n', '\n')
    planted = original
    for old, new in zip(pairs[0::2], pairs[1::2]):        # one fault may change several places at once
        if planted.count(old) != 1:
            planted = None
            break
        planted = planted.replace(old, new)
    if planted is None:
        print('NOT PLANTED (text not found exactly once):', name)
        continue
    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp) / 'DEV'
        shutil.copytree(DEV, copy, ignore=shutil.ignore_patterns('.venv', 'results', 'source_data', '__pycache__',
                                                                 'transitory_data', 'records'))
        (copy / path).write_bytes(planted.replace('\n', '\r\n').encode('ascii'))
        compiled = subprocess.run([sys.executable, '-B', '-c', f'compile(open({str(copy / path)!r}).read(), "x", "exec")'],
                                  capture_output=True, text=True)
        if compiled.returncode != 0:
            broken += 1
            print('BROKEN  ' + name + '  (the planted file does not compile)')
            continue
        run = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'tests.test_research_method_E_076'], cwd=copy,
                             capture_output=True, text=True, timeout=900)
        failed = run.returncode != 0
        caught += failed
        last = [line for line in run.stderr.splitlines() if line.startswith(('FAILED', 'OK'))]
        print(('CAUGHT  ' if failed else 'MISSED  ') + name + '  [' + (last[-1] if last else '?') + ']')
print(caught, 'caught;', broken, 'broken plants')
