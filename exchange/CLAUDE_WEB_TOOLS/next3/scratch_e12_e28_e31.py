"""Scratch calculation for the specification of E_12, E_28 and E_31 (3 December 2026).

Invented draws only. This is NOT the methods' code: it is the author's working, kept so that every number in the
specification can be made again. It reads no results file and uses nothing but Python's standard library.

    python scratch_e12_e28_e31.py answers      the hand answers of the specification, recomputed
    python scratch_e12_e28_e31.py constants    the summary bands of each real barrel, and the Plackett-Luce split
    python scratch_e12_e28_e31.py worlds 200   section 5's tables (invented worlds; see scratch_worlds.py)
    python scratch_e12_e28_e31.py tried 200    three side questions (the spread; TOP and WORST together)
    python scratch_e12_e28_e31.py routes       the second routes of E_12 and E_28, checked and timed (v0.2)

Arithmetic is exact (whole numbers and fractions) everywhere except the invented worlds' random draws.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import sys

# ------------------------------------------------------------------------------------------------------------
# E_28: Markov transitions of draw summaries
# ------------------------------------------------------------------------------------------------------------
KINDS = ('SUM', 'EDGE', 'ODD')


def weight_of(number, kind, low, high):
    """A number's weight in a summary: itself (SUM), twice its distance from the middle of the barrel (EDGE:
    |2 x number - (low + high)|, a whole number), or 1 if it is odd and 0 if even (ODD)."""
    if kind == 'SUM':
        return number
    if kind == 'EDGE':
        return abs(2 * number - (low + high))
    if kind == 'ODD':
        return number % 2
    raise ValueError(kind)


def value_of(draw, kind, low, high):
    """The summary value of one draw: the total of its numbers' weights. (SPREAD, highest minus lowest, is kept
    here only as a form that was tried and not chosen: section 3.4.)"""
    if kind == 'SPREAD':
        return max(draw) - min(draw)
    return sum(weight_of(number, kind, low, high) for number in draw)


def fair_table_brute(low, high, k, kind):
    """By listing every k-set (small barrels only): {value: [how many k-sets, {number: how many of them hold it}]}."""
    table = {}
    for chosen in combinations(range(low, high + 1), k):
        entry = table.setdefault(value_of(chosen, kind, low, high), [0, {number: 0 for number in range(low, high + 1)}])
        entry[0] += 1
        for number in chosen:
            entry[1][number] += 1
    return table


def fair_table(low, high, k, kind):
    """The same table by counting (any barrel). ways[j][t]: how many j-sets of the barrel's numbers have weights
    totalling t, built number by number; the sets that do not hold a number i by taking i out again
    (without[j][t] = ways[j][t] - without[j - 1][t - weight of i]); those that hold i are the rest."""
    numbers = range(low, high + 1)
    if kind == 'SPREAD':
        return fair_table_brute(low, high, k, kind) if comb(high - low + 1, k) < 10 ** 6 else spread_table(low, high, k)
    weights = {number: weight_of(number, kind, low, high) for number in numbers}
    top = sum(sorted(weights.values())[-k:])
    ways = [[0] * (top + 1) for _ in range(k + 1)]
    ways[0][0] = 1
    for number in numbers:
        w = weights[number]
        for j in range(k, 0, -1):
            row, below = ways[j], ways[j - 1]
            for t in range(top, w - 1, -1):
                row[t] += below[t - w]
    table = {t: [ways[k][t], {}] for t in range(top + 1) if ways[k][t]}
    for number in numbers:
        w = weights[number]
        previous = ways[0][:]
        for j in range(1, k + 1):
            current = [ways[j][t] - (previous[t - w] if t >= w else 0) for t in range(top + 1)]
            previous = current
        for t, entry in table.items():
            entry[1][number] = entry[0] - previous[t]
    return table


def spread_table(low, high, k):
    numbers = range(low, high + 1)
    table = {}
    for a in numbers:
        for b in range(a + k - 1, high + 1):
            inside = b - a - 1
            entry = table.setdefault(b - a, [0, {number: 0 for number in numbers}])
            entry[0] += comb(inside, k - 2)
            for number in numbers:
                entry[1][number] += (comb(inside, k - 2) if number in (a, b)
                                     else comb(inside - 1, k - 3) if a < number < b and k >= 3 else 0)
    return table


def cuts(table, bands=3):
    """The band edges: for j = 1 .. bands - 1 the value v whose cumulative fair count is nearest to j/bands of all
    k-sets (the lower value if two are equally near). A draw's band is how many edges lie strictly below its value."""
    values = sorted(table)
    total = sum(table[value][0] for value in values)
    edges = []
    for j in range(1, bands):
        best, running = None, 0
        for value in values:
            running += table[value][0]
            distance = abs(bands * running - j * total)
            if best is None or distance < best[0]:
                best = (distance, value)
        edges.append(best[1])
    return edges


def band_of(value, edges):
    return sum(1 for edge in edges if value > edge)


def decoder(table, edges, low, high, k):
    """{band: (how many k-sets, {number: the fair chance it is in the draw, given the band})}."""
    bands = {}
    for value, (total, holding) in table.items():
        entry = bands.setdefault(band_of(value, edges), [0, {number: 0 for number in range(low, high + 1)}])
        entry[0] += total
        for number, count in holding.items():
            entry[1][number] += count
    return {band: (total, {number: Fraction(count, total) for number, count in holding.items()})
            for band, (total, holding) in bands.items()}


_TABLES = {}


def e28_scores(draws, low, high, kind, brute=False):
    """E_28 for one barrel: draws oldest first, each a list of numbers. {number: Fraction}."""
    k = len(draws[0])
    key = (low, high, k, kind, brute)
    if key not in _TABLES:
        table = (fair_table_brute if brute else fair_table)(low, high, k, kind)
        edges = cuts(table)
        _TABLES[key] = (edges, decoder(table, edges, low, high, k))
    edges, chances = _TABLES[key]
    states = [band_of(value_of(draw, kind, low, high), edges) for draw in draws]
    count = len(states)
    pairs = count - 1                                           # N: positions 1 .. T - 1 with their successors
    now = states[-1]
    seen = sum(1 for s in range(pairs) if states[s] == now)     # N_a
    scores = {number: Fraction(0) for number in range(low, high + 1)}
    if seen == 0:
        return scores
    for band, (total, chance) in chances.items():
        after = sum(1 for s in range(pairs) if states[s] == now and states[s + 1] == band)      # N_ac
        base = sum(1 for s in range(pairs) if states[s + 1] == band)                            # B_c
        excess = Fraction(after, seen) - Fraction(base, pairs)
        for number in scores:
            scores[number] += excess * chance[number]
    return scores


# ------------------------------------------------------------------------------------------------------------
# E_31: exit order carried to the next draw
# ------------------------------------------------------------------------------------------------------------
def e31_scores(ordered, low, high, variant):
    """E_31 for one barrel: ordered = the earlier draws, oldest first, each in the order drawn. variant 'PREV' or
    'LAST'. {number: Fraction}."""
    k = len(ordered[0])
    count = len(ordered)
    sets = [frozenset(draw) for draw in ordered]
    seen = [0] * (k + 1)
    hit = [0] * (k + 1)
    place = {}                                                  # number: exit position at its latest appearance
    for s in range(count - 1):                                  # positions 1 .. T - 1 (here 0 .. T - 2)
        if variant == 'PREV':
            place = {}
        for position, number in enumerate(ordered[s], start=1):
            place[number] = position
        for number, position in place.items():
            seen[position] += 1
            hit[position] += number in sets[s + 1]
    if variant == 'PREV':
        place = {}
    for position, number in enumerate(ordered[-1], start=1):
        place[number] = position
    all_seen, all_hit = sum(seen), sum(hit)
    scores = {number: Fraction(0) for number in range(low, high + 1)}
    for number, position in place.items():
        if seen[position]:
            scores[number] = Fraction(hit[position], seen[position]) - Fraction(all_hit, all_seen)
    return scores


def plackett_luce_split(n, k):
    """For one number in one fair draw of k from n: the variance of the Plackett-Luce score (the derivative of the
    log likelihood in that number's log worth, at equal worths), split into the part that depends only on whether
    the number was drawn and the part that depends on when it left. Returns (inclusion part, order part)."""
    cumulative = [sum(Fraction(1, n - j) for j in range(p)) for p in range(1, k + 1)]      # C(p), p = 1 .. k
    mean = sum(cumulative) / k
    inclusion = Fraction(k, n) * (1 - mean) ** 2 + Fraction(n - k, n) * cumulative[-1] ** 2
    order = Fraction(k, n) * sum((c - mean) ** 2 for c in cumulative) / k
    return inclusion, order


# ------------------------------------------------------------------------------------------------------------
# E_12: the shared see-saw (spectral form of hidden regimes)
# ------------------------------------------------------------------------------------------------------------
def e12_scores(draws, low, high, window, power):
    """E_12 for one barrel. {number: Fraction}. Written plainly from the definition (dense vectors)."""
    numbers = list(range(low, high + 1))
    count = len(draws)
    sets = [frozenset(draw) for draw in draws]
    often = {number: sum(1 for held in sets if number in held) for number in numbers}
    # y_s(i) = [i in D_s] - often_i / T, held as whole numbers T [i in D_s] - often_i
    y = [[count * (number in held) - often[number] for number in numbers] for held in sets]
    width = len(numbers)

    def evidence(position):                                     # position s, 0-based: the draws s - L .. s - 1
        return [sum(y[s][i] for s in range(position - window, position)) for i in range(width)]
    library = range(window, count - window)                     # positions W + 1 .. T - W: none of the present window
    pairs = [(evidence(s), y[s]) for s in library]
    vector = evidence(count)
    for _ in range(power):
        fresh = [0] * width
        for g, after in pairs:
            alpha = sum(a * v for a, v in zip(after, vector))
            beta = sum(b * v for b, v in zip(g, vector))
            for i in range(width):
                fresh[i] += g[i] * alpha + after[i] * beta
        vector = fresh
    scale = count ** (2 * power + 1) * len(library) ** power
    return {number: Fraction(vector[i], scale) for i, number in enumerate(numbers)}


def e12_fast(draws, low, high, window, power, keep_last=False):
    """The same by sparse sums (used for the worlds only): returns whole-number scores, unscaled.
    keep_last=True is NOT the specification's rule: it keeps the last W positions in the library (the form that
    was tried and set aside, section 2.4; used by explore_e12_library.py alone)."""
    count = len(draws)
    width = high - low + 1
    members = [[number - low for number in draw] for draw in draws]
    often = [0] * width
    for draw in members:
        for i in draw:
            often[i] += 1
    windows = []                                                # window counts before each position, as dicts
    current = {}
    for s in range(count + 1):
        if s >= window:
            windows.append(dict(current))
        if s < count:
            for i in members[s]:
                current[i] = current.get(i, 0) + 1
        if s >= window and s < count:
            for i in members[s - window]:
                current[i] -= 1
                if not current[i]:
                    del current[i]
    present = windows[-1]
    vector = [count * present.get(i, 0) - window * often[i] for i in range(width)]
    for _ in range(power):
        cv = sum(often[i] * vector[i] for i in range(width))
        sparse = [0] * width
        constant = 0
        for index, s in enumerate(range(window, count if keep_last else count - window)):
            w = windows[index]
            alpha = count * sum(vector[i] for i in members[s]) - cv                         # y_s . v
            beta = count * sum(times * vector[i] for i, times in w.items()) - window * cv   # g_s . v
            for i, times in w.items():
                sparse[i] += times * alpha
            for i in members[s]:
                sparse[i] += beta
            constant += window * alpha + beta
        vector = [count * sparse[i] - often[i] * constant for i in range(width)]
    return vector


# ------------------------------------------------------------------------------------------------------------
# the specification's answers
# ------------------------------------------------------------------------------------------------------------
def show(title, scores):
    print(f'  {title}: ' + ', '.join(f'{number}: {score}' for number, score in sorted(scores.items())))


def answers():
    print('E_28, toy barrel 1..6, two drawn (15 two-sets)')
    for kind in KINDS:
        table = fair_table_brute(1, 6, 2, kind)
        assert table == fair_table(1, 6, 2, kind), kind
        edges = cuts(table)
        chances = decoder(table, edges, 1, 6, 2)
        print(f'  {kind}: fair counts {dict((v, table[v][0]) for v in sorted(table))}; edges {edges}; bands '
              + '; '.join(f'{band}: {total} sets, chances ' + ' '.join(str(chance[number]) for number in range(1, 7))
                          for band, (total, chance) in sorted(chances.items())))
    toy = [[2, 4], [1, 6], [2, 4], [2, 5], [1, 5], [2, 4], [4, 5], [4, 5]]
    wanted = {'SUM': ['-2/7', '-1/6', '2/21', '-1/21', '1/14', '1/3'],
              'EDGE': ['3/140', '-3/140', '0', '0', '-3/140', '3/140'],
              'ODD': ['1/21', '-1/21', '1/21', '-1/21', '1/21', '-1/21']}
    for kind in KINDS:
        scores = e28_scores(toy, 1, 6, kind, brute=True)
        show(f'answer A28 {kind} (8 draws)', scores)
        assert scores == e28_scores(toy, 1, 6, kind), kind
        assert [scores[n] for n in range(1, 7)] == [Fraction(text) for text in wanted[kind]], kind
    never = e28_scores([[1, 2], [1, 3], [1, 2], [5, 6]], 1, 6, 'SUM')
    show('answer B28 (the present band never seen before: all nought)', never)
    assert set(never.values()) == {Fraction(0)}
    ball = e28_scores([[3], [15], [4], [16], [9], [2], [18], [5]], 1, 20, 'SUM')
    show('answer C28 (one of 20, SUM)', ball)
    assert [ball[1], ball[8], ball[14]] == [Fraction(-3, 49), Fraction(-1, 42), Fraction(4, 49)]
    assert set(e28_scores([[3], [15], [4], [16], [9], [2], [18], [5]], 1, 20, kind)[n] for kind in KINDS
               for n in range(1, 21)) != {Fraction(0)}
    print('E_31, toy barrel 1..6, three drawn, in the order drawn')
    ordered = [[1, 2, 3], [3, 4, 1], [5, 1, 6], [1, 5, 2], [2, 3, 1], [4, 2, 5]]
    for variant, wanted in (('PREV', ['0', '-1/3', '0', '4/15', '1/15', '0']),
                            ('LAST', ['-9/175', '-32/275', '-32/275', '41/175', '-9/175', '-9/175'])):
        scores = e31_scores(ordered, 1, 6, variant)
        show(f'answer A31 {variant}', scores)
        assert [scores[n] for n in range(1, 7)] == [Fraction(text) for text in wanted], variant
        assert set(e31_scores([[d[0]] for d in ordered], 1, 6, variant).values()) == {Fraction(0)}     # one drawn
    swapped = [list(draw) for draw in ordered]
    swapped[1] = [1, 4, 3]
    for variant in ('PREV', 'LAST'):
        show(f'answer B31, the order of draw 2 changed to 1, 4, 3: {variant}', e31_scores(swapped, 1, 6, variant))
    block_a, block_b = [1, 2, 3, 4, 5, 6, 7], [1, 8, 9, 10, 11, 12, 13]
    fixture = [block_a if s % 2 == 0 else block_b for s in range(52)]
    prev, last = e31_scores(fixture, 1, 35, 'PREV'), e31_scores(fixture, 1, 35, 'LAST')
    assert prev[1] == Fraction(6, 7) and {prev[n] for n in range(8, 14)} == {Fraction(-1, 7)}
    assert {prev[n] for n in list(range(2, 8)) + list(range(14, 36))} == {Fraction(0)}
    assert last[1] == Fraction(34, 73) and {last[n] for n in range(2, 14)} == {Fraction(-289, 7373)}
    assert {last[n] for n in range(14, 36)} == {Fraction(0)}
    print('  answer C31 (52 draws, 7 of 35, two alternating ordered draws): PREV 1: 6/7, 8..13: -1/7, others 0; '
          'LAST 1: 34/73, 2..13: -289/7373, others 0')
    print('E_12, toy barrel 1..4, two drawn, eight draws')
    toy12 = [[1, 2], [2, 4], [1, 3], [2, 4], [1, 2], [1, 3], [3, 4], [3, 4]]
    wanted12 = {(1, 1): ['1/6', '-1/6', '1/6', '-1/6'], (1, 3): ['7/54', '-1/18', '1/18', '-7/54'],
                (2, 1): ['-1/2', '1/2', '-1/2', '1/2'], (2, 3): ['-3/8', '7/8', '-7/8', '3/8']}
    for (window, power), wanted in wanted12.items():
        scores = e12_scores(toy12, 1, 4, window, power)
        show(f'answer {"A12" if window == 1 else "B12"}, window {window}, power {power}', scores)
        assert [scores[n] for n in range(1, 5)] == [Fraction(text) for text in wanted]
        fast = e12_fast(toy12, 1, 4, window, power)
        scale = len(toy12) ** (2 * power + 1) * (len(toy12) - 2 * window) ** power
        assert [scores[n] for n in range(1, 5)] == [Fraction(v, scale) for v in fast]
    # answer C12: 60 draws of seven of 35, the sets P = 1..7 and Q = 8..14 in the pattern five P, five Q
    p, q = list(range(1, 8)), list(range(8, 15))
    fixture = [p if s % 10 < 5 else q for s in range(60)]
    signs = [1 if s % 10 < 5 else -1 for s in range(60)]
    for window, wanted in ((1, Fraction(-1000188, 24389)), (8, None)):
        scores = e12_scores(fixture, 1, 35, window, 3)
        # the closed form: C = kappa h h', kappa = (1 / (2 N)) x the sum over the library of sign(s) x (the sum of
        # the W signs before s); the evidence is (the sum of the last W signs) h / 2; h . h = 14
        library = range(window, 60 - window)
        kappa = Fraction(sum(signs[s] * sum(signs[s - lag] for lag in range(1, window + 1)) for s in library),
                         2 * len(library))
        closed = kappa ** 3 * 14 ** 2 * 7 * sum(signs[-window:])
        assert {scores[n] for n in p} == {closed} and {scores[n] for n in q} == {-closed}, (window, scores[1], closed)
        assert {scores[n] for n in range(15, 36)} == {Fraction(0)}
        assert wanted is None or closed == wanted
        fast = e12_fast(fixture, 1, 35, window, 3)
        assert [Fraction(v, 60 ** 7 * len(library) ** 3) for v in fast] == [scores[n] for n in range(1, 36)]
        print(f'  answer C12 (60 draws, 7 of 35, five P then five Q), window {window}: kappa {kappa}; 1..7: {closed}; '
              f'8..14: {-closed}; others 0')
    two = [[3] if s % 10 < 5 else [5] for s in range(60)]
    ball = e12_scores(two, 1, 20, 1, 3)
    assert ball[3] == Fraction(9, 29) ** 3 * 2 ** 2 * -1 and ball[5] == -ball[3] and ball[1] == 0
    print(f'  answer C12, the one-number barrel (five 3s then five 5s), window 1: 3: {ball[3]}; 5: {ball[5]}; others 0')


def constants():
    for name, low, high, k in (('Powerball main', 1, 35, 7), ('Powerball barrel', 1, 20, 1), ('Oz Lotto main', 1, 47, 7)):
        print(name)
        for kind in KINDS:
            table = fair_table(low, high, k, kind)
            total = sum(entry[0] for entry in table.values())
            assert total == comb(high - low + 1, k)
            edges = cuts(table)
            chances = decoder(table, edges, low, high, k)
            shares = ', '.join(f'band {band}: {float(Fraction(count, total)):.4f}' for band, (count, _) in sorted(chances.items()))
            print(f'  {kind}: values {min(table)}..{max(table)}; edges {edges}; {shares}')
            for band, (count, chance) in sorted(chances.items()):
                picks = [low, (low + high) // 2, high]
                assert sum(chance.values()) == k
                print(f'      band {band}: chance of ' + ', '.join(f'{p}: {float(chance[p]):.4f}' for p in picks))
    for n, k in ((35, 7), (47, 7)):
        inclusion, order = plackett_luce_split(n, k)
        print(f'Plackett-Luce score, {k} of {n}: inclusion part {float(inclusion):.6f}, order part {float(order):.6f}, '
              f'order share {float(order / (inclusion + order)) * 100:.3f} per cent')
        steps = [sum(Fraction(1, n - j) for j in range(p)) for p in range(1, k + 1)]
        print('    an appearance counts ' + ', '.join(f'{float(1 - c):.4f}' for c in steps)
              + f' by exit position; an absence {-float(steps[-1]):.4f}')


# ------------------------------------------------------------------------------------------------------------
# the second routes of E_12 and E_28 as specified (sections 2.5 and 3.5), timed with nothing kept between calls
# ------------------------------------------------------------------------------------------------------------
def e28_table_by_splits(low, high, k, kind, edges):
    """Route 2: for each number i, k-sets holding i in each band, from prefix tables (numbers below i) and suffix
    tables (numbers above i) joined with cumulative sums by band. Returns {band: (total, {number: count})}."""
    numbers = list(range(low, high + 1))
    w = {i: weight_of(i, kind, low, high) for i in numbers}
    top = sum(sorted(w.values())[-k:])
    def grow(table, weight):
        new = [row[:] for row in table]
        for j in range(k, 0, -1):
            row, below = new[j], table[j - 1]
            for t in range(weight, top + 1):
                row[t] += below[t - weight]
        return new
    empty = [[1] + [0] * top] + [[0] * (top + 1) for _ in range(k)]
    prefix = [empty]
    for i in numbers:
        prefix.append(grow(prefix[-1], w[i]))
    suffix = [empty]
    for i in reversed(numbers):
        suffix.append(grow(suffix[-1], w[i]))
    suffix.reverse()                      # suffix[p]: numbers at index p .. end
    bounds = [(-1, edges[0]), (edges[0], edges[1]), (edges[1], top)]     # band c: edge_c < value <= edge_(c+1)
    counts = {c: {} for c in range(3)}
    for p, i in enumerate(numbers):
        left, right = prefix[p], suffix[p + 1]
        cum = [[0] * (top + 2) for _ in range(k)]
        for j in range(k):
            run = 0
            for t in range(top + 1):
                run += right[j][t]
                cum[j][t + 1] = run          # cum[j][x] = right[j][0 .. x - 1]
        def upto(j, x):
            return cum[j][max(0, min(x, top + 1))] if x > 0 else 0
        for c, (a, b) in enumerate(bounds):
            total = 0
            for j in range(k):
                for t in range(top + 1):
                    lv = left[j][t]
                    if lv:
                        rest = w[i] + t
                        total += lv * (upto(k - 1 - j, b - rest + 1) - upto(k - 1 - j, a - rest + 1))
            counts[c][i] = total
    return {c: (sum(v.values()) // k, v) for c, v in counts.items() if sum(v.values())}


def e12_dense(draws, low, high, window, power):
    n = high - low + 1; T = len(draws)
    often = [0] * n
    for d in draws:
        for x in d: often[x - low] += 1
    y = [[T * (x + low in set(d)) - often[x] for x in range(n)] for d in draws]
    def ev(s): return [sum(y[s - l][i] for l in range(1, window + 1)) for i in range(n)]
    A = [[0] * n for _ in range(n)]
    for s in range(window, T - window):
        g, yy = ev(s), y[s]
        for i in range(n):
            gi = g[i]
            if gi:
                row = A[i]
                for j in range(n): row[j] += gi * yy[j]
    M = [[A[i][j] + A[j][i] for j in range(n)] for i in range(n)]
    MM = [[sum(M[i][l] * M[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
    g = ev(T)
    v = [sum(M[i][j] * g[j] for j in range(n)) for i in range(n)]
    return [sum(MM[i][j] * v[j] for j in range(n)) for i in range(n)]


def routes():
    """Both routes agree; each timed afresh (no table kept between calls), as the specification's cost line says."""
    import random
    import time
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import scratch_worlds as sw
    for low, high, k in ((1, 6, 2), (1, 8, 3), (2, 9, 4), (1, 35, 7), (1, 47, 7), (1, 20, 1)):
        for kind in KINDS:
            table = fair_table(low, high, k, kind)
            edges = cuts(table)
            one = {c: (total, {i: int(chance * total) for i, chance in g.items()})
                   for c, (total, g) in decoder(table, edges, low, high, k).items()}
            assert one == e28_table_by_splits(low, high, k, kind, edges), (low, high, k, kind)
    print('E_28: the two routes agree on six barrels, three summaries each')

    def timed(f, reps=3):
        start = time.perf_counter()
        for _ in range(reps):
            f()
        return (time.perf_counter() - start) / reps * 1000
    for low, high, k in ((1, 35, 7), (1, 47, 7), (1, 20, 1)):
        cells = []
        for kind in KINDS:
            def first():
                table = fair_table(low, high, k, kind)
                return decoder(table, cuts(table), low, high, k)

            def second():
                return e28_table_by_splits(low, high, k, kind, cuts(fair_table(low, high, k, kind)))
            cells.append(f'{kind} {timed(first):.0f} and {timed(second):.0f} ms')
        print(f'E_28 tables, {k} of {high} (route 1 and route 2, each from nothing): ' + '; '.join(cells))
    rng = random.Random(4)
    for n, k, count in ((35, 7, 450), (47, 7, 240), (20, 1, 450)):
        sw.N, sw.K = n, k
        draws = [sorted(sw.race([1.0] * n, rng)) for _ in range(count)]
        for window in (1, 8):
            assert e12_dense(draws, 1, n, window, 3) == e12_fast(draws, 1, n, window, 3)
            print(f'E_12, {k} of {n}, {count} draws, W {window}: route 1 {timed(lambda: e12_fast(draws, 1, n, window, 3)):.0f} ms, '
                  f'route 2 {timed(lambda: e12_dense(draws, 1, n, window, 3)):.0f} ms (the two agree)')


if __name__ == '__main__':
    command = sys.argv[1] if len(sys.argv) > 1 else 'answers'
    if command == 'answers':
        answers()
    elif command == 'constants':
        constants()
    elif command == 'worlds':
        sys.path.insert(0, str(Path(__file__).resolve().parent))      # so that -I (isolated) runs find it
        import scratch_worlds
        numbers = [int(word) for word in sys.argv[2:]]
        scratch_worlds.main(numbers[0] if numbers else 40, numbers[1] if len(numbers) > 1 else 0,
                            numbers[2] if len(numbers) > 2 else None, tuple(numbers[3:6]) if len(numbers) > 5 else None)
    elif command == 'routes':
        routes()
    elif command == 'tried':
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import scratch_worlds
        scratch_worlds.tried(int(sys.argv[2]) if len(sys.argv) > 2 else 200)
    else:
        print(__doc__)
