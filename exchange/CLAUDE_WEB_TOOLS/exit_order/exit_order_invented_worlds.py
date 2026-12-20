# Invented worlds for the exit-order specification, turn 1 (RAT-187 B; 20 December 2026).
# Author's exploratory evidence, not a gate and not a result of the project: it reads no draw and no file; every
# draw is invented here from a fixed seed. It asks one thing: does each form's ranking move toward the next draw's
# numbers in the world built for it, and stay at chance where the installed families E_22 and E_31 move?
# Run: python -I -B exit_order_invented_worlds.py   (numpy; about a minute and a half)
#
# As the ratified E_12/E_28/E_31 specification, section 5, with 1000 worlds of each kind (it had 200): a cell is
# the TOP (and WORST) ticket's mean hits over every tenth target from the 260th draw of 450 (seven of 35), from the
# 140th of 238 (seven of 47). The same worlds serve every column, so no difference here is claimed as significant.
# The standard error printed is clustered by world (a world's targets share most of their history).
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exit_order_forms import cross_scores, e22_lag1_scores, e31_prev_scores, first_out_scores  # noqa: E402

WORLDS = int(os.environ.get("EXIT_ORDER_WORLDS", "1000"))
SEED = 20261220


def line(text=''):
    print(text, flush=True)


# ---- the worlds: each makes the next draw of every world at once, in the order drawn (balls 0 .. n-1) ----

def race(worth, k, rng):
    times = rng.exponential(size=worth.shape) / worth
    return np.argsort(times, axis=1)[:, :k]


def position_worth(prev, n, k, size):
    # worth[w, b] = 1 + size (k+1-2p)/(k-1) for the ball at position p of prev[w]; 1 for the others.
    worth = np.ones((prev.shape[0], n))
    pos_worth = 1 + size * (k + 1 - 2 * np.arange(1, k + 1)) / (k - 1)
    rows = np.repeat(np.arange(prev.shape[0]), k)
    worth[rows, prev.ravel()] = np.tile(pos_worth, prev.shape[0])
    return worth


def make_worlds(kind, n, k, draws, rng):
    w = WORLDS
    out = np.empty((w, draws, k), dtype=np.int64)
    fav = np.array([rng.permutation(n)[:k] for _ in range(w)])            # seven favourites a world
    half = np.array([rng.permutation(n)[:n // 2] for _ in range(w)])      # a favoured half a world
    partner = np.empty((w, n), dtype=np.int64)                            # partner[w, b] = a, never b itself
    for x in range(w):
        while True:
            p = rng.permutation(n)
            if not np.any(p == np.arange(n)):
                break
        partner[x] = p
    rows_fav = np.repeat(np.arange(w), k)
    for t in range(draws):
        prev = out[:, t - 1, :] if t else None
        if kind == 'fair' or (prev is None and kind in ('cross', 'trigger', 'prevexit')):
            out[:, t] = race(np.ones((w, n)), k, rng)
        elif kind.startswith('firstfav'):
            size = {'firstfav16': 0.6, 'firstfav20': 1.0}[kind]
            worth = np.ones((w, n))
            worth[rows_fav, fav.ravel()] = 1 + size
            first = race(worth, 1, rng)[:, 0]
            rest = np.ones((w, n))
            rest[np.arange(w), first] = 0          # excluded: its time is infinite
            with np.errstate(divide='ignore'):
                tail = race(rest, k - 1, rng)
            out[:, t, 0] = first
            out[:, t, 1:] = tail
        elif kind == 'pureorder':
            chosen = race(np.ones((w, n)), k, rng)
            worth = np.array([np.where(np.isin(chosen[x], fav[x]), 3.0, 1.0) for x in range(w)])
            order = np.argsort(rng.exponential(size=(w, k)) / worth, axis=1)
            out[:, t] = np.take_along_axis(chosen, order, axis=1)
        elif kind == 'static':
            worth = np.full((w, n), 0.8)
            worth[np.repeat(np.arange(w), n // 2), half.ravel()] = 1.2
            out[:, t] = race(worth, k, rng)
        elif kind == 'prevexit':
            out[:, t] = race(position_worth(prev, n, k, 0.5), k, rng)
        elif kind in ('cross', 'trigger'):
            # the worth of ball b follows its partner a = partner[b] in the previous draw
            own = position_worth(prev, n, k, 0.5) if kind == 'cross' else None
            if kind == 'trigger':
                inprev = np.zeros((w, n))
                inprev[np.repeat(np.arange(w), k), prev.ravel()] = 1
                worth = 1 + 0.5 * np.take_along_axis(inprev, partner, axis=1)
            else:
                worth = np.take_along_axis(own, partner, axis=1)
            out[:, t] = race(worth, k, rng)
        else:
            raise ValueError(kind)
    return out


# ---- the methods, in floating point for speed (each checked against the exact forms below) ----

def indicators(hist, n):
    t, k = hist.shape
    x = np.zeros((t, n))
    pos = np.zeros((t, n))
    rows = np.repeat(np.arange(t), k)
    x[rows, hist.ravel()] = 1
    pos[rows, hist.ravel()] = np.tile(np.arange(1, k + 1), t)
    return x, pos


def m_frequency(hist, n):
    x, _ = indicators(hist, n)
    return x.sum(0)


def m_first_out(hist, n):
    x, pos = indicators(hist, n)
    k = hist.shape[1]
    return k * (pos == 1).sum(0) - x.sum(0)


def m_cross(hist, n):
    x, pos = indicators(hist, n)
    k = hist.shape[1]
    wgt = np.where(x > 0, 2 * pos - (k + 1), 0.0)
    xl, wl = x[:-1], wgt[:-1]
    m = xl.sum(0)
    tot = wl.sum(0)
    u = (m * wl - tot * xl)                        # nought where the ball was not drawn
    v = (u * u).sum(0)
    g = u.T @ x[1:]
    with np.errstate(divide='ignore', invalid='ignore'):
        link = np.where(v[:, None] > 0, m[:, None] * g / v[:, None], 0.0)
    np.fill_diagonal(link, 0.0)
    return wgt[-1] @ link


def m_e22(hist, n, c=52):
    x, _ = indicators(hist, n)
    t = x.shape[0]
    xl, xs = x[:-1], x[1:]
    base = xs.sum(0)
    occ = xl.sum(0)
    trig = x[-1] > 0
    nn = xl.T @ xs
    excess = (nn * (t - 1) - occ[:, None] * base[None, :]) / ((t - 1) * (occ[:, None] + c))
    np.fill_diagonal(excess, 0.0)
    return excess[trig].sum(0)


def m_e31_prev(hist, n):
    t, k = hist.shape
    x, _ = indicators(hist, n)
    hit = np.array([x[np.arange(1, t), hist[:-1, c]].sum() for c in range(k)])
    rate = hit / (t - 1) - hit.sum() / (k * (t - 1))
    score = np.zeros(n)
    score[hist[-1]] = rate
    return score


METHODS = (('E_29 FIRST_OUT', m_first_out), ('E_30 CROSS', m_cross), ('E_31 PREV', m_e31_prev),
           ('E_22 LAG1', m_e22), ('frequency', m_frequency))
EXACT = {'E_29 FIRST_OUT': first_out_scores, 'E_30 CROSS': cross_scores, 'E_31 PREV': e31_prev_scores,
         'E_22 LAG1': e22_lag1_scores}


def check_against_exact(rng):
    # Each floating-point method against its exact form on invented histories of 60 draws of 7 from 35.
    worst = {name: 0.0 for name in EXACT}
    for _ in range(3):
        hist = np.array([rng.permutation(35)[:7] for _ in range(60)])
        ordered = [[int(b) + 1 for b in d] for d in hist]
        for name, fn in METHODS:
            if name in EXACT:
                exact = EXACT[name](ordered, 1, 35)
                fast = fn(hist, 35)
                worst[name] = max(worst[name], max(abs(float(exact[b + 1]) - fast[b]) for b in range(35)))
    return worst


def tickets(score, n, k, rng):
    perm = rng.permutation(n)                      # the tie order: random, as the engine's hashed tie rule
    ranking = perm[np.argsort(-score[perm], kind='stable')]
    return ranking[:k], ranking[-k:]


KINDS = (('fair', 'Fair'),
         ('firstfav16', 'First-out favourites, 1.6 times'),
         ('firstfav20', 'First-out favourites, 2 times'),
         ('pureorder', 'Pure order bias (sets fair)'),
         ('static', 'Static half, worth 1.2 / 0.8'),
         ('cross', 'Cross-exit (partner), size 0.5'),
         ('trigger', 'Trigger (partner drawn), 1.5'),
         ('prevexit', 'Previous-exit (own), size 0.5'))


def run(n, k, draws, first_target, rng):
    head = f'| World | ' + ' | '.join(name for name, _ in METHODS) + ' |'
    line(head)
    line('|---|' + '---|' * len(METHODS))
    largest_se = 0.0
    result = {}
    for kind, label in KINDS:
        worlds = make_worlds(kind, n, k, draws, rng)
        top = {name: [] for name, _ in METHODS}
        worst = {name: [] for name, _ in METHODS}
        world_means = {(name, side): [] for name, _ in METHODS for side in ('top', 'worst')}
        for x in range(WORLDS):
            mark = len(top[METHODS[0][0]])
            for target in range(first_target, draws + 1, 10):
                hist = worlds[x, :target - 1]
                outcome = set(worlds[x, target - 1].tolist())
                for name, fn in METHODS:
                    t_set, w_set = tickets(fn(hist, n), n, k, rng)
                    top[name].append(len(outcome & set(t_set.tolist())))
                    worst[name].append(len(outcome & set(w_set.tolist())))
            for name, _ in METHODS:
                world_means[name, 'top'].append(np.mean(top[name][mark:]))
                world_means[name, 'worst'].append(np.mean(worst[name][mark:]))
        se = max(np.std(v) / np.sqrt(len(v)) for v in world_means.values())
        largest_se = max(largest_se, se)
        for name, _ in METHODS:
            result[kind, name] = np.mean(top[name])
        cells = [f'{np.mean(top[name]):.3f} / {np.mean(worst[name]):.3f}' for name, _ in METHODS]
        line(f'| {label} | ' + ' | '.join(cells) + ' |')
    count = len(top[METHODS[0][0]])
    line(f'({count} forecasts a cell, {WORLDS} worlds; fair {k * k / n:.3f}; standard error clustered by world:'
         f' at most {largest_se:.3f} in any cell)')
    return result


def z_today(result, n, k, scored):
    # The Z that each world's TOP gain would give over today's scored draws (one fair ticket's sd of matches).
    p = k / n
    sd = np.sqrt(k * p * (1 - p) * (n - k) / (n - 1))
    for kind, name in (('firstfav16', 'E_29 FIRST_OUT'), ('firstfav16', 'frequency'),
                       ('firstfav20', 'E_29 FIRST_OUT'), ('firstfav20', 'frequency'),
                       ('cross', 'E_30 CROSS'), ('trigger', 'E_22 LAG1'), ('prevexit', 'E_31 PREV')):
        gain = result[kind, name] - k * k / n
        line(f'   {kind:10s} {name:15s} TOP gain {gain:+.3f} matches a draw; Z over {scored} scored draws'
             f' {gain * np.sqrt(scored) / sd:+.2f}')


def main():
    rng = np.random.default_rng(SEED)
    line('Check: largest difference between each floating-point method and its exact form (3 histories, 60 draws):')
    for name, diff in check_against_exact(rng).items():
        line(f'   {name:15s} {diff:.2e}')
    line()
    line('Each cell: TOP mean hits / WORST mean hits.')
    line()
    line('Seven of 35, 450 draws:')
    pb = run(35, 7, 450, 260, rng)
    line()
    line('Seven of 47, 238 draws:')
    oz = run(47, 7, 238, 140, rng)
    line()
    line('The size, said plainly: the Z that a world\'s TOP gain would give today, for a method that needs 52')
    line('earlier draws (Powerball draws 1144 to 1596 less 52: 401 scored; Oz Lotto 1474 to 1713 less 52: 188):')
    z_today(pb, 35, 7, 401)
    z_today(oz, 47, 7, 188)


if __name__ == '__main__':
    main()
