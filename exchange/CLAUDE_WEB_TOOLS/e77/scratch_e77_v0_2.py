"""Scratch for E_77 v0.2: the answers to E77-B01 and E77-B02 (the guard, separate route outcomes, the fourth variant).

INVENTED DRAWS ONLY: no real draw is read; nothing here is project code or a result of the project.
Run from this folder (it imports scratch_e77_mobius.py):  python scratch_e77_v0_2.py     (about two minutes)

Four variants. Route 1: scalar recurrences, plain Python, math.fsum over the numbers, closed 2 by 2 fits; the
fourth variant takes the control's part out of every Mobius 52 feature row and fits on those residual rows.
Route 2: numpy; Mobius by the rescaled ordered matrix product, the control by the closed-form convolution, its own
solves; the fourth variant by its own B and its own residual rows. Each route is run on its own and its outcome
(scores, or a refusal) recorded before the two are compared. A line that says MISMATCH is a finding, shown and
not hidden (one is expected, in section 4, and the specification says what it means).
"""
import itertools
import math
import time
from fractions import Fraction

import numpy as np

from scratch_e77_mobius import ABS, BARRELS, REL, Gauss, MethodFailed, fair, setting, usable

VARIANTS = (('Mobius 26', 'M', 26), ('Mobius 52', 'M', 52), ('linear 52', 'L', 52), ('beyond', 'B', 52))
RIM_BOUND = 1e-9                                  # a Mobius state's modulus may not exceed 1 + RIM_BOUND
LARGEST = {1: 0.0, 2: 0.0}                         # the largest Mobius modulus each route has met


# ------------------------------------------------------------------------------------------------ route 1
def readouts1(draws, n, kind, values):
    """Centred features at every origin, by the scalar recurrence: a list of T + 1 lists of (x, y)."""
    rotation, drawn_value, missed_value, rho = values
    state = [0j] * n
    out = []
    for t in range(len(draws) + 1):
        w = [rotation * z for z in state]
        mx = math.fsum(v.real for v in w) / n
        my = math.fsum(v.imag for v in w) / n
        out.append([(v.real - mx, v.imag - my) for v in w])
        if t == len(draws):
            break
        hit = set(draws[t])
        values_now = [drawn_value if j in hit else missed_value for j in range(n)]
        if kind == 'M':
            below = [1 + a * v for a, v in zip(values_now, w)]
            if not all(math.isfinite(abs(b)) and b != 0 for b in below):
                raise MethodFailed('a denominator is zero or not finite')
            state = [(v + a) / b for a, v, b in zip(values_now, w, below)]
            LARGEST[1] = max(LARGEST[1], max((abs(z) for z in state if math.isfinite(abs(z))), default=0.0))
            if not all(math.isfinite(z.real) and math.isfinite(z.imag) and abs(z) <= 1 + RIM_BOUND for z in state):
                raise MethodFailed('a state is not finite or is outside the disk')
        else:
            state = [rho * v + a for a, v in zip(values_now, w)]
            if not all(math.isfinite(z.real) and math.isfinite(z.imag) for z in state):
                raise MethodFailed('a state is not finite')
    return out


def sums1(rows_a, rows_b, draws):
    """(G of a, the 2 by 2 sum of a b^T) over the earlier origins, exactly rounded over the numbers."""
    g = [0.0, 0.0]
    s = [[0.0, 0.0], [0.0, 0.0]]
    for t, d in enumerate(draws):
        a, b = rows_a[t], rows_b[t]
        for i in range(2):
            g[i] += math.fsum(a[j][i] for j in d)
            for l in range(2):
                s[i][l] += math.fsum(x[i] * y[l] for x, y in zip(a, b))
    return g, s


def fit1(g, s, c, what):
    vxx, vxy, vyy = c * s[0][0], c * s[0][1], c * s[1][1]
    if not all(map(math.isfinite, (g[0], g[1], vxx, vxy, vyy))):
        raise MethodFailed(what + ': not finite')
    trace, det = vxx + vyy, vxx * vyy - vxy * vxy
    if not usable(trace, det):
        raise MethodFailed(what + ': V cannot be inverted')
    return (vyy * g[0] - vxy * g[1]) / det, (vxx * g[1] - vxy * g[0]) / det, trace, det


def route1(draws, n, k, kind, m, keep=None, schur=False, values=None):
    c = k * (n - k) / (n * (n - 1))
    values = values or {}
    if kind != 'B':
        rows = readouts1(draws, n, kind, values.get(kind) or setting(n, k, kind, m))
        g, s = sums1(rows, rows, draws)
        bx, by, trace, det = fit1(g, s, c, 'V')
        if keep is not None:
            keep.update(G=g, V=[[c * v for v in row] for row in s], shape=det / (trace / 2) ** 2)
        return [bx * x + by * y + 0.0 for x, y in rows[-1]]
    rows_m = readouts1(draws, n, 'M', values.get('M') or setting(n, k, 'M', m))
    rows_l = readouts1(draws, n, 'L', values.get('L') or setting(n, k, 'L', m))
    return beyond1(rows_m, rows_l, draws, c, keep, schur)


def beyond1(rows_m, rows_l, draws, c, keep=None, schur=False):
    """Route 1's fourth variant from the two feature tables (so that fixtures can be given directly)."""
    g_l, s_ll = sums1(rows_l, rows_l, draws)
    _, s_ml = sums1(rows_m, rows_l, draws)
    _, _, trace_l, det_l = fit1(g_l, s_ll, c, 'V of the control')
    det_s = s_ll[0][0] * s_ll[1][1] - s_ll[0][1] * s_ll[1][0]
    inverse = [[s_ll[1][1] / det_s, -s_ll[0][1] / det_s], [-s_ll[1][0] / det_s, s_ll[0][0] / det_s]]
    B = [[s_ml[i][0] * inverse[0][l] + s_ml[i][1] * inverse[1][l] for l in range(2)] for i in range(2)]
    if not all(math.isfinite(v) for row in B for v in row):
        raise MethodFailed('B is not finite')
    rows_b = [[(fm[0] - B[0][0] * fl[0] - B[0][1] * fl[1], fm[1] - B[1][0] * fl[0] - B[1][1] * fl[1])
               for fm, fl in zip(a, b)] for a, b in zip(rows_m, rows_l)]
    g_b, s_b = sums1(rows_b, rows_b, draws)
    if schur:                                           # the other way to V_b and G_b, for comparison only
        g_m, s_mm = sums1(rows_m, rows_m, draws)
        g_b = [g_m[i] - B[i][0] * g_l[0] - B[i][1] * g_l[1] for i in range(2)]
        s_b = [[s_mm[i][l] - B[i][0] * s_ml[l][0] - B[i][1] * s_ml[l][1] for l in range(2)] for i in range(2)]
    bx, by, trace, det = fit1(g_b, s_b, c, 'V beyond the control')
    if keep is not None:
        _, s_mm = sums1(rows_m, rows_m, draws)
        keep.update(G=g_b, V=[[c * v for v in row] for row in s_b], shape=det / (trace / 2) ** 2, B=B,
                    shape_control=det_l / (trace_l / 2) ** 2,
                    trace_share=trace / (c * (s_mm[0][0] + s_mm[1][1])),
                    Q=g_b[0] * bx + g_b[1] * by)
    return [bx * x + by * y + 0.0 for x, y in rows_b[-1]]


# ------------------------------------------------------------------------------------------------ route 2
def readouts2(draws, n, kind, values, rescale=True):
    """Centred features at every origin (T + 1, n, 2) by route 2's algebra, and the 0/1 table of the draws."""
    rotation, drawn_value, missed_value, rho = values
    T = len(draws)
    X = np.zeros((T, n))
    for t, d in enumerate(draws):
        X[t, d] = 1.0
    W = np.zeros((T + 1, n), complex)
    if kind == 'M':
        p00, p01 = np.ones(n, complex), np.zeros(n, complex)
        p10, p11 = np.zeros(n, complex), np.ones(n, complex)
        for t in range(T + 1):
            z = p01 / p11
            if np.isfinite(z).all():
                LARGEST[2] = max(LARGEST[2], float(np.abs(z).max()))
            if not (np.isfinite(z).all() and (np.abs(z) <= 1 + RIM_BOUND).all()):
                raise MethodFailed('route 2: a state is not finite or is outside the disk')
            W[t] = rotation * z
            if t == T:
                break
            a = np.where(X[t] > 0, drawn_value, missed_value)
            n00, n01 = rotation * p00 + a * p10, rotation * p01 + a * p11
            n10, n11 = a * rotation * p00 + p10, a * rotation * p01 + p11
            scale = np.abs(n11) if rescale else np.ones(n)
            if not (np.isfinite(scale).all() and (scale > 0).all()):
                raise MethodFailed('route 2: a denominator is zero or not finite')
            p00, p01, p10, p11 = n00 / scale, n01 / scale, n10 / scale, n11 / scale
    else:
        kernel = (rho * rotation) ** np.arange(max(T, 1))
        D = np.where(X > 0, drawn_value, missed_value)
        for j in range(n):
            if T:
                W[1:, j] = rotation * np.convolve(D[:, j], kernel)[:T]
        if not np.isfinite(W).all():
            raise MethodFailed('route 2: a state is not finite')
    F = np.stack([W.real - W.real.mean(axis=1, keepdims=True), W.imag - W.imag.mean(axis=1, keepdims=True)], axis=2)
    return F, X


def fit2(G, V, what):
    if not (np.isfinite(G).all() and np.isfinite(V).all()):
        raise MethodFailed('route 2: %s: not finite' % what)
    if not usable(float(np.trace(V)), float(np.linalg.det(V))):
        raise MethodFailed('route 2: %s: V cannot be inverted' % what)
    return np.linalg.solve(V, G)


def route2(draws, n, k, kind, m, keep=None, values=None):
    c = k * (n - k) / (n * (n - 1))
    values = values or {}
    if kind != 'B':
        F, X = readouts2(draws, n, kind, values.get(kind) or setting(n, k, kind, m))
    else:
        FM, X = readouts2(draws, n, 'M', values.get('M') or setting(n, k, 'M', m))
        FL, _ = readouts2(draws, n, 'L', values.get('L') or setting(n, k, 'L', m))
        F = residual2(FM, FL, X, c)
    return scores2(F, X, c, keep)


def residual2(FM, FL, X, c):
    """Route 2's residual rows (every origin, the target included): its own check of the control and its own B."""
    T = len(X)
    VLL = c * np.einsum('tja,tjb->ab', FL[:T], FL[:T])
    fit2(np.einsum('tj,tja->a', X, FL[:T]), VLL, 'V of the control')
    VML = c * np.einsum('tja,tjb->ab', FM[:T], FL[:T])
    B = np.linalg.solve(VLL.T, VML.T).T                          # B V_LL = V_ML
    if not np.isfinite(B).all():
        raise MethodFailed('route 2: B is not finite')
    return FM - FL @ B.T


def scores2(F, X, c, keep=None):
    T = len(X)
    G = np.einsum('tj,tja->a', X, F[:T])
    V = c * np.einsum('tja,tjb->ab', F[:T], F[:T])
    beta = fit2(G, V, 'V')
    if keep is not None:
        keep.update(G=G, V=V, F=F)
    scores = F[T] @ beta
    if not np.isfinite(scores).all():
        raise MethodFailed('route 2: a score is not finite')
    return [float(v) + 0.0 for v in scores]


def outcome(route, *args, **kwargs):
    try:
        return route(*args, **kwargs)
    except MethodFailed:
        return None


def compare(a, b):
    """'both refused', 'agree' (with the worst difference as a share of the tolerance) or 'MISMATCH'."""
    if a is None and b is None:
        return 'both refused', 0.0
    if a is None or b is None:
        return 'MISMATCH (one refused)', math.inf
    share = max(abs(x - y) / max(REL * max(abs(x), abs(y)), ABS) for x, y in zip(a, b))
    return ('agree' if share <= 1 else 'MISMATCH (scores)'), share


# ------------------------------------------------------------------------------------------------ exact
def exact_beyond(draws, n, k, rotation, mobius, linear, rho):
    """The fourth variant in exact arithmetic: (B, G_b, V_b, beta_b, scores)."""
    c = Fraction(k * (n - k), n * (n - 1))
    rows = {}
    for kind, (dv, mv) in (('M', mobius), ('L', linear)):
        state = [Gauss(0)] * n
        out = []
        for t in range(len(draws) + 1):
            w = [rotation * z for z in state]
            mx, my = sum(v.x for v in w) / n, sum(v.y for v in w) / n
            out.append([(v.x - mx, v.y - my) for v in w])
            if t == len(draws):
                break
            hit = set(draws[t])
            vals = [Gauss(dv if j in hit else mv) for j in range(n)]
            state = ([(v + a) / (Gauss(1) + a * v) for a, v in zip(vals, w)] if kind == 'M'
                     else [Gauss(rho) * v + a for a, v in zip(vals, w)])
        rows[kind] = out

    def sums(a, b):
        g = [sum(a[t][j][i] for t, d in enumerate(draws) for j in d) for i in range(2)]
        s = [[sum(x[i] * y[l] for t in range(len(draws)) for x, y in zip(a[t], b[t])) for l in range(2)]
             for i in range(2)]
        return g, s

    _, s_ll = sums(rows['L'], rows['L'])
    _, s_ml = sums(rows['M'], rows['L'])
    det = s_ll[0][0] * s_ll[1][1] - s_ll[0][1] * s_ll[1][0]
    inv = [[s_ll[1][1] / det, -s_ll[0][1] / det], [-s_ll[1][0] / det, s_ll[0][0] / det]]
    B = [[s_ml[i][0] * inv[0][l] + s_ml[i][1] * inv[1][l] for l in range(2)] for i in range(2)]
    res = [[(fm[0] - B[0][0] * fl[0] - B[0][1] * fl[1], fm[1] - B[1][0] * fl[0] - B[1][1] * fl[1])
            for fm, fl in zip(a, b)] for a, b in zip(rows['M'], rows['L'])]
    g, s = sums(res, res)
    v = [[c * x for x in row] for row in s]
    d = v[0][0] * v[1][1] - v[0][1] * v[1][0]
    beta = ((v[1][1] * g[0] - v[0][1] * g[1]) / d, (v[0][0] * g[1] - v[0][1] * g[0]) / d)
    return B, g, v, beta, [beta[0] * x + beta[1] * y for x, y in res[-1]]


# ------------------------------------------------------------------------------------------------ sections
def show(v):
    return '(' + ', '.join(str(x) for x in v) + ')'


def main():
    t_start = time.perf_counter()
    rng = np.random.default_rng(7702)

    print('1. EVERY PREFIX, EACH ROUTE RUN ON ITS OWN (prefixes 1 to 130 of one fair history a barrel; the outcomes')
    print('   compared afterwards: both refused, or both scored within max(1e-9 relative, 1e-12))')
    for bname, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, 130)
        for name, kind, m in VARIANTS:
            tally = {}
            worst = 0.0
            first_scored = None
            for cut in range(1, 131):
                verdict, share = compare(outcome(route1, draws[:cut], n, k, kind, m),
                                         outcome(route2, draws[:cut], n, k, kind, m))
                tally[verdict] = tally.get(verdict, 0) + 1
                if verdict == 'agree':
                    worst = max(worst, share)
                    first_scored = first_scored or cut
                elif verdict.startswith('MISMATCH'):
                    print('      %s %s prefix %d: %s' % (bname, name, cut, verdict))
            print('  %-8s %-9s %s; first scored prefix %s; worst agreement %.2e of the tolerance'
                  % (bname, name, ', '.join('%s %d' % kv for kv in sorted(tally.items())), first_scored, worst))

    print()
    print('2. STRESS AND DEGENERATE HISTORIES (each barrel; 104 draws and 3,000; each route on its own)')
    for bname, (n, k, T) in BARRELS.items():
        A, B_ = list(range(k)), list(range(n - k, n))
        five = [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(5)]
        for length in (104, 3000):
            cases = (('constant', [A] * length), ('alternating', [A, B_] * (length // 2)),
                     ('constant, last 20 another set', [A] * (length - 20) + [B_] * 20),
                     ('a cycle of five sets', (five * (length // 5 + 1))[:length]),
                     ('ordinary', fair(rng, n, k, length)))
            for label, draws in cases:
                cells = []
                for name, kind, m in VARIANTS:
                    keep = {}
                    r1 = outcome(route1, draws, n, k, kind, m, keep=keep)
                    verdict, share = compare(r1, outcome(route2, draws, n, k, kind, m))
                    extra = ''
                    if kind == 'B' and r1 is not None:
                        extra = ', trace share %.3f' % keep['trace_share']
                    cells.append('%s %s%s' % (name, verdict if verdict != 'agree' else 'agree %.1e' % share,
                                              (', shape %.2e' % keep['shape'] if r1 is not None else '') + extra))
                print('  %-8s %5d %-30s %s' % (bname, length, label, ';  '.join(cells)))

    print()
    print('3. THE FOURTH VARIANT ON FAIR HISTORIES (30 a barrel, full length): the shapes, the share of the Mobius')
    print('   trace left after the control\'s part is taken out, the identity Q_b = Q(joint) - Q(control), and')
    print('   V_b got directly against V_b got by subtraction (the Schur complement)')
    for bname, (n, k, T) in BARRELS.items():
        shapes, controls, shares, qerr, verr, worst = [], [], [], [], [], 0.0
        for _ in range(30):
            draws = fair(rng, n, k, T)
            keep, other = {}, {}
            r1 = route1(draws, n, k, 'B', 52, keep=keep)
            route1(draws, n, k, 'B', 52, keep=other, schur=True)
            k2 = {}
            r2 = route2(draws, n, k, 'B', 52, keep=k2)
            worst = max(worst, compare(r1, r2)[1])
            shapes.append(keep['shape'])
            controls.append(keep['shape_control'])
            shares.append(keep['trace_share'])
            # the joint four-feature Q less the control's, by route 2's arrays
            FM, X = readouts2(draws, n, 'M', setting(n, k, 'M', 52))
            FL, _ = readouts2(draws, n, 'L', setting(n, k, 'L', 52))
            F4 = np.concatenate([FM, FL], axis=2)
            c = k * (n - k) / (n * (n - 1))
            G4 = np.einsum('tj,tja->a', X, F4[:T])
            V4 = c * np.einsum('tja,tjb->ab', F4[:T], F4[:T])
            joint = float(G4 @ np.linalg.solve(V4, G4))
            control = float(G4[2:] @ np.linalg.solve(V4[2:, 2:], G4[2:]))
            qerr.append(abs(keep['Q'] - (joint - control)) / max(1.0, joint))
            verr.append(max(abs(a - b) for ra, rb in zip(keep['V'], other['V']) for a, b in zip(ra, rb))
                        / max(abs(v) for row in keep['V'] for v in row))
        print('  %-8s shape of V_b %.3f to %.3f; of the control\'s V %.3f to %.3f; trace share %.3f to %.3f; '
              'routes agree to %.1e of the tolerance' % (bname, min(shapes), max(shapes), min(controls),
                                                         max(controls), min(shares), max(shares), worst))
        print('           Q identity: largest error %.1e of max(1, Q joint); direct V_b against subtraction: '
              'largest relative difference %.1e' % (max(qerr), max(verr)))

    print()
    print('4. FIXTURES FOR THE FOURTH VARIANT (feature tables given directly to each route\'s fit; 61 origins of 35')
    print('   numbers, 7 drawn; "another" is a second, unrelated table; V_b direct and by subtraction for comparison)')
    fixture_rng = np.random.default_rng(5)
    base = fixture_rng.normal(size=(61, 35, 2)) * 0.3
    base -= base.mean(axis=1, keepdims=True)
    other = fixture_rng.normal(size=(61, 35, 2)) * 0.3
    other -= other.mean(axis=1, keepdims=True)
    turn = np.array([[0.6, -0.8], [0.8, 0.6]])
    fixture_draws = [sorted(fixture_rng.choice(35, size=7, replace=False).tolist()) for _ in range(60)]
    X = np.zeros((60, 35))
    for t, d in enumerate(fixture_draws):
        X[t, d] = 1.0
    c = 7 * 28 / (35 * 34)
    cases = (('an exact copy of the control', base.copy()), ('twice the control', 2 * base),
             ('the control turned and stretched', base @ (3 * turn).T),
             ('the control times 1e6 (out of range)', 1e6 * base),
             ('the control plus 1e-7 of another', base + 1e-7 * other),
             ('the control plus 1e-5 of another', base + 1e-5 * other),
             ('the control plus 1e-3 of another', base + 1e-3 * other),
             ('the control plus another', base + other), ('another', other))
    for label, FM in cases:
        rows_m = [[tuple(v) for v in origin] for origin in FM.tolist()]
        rows_l = [[tuple(v) for v in origin] for origin in base.tolist()]
        keep = {}
        r1 = outcome(beyond1, rows_m, rows_l, fixture_draws, c, keep)
        r2 = outcome(lambda: scores2(residual2(FM, base, X, c), X, c))
        verdict, share = compare(r1, r2)
        VLL = c * np.einsum('tja,tjb->ab', base[:60], base[:60])
        VML = c * np.einsum('tja,tjb->ab', FM[:60], base[:60])
        VMM = c * np.einsum('tja,tjb->ab', FM[:60], FM[:60])
        Bm = np.linalg.solve(VLL.T, VML.T).T
        R = FM[:60] - base[:60] @ Bm.T
        direct = c * np.einsum('tja,tjb->ab', R, R)
        schur = VMM - Bm @ VML.T
        print('  %-37s routes: %s%s; trace of V_b direct %.1e (%.0e of V_MM\'s), by subtraction %.1e'
              % (label, verdict, '' if verdict != 'agree' else ' to %.1e of the tolerance' % share,
                 float(np.trace(direct)), float(np.trace(direct)) / float(np.trace(VMM)), float(np.trace(schur))))

    print()
    print('5. KNOWN ANSWER FOR THE FOURTH VARIANT (exact; n 5, k 2; quarter turn; Mobius boosts 1/2 and -1/4;')
    print('   control d = 3/5 and -2/5, rho 3/4), and the floating routes with the same settings')
    quarter = Gauss(0, 1)
    toy = {'M': (1j, 0.5, -0.25, 0.0), 'L': (1j, 0.6, -0.4, 0.75)}
    for hist in ([[0, 1], [1, 2], [2, 3]], [[0, 1], [1, 2], [2, 3], [0, 4]],
                 [[0, 1], [1, 2], [2, 3], [0, 4], [1, 3], [0, 2], [3, 4], [1, 4]]):
        B, g, v, beta, scores = exact_beyond(hist, 5, 2, quarter, (Fraction(1, 2), Fraction(-1, 4)),
                                             (Fraction(3, 5), Fraction(-2, 5)), Fraction(3, 4))
        print('  %d earlier draws %s' % (len(hist), hist))
        if max(len(str(x)) for x in scores) < 60:
            print('    B (row by row) = %s' % show(x for row in B for x in row))
            print('    G_b = %s' % show(g))
            print('    V_b (xx, xy, yy) = %s' % show((v[0][0], v[0][1], v[1][1])))
            print('    beta_b = %s' % show(beta))
            print('    scores = %s' % show(scores))
        else:
            print('    (the exact fractions are too long to print)')
        print('    B, the exact values rounded: %s' % ', '.join(repr(float(x)) for row in B for x in row))
        print('    scores, the exact values rounded: %s' % ', '.join(repr(float(x)) for x in scores))
        for which, fn in (('route 1', route1), ('route 2', route2)):
            got = fn(hist, 5, 2, 'B', 52, values=toy)
            print('    %s differs from the exact scores by at most %.1e' % (
                which, max(abs(a - float(b)) for a, b in zip(got, scores))))
    print()
    print('6. RENAMING AND COST (the fourth variant; route 1 to the bit; one forecast at full length)')
    for bname, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        order = rng.permutation(n).tolist()
        renamed = [sorted(order[j] for j in d) for d in draws]
        t0 = time.perf_counter()
        a = route1(draws, n, k, 'B', 52)
        t1 = time.perf_counter()
        route2(draws, n, k, 'B', 52)
        t2 = time.perf_counter()
        b = route1(renamed, n, k, 'B', 52)
        print('  %-8s renaming renames the scores to the bit: %s; route 1 %.3f s, route 2 %.3f s'
              % (bname, all(a[j] == b[order[j]] for j in range(n)), t1 - t0, t2 - t1))

    print()
    print('7. A TOY BARREL, EVERY HISTORY OF 7 DRAWS FROM 4 SETS (n 5, k 2; 16,384 histories; each route on its own)')
    sets = ([0, 1], [1, 2], [2, 3], [0, 4])
    for name, kind, m in VARIANTS:
        tally = {}
        worst = 0.0
        for combo in itertools.product(range(4), repeat=7):
            draws = [sets[i] for i in combo]
            verdict, share = compare(outcome(route1, draws, 5, 2, kind, m), outcome(route2, draws, 5, 2, kind, m))
            tally[verdict] = tally.get(verdict, 0) + 1
            if verdict == 'agree':
                worst = max(worst, share)
        print('  %-9s %s; worst agreement %.2e of the tolerance'
              % (name, ', '.join('%s %d' % kv for kv in sorted(tally.items())), worst))
    print()
    print('8. FIELDS, G AND V COMPARED DIRECTLY (one fair history a barrel, full length; route 1 against route 2)')
    for bname, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        for name, kind, m in VARIANTS:
            k1, k2 = {}, {}
            route1(draws, n, k, kind, m, keep=k1)
            route2(draws, n, k, kind, m, keep=k2)
            line = '  %-8s %-9s G differs by %.1e of its size, V by %.1e' % (
                bname, name, np.abs(np.array(k1['G']) - k2['G']).max() / np.abs(k2['G']).max(),
                np.abs(np.array(k1['V']) - k2['V']).max() / np.abs(k2['V']).max())
            if kind != 'B':
                rows = np.array(readouts1(draws, n, kind, setting(n, k, kind, m)))
                line += '; the features differ by at most %.1e' % np.abs(rows - k2['F']).max()
            else:
                FL, X = readouts2(draws, n, 'L', setting(n, k, 'L', m))
                cross = np.einsum('tja,tjb->ab', k2['F'][:T], FL[:T])
                size = math.sqrt(np.einsum('tja,tja->', k2['F'][:T], k2['F'][:T])
                                 * np.einsum('tja,tja->', FL[:T], FL[:T]))
                line += '; residual rows against the control, cross sum %.1e of its bound' % (
                    np.abs(cross).max() / size)
            print(line)

    print()
    print('9. THE FOURTH VARIANT ON CONSTANT AND ALTERNATING HISTORIES, BY LENGTH (route agreement as a share of')
    print('   the tolerance, and how much of the Mobius drift the control takes out: |G_M| over |G_b|)')
    for bname, (n, k, T) in BARRELS.items():
        A, B_ = list(range(k)), list(range(n - k, n))
        for label, unit in (('constant', [A]), ('alternating', [A, B_])):
            cells = []
            for length in (104, 250, 500, 1000, 2000, 3000):
                draws = (unit * length)[:length]
                keep, km = {}, {}
                r1 = outcome(route1, draws, n, k, 'B', 52, keep=keep)
                outcome(route1, draws, n, k, 'M', 52, keep=km)
                verdict, share = compare(r1, outcome(route2, draws, n, k, 'B', 52))
                cells.append('%d: %s %.1e, ratio %.0f' % (length, verdict, share,
                                                         math.hypot(*km['G']) / math.hypot(*keep['G'])))
            print('  %-8s %-11s %s' % (bname, label, ';  '.join(cells)))

    print()
    print('10. THE FLOOR AND THE GUARD')
    for trace, shape in ((1e-12, 1.0), (1.0000001e-12, 1.0), (1.0, 1e-9), (1.0, 1.0000001e-9), (1.0, 0.9999999e-9),
                         (-1.0, 1.0), (0.0, 0.0), (float('nan'), 1.0), (float('inf'), 1.0)):
        det = shape * (trace / 2) ** 2 if math.isfinite(trace) else trace
        try:
            verdict = 'usable' if usable(trace, det) else 'refused'
        except Exception as error:                              # shown, not hidden
            verdict = 'raised %s' % type(error).__name__
        print('  trace %-14r shape %-14r %s' % (trace, shape, verdict))
    print('  the largest Mobius modulus met in this whole run: route 1 1 + %.1e, route 2 1 + %.1e (the bound: 1 + %.0e)'
          % (LARGEST[1] - 1, LARGEST[2] - 1, RIM_BOUND))
    n, k = 35, 7
    draws = fair(rng, n, k, 60)
    rotation = setting(n, k, 'M', 52)[0]
    for label, values in (('a boost of 1.5 (not a map of the disk)', (rotation, 1.5, -0.07, 0.0)),
                          ('a boost of exactly 1 with the rotation -1', (-1.0 + 0j, 1.0, -1.0, 0.0)),
                          ('a boost that is not a number', (rotation, float('nan'), -0.07, 0.0))):
        cells = []
        for which, fn in (('route 1', readouts1), ('route 2', readouts2)):
            try:
                fn(draws, n, 'M', values)
                cells.append('%s: NOT REFUSED' % which)
            except MethodFailed as error:
                cells.append('%s refused (%s)' % (which, str(error).replace('route 2: ', '')))
        print('  guard fixture, %-42s %s' % (label + ':', ';  '.join(cells)))
    print('  the Mobius product WITHOUT its rescaling (route 2; one fair history a barrel; the two Mobius variants):')
    for bname, (n, k, T) in BARRELS.items():
        cells = []
        for length in (T, 3000, 20000, 60000):
            draws = fair(rng, n, k, length)
            verdicts = []
            for m in (26, 52):
                values = setting(n, k, 'M', m)
                try:
                    with np.errstate(all='ignore'):
                        plain, _ = readouts2(draws, n, 'M', values, rescale=False)
                    kept, _ = readouts2(draws, n, 'M', values)
                    verdicts.append('differs by %.0e' % np.abs(plain - kept).max())
                except MethodFailed:
                    verdicts.append('REFUSED')
            cells.append('%d draws: %s' % (length, ', '.join(verdicts)))
        print('    %-8s %s' % (bname, ';  '.join(cells)))
    print()
    print('[%.0f s]' % (time.perf_counter() - t_start))


if __name__ == '__main__':
    main()
