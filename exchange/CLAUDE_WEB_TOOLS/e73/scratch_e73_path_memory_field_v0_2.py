# Scratch calculation for the E_73 specification v0.2 (15 December 2026; v0.1's file is kept beside it).
# INVENTED DRAWS ONLY: it reads no file of
# the project's results and contacts nothing. It is not the method's code and decides nothing; what it prints is
# "suggestive" only. Usage: python scratch_e73_path_memory_field_v0_2.py MODE [n], with MODE one of
# agree, answers, identities, theory, rounding, cost, relations, worlds, fair.
#
# The model (specification v0.1 section 3), for one barrel of n numbers, kb drawn each time, places 2 pi d / n:
#   psi_t(j) = sum over earlier draws s < t, and the numbers i drawn at s, of
#              rho^(t-s) * sum over the modes k of  cos(k (place_j - place_i)) * exp(-1j * alpha * k^2 * (t-s))
#   readout  AMP: f = Re psi          INT: f = |psi|^2 less its mean over the barrel
#   g_t = sum of f_t over the numbers drawn at t;  v_t = c * sum over all numbers of f_t^2,  c = kb (n-kb) / (n (n-1))
#   G = sum of g_t, V = sum of v_t (t = 2 .. T);  z^2 = G^2 / V;  strength = G / V;  score(j) = strength * f_(T+1)(j)
# Three routes: brute() is the definition, by direct double sums; modes() works in mode space; places() works in
# position space with an explicit circulant propagator.
# Changed from v0.1's file (the reviewer's E73-C01, C02, C05): a grid point whose V is at most FLOOR is passed over
# and a barrel with none left is refused (NoField); the invented worlds are drawn by the product-weight law
# itself (exact), not by Gumbel top-k; the tipping point of a turning mode is the reviewer's, checked numerically.
import math
import sys
import time
from fractions import Fraction

import numpy as np

MEMORIES = (4, 16, 64)                       # rho = 1 - 1/M: 3/4, 15/16, 63/64
REVIVALS = (2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128)    # alpha = 2 pi / R; alpha = 0 is listed first
BAND = 1e-9                                  # z^2 values within this relative distance of the greatest are tied
FLOOR = 1e-12                                # a V at most this is rounding only: the grid point is passed over


class NoField(Exception):
    """Every grid point's V is at most FLOOR: the earlier draws left no field to fit."""
BARRELS = {'PB_MAIN': (35, 7), 'PB_BALL': (20, 1), 'OZ_MAIN': (47, 7)}


def grid_of(variant):
    """The variant's grid, in its declared order: a list of (modes, alpha, rho, readout, label)."""
    if variant == 'STANDING':
        return [((h,), 0.0, 1 - 1 / m, 'AMP', f'h{h} M{m}') for h in (1, 2, 3) for m in MEMORIES]
    readout = {'FREE_AMP': 'AMP', 'FREE_INT': 'INT'}[variant]
    alphas = [(0.0, 'R-')] + [(2 * math.pi / r, f'R{r}') for r in REVIVALS]
    return [((1, 2, 3), a, 1 - 1 / m, readout, f'{label} M{m}') for a, label in alphas for m in MEMORIES]


def constant(n, kb):
    return kb * (n - kb) / (n * (n - 1))


def choose(g_sums, v_sums):
    """The declared choice: among the grid points with V above FLOOR, the first whose z^2 is within BAND of the
    greatest; (index, strength). Raises NoField if no grid point has V above FLOOR."""
    usable = v_sums > FLOOR
    if not usable.any():
        raise NoField('no grid point has a field')
    zsq = np.where(usable, g_sums ** 2 / np.where(usable, v_sums, 1.0), -1.0)
    first = int(np.argmax(zsq >= zsq.max() * (1 - BAND)))
    return first, g_sums[first] / v_sums[first]


def brute(draws, n, kb, variant):
    """The definition, by direct double sums over the earlier draws with the kernel (slow; small histories)."""
    T, c, out_g, out_v, finals = len(draws), constant(n, kb), [], [], []
    for modes, alpha, rho, readout, _ in grid_of(variant):
        G = V = 0.0
        for t in range(2, T + 2):                                    # draw t is draws[t - 1]; t = T + 1 the target
            psi = [0j] * n
            for s in range(1, t):
                for i in draws[s - 1]:
                    for j in range(n):
                        for k in modes:
                            psi[j] += (rho ** (t - s) * math.cos(2 * math.pi * k * (j - i) / n)
                                       * complex(math.cos(alpha * k * k * (t - s)), -math.sin(alpha * k * k * (t - s))))
            if readout == 'AMP':
                f = [value.real for value in psi]
            else:
                f = [abs(value) ** 2 for value in psi]
                mean = sum(f) / n
                f = [value - mean for value in f]
            if t <= T:
                G += sum(f[j] for j in draws[t - 1])
                V += c * sum(value * value for value in f)
        out_g.append(G), out_v.append(V), finals.append(f)
    index, strength = choose(np.array(out_g), np.array(out_v))
    return index, strength, np.array([strength * value for value in finals[index]]), np.array(out_g), np.array(out_v)


def modes(draws, n, kb, variant):
    """Route 1: mode space. Two complex recursions a mode (turning by -alpha k^2 and +alpha k^2 a draw)."""
    grid, T, c = grid_of(variant), len(draws), constant(n, kb)
    ks = np.array([1, 2, 3])
    weight = np.array([[1.0 if k in g[0] else 0.0 for k in ks] for g in grid])
    alpha = np.array([g[1] for g in grid])[:, None]
    rho = np.array([g[2] for g in grid])[:, None]
    intensity = grid[0][3] == 'INT'
    theta = 2 * np.pi * np.arange(n) / n
    wave = np.exp(1j * np.outer(theta, ks))                           # wave[j, k] = exp(i k theta_j)
    deposits = np.array([wave[draw].conj().sum(axis=0) for draw in draws])       # B_k(t) = sum exp(-i k theta_i)
    turn_p, turn_r = rho * np.exp(-1j * alpha * ks * ks), rho * np.exp(1j * alpha * ks * ks)
    p = np.zeros((len(grid), 3), complex)
    r = np.zeros((len(grid), 3), complex)
    G, V = np.zeros(len(grid)), np.zeros(len(grid))

    def field():
        psi = ((weight * p) @ wave.T + (weight * r.conj()) @ wave.conj().T) / 2
        f = psi.real ** 2 + psi.imag ** 2
        return f - f.mean(axis=1, keepdims=True)

    for t in range(T):
        if t >= 1:
            if intensity:
                f = field()
                G += f[:, draws[t]].sum(axis=1)
                V += c * (f * f).sum(axis=1)
            else:
                half = (p + r) / 2                                    # Re psi(j) = sum_k Re(half_k exp(i k theta_j))
                G += (weight * (half * deposits[t].conj()).real).sum(axis=1)
                V += c * n / 2 * (weight * (half.real ** 2 + half.imag ** 2)).sum(axis=1)
        p = turn_p * (p + deposits[t])
        r = turn_r * (r + deposits[t])
    index, strength = choose(G, V)
    if intensity:
        final = field()[index]
    else:
        final = ((weight[index] * (p[index] + r[index]) / 2) @ wave.T).real
    return index, strength, strength * final, G, V


def places(draws, n, kb, variant):
    """Route 2: position space. The field's values at the n places, moved on by an explicit circulant matrix."""
    grid, T, c = grid_of(variant), len(draws), constant(n, kb)
    intensity = grid[0][3] == 'INT'
    distance = (np.arange(n)[:, None] - np.arange(n)[None, :]) % n     # distance[j, i] = (j - i) mod n
    move, drop = [], []
    for wanted, alpha, rho, _, _ in grid:
        bump = np.zeros(n)
        step = np.zeros(n, complex)
        for k in wanted:
            cosine = np.array([math.cos(2 * math.pi * ((k * d) % n) / n) for d in range(n)])
            bump += cosine
            step += 2 * cosine * complex(math.cos(alpha * k * k), -math.sin(alpha * k * k)) / n
        drop.append(bump[distance])
        move.append(rho * step[distance])
    move, drop = np.array(move), np.array(drop)
    psi = np.zeros((len(grid), n), complex)
    G, V = np.zeros(len(grid)), np.zeros(len(grid))

    def read(values):
        if not intensity:
            return values.real
        f = (values * values.conj()).real
        return f - f.sum(axis=1, keepdims=True) / n

    for t in range(T):
        if t >= 1:
            f = read(psi)
            for number in draws[t]:
                G += f[:, number]
            V += c * np.einsum('gj,gj->g', f, f)
        landed = drop[:, :, draws[t]].sum(axis=2)
        psi = np.einsum('gji,gi->gj', move, psi + landed)
    index, strength = choose(G, V)
    return index, strength, strength * read(psi)[index], G, V


def fair_history(rng, n, kb, T):
    return [sorted(rng.choice(n, kb, replace=False).tolist()) for _ in range(T)]


def same(a, b):
    return bool(np.all(np.abs(a - b) <= np.maximum(1e-9 * np.abs(b), 1e-12)))


def worst(a, b):
    """The largest error as a fraction of the tolerance max(1e-9 |wanted|, 1e-12)."""
    return float(np.max(np.abs(a - b) / np.maximum(1e-9 * np.abs(b), 1e-12)))


def run_agree():
    rng = np.random.default_rng(73)
    print('brute against both routes, T = 9 and 14 (choice, strength, every score):')
    for name, (n, kb) in BARRELS.items():
        for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
            bad = 0
            w = 0.0
            for T in (9, 14):
                draws = fair_history(rng, n, kb, T)
                b, m, q = brute(draws, n, kb, variant), modes(draws, n, kb, variant), places(draws, n, kb, variant)
                bad += not (b[0] == m[0] == q[0] and same(m[2], b[2]) and same(q[2], b[2]))
                w = max(w, worst(m[2], b[2]), worst(q[2], b[2]), worst(m[3], b[3]), worst(q[3], b[3]),
                        worst(m[4], b[4]), worst(q[4], b[4]))
            print(f'  {name:8s} {variant:9s} disagreements {bad}, worst error {w:.1e} of the tolerance')
    print('route 1 against route 2 at real lengths (20 invented fair histories each):')
    for name, (n, kb) in BARRELS.items():
        T = 239 if name == 'OZ_MAIN' else 452
        for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
            w, bad, gap = 0.0, 0, 1.0
            for _ in range(20):
                draws = fair_history(rng, n, kb, T)
                m, q = modes(draws, n, kb, variant), places(draws, n, kb, variant)
                bad += m[0] != q[0]
                w = max(w, worst(m[2], q[2]))
                zsq = np.sort(m[3] ** 2 / m[4])
                gap = min(gap, 1 - zsq[-2] / zsq[-1])
            print(f'  {name:8s} T {T} {variant:9s} choice differs {bad}/20, worst score error {w:.1e} of the '
                  f'tolerance, smallest gap between the best two z^2 {gap:.1e}')


def exact_standing_same_ball(T, m):
    """Known answer A in exact fractions: one ball of a 20-ring drawn every time; mode h; rho = 1 - 1/m.
    The field seen by draw t is a_t cos(h place), a_t = rho + .. + rho^(t-1); g_t = a_t; v_t = a_t^2 / 2 (c = 1/20;
    the squares of a cosine sum to 10)."""
    rho = Fraction(m - 1, m)
    a = [sum(rho ** l for l in range(1, t)) for t in range(1, T + 2)]            # a[t - 1] = a_t
    G, V = sum(a[1:T]), sum(x * x for x in a[1:T]) / 2
    return G * G / V, G / V, G / V * a[T]


def run_answers():
    """The known answers of section 6: the Powerball barrel (a ring of 20, one ball a draw), T = 104, by the
    definition and both routes; ball b is place b - 1."""
    T = 104
    print('Exact, for answer A (ball 1 every draw) with one standing mode, any h:')
    for m in MEMORIES:
        zsq, strength, top = exact_standing_same_ball(T, m)
        print(f'  M {m}: z^2 = {float(zsq):.10f}  strength = {float(strength):.12f}  score of ball 1 = '
              f'{float(top):.15f}')
    print(f'  175/86 = {175 / 86:.15f}; 8750/43 = {8750 / 43:.10f}')
    histories = (('A: ball 1 every draw', [[0]] * T),
                 ('B: balls 1, 11 in turn, the newest 11', [[0] if s % 2 == 0 else [10] for s in range(T)]),
                 ('C: balls 1, 6, 11, 16 in turn, the newest 16', [[5 * (s % 4)] for s in range(T)]))
    seven = [[0, 5, 10, 15, 20, 25, 30]] * T
    deposit = max(abs(np.exp(-1j * m * 2 * np.pi * np.array(seven[0]) / 35).sum()) for m in (1, 2, 3))
    print(f'Answer D: 1, 6, 11, 16, 21, 26, 31 at every draw of a ring of 35 (largest mode sum {deposit:.1e}):')
    for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
        for route in (modes, places):
            try:
                route(seven, 35, 7, variant)
                print(f'  {variant:9s} {route.__name__:6s}: NOT REFUSED')
            except NoField:
                print(f'  {variant:9s} {route.__name__:6s}: refused, no grid point has V above {FLOOR:g}')
    rng = np.random.default_rng(4)
    mixed = [seven[0] if s % 2 else sorted(rng.choice(35, 7, replace=False).tolist()) for s in range(T)]
    plain = [draw for draw in mixed if draw != seven[0]]
    for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
        index, _, scores, G, V = modes(mixed, 35, 7, variant)
        again = places(mixed, 35, 7, variant)
        print(f'  every other draw the evenly spaced seven, {variant:9s}: chose {grid_of(variant)[index][4]}, '
              f'smallest V {V.min():.3g}, routes agree {index == again[0] and same(scores, again[2])}'
              + (f', {len(plain)} ordinary draws' if variant == 'STANDING' else ''))
    for title, draws in histories:
        print(f'Answer {title}')
        for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
            for route in (brute, modes, places):
                index, strength, scores, G, V = route(draws, 20, 1, variant)
                zsq = G ** 2 / V
                order = np.argsort(-zsq)
                grid = grid_of(variant)
                print(f'  {variant:9s} {route.__name__:6s}: chose {grid[index][4]} (z^2 {zsq[index]:.6f}; next '
                      f'{grid[order[1]][4]} {zsq[order[1]]:.6f}); strength {strength:.12g}; balls 1, 2, 6, 11, 16: '
                      + ' '.join(f'{scores[j]:.12f}' for j in (0, 1, 5, 10, 15)))


def run_rounding():
    """How large V comes out when every deposit cancels in the mathematics (answer D's draw), by rounding alone."""
    global FLOOR
    kept, FLOOR = FLOOR, -1.0
    for T in (104, 452):
        draws = [[0, 5, 10, 15, 20, 25, 30]] * T
        line = f'T {T}: largest V by rounding alone:'
        for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
            line += (f' {variant} modes {modes(draws, 35, 7, variant)[4].max():.1e} places '
                     f'{places(draws, 35, 7, variant)[4].max():.1e};')
        print(line)
    FLOOR = kept
    rng = np.random.default_rng(8)
    least = min(modes(fair_history(rng, n, kb, 104), n, kb, variant)[4].min()
                for n, kb in BARRELS.values() for variant in ('STANDING', 'FREE_AMP', 'FREE_INT') for _ in range(50))
    print(f'smallest V of any grid point over 50 invented fair histories of 104 draws, every barrel and variant: '
          f'{least:.3g}')


def run_cost():
    rng = np.random.default_rng(7)
    for name, (n, kb) in BARRELS.items():
        T = 239 if name == 'OZ_MAIN' else 452
        draws = fair_history(rng, n, kb, T)
        for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
            line = f'{name:8s} T {T} {variant:9s}'
            for route in (modes, places):
                start = time.perf_counter()
                for _ in range(3):
                    route(draws, n, kb, variant)
                line += f'  {route.__name__} {(time.perf_counter() - start) / 3:.3f} s'
            print(line)


def product_weight_draw(rng, weights, kb):
    """One draw of kb numbers by the product-weight law itself, P(S) proportional to the product of the weights of
    S (exact; conditional sampling by the elementary symmetric sums of the weights not yet passed)."""
    n = len(weights)
    tail = np.zeros((n + 1, kb + 1))                  # tail[j][r] = e_r(weights[j:])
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


def world(rng, n, kb, T, modes_, alpha, rho, readout, kappa):
    """Draws made by the model itself: weights exp(kappa * f_t), each draw by the product-weight law (exact).
    Returns the draws and the mean rms of kappa * f_t over the barrel (the later half of the history)."""
    ks = np.array(modes_)
    theta = 2 * np.pi * np.arange(n) / n
    wave = np.exp(1j * np.outer(theta, ks))
    p, r = np.zeros(len(ks), complex), np.zeros(len(ks), complex)
    turn_p, turn_r = rho * np.exp(-1j * alpha * ks * ks), rho * np.exp(1j * alpha * ks * ks)
    draws, swing = [], []
    for _ in range(T):
        psi = (wave @ p + wave.conj() @ r.conj()) / 2
        f = psi.real if readout == 'AMP' else np.abs(psi) ** 2 - np.mean(np.abs(psi) ** 2)
        swing.append(abs(kappa) * math.sqrt(np.mean(f * f)))
        drawn = product_weight_draw(rng, np.exp(kappa * (f - f.max())), kb)
        draws.append(drawn)
        deposit = wave[drawn].conj().sum(axis=0)
        p, r = turn_p * (p + deposit), turn_r * (r + deposit)
    return draws, float(np.mean(swing[len(swing) // 2:]))


def hits_of(scores, draw, kb, rng):
    """The hits of the kb top-scored numbers at a draw, exact ties broken at random."""
    order = np.lexsort((rng.random(len(scores)), -scores))[:kb]
    return len(set(order.tolist()) & set(draw))


def critical(n, kb, memory):
    """The tipping point of the amplitude worlds' feedback (specification section 2.4): above this strength a mode
    that stands still (or turns by half a turn a draw) grows by itself. 2 (1/rho - 1) / (c n)."""
    return 2 * (1 / (1 - 1 / memory) - 1) / (constant(n, kb) * n)


def run_worlds(count):
    """Mean hits of the TOP kb at one further draw, a world; Powerball main barrel (7 of 35, 450 earlier draws)."""
    n, kb, T = 35, 7, 450
    rng = np.random.default_rng(2026)
    true = {'STANDING': ((1,), 0.0, 1 - 1 / 16, 'AMP'), 'FREE_AMP': ((1, 2, 3), 2 * math.pi / 8, 1 - 1 / 16, 'AMP'),
            'FREE_INT': ((1, 2, 3), 2 * math.pi / 8, 1 - 1 / 16, 'INT')}
    labels = {'STANDING': 'h1 M16', 'FREE_AMP': 'R8 M16', 'FREE_INT': 'R8 M16'}
    tip = critical(n, kb, 16)
    cases = [('fair draws', None, 0.0)]
    for made_by in ('STANDING', 'FREE_AMP'):
        cases += [(f'{made_by} world, {share:+.1f} of the tipping point', made_by, share * tip)
                  for share in (0.5, 0.8, -1.0)]
    cases += [(f'FREE_INT world, kappa {kappa:+.4f}', 'FREE_INT', kappa) for kappa in INT_KAPPAS]
    print(f'tipping point (M 16) {tip:.5f}; {count} worlds a line; one forecast a world; fair draws give 1.400; '
          f'standard error of a mean about {math.sqrt(7 * 0.2 * 0.8 * 28 / 34 / count):.3f}')
    for title, made_by, kappa in cases:
        hits = {v: [] for v in true}
        found = {v: 0 for v in true}
        zs = {v: [] for v in true}
        realised = []
        for _ in range(count):
            if made_by is None:
                draws = fair_history(rng, n, kb, T + 1)
            else:
                mo, al, rh, rd = true[made_by]
                draws, s = world(rng, n, kb, T + 1, mo, al, rh, rd, kappa)
                realised.append(s)
            for variant in true:
                index, strength, scores, G, V = modes(draws[:T], n, kb, variant)
                hits[variant].append(hits_of(scores, draws[T], kb, rng))
                found[variant] += (variant == made_by and grid_of(variant)[index][4] == labels[variant]
                                   and strength * kappa > 0)
                zs[variant].append(abs(G[index]) / math.sqrt(V[index]))
        line = f'{title:44s}'
        line += f' swing {np.mean(realised):.3f};' if realised else ' swing 0;'
        for variant in true:
            line += f' {variant} hits {np.mean(hits[variant]):.3f} |z| {np.mean(zs[variant]):.2f}'
            if variant == made_by:
                line += f' found {found[variant]}'
        print(line, flush=True)


def calibrate():
    """The typical rms over the barrel of the intensity world's f under fair draws (R8, M16), for choosing kappa."""
    rng = np.random.default_rng(11)
    _, rms = world(rng, 35, 7, 4000, (1, 2, 3), 2 * math.pi / 8, 15 / 16, 'INT', 1e-12)
    return rms / 1e-12


def run_relations(count):
    """How the three variants' rankings relate under fair draws, and what keeping the constant mode would do."""
    n, kb, T = 35, 7, 450
    rng = np.random.default_rng(5)

    def ranks(values):
        return np.argsort(np.argsort(values))

    pairs = {'STANDING~FREE_AMP': [], 'FREE_AMP~FREE_INT': [], 'STANDING~FREE_INT': []}
    kept, left = [], []
    for _ in range(count):
        draws = fair_history(rng, n, kb, T)
        s = {v: modes(draws, n, kb, v)[2] for v in ('STANDING', 'FREE_AMP', 'FREE_INT')}
        for name in pairs:
            a, b = name.split('~')
            pairs[name].append(abs(np.corrcoef(ranks(s[a]), ranks(s[b]))[0, 1]))
        ks, alpha, rho = np.array([1, 2, 3]), 2 * math.pi / 8, 15 / 16
        theta = 2 * np.pi * np.arange(n) / n
        wave = np.exp(1j * np.outer(theta, ks))
        p, r, zero = np.zeros(3, complex), np.zeros(3, complex), 0.0
        for draw in draws:
            deposit = wave[draw].conj().sum(axis=0)
            p = rho * np.exp(-1j * alpha * ks * ks) * (p + deposit)
            r = rho * np.exp(1j * alpha * ks * ks) * (r + deposit)
            zero = rho * (zero + kb / 2)
        psi = (wave @ p + wave.conj() @ r.conj()) / 2
        kept.append(np.corrcoef(ranks(np.abs(zero + psi) ** 2), ranks(psi.real))[0, 1])
        left.append(np.corrcoef(ranks(np.abs(psi) ** 2), ranks(psi.real))[0, 1])
    for name, values in pairs.items():
        print(f'mean |rank correlation| of the scores, {name}: {np.mean(values):.3f}')
    print(f'intensity against amplitude (R8, M16): constant mode kept {np.mean(kept):.3f}, left out '
          f'{np.mean(left):.3f}')


def run_identities():
    """Whole-draw identities of the kernel (one deposit at place 0 of a ring of 20, modes 1 to 3, no decay), the
    E_61 identity, and the fair-draw behaviour of the choice."""
    n, ks = 20, np.array([1, 2, 3])
    d = 2 * np.pi * np.arange(n) / n
    bump = sum(np.cos(k * d) for k in ks)

    def kernel(revival, lag):
        alpha = 2 * math.pi / revival
        return sum(np.cos(k * d) * np.exp(-1j * alpha * k * k * lag) for k in ks)

    print('R2 lag 1 is the bump at the opposite place:', np.allclose(kernel(2, 1), np.roll(bump, 10)))
    print('R2 lag 2, R4 lag 4, R8 lag 8 are the bump at its own place:',
          all(np.allclose(kernel(r, r), bump) for r in (2, 4, 8)))
    print('R4 lag 2, R8 lag 4 are the bump at the opposite place:',
          all(np.allclose(kernel(r, r // 2), np.roll(bump, 10)) for r in (4, 8)))
    quarter = kernel(4, 1)
    print('R4 lag 1: real part cos 2d, imaginary part -(cos d + cos 3d):',
          np.allclose(quarter.real, np.cos(2 * d)) and np.allclose(quarter.imag, -(np.cos(d) + np.cos(3 * d))))
    print('R4 lag 1 = (1-i)/2 of the bump at its place + (1+i)/2 of the bump opposite:',
          np.allclose(quarter, (1 - 1j) / 2 * bump + (1 + 1j) / 2 * np.roll(bump, 10)))
    rng = np.random.default_rng(61)
    draws, h, omega = fair_history(rng, 35, 7, 200), 2, 0.7
    theta = 2 * np.pi * np.arange(35) / 35
    Z = sum(np.exp(1j * (h * theta[i] + omega * (200 - s))) for s, draw in enumerate(draws) for i in draw)
    e61 = (np.conj(Z) * np.exp(1j * h * theta)).real
    field = sum(np.cos(h * (theta - theta[i]) - omega * (200 - s)) for s, draw in enumerate(draws) for i in draw)
    print('E_61 fitted wave = an undamped one-way deposit field:', np.allclose(e61, field))
    for name, (size, kb) in BARRELS.items():
        T = 239 if name == 'OZ_MAIN' else 452
        for variant in ('STANDING', 'FREE_AMP', 'FREE_INT'):
            zs, negative, counts = [], 0, {}
            for _ in range(400):
                index, strength, _, G, V = modes(fair_history(rng, size, kb, T), size, kb, variant)
                zs.append(abs(G[index]) / math.sqrt(V[index]))
                negative += strength < 0
                label = grid_of(variant)[index][4].split()[-1]
                counts[label] = counts.get(label, 0) + 1
            print(f'fair draws {name:8s} {variant:9s}: mean chosen |z| {np.mean(zs):.2f}, 95th centile '
                  f'{np.percentile(zs, 95):.2f}, strength negative {negative}/400, memories chosen '
                  f'{sorted(counts.items())}')


def run_fair(count):
    """Fair draws only: the TOP seven's mean hits at one further draw (7 of 35, 450 earlier draws)."""
    rng = np.random.default_rng(999)
    hits = {variant: [] for variant in ('STANDING', 'FREE_AMP', 'FREE_INT')}
    for _ in range(count):
        draws = fair_history(rng, 35, 7, 451)
        for variant in hits:
            scores = modes(draws[:450], 35, 7, variant)[2]
            hits[variant].append(hits_of(scores, draws[450], 7, rng))
    print(f'fair draws, {count} worlds, standard error {math.sqrt(7 * 0.2 * 0.8 * 28 / 34 / count):.3f}: '
          + ', '.join(f'{variant} {np.mean(values):.3f}' for variant, values in hits.items()))


def spectral_radius(rho, phi, b):
    matrix = rho * np.diag([np.exp(-1j * phi), np.exp(1j * phi)]) @ (np.eye(2) + b / 2 * np.ones((2, 2)))
    return abs(np.linalg.eigvals(matrix)).max()


def numeric_threshold(rho, phi):
    """The least b > 0 at which the turning mode's map has an eigenvalue of size 1, by bisection."""
    low, high = 0.0, 50.0
    for _ in range(80):
        middle = (low + high) / 2
        low, high = (middle, high) if spectral_radius(rho, phi, middle) < 1 else (low, middle)
    return low


def mode_threshold(rho, phi):
    """The same by the reviewer's formula (E73-C01): the smaller of b_D = 1/rho^2 - 1 (the determinant reaches 1)
    and, where q = |cos phi| > rho, b_R = (1 - 2 rho q + rho^2) / (rho (q - rho)) (a real eigenvalue reaches 1)."""
    q, b_d = abs(math.cos(phi)), 1 / rho ** 2 - 1
    return min(b_d, (1 - 2 * rho * q + rho * rho) / (rho * (q - rho))) if q > rho else b_d


def run_theory():
    """Section 2.4's figures: the tipping points, the swings it predicts for the standing worlds of run_worlds, the
    tipping point of a turning mode from the 2 by 2 linear map, and G / sqrt(V) under fair draws."""
    for name, (n, kb) in BARRELS.items():
        print(f'{name:8s} c n = {constant(n, kb) * n:.4f}; tipping points at M 4, 16, 64: '
              + ', '.join(f'{critical(n, kb, m):.4f}' for m in MEMORIES))
    n, kb, rho = 35, 7, 15 / 16
    cn, tip = constant(n, kb) * n, critical(35, 7, 16)
    for share in (0.5, 0.8, -1.0):
        kappa = share * tip
        grown = rho * (1 + kappa * cn / 2)
        swing = abs(kappa) * math.sqrt(math.pi / 8) * math.sqrt(cn * rho * rho / (1 - grown * grown))
        print(f'standing world (h 1, M 16) at {share:+.1f} of the tipping point: predicted swing {swing:.3f}')
    print('A mode turning by phi a draw (b = kappa c n / 2): the map [p, r] -> rho diag(e^-i phi, e^+i phi) '
          '(I + (b/2) [[1, 1], [1, 1]]) [p, r].')
    print('Its first loss of stability for b > 0, as a multiple of the standing b* = 1/rho - 1: the formula '
          'min(b_D, b_R) against the eigenvalues, worst difference over the grid:')
    worst_gap, table = 0.0, {}
    for memory in MEMORIES:
        rho_m = 1 - 1 / memory
        for revival in REVIVALS:
            by_mode = []
            for m in (1, 2, 3):
                phi = 2 * math.pi * m * m / revival
                by_mode.append(mode_threshold(rho_m, phi) / (1 / rho_m - 1))
                worst_gap = max(worst_gap, abs(by_mode[-1] - numeric_threshold(rho_m, phi) / (1 / rho_m - 1)))
            table[(memory, revival)] = by_mode
    print(f'  {worst_gap:.1e}')
    print('  the reviewer\'s case M 4, R 128, mode 1: '
          f'{table[(4, 128)][0]:.5f}; by the eigenvalues '
          f'{numeric_threshold(0.75, 2 * math.pi / 128) / (1 / 0.75 - 1):.5f}')
    print('Whole-field threshold of the wave forms (the least over modes 1, 2, 3), as a multiple of the standing one:')
    for memory in MEMORIES:
        print(f'  M {memory:2d}: '
              + ', '.join(f'R{revival} {min(table[(memory, revival)]):.3f}' for revival in REVIVALS))
    unstable = 0
    for memory in MEMORIES:
        for phi in np.linspace(0, math.pi, 181):
            for b in np.linspace(-1, 0, 101)[:-1]:
                unstable += spectral_radius(1 - 1 / memory, phi, b) >= 1
    print(f'strengths with -1 <= b < 0 (kappa from -2 / (c n) up to 0): unstable cases found {unstable} of '
          f'{3 * 181 * 100}; for a standing mode the lower limit is b = -(1 + 1/rho)')
    rng = np.random.default_rng(3)
    draws = fair_history(rng, 35, 7, 452)
    _, _, _, G, V = modes(draws, 35, 7, 'STANDING')
    theta = 2 * np.pi * np.arange(35) / 35
    amplitude, deposits = 0j, 0.0
    for draw in draws:                                               # mode 2, M 16: grid point 4 of STANDING
        deposit = np.exp(-2j * theta[draw]).sum()
        amplitude, deposits = rho * (amplitude + deposit), deposits + abs(deposit) ** 2
    identity = (1 / rho ** 2 - 1) / cn * V[4] + abs(amplitude) ** 2 / (2 * rho * rho) - deposits / 2
    print(f'the standing identity G = (1/rho^2 - 1) V / (c n) + |A_(T+1)|^2 / (2 rho^2) - sum |B_t|^2 / 2: '
          f'{G[4]:.9f} against {identity:.9f}')
    for variant, index in (('STANDING', 4), ('FREE_AMP', 13), ('FREE_INT', 13)):
        gs, vs = [], []
        for _ in range(2000):
            _, _, _, G, V = modes(fair_history(rng, 35, 7, 452), 35, 7, variant)
            gs.append(G[index]), vs.append(V[index])
        gs, vs = np.array(gs), np.array(vs)
        print(f'fair draws, {variant} grid point {grid_of(variant)[index][4]}, 2000 histories: mean G / sd G '
              f'{gs.mean() / gs.std():+.3f}; var G / mean V {gs.var() / vs.mean():.3f}; G / sqrt(V): mean '
              f'{np.mean(gs / np.sqrt(vs)):+.3f}, sd {np.std(gs / np.sqrt(vs)):.3f}; correlation of G and V '
              f'{np.corrcoef(gs, vs)[0, 1]:+.2f}')


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'agree'
    number = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    if what == 'agree':
        run_agree()
    elif what == 'answers':
        run_answers()
    elif what == 'cost':
        run_cost()
    elif what == 'worlds':
        unit = calibrate()
        INT_KAPPAS = tuple(round(share / unit, 4) for share in (0.1, 0.2, -0.2))
        print(f'intensity world: rms of f under fair draws {unit:.3f}')
        run_worlds(number)
    elif what == 'relations':
        run_relations(number)
    elif what == 'identities':
        run_identities()
    elif what == 'rounding':
        run_rounding()
    elif what == 'fair':
        run_fair(number)
    elif what == 'theory':
        run_theory()
