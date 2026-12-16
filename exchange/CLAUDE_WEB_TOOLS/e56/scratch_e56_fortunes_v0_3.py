"""Scratch for the E_56 specification v0.3 (the fortunes of simple predictors: follow or fade a rule's run of luck).

INVENTED DRAWS ONLY: no real draw is read, and nothing here is project code or a result of the project.

One barrel: n numbers, k drawn a draw. Three fixed rules of thumb, each a ranking of the numbers made from the draws
before an origin, on three spans that share no draw:
    LAST    1 if the number was in the last draw, else 0
    RECENT  its count in the SPAN (12) draws before the last
    LONG    its count in every draw earlier than those
Each is centred and scaled to unit fair variance at each origin (nought where every number has the same value). A
rule's success at a draw is the sum of its scaled values over the numbers drawn; its fortune is the discounted sum
of its earlier successes, L(t+1) = lambda L(t) + a(t); the feature is f_t(j) = sum over rules of L_m(t) s_m(j, t);
one strength kappa = G / V over the earlier origins, of either sign; score = kappa f at the target.
Variants: lambda = 0 (memory 1: how each rule did at the last draw), 12/13 (memory 13), 1 (full memory: the
non-fading comparator).

v0.2 (the reviewer's E56-B01): known answer G (its toy, in which the full memory's fitted sign turns the running
totals' direction round) and the section "direct": a direct first-order comparator on the same three rules, for the
scratch only (each rule weighted by its mean earlier success; no strength fitted on top), beside the three memories
on the same invented histories. Every other section prints what v0.1's printed.

v0.3 (the owner's decision, option (b) of difference 4): the direct first-order comparator becomes the fourth
variant, FORTUNES_DIRECT_V1: its own two routes (route1_direct, route2_direct), its known answers (A and G), and, at
the end of the section "direct", its routes' agreement and its fair-draw hits in the three barrels. Every line that
v0.2 printed is printed again unchanged (timings apart).

Sections (python scratch_e56_fortunes_v0_3.py [answers] [routes] [fair] [panel] [memory] [worlds] [direct] [cost]);
each has its own seed.
"""
import itertools
import math
import sys
import time
from fractions import Fraction

import numpy as np

BARRELS = {'Powerball main': (35, 7, 452), 'Powerball ball': (20, 1, 452), 'Oz Lotto main': (47, 7, 239)}
MINIMUM = 104
SPAN = 12                                   # RECENT: the 12 draws before the last
MEMORIES = {'memory 1': 0.0, 'memory 13': 12 / 13, 'full memory': 1.0}
RULES = ('LAST', 'RECENT', 'LONG')


class MethodFailed(Exception):
    pass


# ------------------------------------------------------------------------------------------------ route 1
# Plain Python, carried draw to draw: rolling counts, whole-number centring, the fortune by its recursion.
def scaled(raw, n, k):
    """One rule's values at one origin, centred and scaled to unit fair variance: (n r - R) / sqrt(k (n-k) Q /
    (n (n-1))), R the sum of the raw values and Q the sum of the squares of n r - R; all nought where Q = 0."""
    total = sum(raw)
    centred = [n * r - total for r in raw]
    square = sum(d * d for d in centred)
    if square == 0:
        return [0.0] * n
    size = math.sqrt(k * (n - k) * square / (n * (n - 1)))
    return [d / size for d in centred]


def route1(draws, n, k, lam):
    """Scores at the target (list of n floats) and (G, V, fortunes at the target, feature at the target)."""
    T = len(draws)
    c = k * (n - k) / (n * (n - 1))
    recent = [0] * n
    long_ = [0] * n
    fortunes = [0.0, 0.0, 0.0]
    G = V = 0.0
    feature = [0.0] * n
    for t in range(T + 1):                  # origin t forecasts draws[t] from draws[0 .. t-1]; t = T is the target
        last = [0] * n
        if t >= 1:
            for j in draws[t - 1]:
                last[j] = 1
        rules = [scaled(last, n, k), scaled(recent, n, k), scaled(long_, n, k)]
        feature = [fortunes[0] * rules[0][j] + fortunes[1] * rules[1][j] + fortunes[2] * rules[2][j]
                   for j in range(n)]
        if t == T:
            break
        successes = [sum(rule[j] for j in draws[t]) for rule in rules]
        G += fortunes[0] * successes[0] + fortunes[1] * successes[1] + fortunes[2] * successes[2]
        V += c * sum(x * x for x in feature)
        fortunes = [lam * fortunes[m] + successes[m] for m in range(3)]
        if t >= 1:                          # the old last draw joins RECENT; the draw SPAN before it moves to LONG
            for j in draws[t - 1]:
                recent[j] += 1
            if t - 1 - SPAN >= 0:
                for j in draws[t - 1 - SPAN]:
                    recent[j] -= 1
                    long_[j] += 1
    if V == 0.0:
        raise MethodFailed('no earlier origin had a feature that was not nought: no strength can be fitted')
    kappa = G / V
    return [kappa * x + 0.0 for x in feature], (G, V, fortunes, feature)


# ------------------------------------------------------------------------------------------------ route 2
# numpy, from the definition at every origin: cumulative incidence, each rule recounted from it, the fortune as its
# explicit discounted sum (a matrix of discounts), G as the quadratic form of the successes in that matrix, V from
# the rules' cross-products; and, where lambda is not nought, the reviewer's identity (G from squares only) must
# agree.
def rule_tables(draws, n, k, panel='spans'):
    """S[m][t] = rule m's scaled values at origin t (t = 0 .. T), from the cumulative incidence."""
    T = len(draws)
    X = np.zeros((T, n))
    for t, draw in enumerate(draws):
        X[t, draw] = 1.0
    C = np.vstack([np.zeros((1, n)), np.cumsum(X, axis=0)])        # C[t] = counts over draws[0 .. t-1]
    c = k * (n - k) / (n * (n - 1))
    raws = []
    if panel == 'spans':
        last = np.vstack([np.zeros((1, n)), X])                    # last[t] = X[t-1]
        cut = np.maximum(np.arange(T + 1) - 1 - SPAN, 0)           # draws[0 .. cut-1] are LONG's
        upto = np.maximum(np.arange(T + 1) - 1, 0)                 # draws[0 .. t-2] are RECENT's and LONG's
        raws = [last, C[upto] - C[cut], C[cut]]
    else:                                                          # turn 1's four overlapping rules (comparison only)
        last = np.vstack([np.zeros((1, n)), X])
        w13 = C - C[np.maximum(np.arange(T + 1) - 13, 0)]
        age = np.zeros((T + 1, n))
        seen = np.full(n, -1)
        for t in range(T + 1):
            age[t] = np.where(seen >= 0, t - seen, t + 1)          # draws since last seen; never seen: t + 1
            if t < T:
                seen[draws[t]] = t
        raws = [-age, w13, C, last]
    tables = []
    for raw in raws:
        centred = raw - raw.mean(axis=1, keepdims=True)
        centred[raw.max(axis=1) == raw.min(axis=1)] = 0.0
        size = np.sqrt(c * (centred ** 2).sum(axis=1, keepdims=True))
        tables.append(np.divide(centred, size, out=np.zeros_like(centred), where=size > 0))
    return X, tables


def route2(draws, n, k, lam):
    T = len(draws)
    c = k * (n - k) / (n * (n - 1))
    X, S = rule_tables(draws, n, k)
    successes = np.array([(table[:T] * X).sum(axis=1) for table in S])              # successes[m][t]
    lags = np.arange(T + 1)[:, None] - 1 - np.arange(T)[None, :]                    # lags[t][u] = t - 1 - u
    discounts = np.where(lags >= 0, float(lam) ** np.maximum(lags, 0), 0.0)         # (T + 1, T); 0 ** 0 is 1
    fortunes = successes @ discounts.T                                              # fortunes[m][t], t = 0 .. T
    G = float(sum(successes[m] @ (discounts[:T] @ successes[m]) for m in range(3)))
    if lam > 0:                 # the reviewer's identity: 2 lam L_t a_t = L_(t+1)^2 - lam^2 L_t^2 - a_t^2, summed
        squares = ((fortunes[:, T] ** 2).sum() + (1 - lam * lam) * (fortunes[:, 1:T] ** 2).sum()
                   - (successes ** 2).sum()) / (2 * lam)
        if abs(squares - G) > 1e-9 * max((successes ** 2).sum(), 1.0):
            raise MethodFailed('the identity of the squares failed: a broken calculation')
    V = 0.0
    for t in range(T):                                                              # V from the cross-products
        gram = np.array([[S[a][t] @ S[b][t] for b in range(3)] for a in range(3)])
        V += c * float(fortunes[:, t] @ gram @ fortunes[:, t])
    if not V > 0.0:
        raise MethodFailed('no earlier origin had a feature that was not nought (second route)')
    target = sum(fortunes[m, T] * S[m][T] for m in range(3))
    strength = G / V
    return [float(strength * x) + 0.0 for x in target], (float(G), V, fortunes[:, T].tolist(), target.tolist())


# ------------------------------------------------------------------------------------------------ the direct variant
def route1_direct(draws, n, k):
    """FORTUNES_DIRECT_V1, route 1 (plain Python, carried draw to draw): each rule weighted by its mean success over
    the earlier origins at which it spoke; the score is that feature as it stands."""
    T = len(draws)
    recent = [0] * n
    long_ = [0] * n
    totals = [0.0, 0.0, 0.0]
    spoke = [0, 0, 0]
    feature = [0.0] * n
    for t in range(T + 1):
        last = [0] * n
        if t >= 1:
            for j in draws[t - 1]:
                last[j] = 1
        rules = [scaled(last, n, k), scaled(recent, n, k), scaled(long_, n, k)]
        weights = [totals[m] / spoke[m] if spoke[m] else 0.0 for m in range(3)]
        feature = [weights[0] * rules[0][j] + weights[1] * rules[1][j] + weights[2] * rules[2][j] for j in range(n)]
        if t == T:
            break
        for m in range(3):
            if any(rules[m]):                                 # a silent rule is not counted and adds nothing
                totals[m] += sum(rules[m][j] for j in draws[t])
                spoke[m] += 1
        if t >= 1:
            for j in draws[t - 1]:
                recent[j] += 1
            if t - 1 - SPAN >= 0:
                for j in draws[t - 1 - SPAN]:
                    recent[j] -= 1
                    long_[j] += 1
    if not any(spoke):
        raise MethodFailed('no rule spoke at any earlier origin: no weight can be fitted')
    return [x + 0.0 for x in feature], (totals, spoke)


def route2_direct(draws, n, k):
    """FORTUNES_DIRECT_V1, route 2 (numpy, from the definition): the rules from the cumulative incidence, each
    rule's mean success over its speaking origins from whole-table sums, its own final arithmetic."""
    T = len(draws)
    X, S = rule_tables(draws, n, k)
    means = []
    for table in S:
        speaking = np.abs(table[:T]).sum(axis=1) > 0
        count = int(speaking.sum())
        means.append(float((table[:T] * X).sum()) / count if count else 0.0)
    if not any(np.abs(table[:T]).sum() > 0 for table in S):
        raise MethodFailed('no rule spoke at any earlier origin (second route)')
    target = means[0] * S[0][T] + means[1] * S[1][T] + means[2] * S[2][T]
    return [float(x) + 0.0 for x in target], means


# ------------------------------------------------------------------------------------------------ helpers
def fair(rng, n, k, T):
    return [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(T)]


def esp_suffix(w, k):
    n = len(w)
    S = np.zeros((n + 1, k + 1))
    S[:, 0] = 1.0
    for i in range(n - 1, -1, -1):
        S[i, 1:] = S[i + 1, 1:] + w[i] * S[i + 1, :-1]
    return S


def law_draw(rng, w, k):
    """One set drawn EXACTLY from P(S) proportional to the product of its members' weights."""
    S = esp_suffix(w, k)
    out, m = [], k
    for i in range(len(w)):
        if m == 0:
            break
        if rng.random() < w[i] * S[i + 1, m - 1] / S[i, m]:
            out.append(i)
            m -= 1
    return out


def law_chances(w, k):
    total = esp_suffix(w, k)[0, k]
    return np.array([w[j] * esp_suffix(np.delete(w, j), k - 1)[0, k - 1] / total for j in range(len(w))])


def planted(rng, n, k, T, kind, strength):
    """A world whose every draw is drawn exactly from a product-weight law. Returns (draws, mean share of chance
    moved: the standard deviation across numbers of the true chance relative to fair, sampled every 25 draws)."""
    draws = [fair(rng, n, k, 1)[0]]
    hot = np.zeros(n)
    hot[rng.permutation(n)[:max(n // 5, 1)]] = 1.0
    regime = 1.0
    moved = []
    while len(draws) < T:
        t = len(draws)
        x1 = np.zeros(n)
        x1[draws[-1]] = 1.0
        recent = np.zeros(n)
        for draw in draws[-13:]:
            recent[draw] += 1.0
        recent = (recent - recent.mean()) / max(recent.std(), 1e-12)
        epoch26 = 1.0 if (t // 26) % 2 == 0 else -1.0
        if kind == 'fair':
            f = np.zeros(n)
        elif kind == 'hot numbers, fixed':
            f = hot
        elif kind == 'hot numbers, a new set every 52 draws':
            if t % 52 == 0:
                hot = np.zeros(n)
                hot[rng.permutation(n)[:max(n // 5, 1)]] = 1.0
            f = hot
        elif kind == 'repeat the last draw, always':
            f = x1
        elif kind == 'repeat, then avoid, the last draw: turns of 26':
            f = epoch26 * x1
        elif kind == 'repeat, then avoid, the last draw: turn about each draw':
            f = (1.0 if t % 2 == 0 else -1.0) * x1
        elif kind == 'repeat or avoid the last draw: random turns (mean 20 draws)':
            if rng.random() < 0.05:
                regime = -regime
            f = regime * x1
        elif kind == 'follow, then shun, the recently drawn: turns of 26':
            f = epoch26 * recent
        w = np.exp(strength * f)
        if t % 25 == 0 and t >= MINIMUM:
            moved.append(np.std(law_chances(w, k) / (k / n) - 1))
        draws.append(law_draw(rng, w, k))
    return draws, float(np.mean(moved)) if moved else 0.0


def walk(draws, n, k, lam, rng, panel='spans', deviation=False, first=MINIMUM, direct=False):
    """A walk-forward over one history, vectorised (the definition, as route 2). Returns (hits a draw of the top
    list, of the worst list, z = G / sqrt(V) at the end, the share of scored origins with kappa above nought).
    Lists: the best and worst k numbers by kappa f, ties broken fairly at random; unrounded scores.
    panel='turn1' and deviation=True (each success less the rule's own running mean before it) are for the design
    comparisons only. direct=True is the first-order comparator (scratch only): the feature is each rule weighted by
    its mean success over the earlier origins at which it spoke, used as it stands, with no strength fitted on top
    (lam is not used); the z returned is then its own gain over the root of its own fair variance."""
    T = len(draws)
    c = k * (n - k) / (n * (n - 1))
    X, S = rule_tables(draws, n, k, panel)
    rules = len(S)
    successes = np.array([(table[:T] * X).sum(axis=1) for table in S])
    fortunes = np.zeros((rules, T + 1))
    running = np.zeros(rules)
    for t in range(T):
        step = successes[:, t] - (running / t if deviation and t > 0 else 0.0)
        fortunes[:, t + 1] = lam * fortunes[:, t] + step
        running += successes[:, t]
    if direct:
        spoke = np.array([(table[:T] != 0).any(axis=1) for table in S], dtype=float)
        totals = np.concatenate([np.zeros((rules, 1)), np.cumsum(successes, axis=1)], axis=1)
        counts = np.concatenate([np.zeros((rules, 1)), np.cumsum(spoke, axis=1)], axis=1)
        fortunes = np.divide(totals, counts, out=np.zeros_like(totals), where=counts > 0)
    feature = sum(fortunes[m][:, None] * S[m] for m in range(rules))               # (T + 1, n)
    gains = (feature[:T] * X).sum(axis=1)
    spreads = c * (feature[:T] ** 2).sum(axis=1)
    G = np.concatenate([[0.0], np.cumsum(gains)])                                   # G[t]: origins before t
    V = np.concatenate([[0.0], np.cumsum(spreads)])
    top = worst = scored = positive = 0
    for t in range(first, T):
        if V[t] <= 0.0:
            continue
        key = feature[t] if direct else (G[t] / V[t]) * feature[t]
        order = np.lexsort((rng.random(n), -key))
        target = X[t]
        top += target[order[:k]].sum()
        worst += target[order[-k:]].sum()
        scored += 1
        positive += G[t] > 0
    z = G[T] / math.sqrt(V[T]) if V[T] > 0 else 0.0
    return top / max(scored, 1), worst / max(scored, 1), z, positive / max(scored, 1)


# ------------------------------------------------------------------------------------------------ sections
def run_answers():
    print('KNOWN ANSWERS')
    draws = [[0], [0], [0], [1]]
    print('  A. five numbers, one a draw, draws 0 0 0 1 (a rule that marks one number scores it 2 and the others -1/2)')
    for name, lam, exact in (('full memory', 1.0, Fraction(1)), ('memory 13', 12 / 13, Fraction(12, 13)),
                             ('memory 1', 0.0, Fraction(0))):
        one = exact * (2 * exact + 2) - Fraction(1, 2)                  # LAST's fortune at the target
        two = 2 * exact - Fraction(1, 2)                                # RECENT's
        G = 2 - exact
        V = 4 + (2 * exact + 4) ** 2
        feature = [-one / 2 + 2 * two, 2 * one - two / 2] + [-(one + two) / 2] * 3
        wanted = [G / V * x for x in feature]
        s1, (G1, V1, L1, _) = route1(draws, 5, 1, lam)
        s2, (G2, V2, L2, _) = route2(draws, 5, 1, lam)
        worst = max(max(abs(a - float(w)), abs(b - float(w))) for a, b, w in zip(s1, s2, wanted))
        print(f'     {name}: by hand: fortunes LAST {one}, RECENT {two}; G = {G}, V = {V}; scores '
              f'{[str(w) for w in wanted]}; both routes within {worst:.1e} of them (route 1 G {G1:.12g}, V {V1:.12g})')
    d1, _ = route1_direct(draws, 5, 1)
    d2, _ = route2_direct(draws, 5, 1)
    wanted = [Fraction(11, 12), Fraction(47, 24)] + [Fraction(-23, 24)] * 3
    print(f'     the direct variant: by hand: mean successes LAST 7/6, RECENT 3/4; scores {[str(w) for w in wanted]}; '
          f'both routes within {max(max(abs(a - float(w)), abs(b - float(w))) for a, b, w in zip(d1, d2, wanted)):.1e}')
    # B. unit fair variance: every active rule's success over every possible next draw has mean 0 and variance 1
    rng = np.random.default_rng(5601)
    worst_mean = worst_var = 0.0
    checked = 0
    for n, k in ((6, 2), (7, 3), (9, 1)):
        history = fair(rng, n, k, 30)
        _, S = rule_tables(history, n, k)
        for t in (2, 5, 14, 20, 30):
            for m in range(3):
                values = [S[m][t][list(draw)].sum() for draw in itertools.combinations(range(n), k)]
                if not S[m][t].any():
                    continue
                worst_mean = max(worst_mean, abs(np.mean(values)))
                worst_var = max(worst_var, abs(np.mean(np.square(values)) - 1))
                checked += 1
    print(f'  B. every possible next draw enumerated ({checked} active rule-origins in toy barrels): the success has '
          f'mean 0 within {worst_mean:.1e} and variance 1 within {worst_var:.1e}')
    # C. the same draw every time
    same = [[1, 2, 3, 4, 5, 6, 7]] * 110
    s1, (G, V, L, _) = route1(same, 35, 7, 12 / 13)
    best = sorted(sorted(range(35), key=lambda j: -s1[j])[:7])
    print(f'  C. 110 identical draws of seven from 35 (memory 13): G = {G:.6g} (above nought: follow); fortunes '
          f'{[round(x, 3) for x in L]}; the seven best-scored numbers are {best}')
    # D. two balls taking turns
    for length in (110, 111):
        alt = [[t % 2] for t in range(length)]
        s1, (G, V, L, _) = route1(alt, 20, 1, 12 / 13)
        s2, _ = route2(alt, 20, 1, 12 / 13)
        top = max(s1)
        print(f'  D. {length} draws alternating between balls 0 and 1 (memory 13): G = {G:.6g}; fortunes '
              f'{[round(x, 3) for x in L]}; the last ball was {alt[-1][0]}; uniquely best-scored: '
              f'{[j for j in range(20) if s1[j] == top]}; routes within '
              f'{max(abs(a - b) for a, b in zip(s1, s2)) / top:.1e}')
    # E. the reviewer's toy of its identity (R-040 turn 2, C3.3)
    a, lam = (0.5, -1.0, 2.0, 0.0, -0.3), 0.9
    L, direct, squares = 0.0, 0.0, 0.0
    for x in a:
        direct += L * x
        after = lam * L + x
        squares += after * after - lam * lam * L * L - x * x
        L = after
    print(f'  E. the reviewer\'s toy (successes {a}, lambda {lam}): sum of L a = {direct!r}; by squares only '
          f'{squares / (2 * lam)!r}')
    # G. the reviewer's toy (E56-B01): the full memory's fitted sign turns its running totals' direction round
    toy = [[0], [0], [1], [0]]
    s1, (G, V, L, f) = route1(toy, 5, 1, 1.0)
    s2, _ = route2(toy, 5, 1, 1.0)
    X, S = rule_tables(toy, 5, 1)
    means = []
    for m in range(3):
        spoke = [t for t in range(4) if S[m][t].any()]
        means.append(sum(float(S[m][t][toy[t]].sum()) for t in spoke) / len(spoke) if spoke else 0.0)
    h = sum(means[m] * S[m][4] for m in range(3))
    as_fraction = lambda x: str(Fraction(float(x)).limit_denominator(1000))
    print(f'  G. the reviewer\'s toy (five numbers, one a draw, draws 0 0 1 0, full memory): running totals '
          f'{[as_fraction(x) for x in L]}; G = {as_fraction(G)}, V = {as_fraction(V)}; feature '
          f'{[as_fraction(x) for x in f]}; scores {[as_fraction(x) for x in s1]} (routes within '
          f'{max(abs(a - b) for a, b in zip(s1, s2)):.1e}): number 0 is uniquely WORST; the direct first-order '
          f'comparator: mean successes {[as_fraction(x) for x in means]}, feature {[as_fraction(x) for x in h]}: '
          f'number 0 is BEST')
    d1, _ = route1_direct(toy, 5, 1)
    d2, _ = route2_direct(toy, 5, 1)
    wanted = [Fraction(95, 48), Fraction(5, 24)] + [Fraction(-35, 48)] * 3
    print(f'     the direct variant\'s two routes on the same toy: within '
          f'{max(max(abs(a - float(w)), abs(b - float(w))) for a, b, w in zip(d1, d2, wanted)):.1e} of '
          f'{[str(w) for w in wanted]}')
    # F. too little to fit; rules with nothing to say
    for history in ([[0], [1]], [[0, 1], [2, 3]]):
        try:
            route1(history, 5, len(history[0]), 1.0)
            print('  F. two draws: NOT refused')
        except MethodFailed as error:
            print(f'  F. two draws {history}: refused: {error}')
    _, S = rule_tables(fair(rng, 35, 7, 20), 35, 7)
    print(f'  F. which rules have something to say at the first origins (35 numbers, seven a draw): LAST from origin '
          f'{min(t for t in range(21) if S[0][t].any()) + 1}, RECENT from origin '
          f'{min(t for t in range(21) if S[1][t].any()) + 1}, LONG from origin '
          f'{min(t for t in range(21) if S[2][t].any()) + 1} (origin t forecasts draw t)')


def run_routes():
    print('THE TWO ROUTES (invented fair histories; lengths 104 to full; every variant)')
    rng = np.random.default_rng(5602)
    for label, (n, k, T) in BARRELS.items():
        worst = worst_sums = 0.0
        runs = 0
        for length in (MINIMUM, 150, 200, T):
            if length > T:
                continue
            for _ in range(2):
                history = fair(rng, n, k, length)
                for lam in MEMORIES.values():
                    s1, (G1, V1, L1, f1) = route1(history, n, k, lam)
                    s2, (G2, V2, L2, f2) = route2(history, n, k, lam)
                    largest = max(abs(x) for x in s1)
                    worst = max(worst, max(abs(a - b) for a, b in zip(s1, s2)) / largest)
                    worst_sums = max(worst_sums, abs(G1 - G2) / max(abs(G1), 1e-300), abs(V1 - V2) / V1)
                    runs += 1
        ties = 0
        s1, _ = route1(fair(rng, n, k, T), n, k, 12 / 13)
        ties = n - len(set(s1))
        print(f'  {label}: {runs} runs: the routes\' scores differ by at most {worst:.1e} of the largest score; their G '
              f'and V by at most {worst_sums:.1e} (relative); in one full-length forecast {ties} of {n} numbers '
              f'shared a score with another')
    history = fair(rng, 35, 7, 130)
    drift = 0.0
    for end in range(3, 131):
        s1, (G1, V1, _, _) = route1(history[:end], 35, 7, 12 / 13)
        s2, (G2, V2, _, _) = route2(history[:end], 35, 7, 12 / 13)
        drift = max(drift, max(abs(a - b) for a, b in zip(s1, s2)), abs(G1 - G2), abs(V1 - V2) / V1)
    print(f'  every prefix of 3 to 130 draws of one history (memory 13): scores, G and V agree within {drift:.1e} '
          f'(absolute for scores and G, relative for V)')


def run_fair():
    print('FAIR DRAWS (200 invented histories a barrel; hits a draw of the top and worst lists; z = G / sqrt(V))')
    rng = np.random.default_rng(5603)
    for label, (n, k, T) in BARRELS.items():
        rows = {name: [] for name in MEMORIES}
        for _ in range(200):
            history = fair(rng, n, k, T)
            for name, lam in MEMORIES.items():
                rows[name].append(walk(history, n, k, lam, rng))
        for name in MEMORIES:
            r = np.array(rows[name])
            se = r[:, 0].std() / math.sqrt(len(r))
            print(f'  {label}, {name}: top {r[:, 0].mean():.4f}, worst {r[:, 1].mean():.4f} (chance {k * k / n:.4f}; '
                  f'standard error {se:.4f}); z mean {r[:, 2].mean():+.2f}, sd {r[:, 2].std():.2f}; strength above '
                  f'nought in {100 * r[:, 3].mean():.0f}% of scored origins')
    # one row above stood two standard errors high (Oz Lotto, memory 1): the same again with 1500 histories
    rng = np.random.default_rng(5611)
    for label in ('Oz Lotto main', 'Powerball main'):
        n, k, T = BARRELS[label]
        r = np.array([walk(fair(rng, n, k, T), n, k, 0.0, rng) for _ in range(1500)])
        print(f'  {label}, memory 1, 1500 histories: top {r[:, 0].mean():.4f}, worst {r[:, 1].mean():.4f} (chance '
              f'{k * k / n:.4f}; standard error {r[:, 0].std() / math.sqrt(len(r)):.4f}); z mean {r[:, 2].mean():+.3f}, '
              f'sd {r[:, 2].std():.2f}')


def run_panel():
    print('THE PANEL (design comparisons; Powerball main sizes)')
    rng = np.random.default_rng(5604)
    n, k, T = BARRELS['Powerball main']
    for panel, names in (('spans', RULES), ('turn1', ('minus age', 'last 13', 'all', 'last draw'))):
        sums = np.zeros((len(names), len(names)))
        early = np.zeros((len(names), len(names)))
        count = 0
        for _ in range(40):
            history = fair(rng, n, k, T)
            _, S = rule_tables(history, n, k, panel)
            c = k * (n - k) / (n * (n - 1))
            for t in range(MINIMUM, T + 1, 10):
                sums += np.array([[abs(c * (S[a][t] @ S[b][t])) for b in range(len(names))]
                                  for a in range(len(names))])
                count += 1
            early += np.array([[abs(c * (S[a][8] @ S[b][8])) for b in range(len(names))] for a in range(len(names))])
        pairs = ', '.join(f'{names[a]} with {names[b]} {sums[a, b] / count:.2f}'
                          for a in range(len(names)) for b in range(a + 1, len(names)))
        first = ', '.join(f'{names[a]} with {names[b]} {early[a, b] / 40:.2f}'
                          for a in range(len(names)) for b in range(a + 1, len(names)))
        print(f'  panel {panel}: mean size of the correlation between two rules\' values across the numbers, origins '
              f'104 on: {pairs}')
        print(f'     the same at the ninth origin: {first}')
    for kind, strength in (('fair', 0.0), ('repeat, then avoid, the last draw: turns of 26', 0.5),
                           ('follow, then shun, the recently drawn: turns of 26', 0.12),
                           ('hot numbers, fixed', 0.3)):
        rows = {'spans': [], 'turn1': [], 'spans, each success less its own running mean': []}
        for _ in range(40):
            history, _ = planted(rng, n, k, T, kind, strength)
            rows['spans'].append(walk(history, n, k, 12 / 13, rng))
            rows['turn1'].append(walk(history, n, k, 12 / 13, rng, panel='turn1'))
            rows['spans, each success less its own running mean'].append(
                walk(history, n, k, 12 / 13, rng, deviation=True))
        said = '; '.join(f'{name}: top {np.mean([r[0] for r in rs]):.3f}, z {np.mean([r[2] for r in rs]):+.2f}'
                         for name, rs in rows.items())
        print(f'  memory 13 in the world "{kind}" (strength {strength}): {said}')


def run_memory():
    print('THE MEMORY (design comparison; Powerball main sizes; 40 histories a world; top / worst hits, z, share of '
          'origins with the strength above nought)')
    rng = np.random.default_rng(5610)
    n, k, T = BARRELS['Powerball main']
    memories = {'1': 0.0, '2': 0.5, '4': 0.75, '13': 12 / 13, '26': 25 / 26, '52': 51 / 52, 'full': 1.0}
    for kind, strength in (('fair', 0.0), ('repeat, then avoid, the last draw: turn about each draw', 0.5),
                           ('repeat, then avoid, the last draw: turns of 26', 0.5),
                           ('repeat or avoid the last draw: random turns (mean 20 draws)', 0.5),
                           ('hot numbers, fixed', 0.3), ('repeat the last draw, always', 0.3)):
        rows = {name: [] for name in memories}
        for _ in range(40):
            history, _ = planted(rng, n, k, T, kind, strength)
            for name, lam in memories.items():
                rows[name].append(walk(history, n, k, lam, rng))
        print(f'  "{kind}" (weight e^{strength}):')
        print('     ' + '; '.join(f'memory {name}: {np.mean([r[0] for r in rs]):.3f} / {np.mean([r[1] for r in rs]):.3f}, '
                                  f'z {np.mean([r[2] for r in rs]):+.1f}, {100 * np.mean([r[3] for r in rs]):.0f}%'
                                  for name, rs in rows.items()))


WORLDS = (('hot numbers, fixed', (0.15, 0.3)),
          ('hot numbers, a new set every 52 draws', (0.3, 0.6)),
          ('repeat the last draw, always', (0.15, 0.3)),
          ('repeat, then avoid, the last draw: turns of 26', (0.25, 0.5)),
          ('repeat or avoid the last draw: random turns (mean 20 draws)', (0.25, 0.5)),
          ('repeat, then avoid, the last draw: turn about each draw', (0.25, 0.5)),
          ('follow, then shun, the recently drawn: turns of 26', (0.06, 0.12)))


def run_worlds(which):
    print(f'INVENTED WORLDS, {which} (40 histories a row; top / worst hits a draw; z; share of origins with the '
          f'strength above nought)')
    rng = np.random.default_rng(5605 + list(BARRELS).index(which))
    n, k, T = BARRELS[which]
    scale = 2.8 if k == 1 else 1.0                       # the one-ball barrel is given stronger worlds
    for kind, strengths in WORLDS:
        for strength in strengths:
            rows = {name: [] for name in MEMORIES}
            moved = []
            for _ in range(40):
                history, share = planted(rng, n, k, T, kind, strength * scale)
                moved.append(share)
                for name, lam in MEMORIES.items():
                    rows[name].append(walk(history, n, k, lam, rng))
            said = '; '.join(f'{name}: {np.mean([r[0] for r in rs]):.3f} / {np.mean([r[1] for r in rs]):.3f}, z '
                             f'{np.mean([r[2] for r in rs]):+.1f}, {100 * np.mean([r[3] for r in rs]):.0f}%'
                             for name, rs in rows.items())
            print(f'  {kind}, weight e^{strength * scale:.2f} (chances moved {100 * np.mean(moved):.1f}%; chance '
                  f'{k * k / n:.3f}): {said}')


def run_direct():
    print('THE DIRECT VARIANT BESIDE THE THREE MEMORIES (Powerball main sizes; 40 histories a world; the same '
          'histories for all four; top / worst hits a draw; for the memories also the share of origins with the '
          'strength above nought)')
    rng = np.random.default_rng(5612)
    n, k, T = BARRELS['Powerball main']
    for kind, strength in (('fair', 0.0), ('hot numbers, fixed', 0.3), ('repeat the last draw, always', 0.3),
                           ('repeat, then avoid, the last draw: turns of 26', 0.5),
                           ('repeat, then avoid, the last draw: turn about each draw', 0.5)):
        rows = {name: [] for name in ('direct',) + tuple(MEMORIES)}
        for _ in range(40):
            history, _ = planted(rng, n, k, T, kind, strength)
            rows['direct'].append(walk(history, n, k, 1.0, rng, direct=True))
            for name, lam in MEMORIES.items():
                rows[name].append(walk(history, n, k, lam, rng))
        said = '; '.join(f'{name}: {np.mean([r[0] for r in rs]):.3f} / {np.mean([r[1] for r in rs]):.3f}'
                         + ('' if name == 'direct' else f' ({100 * np.mean([r[3] for r in rs]):.0f}%)')
                         for name, rs in rows.items())
        print(f'  "{kind}" (weight e^{strength}; chance {k * k / n:.3f}): {said}')
    # v0.3: the direct variant's own two routes, and its fair-draw hits in the three barrels
    rng = np.random.default_rng(5613)
    for label, (n, k, T) in BARRELS.items():
        worst = 0.0
        runs = 0
        for length in (MINIMUM, 150, 200, T):
            if length > T:
                continue
            for _ in range(2):
                history = fair(rng, n, k, length)
                d1, _ = route1_direct(history, n, k)
                d2, _ = route2_direct(history, n, k)
                worst = max(worst, max(abs(a - b) for a, b in zip(d1, d2)) / max(abs(x) for x in d1))
                runs += 1
        rows = np.array([walk(fair(rng, n, k, T), n, k, 1.0, rng, direct=True) for _ in range(200)])
        print(f'  the direct variant, {label}: its routes\' scores differ by at most {worst:.1e} of the largest in '
              f'{runs} runs; fair draws (200 histories): top {rows[:, 0].mean():.4f}, worst {rows[:, 1].mean():.4f} '
              f'(chance {k * k / n:.4f}; standard error {rows[:, 0].std() / math.sqrt(len(rows)):.4f})')
    # one row above stood more than two standard errors off (the ball, worst list): the same again, 1500 histories
    rng = np.random.default_rng(5614)
    n, k, T = BARRELS['Powerball ball']
    rows = np.array([walk(fair(rng, n, k, T), n, k, 1.0, rng, direct=True) for _ in range(1500)])
    print(f'  the direct variant, Powerball ball, 1500 histories: top {rows[:, 0].mean():.4f}, worst '
          f'{rows[:, 1].mean():.4f} (chance {k * k / n:.4f}; standard error '
          f'{rows[:, 0].std() / math.sqrt(len(rows)):.4f})')
    for name, history in (('two draws', [[0], [1]]), ('one draw', [[0]])):
        try:
            scores, (_, spoke) = route1_direct(history, 5, 1)
            print(f'  the direct variant, {name}: answered (rules that have spoken: {spoke}); scores {scores}')
        except MethodFailed as error:
            print(f'  the direct variant, {name}: refused: {error}')


def run_cost():
    print('COST (this workspace; one forecast of one barrel at full length)')
    rng = np.random.default_rng(5609)
    for label, (n, k, T) in BARRELS.items():
        history = fair(rng, n, k, T)
        start = time.perf_counter()
        for _ in range(5):
            route1(history, n, k, 12 / 13)
        one = (time.perf_counter() - start) / 5
        start = time.perf_counter()
        for _ in range(5):
            route2(history, n, k, 12 / 13)
        two = (time.perf_counter() - start) / 5
        print(f'  {label}: route 1 {one:.3f} s, route 2 {two:.3f} s')
        start = time.perf_counter()
        for _ in range(5):
            route1_direct(history, n, k)
        one = (time.perf_counter() - start) / 5
        start = time.perf_counter()
        for _ in range(5):
            route2_direct(history, n, k)
        two = (time.perf_counter() - start) / 5
        print(f'  {label}, the direct variant: route 1 {one:.3f} s, route 2 {two:.3f} s')


if __name__ == '__main__':
    chosen = sys.argv[1:] or ['answers', 'routes', 'fair', 'panel', 'memory', 'worlds', 'direct', 'cost']
    for section in chosen:
        if section == 'answers':
            run_answers()
        elif section == 'routes':
            run_routes()
        elif section == 'fair':
            run_fair()
        elif section == 'panel':
            run_panel()
        elif section == 'memory':
            run_memory()
        elif section == 'worlds':
            for barrel in BARRELS:
                run_worlds(barrel)
        elif section in BARRELS or section.replace('_', ' ') in BARRELS:
            run_worlds(section.replace('_', ' '))
        elif section == 'direct':
            run_direct()
        elif section == 'cost':
            run_cost()
