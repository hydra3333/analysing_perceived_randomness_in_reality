"""Scratch for the E_40 specification v0.2 (pulse-coupled nonlinear clocks). INVENTED DRAWS ONLY: no real draw is
read anywhere in this file. It is not project code and is never installed; it exists so that every figure quoted in
the specification can be made again:  python scratch_e40_pulse_coupled_clocks_v0_2.py <mode>
modes: agree answers antipode ageclass regimes scan relabel sensitivity fair worlds relations cost   (optional count
after the mode)

Changed from v0.1's scratch (the reviewer's CONDITIONAL PASS, 15 December 2026):
  C02  the tug is rounded to the nearest whole step, a tie toward nought; a reset keeps its part rounded toward
       nought (v0.1 used floor division for both);
  C01  the mode "antipode": the reviewer's counterexample to "an early change is always forgotten";
  C03  "moved" in the worlds is now the spread of the true chances of being drawn (the marginal inclusion
       probabilities of the product-weight law), not of the normalised weights;
  C05  the definition makes its own fit and choice (it no longer shares choose() with the fast route), and the
       two routes' whole-number states are compared at every grid point.
"""
import math
import sys
import time
from fractions import Fraction

import numpy as np

TURN = 1 << 20                      # lattice steps in one turn of a clock
QUARTER, HALF = TURN // 4, TURN // 2
PERIODS = ((1, 2), (1, 1), (2, 1))  # the clock's period as p/q times the mean wait n/k
COUPLINGS = ((1, 8), (1, 4), (1, 2))   # attracting only; repulsion is examined below and not proposed
TIE_BAND = 1e-9
FLOOR = 1e-9                        # V is unusable when det <= FLOOR * (trace/2)^2 or trace <= 1e-12
MINIMUM = 104

VARIANTS = {
    'OWN': dict(couplings=((0, 1),), reset=(1, 2)),
    'IDENT': dict(couplings=COUPLINGS, reset=(1, 1)),
    'HALF': dict(couplings=COUPLINGS, reset=(1, 2)),
    'PLAIN': dict(couplings=((0, 1),), reset=(1, 1)),   # the plain recurrence clock: a reference, not a variant
    'REPEL': dict(couplings=((-1, 8), (-1, 4), (-1, 2)), reset=(1, 2)),   # examined, not proposed
}


class NoFit(Exception):
    pass


def rate_of(n, kb, period):
    """The whole number of lattice steps a clock advances a draw: TURN * kb * q / (n * p), rounded half up."""
    p, q = period
    return (2 * TURN * kb * q + n * p) // (2 * n * p)


def grid_of(variant):
    v = VARIANTS[variant]
    return [(period, eps, v['reset']) for eps in v['couplings'] for period in PERIODS]


def tri(d):
    """The triangle wave on the lattice, d in 0..TURN-1 (scalar, the definition's own form)."""
    if d <= QUARTER:
        return d
    if d < 3 * QUARTER:
        return HALF - d
    return d - TURN


def constant(n, kb):
    return kb * (n - kb) / (n * (n - 1))


def choose(G, V):
    """G: (g,2), V: (g,2,2). Returns (index, kappa(2,), zsq array)."""
    zs, ks = [], []
    for g in range(len(G)):
        a, b, d = V[g][0][0], V[g][0][1], V[g][1][1]
        tr, det = a + d, a * d - b * b
        if not (tr > 1e-12 and det > FLOOR * (tr / 2) ** 2):
            zs.append(-1.0)
            ks.append((0.0, 0.0))
            continue
        kx = (d * G[g][0] - b * G[g][1]) / det
        ky = (a * G[g][1] - b * G[g][0]) / det
        zs.append(kx * G[g][0] + ky * G[g][1])
        ks.append((kx, ky))
    best = max(zs)
    if best < 0:
        raise NoFit('no setting has a usable V')
    for g, z in enumerate(zs):
        if z >= 0 and z >= best * (1 - TIE_BAND):
            return g, ks[g], zs
    raise AssertionError


# ---------------------------------------------------------------- the definition: plain loops, Python whole numbers
def definition_states(draws, n, kb, period, eps, reset):
    """Every clock's phase as each draw meets it: a list of T+1 lists (the last is the target's)."""
    rate = rate_of(n, kb, period)
    num, den = eps
    rn, rd = reset
    phase = [0] * n
    out = [list(phase)]
    for draw in draws:
        drawn = set(draw)
        new = [0] * n
        for j in range(n):
            if j in drawn:
                w = phase[j] - TURN if phase[j] >= HALF else phase[j]
                kept = (abs(w) * (rd - rn)) // rd                # the part kept, rounded toward nought
                new[j] = kept if w >= 0 else -kept
            else:
                total = 0
                for i in draw:
                    total += tri((phase[i] - phase[j]) % TURN)
                whole, rest = divmod(abs(num * total), den * kb)  # nearest whole step, a tie toward nought
                if 2 * rest > den * kb:
                    whole += 1
                new[j] = phase[j] + (whole if num * total >= 0 else -whole)
        phase = [(value + rate) % TURN for value in new]
        out.append(list(phase))
    return out


def plain_choice(G, V):
    """The definition's own fit and choice (section 3, step 6), written apart from choose()."""
    zs = []
    for (gx, gy), ((vxx, vxy), (_, vyy)) in zip(G, V):
        trace = vxx + vyy
        det = vxx * vyy - vxy * vxy
        if trace <= 1e-12 or det <= 1e-9 * (trace / 2) * (trace / 2):
            zs.append(None)
            continue
        kx = (vyy * gx - vxy * gy) / det
        ky = (vxx * gy - vxy * gx) / det
        zs.append(kx * gx + ky * gy)
    usable = [z for z in zs if z is not None]
    if not usable:
        raise NoFit('no setting has a usable V')
    top = max(usable)
    for index, z in enumerate(zs):
        if z is not None and z >= top * (1 - 1e-9):
            (gx, gy), ((vxx, vxy), (_, vyy)) = G[index], V[index]
            det = vxx * vyy - vxy * vxy
            return index, ((vyy * gx - vxy * gy) / det, (vxx * gy - vxy * gx) / det), [
                -1.0 if z is None else z for z in zs]
    raise AssertionError


def definition(draws, n, kb, variant):
    c = constant(n, kb)
    G, V, last = [], [], []
    for period, eps, reset in grid_of(variant):
        states = definition_states(draws, n, kb, period, eps, reset)
        gx = gy = vxx = vxy = vyy = 0.0
        for t, draw in enumerate(draws):
            xs = [math.cos(2 * math.pi * s / TURN) for s in states[t]]
            ys = [math.sin(2 * math.pi * s / TURN) for s in states[t]]
            mx, my = math.fsum(xs) / n, math.fsum(ys) / n
            xs = [x - mx for x in xs]
            ys = [y - my for y in ys]
            gx += math.fsum(xs[i] for i in draw)
            gy += math.fsum(ys[i] for i in draw)
            vxx += c * math.fsum(x * x for x in xs)
            vxy += c * math.fsum(x * y for x, y in zip(xs, ys))
            vyy += c * math.fsum(y * y for y in ys)
        G.append((gx, gy))
        V.append(((vxx, vxy), (vxy, vyy)))
        xs = [math.cos(2 * math.pi * s / TURN) for s in states[-1]]
        ys = [math.sin(2 * math.pi * s / TURN) for s in states[-1]]
        mx, my = math.fsum(xs) / n, math.fsum(ys) / n
        last.append(([x - mx for x in xs], [y - my for y in ys], states[-1]))
    index, kappa, zs = plain_choice(G, V)
    xs, ys, state = last[index]
    scores = [kappa[0] * x + kappa[1] * y for x, y in zip(xs, ys)]
    return index, kappa, scores, zs, [entry[2] for entry in last]


# ---------------------------------------------------------------- the fast route: numpy, every grid point at once
class Clocks:
    def __init__(self, n, kb, grid):
        self.n, self.kb, self.grid = n, kb, grid
        self.rate = np.array([rate_of(n, kb, p) for p, _, _ in grid], dtype=np.int64)[:, None]
        self.num = np.array([e[0] for _, e, _ in grid], dtype=np.int64)[:, None]
        self.den = np.array([e[1] * kb for _, e, _ in grid], dtype=np.int64)[:, None]
        self.rn = np.array([r[0] for _, _, r in grid], dtype=np.int64)[:, None]
        self.rd = np.array([r[1] for _, _, r in grid], dtype=np.int64)[:, None]
        self.phase = np.zeros((len(grid), n), dtype=np.int64)
        self.c = constant(n, kb)
        self.G = np.zeros((len(grid), 2))
        self.V = np.zeros((len(grid), 2, 2))

    def readout(self):
        angle = self.phase * (2 * math.pi / TURN)
        x, y = np.cos(angle), np.sin(angle)
        return x - x.mean(axis=1, keepdims=True), y - y.mean(axis=1, keepdims=True)

    def meet(self, draw, x=None, y=None):
        """Add this draw's evidence, then move every clock on."""
        if x is None:
            x, y = self.readout()
        draw = np.asarray(draw)
        self.G[:, 0] += x[:, draw].sum(axis=1)
        self.G[:, 1] += y[:, draw].sum(axis=1)
        self.V[:, 0, 0] += self.c * (x * x).sum(axis=1)
        self.V[:, 0, 1] += self.c * (x * y).sum(axis=1)
        self.V[:, 1, 0] = self.V[:, 0, 1]
        self.V[:, 1, 1] += self.c * (y * y).sum(axis=1)
        pre = self.phase
        d = (pre[:, None, draw] - pre[:, :, None]) % TURN                 # (g, n, kb)
        wave = QUARTER - np.abs((d + QUARTER) % TURN - HALF)
        pull = self.num * wave.sum(axis=2)
        new = pre + np.sign(pull) * ((2 * np.abs(pull) + self.den - 1) // (2 * self.den))
        w = pre[:, draw]
        w = np.where(w >= HALF, w - TURN, w)
        new[:, draw] = np.sign(w) * ((np.abs(w) * (self.rd - self.rn)) // self.rd)
        self.phase = (new + self.rate) % TURN

    def forecast(self):
        index, kappa, zs = choose(self.G, self.V)
        values, where = np.unique(self.phase[index], return_inverse=True)     # one cosine a distinct phase
        angle = values * (2 * math.pi / TURN)
        x, y = np.cos(angle)[where], np.sin(angle)[where]
        x, y = x - x.mean(), y - y.mean()
        return index, kappa, kappa[0] * x + kappa[1] * y, zs


def fast(draws, n, kb, variant):
    clocks = Clocks(n, kb, grid_of(variant))
    for draw in draws:
        clocks.meet(draw)
    index, kappa, scores, zs = clocks.forecast()
    return index, kappa, scores, zs, clocks.phase.tolist()


# ---------------------------------------------------------------- helpers for the invented worlds
def fair_history(rng, n, kb, T):
    return [sorted(rng.choice(n, size=kb, replace=False).tolist()) for _ in range(T)]


def product_weight_draw(rng, weights, kb):
    """One draw by the product-weight law itself (exact; as the E_73 scratch)."""
    n = len(weights)
    tail = np.zeros((n + 1, kb + 1))
    tail[n][0] = 1.0
    for j in range(n - 1, -1, -1):
        tail[j] = tail[j + 1]
        tail[j][1:] += weights[j] * tail[j + 1][:-1]
    drawn, left = [], kb
    for j in range(n):
        if left and rng.random() * tail[j][left] < weights[j] * tail[j + 1][left - 1]:
            drawn.append(j)
            left -= 1
    return drawn


def inclusion(weights, kb):
    """Each number's true chance of being in a draw of kb by the product-weight law: w_j e_(kb-1)(the others) /
    e_kb(all), the elementary symmetric sums by the stable two-sided products (no subtraction)."""
    n = len(weights)
    head = np.zeros((n + 1, kb + 1))                 # head[j][r] = e_r(weights[:j])
    tail = np.zeros((n + 1, kb + 1))                 # tail[j][r] = e_r(weights[j:])
    head[0][0] = tail[n][0] = 1.0
    for j in range(n):
        head[j + 1] = head[j]
        head[j + 1][1:] += weights[j] * head[j][:-1]
    for j in range(n - 1, -1, -1):
        tail[j] = tail[j + 1]
        tail[j][1:] += weights[j] * tail[j + 1][:-1]
    total = tail[0][kb]
    out = np.zeros(n)
    for j in range(n):
        without = sum(head[j][r] * tail[j + 1][kb - 1 - r] for r in range(kb))
        out[j] = weights[j] * without / total
    return out


def world(rng, n, kb, T, setting, kappa):
    """A history in which the clocks really steer the draws: draw t by the product-weight law with log-weights
    kappa . f_t, then the clocks moved on by that draw."""
    clocks = Clocks(n, kb, [setting])
    draws = []
    for _ in range(T):
        x, y = clocks.readout()
        weights = np.exp(kappa[0] * x[0] + kappa[1] * y[0])
        draw = product_weight_draw(rng, weights, kb)
        draws.append(draw)
        clocks.meet(draw, x, y)
    return draws


def expected_hits(scores, draw, kb):
    """Hits of the top kb by score in the draw. Scores tied at the cut share the places left evenly (the
    expectation over a random order of the tied numbers): NOT the engine's tie order, which is fixed."""
    scores = np.asarray(scores)
    order = np.sort(scores)[::-1]
    cut = order[kb - 1]
    above = scores > cut
    level = scores == cut
    drawn = np.zeros(len(scores), dtype=bool)
    drawn[list(draw)] = True
    need = kb - above.sum()
    return float((above & drawn).sum() + (level & drawn).sum() * need / level.sum())


def walk(draws, n, kb, variant, start=MINIMUM):
    """One pass: the forecast for every target from `start` earlier draws on. Returns mean hits, the list of chosen
    grid points and the clocks. A target with no usable setting (NoFit) is counted at chance, kb*kb/n, and its
    choice recorded as -1; run_fair and run_worlds print how many there were."""
    clocks = Clocks(n, kb, grid_of(variant))
    hits, chosen = [], []
    for t, draw in enumerate(draws):
        if t >= start:
            try:
                index, kappa, scores, zs = clocks.forecast()
                hits.append(expected_hits(scores, draw, kb))
                chosen.append(index)
            except NoFit:
                hits.append(kb * kb / n)
                chosen.append(-1)
        clocks.meet(draw)
    return float(np.mean(hits)), chosen, clocks


BARRELS = {'PB main': (35, 7, 452), 'PB ball': (20, 1, 452), 'Oz main': (47, 7, 239)}


def name_of(setting):
    (p, q), (a, b), (rn, rd) = setting
    return f'period {p}/{q} coupling {a}/{b} reset {rn}/{rd}'


# ---------------------------------------------------------------- modes
def run_agree():
    rng = np.random.default_rng(40)
    print('AGREE: the definition (plain loops, Python whole numbers, math.fsum) against the fast route (numpy)')
    for label, (n, kb, T) in list(BARRELS.items()) + [('toy 8/2', (8, 2, 30)), ('toy 11/3', (11, 3, 40))]:
        for variant in ('OWN', 'IDENT', 'HALF', 'PLAIN', 'REPEL'):
            worst, same_choice, same_state, gap, shape = 0.0, 0, 0, 1.0, 1.0
            trials = 3 if T > 100 else 6
            for _ in range(trials):
                draws = fair_history(rng, n, kb, T)
                i1, k1, s1, z1, st1 = definition(draws, n, kb, variant)
                i2, k2, s2, z2, st2 = fast(draws, n, kb, variant)
                clocks = Clocks(n, kb, grid_of(variant))
                for draw in draws:
                    clocks.meet(draw)
                for v in clocks.V:
                    shape = min(shape, (v[0][0] * v[1][1] - v[0][1] ** 2) / ((v[0][0] + v[1][1]) / 2) ** 2)
                same_choice += i1 == i2
                same_state += st1 == st2                         # the states of every grid point
                for a, b in zip(s1, s2):
                    worst = max(worst, abs(a - b) / max(1e-9 * abs(a), 1e-12))
                top = sorted(z1, reverse=True)
                if len(top) > 1 and top[0] > 0:
                    gap = min(gap, (top[0] - top[1]) / top[0])
            print(f'  {label:9s} {variant:5s}: states equal {same_state}/{trials}, '
                  f'choice equal {same_choice}/{trials}, '
                  f'worst score difference {worst:.2e} of the tolerance, closest two z^2 {gap:.1e}, '
                  f'least det/(trace/2)^2 {shape:.2f}')


def turn(value):
    return Fraction(value, TURN)


def run_answers():
    print('ANSWERS (toy barrel of 8 numbers, 2 a draw, places 0..7; phases as fractions of a turn)')
    n, kb = 8, 2
    print('  rates: ', [str(turn(rate_of(n, kb, p))) for p in PERIODS], 'of a turn a draw (periods 2, 4, 8 draws)')
    # A: the plain clock (no coupling, identical reset): phase = rate * age, by hand
    draws = [[0, 1], [2, 3], [0, 4], [5, 6]]
    for period in PERIODS:
        states = definition_states(draws, n, kb, period, (0, 1), (1, 1))
        print(f'  A period {period[0]}/{period[1]}: target phases', [str(turn(s)) for s in states[-1]])
    # B: one coupled step by hand
    draws = [[0, 1], [2, 3]]
    for eps in ((1, 2), (-1, 2)):
        for reset in ((1, 1), (1, 2)):
            states = definition_states(draws, n, kb, (1, 1), eps, reset)
            print(f'  B coupling {eps[0]}/{eps[1]} reset {reset[0]}/{reset[1]}:',
                  ' -> '.join('[' + ' '.join(str(turn(s)) for s in st) + ']' for st in states))
    # C: three draws, the half reset and the coupling together
    draws = [[0, 1], [2, 3], [0, 2]]
    states = definition_states(draws, n, kb, (2, 1), (1, 2), (1, 2))
    print('  C period 2/1 coupling 1/2 reset 1/2:')
    for st in states:
        print('     ', [str(turn(s)) for s in st])
    # the evidence and scores of a tiny history, all three variants (for the test file's table)
    draws = [[0, 1], [2, 3], [0, 2], [1, 4], [5, 6], [0, 7], [2, 5], [3, 6], [1, 2], [4, 7]]
    for variant in ('PLAIN', 'OWN', 'IDENT', 'HALF'):
        index, kappa, scores, zs, state = definition(draws, n, kb, variant)
        print(f'  D {variant:5s}: chosen {index} ({name_of(grid_of(variant)[index])}), kappa ({kappa[0]:.12f}, '
              f'{kappa[1]:.12f}), z^2 {zs[index]:.12f}')
        print('     scores', ' '.join(f'{s:.9f}' for s in scores))
    # ties: two numbers never drawn have the same phase and exactly the same score
    index, kappa, scores, zs, states = definition(draws[:4], n, kb, 'HALF')
    state = states[index]
    print('  E never-drawn numbers 5, 6 and 7 after four draws: phases', turn(state[5]), turn(state[6]), turn(state[7]),
          'scores equal exactly:', scores[5] == scores[6] == scores[7])
    f1 = fast(draws[:4], n, kb, 'HALF')
    print('    and by the fast route:', f1[2][5] == f1[2][6] == f1[2][7], '(a cosine once for each distinct phase)')
    # F: the settings passed over in the toy barrel (identical reset, period 1/2)
    clocks = Clocks(n, kb, grid_of('IDENT'))
    for draw in draws:
        clocks.meet(draw)
    for g in (0, 3, 6):
        v = clocks.V[g]
        print(f'  F {name_of(clocks.grid[g])}: phases {sorted(set(turn(s) for s in clocks.phase[g].tolist()))}, '
              f'trace {v[0][0] + v[1][1]:.6f}, determinant {v[0][0] * v[1][1] - v[0][1] ** 2:.1e}')
    # an earlier change: the first draw changes nothing (every clock is still at 0); the second does
    for which, other in (('first draw {0,1} to {0,5}', [[0, 5]] + draws[1:]),
                         ('second draw {2,3} to {2,5}', [draws[0], [2, 5]] + draws[2:])):
        for variant in ('OWN', 'IDENT', 'HALF'):
            a = definition(draws, n, kb, variant)[2]
            b = definition(other, n, kb, variant)[2]
            print(f'  G {variant:5s}: {which}; greatest change of a score '
                  f'{max(abs(x - y) for x, y in zip(a, b)):.6f}')


def run_ageclass():
    rng = np.random.default_rng(41)
    print('AGE CLASSES: with the identical reset every number of the same age has the same phase, whatever the '
          'coupling (exactly)')
    for label, (n, kb, T) in BARRELS.items():
        for variant in ('IDENT', 'HALF'):
            exact, classes, distinct = 0, [], []
            for _ in range(20):
                draws = fair_history(rng, n, kb, T)
                age = [T + 1] * n
                for t, draw in enumerate(draws):
                    for i in draw:
                        age[i] = T - t
                clocks = Clocks(n, kb, grid_of(variant))
                for draw in draws:
                    clocks.meet(draw)
                ok = True
                for g in range(len(clocks.grid)):
                    by_age = {}
                    for j in range(n):
                        by_age.setdefault(age[j], set()).add(int(clocks.phase[g][j]))
                    ok = ok and all(len(v) == 1 for v in by_age.values())
                    distinct.append(len(set(clocks.phase[g].tolist())))
                classes.append(len(set(age)))
                exact += ok
            print(f'  {label} {variant}: phase a function of age in {exact}/20 histories; age classes '
                  f'{np.mean(classes):.1f} of {n} numbers; distinct phases {np.mean(distinct):.1f}')


def spearman(a, b):
    ra = np.argsort(np.argsort(a))
    rb = np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def run_fair(count):
    rng = np.random.default_rng(42)
    print(f'FAIR DRAWS ({count} invented histories a barrel; chance hits = k*k/n)')
    for label, (n, kb, T) in BARRELS.items():
        for variant in ('OWN', 'IDENT', 'HALF'):
            hits, zfinal, picks, nofit = [], [], np.zeros(len(grid_of(variant))), 0
            for _ in range(count):
                draws = fair_history(rng, n, kb, T)
                h, chosen, clocks = walk(draws, n, kb, variant)
                hits.append(h)
                nofit += chosen.count(-1)
                index, kappa, zs = choose(clocks.G, clocks.V)
                zfinal.append(zs[index])
                picks[index] += 1
            print(f'  {label} {variant:5s}: hits {np.mean(hits):.4f} +- {np.std(hits) / math.sqrt(count):.4f} '
                  f'(chance {kb * kb / n:.4f}); chosen z^2 mean {np.mean(zfinal):.2f} (one setting alone: 2); '
                  f'picks {picks.astype(int).tolist()}; targets with no usable setting: {nofit}')


def order_parameter(phase):
    z = np.exp(1j * phase * (2 * math.pi / TURN))
    return np.abs(z.mean(axis=-1))


def run_regimes(count):
    rng = np.random.default_rng(43)
    print(f'REGIMES under fair draws ({count} histories): the order parameter R = |mean exp(i phase)| '
          'averaged over the draws after the first 104, '
          'the number of distinct phases, the share of the readout that is a function of age (adjusted for the number '
          'of age classes; n/a where every number has its own age), and the share a fading count explains')
    for label, (n, kb, T) in BARRELS.items():
        for variant in ('PLAIN', 'OWN', 'IDENT', 'HALF', 'REPEL'):
            grid = grid_of(variant)
            R = np.zeros((count, len(grid)))
            distinct = np.zeros((count, len(grid)))
            eta = np.zeros((count, len(grid)))
            decay = np.zeros((count, len(grid)))
            for h in range(count):
                draws = fair_history(rng, n, kb, T)
                clocks = Clocks(n, kb, grid)
                age = np.full(n, T + 1)
                rate9 = np.zeros(n)
                for t, draw in enumerate(draws):
                    clocks.meet(draw)
                    if t >= MINIMUM:
                        R[h] += order_parameter(clocks.phase) / (T - MINIMUM)
                    age += 1
                    age[draw] = 1
                    rate9 *= 18 / 19
                    rate9[draw] += 1
                x, y = clocks.readout()
                for g in range(len(grid)):
                    distinct[h, g] = len(set(clocks.phase[g].tolist()))
                    # the share of the readout's variance that lies between age classes (1 = a function of age)
                    total = (x[g] ** 2 + y[g] ** 2).sum()
                    between = 0.0
                    for a in set(age.tolist()):
                        m = age == a
                        between += m.sum() * (x[g][m].mean() ** 2 + y[g][m].mean() ** 2)
                    classes = len(set(age.tolist()))
                    raw = between / total if total > 0 else 1.0
                    eta[h, g] = 1 - (1 - raw) * (n - 1) / (n - classes) if classes < n else np.nan
                    # the best straight-line account of the readout by a fading count (E_9's kind)
                    r = rate9 - rate9.mean()
                    num = (x[g] @ r) ** 2 + (y[g] @ r) ** 2
                    decay[h, g] = num / (total * (r @ r)) if total > 0 else 0.0
            for g, setting in enumerate(grid):
                print(f'  {label} {variant:5s} {name_of(setting):40s}: R {R[:, g].mean():.2f}, distinct phases '
                      f'{distinct[:, g].mean():5.1f} of {n}, age share '
                      + ('n/a' if np.isnan(eta[:, g]).all() else f'{np.nanmean(eta[:, g]):.2f}') + ', '
                      f'fading-count share {decay[:, g].mean():.2f}')


def run_worlds(count):
    rng = np.random.default_rng(44)
    print(f'INVENTED WORLDS in which the clocks steer the draws ({count} worlds each; exact product-weight law)')
    cases = [
        ('PB main', ((1, 1), (1, 2), (1, 2)), 0.10),
        ('PB main', ((1, 1), (1, 2), (1, 2)), 0.20),
        ('PB main', ((1, 1), (1, 2), (1, 2)), 0.30),
        ('PB main', ((1, 1), (1, 4), (1, 2)), 0.10),
        ('PB main', ((1, 1), (1, 4), (1, 2)), 0.15),
        ('PB main', ((2, 1), (1, 8), (1, 2)), 0.10),
        ('PB main', ((1, 1), (0, 1), (1, 2)), 0.10),
        ('PB main', ((1, 1), (1, 2), (1, 1)), 0.10),
        ('PB main', ((1, 1), (1, 2), (1, 1)), 0.15),
        ('PB main', ((1, 1), (0, 1), (1, 1)), 0.10),
        ('Oz main', ((1, 1), (1, 4), (1, 2)), 0.15),
        ('Oz main', ((1, 1), (1, 4), (1, 2)), 0.25),
        ('Oz main', ((1, 1), (1, 2), (1, 1)), 0.20),
        ('PB ball', ((1, 1), (1, 8), (1, 2)), 0.60),
        ('PB ball', ((1, 1), (1, 8), (1, 2)), 1.00),
        ('PB ball', ((1, 1), (0, 1), (1, 2)), 0.50),
    ]
    for label, setting, strength in cases:
        n, kb, T = BARRELS[label]
        kappa = (strength, 0.0)
        out = {v: [] for v in ('OWN', 'IDENT', 'HALF')}
        right = {v: 0 for v in out}
        swing = []
        nofit = 0
        for _ in range(count):
            draws = world(rng, n, kb, T, setting, kappa)
            for variant in out:
                h, chosen, clocks = walk(draws, n, kb, variant)
                out[variant].append(h)
                nofit += chosen.count(-1)
                grid = grid_of(variant)
                if setting in grid:
                    index, _, _ = choose(clocks.G, clocks.V)
                    right[variant] += grid[index] == setting
            clocks = Clocks(n, kb, [setting])
            x, y = None, None
            sd = []
            for t, draw in enumerate(draws):
                x, y = clocks.readout()
                if t >= MINIMUM and t % 4 == 0:      # the true chances, every fourth draw after the first 104
                    chance = inclusion(np.exp(strength * x[0]), kb)
                    sd.append(float(np.std(chance / (kb / n))))
                clocks.meet(draw, x, y)
            swing.append(np.mean(sd))
        text = '; '.join(f'{v} {np.mean(out[v]):.3f}' + (f' (true setting {right[v]}/{count})'
                                                          if setting in grid_of(v) else '') for v in out)
        print(f'  {label} {name_of(setting)} strength {strength}: a number\'s chance moved by about '
              f'{100 * np.mean(swing):.1f}% (one s.d. of its true chance); hits (chance {kb * kb / n:.2f}): {text}; '
              f'targets with no usable setting: {nofit}')


def run_relations(count):
    rng = np.random.default_rng(45)
    print(f'RELATIONS ({count} worlds each): simple stand-ins for the installed kinds, scored on E_40 worlds, and '
          'E_40 on a fading-count world')
    n, kb, T = BARRELS['PB main']
    setting = ((1, 1), (1, 4), (1, 2))
    res = {'E_40 HALF': [], 'age (overdue first)': [], 'age (recent first)': [], 'fading count 18/19': [],
           'fading count, cold first': []}
    for _ in range(count):
        draws = world(rng, n, kb, T, setting, (0.15, 0.0))
        h, _, _ = walk(draws, n, kb, 'HALF')
        res['E_40 HALF'].append(h)
        age = np.full(n, 0.0)
        cnt = np.zeros(n)
        ha, hr, hc, hk = [], [], [], []
        for t, draw in enumerate(draws):
            if t >= MINIMUM:
                ha.append(expected_hits(age, draw, kb))
                hr.append(expected_hits(-age, draw, kb))
                hc.append(expected_hits(cnt, draw, kb))
                hk.append(expected_hits(-cnt, draw, kb))
            age += 1
            age[draw] = 0
            cnt *= 18 / 19
            cnt[draw] += 1
        res['age (overdue first)'].append(np.mean(ha))
        res['age (recent first)'].append(np.mean(hr))
        res['fading count 18/19'].append(np.mean(hc))
        res['fading count, cold first'].append(np.mean(hk))
    print('  on E_40 worlds (PB main, period 1/1, coupling 1/4, half reset, strength 0.15):',
          '; '.join(f'{k} {np.mean(v):.3f}' for k, v in res.items()), '(chance 1.40)')
    # a world steered by a fading count (hot numbers favoured): does E_40 see it?
    out = {v: [] for v in ('OWN', 'IDENT', 'HALF')}
    base = []
    for _ in range(count):
        cnt = np.zeros(n)
        draws = []
        for _t in range(T):
            w = np.exp(0.05 * (cnt - cnt.mean()))
            draw = product_weight_draw(rng, w, kb)
            draws.append(draw)
            cnt *= 18 / 19
            cnt[draw] += 1
        for v in out:
            out[v].append(walk(draws, n, kb, v)[0])
        cnt = np.zeros(n)
        hc = []
        for t, draw in enumerate(draws):
            if t >= MINIMUM:
                hc.append(expected_hits(cnt, draw, kb))
            cnt *= 18 / 19
            cnt[draw] += 1
        base.append(np.mean(hc))
    print('  on a fading-count world (hot numbers favoured, log-weight 0.05 a unit of the count): '
          'the fading count itself',
          f'{np.mean(base):.3f};', '; '.join(f'{v} {np.mean(h):.3f}' for v, h in out.items()))


def run_sensitivity():
    rng = np.random.default_rng(46)
    print('SENSITIVITY: one number of one early draw changed (draw 10 of the history); how far the target phases '
          'move (in turns, the mean over the numbers of the circular distance), by setting')
    for label, (n, kb, T) in BARRELS.items():
        for variant in ('OWN', 'IDENT', 'HALF', 'REPEL'):
            grid = grid_of(variant)
            moved = np.zeros((20, len(grid)))
            changed = np.zeros((20, len(grid)))
            for h in range(20):
                draws = fair_history(rng, n, kb, T)
                other = [list(d) for d in draws]
                free = [j for j in range(n) if j not in other[9]]
                other[9][0] = free[0]
                a = Clocks(n, kb, grid)
                b = Clocks(n, kb, grid)
                for d1, d2 in zip(draws, other):
                    a.meet(d1)
                    b.meet(sorted(d2))
                diff = np.abs(a.phase - b.phase)
                diff = np.minimum(diff, TURN - diff) / TURN
                moved[h] = diff.mean(axis=1)
                changed[h] = (diff > 0).mean(axis=1)
            for g, setting in enumerate(grid):
                print(f'  {label} {variant:5s} {name_of(setting):40s}: mean move {moved[:, g].mean():.4f} turn; '
                      f'clocks changed {100 * changed[:, g].mean():.0f}%')


def own_clock_path(present, rate, appearances):
    """One own clock (no tug, half reset) by section 3's rules, alone: `present` says whether its number is in
    draws 1, 2, 3, ...; returns the phase after each appearance from the third draw on."""
    phase, seen, out = 0, 0, []
    for t, here in enumerate(present, start=1):
        if here:
            w = phase - TURN if phase >= HALF else phase
            kept = abs(w) // 2
            phase = kept if w >= 0 else -kept
            if t > 2:
                seen += 1
                out.append((seen, (phase + rate) % TURN))
        phase = (phase + rate) % TURN
        if seen >= appearances:
            break
    return out


def run_antipode():
    print('ANTIPODE (the reviewer\'s counterexample, C01): an own clock of the Powerball main barrel, period 1; its '
          'number is in draw 2 in one history and not in the other; after that both histories are the same: absent '
          'one draw, present the next, for ever')
    n, kb = 35, 7
    rate = rate_of(n, kb, (1, 1))
    pattern = [False, True] + [False, True] * 120
    other = [False, False] + [False, True] * 120
    a = dict(own_clock_path(pattern, rate, 110))
    b = dict(own_clock_path(other, rate, 110))
    print(f'  rate {rate}; after draw 2: {(dict(own_clock_path(pattern[:2] + [False, True], rate, 1)) or None)}')
    first = Clocks(n, kb, [((1, 1), (0, 1), (1, 2))])
    second = Clocks(n, kb, [((1, 1), (0, 1), (1, 2))])
    for t in range(2):
        first.meet([0, 1, 2, 3, 4, 5, 6] if pattern[t] else [1, 2, 3, 4, 5, 6, 7])
        second.meet([0, 1, 2, 3, 4, 5, 6] if other[t] else [1, 2, 3, 4, 5, 6, 7])
    print(f'  after draw 2 (as draw 3 meets them): in draw 2: {int(first.phase[0][0])}; not in draw 2: '
          f'{int(second.phase[0][0])}')
    for count in (1, 2, 5, 20, 40, 100, 101, 102, 103, 104, 105, 106):
        gap = abs(a[count] - b[count])
        print(f'  after {count:3d} identical later appearances: {a[count]} and {b[count]}; apart by '
              f'{min(gap, TURN - gap)} steps ({min(gap, TURN - gap) / TURN:.4f} turn)')
    cycle = [a[c] for c in range(20, 25)]
    print(f'  from the 20th later appearance on, each history repeats the cycle of five {cycle}; the second runs '
          f'two appearances behind the first: {all(b[c] == a[c - 2] for c in range(3, 111))} (checked to the '
          f'110th); the cycle repeats: {all(a[c] == a[c - 5] for c in range(25, 111))}')
    # the same by the whole barrel's fast route (the other numbers fill the draws)
    for label, plan in (('in draw 2', pattern), ('not in draw 2', other)):
        clocks = Clocks(n, kb, [((1, 1), (0, 1), (1, 2))])
        for t in range(2 + 2 * 100):
            clocks.meet([0, 1, 2, 3, 4, 5, 6] if plan[t] else [1, 2, 3, 4, 5, 6, 7])
        print(f'  by the fast route, {label}: the phase as the next draw meets it {int(clocks.phase[0][0])}')
    # how often does an early change survive on fair histories? (one number of draw 10 moved)
    rng = np.random.default_rng(48)
    for label, (n, kb, T) in BARRELS.items():
        kept = clocks_kept = 0
        for _ in range(200):
            draws = fair_history(rng, n, kb, T)
            alt = [list(d) for d in draws]
            alt[9][0] = [j for j in range(n) if j not in alt[9]][0]
            one = Clocks(n, kb, grid_of('OWN'))
            two = Clocks(n, kb, grid_of('OWN'))
            for d1, d2 in zip(draws, alt):
                one.meet(d1)
                two.meet(sorted(d2))
            differ = (one.phase != two.phase).any(axis=1)
            kept += int(differ.any())
            clocks_kept += int((one.phase != two.phase).sum())
        print(f'  fair histories, {label}: an own-clock setting still differed at the end in {kept} of 200 '
              'histories '
              f'({clocks_kept} clock-settings of {200 * 3 * 2} that could differ)')


def run_scan():
    rng = np.random.default_rng(7)
    print('SCAN: the order parameter R (averaged over the draws after the first 104; 20 fair histories) and the '
          'distinct phases at the end, by tug and by reset fraction, period 1')
    tugs = ((1, 16), (1, 8), (1, 4), (1, 2), (1, 1), (-1, 16), (-1, 8), (-1, 4), (-1, 2), (-1, 1))
    for label, (n, kb, T) in BARRELS.items():
        for reset in ((1, 4), (1, 2), (3, 4), (1, 1)):
            grid = [((1, 1), e, reset) for e in tugs]
            R = np.zeros((20, len(grid)))
            D = np.zeros((20, len(grid)))
            for h in range(20):
                draws = fair_history(rng, n, kb, T)
                clocks = Clocks(n, kb, grid)
                for t, draw in enumerate(draws):
                    clocks.meet(draw)
                    if t >= MINIMUM:
                        R[h] += order_parameter(clocks.phase) / (T - MINIMUM)
                D[h] = [len(set(clocks.phase[g].tolist())) for g in range(len(grid))]
            print(f'  {label} reset {reset[0]}/{reset[1]}: ' + ' '.join(
                f'{e[0]}/{e[1]}: R {R[:, g].mean():.2f} ({D[:, g].mean():.0f})' for g, (_, e, _) in enumerate(grid)))


def run_relabel():
    rng = np.random.default_rng(1)
    print('RELABEL: the numbers renamed by a random permutation; the states of every setting must permute exactly')
    for label, (n, kb, T) in BARRELS.items():
        for variant in ('OWN', 'IDENT', 'HALF'):
            draws = fair_history(rng, n, kb, T)
            perm = rng.permutation(n)
            renamed = [sorted(int(perm[j]) for j in d) for d in draws]
            a = fast(draws, n, kb, variant)
            b = fast(renamed, n, kb, variant)
            print(f'  {label} {variant:5s}: choice equal {a[0] == b[0]}, states permuted exactly '
                  f'{all(sa[j] == sb[perm[j]] for sa, sb in zip(a[4], b[4]) for j in range(n))}, '
                  'greatest score difference '
                  f'{max(abs(a[2][j] - b[2][perm[j]]) for j in range(n)):.1e}')


def run_cost():
    rng = np.random.default_rng(47)
    print('COST (this cloud machine; one forecast of one barrel at full length)')
    for label, (n, kb, T) in BARRELS.items():
        draws = fair_history(rng, n, kb, T)
        for variant in ('OWN', 'IDENT', 'HALF'):
            t0 = time.perf_counter()
            for _ in range(3):
                fast(draws, n, kb, variant)
            t1 = time.perf_counter()
            definition(draws, n, kb, variant)
            t2 = time.perf_counter()
            print(f'  {label} {variant:5s}: fast route {(t1 - t0) / 3:.3f} s; definition {(t2 - t1):.3f} s')


if __name__ == '__main__':
    mode = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    {'agree': run_agree, 'answers': run_answers, 'ageclass': run_ageclass,
     'fair': lambda: run_fair(count or 200), 'worlds': lambda: run_worlds(count or 100),
     'relations': lambda: run_relations(count or 100), 'sensitivity': run_sensitivity, 'cost': run_cost,
     'regimes': lambda: run_regimes(count or 50), 'scan': run_scan, 'relabel': run_relabel,
     'antipode': run_antipode}[mode]()
