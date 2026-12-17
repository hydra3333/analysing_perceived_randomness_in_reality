"""Plant one fault at a time in a copy of DEV's E_077 family files, run the E_077 tests, report which are caught.

Run from the root of a DEV tree (a copy, never the real one), with the family and its tests in place. Each planted
file is compiled first: a plant that does not compile is reported as BROKEN, never as caught (the lesson of
E_075's planted faults). Each fault is named for exactly what it changes and in which route (E76-C04, E77-C02).
Not planted (the specification's section 8): the product's rescaling removed, which no test of practical length
can show and which is not called equivalent. INVENTED DRAWS ONLY. Nothing here is project code. The texts are
matched with the files' line endings taken out and put back.

    python <this file> [words]     (optional words: plant only the faults whose names hold one of them)
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

DEV = pathlib.Path('.').resolve()
CORE = 'src/methods/E_077/core_v1.py'
VARIANTS = 'src/methods/E_077/variants.py'
ROUTE_1_VALUES = '    rotation, drawn_value, missed_value, rho = values\n    state = [0j] * size\n'
ROUTE_2_VALUES = '    rotation, drawn_value, missed_value, rho = values\n    table = numpy.zeros((total, size))\n'
FAULTS = [
    # --- the recurrences and the readouts
    ('route 1: each draw scored against the readouts after it was taken in (the sums from origin t + 1)', CORE,
     '        a, b = rows_a[origin], rows_b[origin]\n', '        a, b = rows_a[origin + 1], rows_b[origin + 1]\n'),
    ('route 1: the drawn and missed values swapped (both kinds of memory)', CORE,
     '            a = drawn_value if place in chosen else missed_value\n',
     '            a = missed_value if place in chosen else drawn_value\n'),
    ('the definition (both routes): eta without p (1 - p)', CORE,
     '        eta = 1 / math.sqrt(scale * p * (1 - p))', '        eta = 1 / math.sqrt(scale)'),
    ('the definition (both routes): half the rotation', CORE,
     '    theta = 2 * math.pi * p\n', '    theta = math.pi * p\n'),
    ('the definition (both routes): the control with rho = 1', CORE,
     '        return rotation, 1 - p, -p, 1 - 1 / scale', '        return rotation, 1 - p, -p, 1.0'),
    ('route 1: the control stepped from the unrotated state', CORE,
     '                z = rho * v + a\n', '                z = rho * (v / rotation) + a\n'),
    ('route 1: the readout read before the rotation (the scores cannot show it; caught at the raw readouts)', CORE,
     '        mean_x = math.fsum(v.real for v in w) / size\n        mean_y = math.fsum(v.imag for v in w) / size\n'
     '        raw.append(w)\n        features.append([(v.real - mean_x, v.imag - mean_y) for v in w])\n',
     '        mean_x = math.fsum(v.real for v in state) / size\n        mean_y = math.fsum(v.imag for v in state) / size\n'
     '        raw.append(state)\n        features.append([(v.real - mean_x, v.imag - mean_y) for v in state])\n'),
    ('route 1: the readout not centred', CORE,
     '        features.append([(v.real - mean_x, v.imag - mean_y) for v in w])\n',
     '        features.append([(v.real, v.imag) for v in w])\n'),
    ('route 1: the guard at the rim removed', CORE,
     '                if not cmath.isfinite(z) or abs(z) > 1 + RIM_BOUND:\n',
     '                if False:\n'),
    ('route 1: the zero-denominator check removed', CORE,
     '                if not cmath.isfinite(below) or below == 0:\n', '                if False:\n'),
    ('route 2: the guard at the rim removed', CORE,
     '            if not (numpy.all(numpy.isfinite(state)) and numpy.all(numpy.abs(state) <= 1 + RIM_BOUND)):\n',
     '            if False:\n'),
    # --- the sense of rotation (the scores cannot show it; each is caught at that route's raw readouts)
    ('route 1 only: the rotation reversed', CORE,
     ROUTE_1_VALUES, ROUTE_1_VALUES + '    rotation = rotation.conjugate()\n'),
    ('route 2 only: the rotation reversed', CORE,
     ROUTE_2_VALUES, ROUTE_2_VALUES + '    rotation = rotation.conjugate()\n'),
    ('both routes: the rotation reversed', CORE,
     ROUTE_1_VALUES, ROUTE_1_VALUES + '    rotation = rotation.conjugate()\n',
     ROUTE_2_VALUES, ROUTE_2_VALUES + '    rotation = rotation.conjugate()\n'),
    # --- the fit
    ('route 1: c left out of V', CORE,
     "    beta_x, beta_y = fit_plain(g, s, constant, 'V')\n    scores = {",
     "    beta_x, beta_y = fit_plain(g, s, 1.0, 'V')\n    scores = {"),
    ('route 1: G of origin t summed over the numbers of the draw before it (D_(t-1))', CORE,
     '            g[i] += math.fsum(a[place][i] for place in drawn_places)\n',
     '            g[i] += math.fsum(a[place][i] for place in places[origin - 1])\n'),
    ('route 1: the off-diagonal sign of the fit', CORE,
     '    return (v_yy * g[0] - v_xy * g[1]) / determinant, (v_xx * g[1] - v_xy * g[0]) / determinant',
     '    return (v_yy * g[0] + v_xy * g[1]) / determinant, (v_xx * g[1] + v_xy * g[0]) / determinant'),
    ('route 1: the V rule removed', CORE,
     '    if not _usable(trace, determinant):\n        raise MethodFailed(f\'{METHOD_ID}: {what} cannot',
     '    if False:\n        raise MethodFailed(f\'{METHOD_ID}: {what} cannot'),
    ('route 2: the V rule removed', CORE,
     '    if not (trace > TRACE_FLOOR and determinant > SHAPE_FLOOR * (trace / 2) ** 2):\n',
     '    if False:\n'),
    ('route 2 sharing route 1\'s final arithmetic (both kinds of call)', CORE,
     '        return _fit_and_score_2(features, table, constant, low)\n',
     '        return _fit_and_score_1(features.tolist(), [list(numpy.flatnonzero(r)) for r in table], constant, low)\n',
     '    return _fit_and_score_2(rows, table, constant, low)\n',
     '    return _fit_and_score_1(rows.tolist(), [list(numpy.flatnonzero(r)) for r in table], constant, low)\n'),
    ('verify: the tolerance widened to 1e-3', CORE,
     'RELATIVE_TOLERANCE = 1e-9\n', 'RELATIVE_TOLERANCE = 1e-3\n'),
    ('verify: the second route\'s MethodFailed not converted', CORE,
     '        except MethodFailed as failure:\n            raise ValueError(f\'{METHOD_ID} check: the second route failed',
     '        except ZeroDivisionError as failure:\n            raise ValueError(f\'{METHOD_ID} check: the second route failed'),
    # --- route 2's algebra
    ('route 2: the matrix multiplied on the wrong side (newest on the right)', CORE,
     '            n00, n01 = rotation * p00 + a * p10, rotation * p01 + a * p11\n'
     '            n10, n11 = a * rotation * p00 + p10, a * rotation * p01 + p11\n',
     '            n00, n01 = p00 * rotation + p01 * a * rotation, p00 * a + p01\n'
     '            n10, n11 = p10 * rotation + p11 * a * rotation, p10 * a + p11\n'),
    ('route 2: the kernel one lag late', CORE,
     '                raw[1:, place] = rotation * numpy.convolve(steps[:, place], kernel)[:total]\n',
     '                raw[2:, place] = rotation * numpy.convolve(steps[:, place], kernel)[:total - 1]\n'),
    # --- the fourth variant
    ('route 1, fourth variant: B from the transposed block (S_LM for S_ML)', CORE,
     '    _, s_ml = sums_plain(rows_m, rows_l, places)\n', '    _, s_ml = sums_plain(rows_l, rows_m, places)\n'),
    ('route 1, fourth variant: B applied transposed', CORE,
     '    rows = [[(xm - b_xx * xl - b_xy * yl, ym - b_yx * xl - b_yy * yl)',
     '    rows = [[(xm - b_xx * xl - b_yx * yl, ym - b_xy * xl - b_yy * yl)'),
    ('route 1, fourth variant: the target\'s rows included in B\'s sums', CORE,
     '    g_l, s_ll = sums_plain(rows_l, rows_l, places)\n    _, s_ml = sums_plain(rows_m, rows_l, places)\n',
     '    g_l, s_ll = sums_plain(rows_l, rows_l, places + [[]])\n'
     '    _, s_ml = sums_plain(rows_m, rows_l, places + [[]])\n'),
    ('route 1, fourth variant: the residual step left out (r = f_M)', CORE,
     '    return ((b_xx, b_xy), (b_yx, b_yy)), rows\n', '    return ((b_xx, b_xy), (b_yx, b_yy)), rows_m\n'),
    ('route 1, fourth variant: r = f_M + B f_L', CORE,
     '    rows = [[(xm - b_xx * xl - b_xy * yl, ym - b_yx * xl - b_yy * yl)',
     '    rows = [[(xm + b_xx * xl + b_xy * yl, ym + b_yx * xl + b_yy * yl)'),
    ('route 1, fourth variant: B scaled by 2', CORE,
     '    shape = l_xx * l_yy - l_xy * l_xy\n', '    shape = (l_xx * l_yy - l_xy * l_xy) / 2\n'),
    ('route 1, fourth variant: Mobius 52\'s own beta used on the residual rows', CORE,
     '    _, rows = residual_rows_plain(rows_m, rows_l, places, constant)\n'
     '    return _fit_and_score_1(rows, places, constant, low)\n',
     '    _, rows = residual_rows_plain(rows_m, rows_l, places, constant)\n'
     '    g, s = sums_plain(rows_m, rows_m, places)\n'
     '    beta_x, beta_y = fit_plain(g, s, constant, \'V\')\n'
     '    return {low + place: beta_x * x + beta_y * y + 0.0 for place, (x, y) in enumerate(rows[len(places)])}\n'),
    ('route 1, fourth variant: the control\'s refusal removed', CORE,
     '    fit_plain(g_l, s_ll, constant, \'the control\\\'s V\')', '    (g_l, s_ll, constant)'),
    ('route 1, fourth variant: B kept from the call before', CORE,
     '    b_xx = (m_xx * l_yy - m_xy * l_xy) / shape\n',
     '    global _KEPT\n'
     '    if \'_KEPT\' in globals():\n'
     '        m_xx, m_xy, m_yx, m_yy, l_xx, l_xy, l_yy, shape = _KEPT\n'
     '    _KEPT = (m_xx, m_xy, m_yx, m_yy, l_xx, l_xy, l_yy, shape)\n'
     '    b_xx = (m_xx * l_yy - m_xy * l_xy) / shape\n'),
    ('route 2, fourth variant: the residual step left out (r = f_M)', CORE,
     '    return b, features_m - features_l @ b.T\n', '    return b, features_m\n'),
    ('route 2, fourth variant: B from the transposed block', CORE,
     '    b = _solve_2(cross.T, variance_l.T, ', '    b = _solve_2(cross, variance_l.T, '),
    # --- the settings
    ('the minimum 103', VARIANTS,
     "'MOBIUS_MEMORY52_V1': VariantSettings(kind=MOBIUS, scale=52, minimum_earlier_draws=104)",
     "'MOBIUS_MEMORY52_V1': VariantSettings(kind=MOBIUS, scale=52, minimum_earlier_draws=103)"),
    ('the memory scale 25 for 26', VARIANTS,
     "'MOBIUS_MEMORY26_V1': VariantSettings(kind=MOBIUS, scale=26, minimum_earlier_draws=104)",
     "'MOBIUS_MEMORY26_V1': VariantSettings(kind=MOBIUS, scale=25, minimum_earlier_draws=104)"),
]
caught = broken = 0
only = sys.argv[1:]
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
        compiled = subprocess.run([sys.executable, '-B', '-c',
                                   f'compile(open({str(copy / path)!r}).read(), "x", "exec")'],
                                  capture_output=True, text=True)
        if compiled.returncode != 0:
            broken += 1
            print('BROKEN  ' + name + '  (the planted file does not compile)')
            continue
        run = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'tests.test_research_method_E_077'], cwd=copy,
                             capture_output=True, text=True, timeout=1800)
        failed = run.returncode != 0
        caught += failed
        last = [line for line in run.stderr.splitlines() if line.startswith(('FAILED', 'OK'))]
        print(('CAUGHT  ' if failed else 'MISSED  ') + name + '  [' + (last[-1] if last else '?') + ']', flush=True)
print(caught, 'caught;', broken, 'broken plants')
