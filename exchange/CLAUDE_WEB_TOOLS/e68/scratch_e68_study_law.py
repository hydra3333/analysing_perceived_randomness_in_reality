# Scratch calculation for the E_68 study specification v0.1 (2 December 2026): the declared discrete two-wave law
# on the ring of the numbers, its estimate from the earlier draws, and the evidence in bits, in exact whole-number
# arithmetic; checked against listing every set; and exploratory invented worlds for the specification's table.
# Invented draws only; it reads no file of the project's results. It is not the study's code and decides nothing.
# Run from a_p_r_i_r_DEV:  python -I -B <this file>            (the checks; seconds)
#                          python -I -B <this file> worlds 40 35   and   ... worlds 40 47
#                          (the specification's tables, one barrel a run; needs numpy; about ten minutes in all)
# 'full' is the specified bet; 'half' (half the estimate) was tried and not chosen (specification section 12, R3).
import math, random, sys
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd
sys.path.insert(0, 'src/methods')
from _shared.wave_fit_v1 import COSINE, lowest_step
STEPS, QUARTER, NYQUIST, UNIT2 = 512, 128, 256, 10 ** 12
def ring_place(a, n):
    """Where position a of a ring of n sits on the table's 512 steps: the nearest step to 512 a / n (E_61's rule)."""
    return (2 * STEPS * a + n) // (2 * n) % STEPS
def total(draw, low, high): return sum(j - low for j in draw) % (high - low + 1)
def counts(n, k):
    """N[s]: how many k-sets of a ring of n have total place s (size by total, position by position)."""
    table = [[0] * n for _ in range(k + 1)]; table[0][0] = 1
    for j in range(n):
        for r in range(k, 0, -1):
            below, row = table[r - 1], table[r]
            for s in range(n): row[s] += below[(s - j) % n]
    return table[k]
def mobius(d):
    out, p = 1, 2
    while p * p <= d:
        if d % p == 0:
            d //= p
            if d % p == 0: return 0
            out = -out
        p += 1
    return -out if d > 1 else out
def ramanujan(d, s): return sum(mobius(d // e) * e for e in range(1, d + 1) if d % e == 0 and s % e == 0)
def counts_closed(n, k):
    """The same counts by the closed form: (1/n) sum over d | gcd(n, k) of (-1)^(k + k/d) c_d(s) C(n/d, k/d)."""
    out = []
    for s in range(n):
        value = sum((-1) ** (k + k // d) * ramanujan(d, s) * comb(n // d, k // d) for d in range(1, gcd(n, k) + 1) if gcd(n, k) % d == 0)
        assert value % n == 0; out.append(value // n)
    return out
def candidates(T):
    first = lowest_step(T)
    return [0] + [m for m in range(first, NYQUIST + 1)] + [-m for m in range(first, NYQUIST)]
def search(totals, n, h):
    """The chosen signed step and Z's two parts for crest h: greatest power; ties to the smaller |m|, + before -."""
    T = len(totals); places = [ring_place(h * s % n, n) for s in totals]; best = None
    for m in candidates(T):
        idx = [(places[T - l] + m * l) % STEPS for l in range(1, T + 1)]
        zc = sum(COSINE[x] for x in idx); zs = sum(COSINE[(x - QUARTER) % STEPS] for x in idx)
        new = (zc * zc + zs * zs, m, zc, zs)
        if best is None or new[0] > best[0] or (new[0] == best[0] and (abs(m), m < 0) < (abs(best[1]), best[1] < 0)): best = new
    return best[1], best[2], best[3]
def weights(T, n, zc, zs, bet=(1, 1), cap=(9, 10)):
    """W[a] for ring position a = 0..n-1: floor + cap_n * bet_n * amp(a), all whole numbers above nought."""
    amp = [2 * (zc * COSINE[ring_place(a, n)] + zs * COSINE[(ring_place(a, n) - QUARTER) % STEPS]) for a in range(n)]
    peak = max(abs(a) for a in amp)
    floor = max(cap[0] * bet[1] * T * UNIT2, cap[1] * bet[0] * peak)
    return [floor + cap[0] * bet[0] * a for a in amp]
if __name__ == '__main__' and len(sys.argv) == 1:
    rnd = random.Random(680)
    # 1. The counts: the sum over positions, the closed form and listing every set agree.
    for n in range(2, 14):
        for k in range(1, n):
            listed = [0] * n
            for S in combinations(range(n), k): listed[sum(S) % n] += 1
            assert counts(n, k) == counts_closed(n, k) == listed, (n, k)
    print('counts by positions = closed form = listing every set, every k of every ring of 2 to 13')
    for n in (35, 47):
        N = counts(n, 7); assert N == counts_closed(n, 7) and sum(N) == comb(n, 7)
        print(f'7 of {n}: {sum(N)} sets; a total place holds {min(N)} to {max(N)} sets; the fuller ones: {[s for s in range(n) if N[s] == max(N)] if min(N) != max(N) else "all equal"}')
    # 2. The whole law against listing every set: positive, sums to 1, the cap holds, and the fair mean of the factor is 1.
    for n, k in ((9, 4), (11, 3), (12, 5)):
        N = counts(n, k); hist = [sum(rnd.sample(range(n), k)) % n for _ in range(120)]
        for h in (1, 2, 3):
            for bet in ((1, 1), (1, 2)):
                m, zc, zs = search(hist, n, h); W = weights(len(hist), n, zc, zs, bet)
                Z = sum(N[s] * W[h * s % n] for s in range(n))
                law = {S: F(W[h * sum(S) % n], Z) for S in combinations(range(n), k)}
                assert sum(law.values()) == 1 and min(W) > 0 and 10 * (max(W) - min(W)) <= 9 * (max(W) + min(W))
                assert sum(law[S] * comb(n, k) for S in law) == comb(n, k)
    print('the law by total places = the law by listing every set: positive, sums to 1, capped (3 rings x 3 crests x 2 bets)')
    # 3. Hand answers: one ball on a ring of four going round by one place a draw.
    hist = [(s) % 4 for s in range(1, 105)]            # ends at 0: the target's ball should be at position 1
    for h, want in ((1, 128), (2, 256), (3, -128)):
        m, zc, zs = search(hist, 4, h); print(f'ring of 4, one ball stepping on by one place: crest {h} chooses step {m:+d} (wanted {want:+d}); Z = ({zc}, {zs}); weights {weights(104, 4, zc, zs)}')
    # 4. A planted wave is found: crest 2, step +37, strength 0.8, 300 draws of 7 of 35.
    n, k = 35, 7; hist = []
    while len(hist) < 300:
        s = sum(rnd.sample(range(n), k)) % n; t = len(hist) + 1
        if rnd.random() < (1 + 0.8 * COSINE[(ring_place(2 * s % n, n) - 37 * t - 100) % STEPS] / 10 ** 6) / 1.8: hist.append(s)
    for h in (1, 2, 3):
        m, zc, zs = search(hist, n, h); print(f'planted crest 2 step +37 strength 0.8, 300 draws: crest {h} chooses step {m:+d}, strength {2 * math.hypot(zc, zs) / 300 / 10 ** 6:.3f}')
    # 5. How far a number's own chance moves under the declared law (the sets holding position i, by total place).
    for n in (35, 47):
        k = 7; N = counts(n, k); worst = 0
        def holding(i):
            t = [[0] * n for _ in range(k)]; t[0][0] = 1
            for j in range(n):
                if j == i: continue
                for r in range(k - 1, 0, -1):
                    for u in range(n): t[r][u] += t[r - 1][(u - j) % n]
            return [t[k - 1][(u - i) % n] for u in range(n)]
        Ni = [holding(i) for i in range(n)]
        for trial in range(30):
            T = rnd.choice((104, 238, 450)); hist = [sum(rnd.sample(range(n), k)) % n for _ in range(T)]
            if trial % 3 == 0: hist = [(3 * t) % n for t in range(T)]          # a strong wave: the cap is at work
            for h in (1, 2, 3):
                m, zc, zs = search(hist, n, h); W = weights(T, n, zc, zs); Z = sum(N[u] * W[h * u % n] for u in range(n))
                worst = max(worst, max(abs(F(sum(Ni[i][u] * W[h * u % n] for u in range(n)) * n, Z * k) - 1) for i in range(n)))
        print(f'7 of {n}: under the declared law a number\'s chance is within {float(worst):.1e} of itself of fair (30 histories x 3 crests)')
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'worlds':
    import numpy as np
    worlds = int(sys.argv[2]); C = np.array(COSINE, dtype=np.int64); rnd = random.Random(68)
    only = sys.argv[3] if len(sys.argv) > 3 else None     # '35' or '47' for one barrel only (each has its own stream then)
    def run(n, k, draws, kind, kappa0):
        N = counts(n, k); sets = comb(n, k); out = {b: [] for b in ('full', 'half')}
        for _ in range(worlds):
            h0 = rnd.choice((1, 2, 3)); m0 = 0 if kind == 'static' else rnd.choice([m for m in candidates(draws) if m]); f0 = rnd.randrange(STEPS)
            hist = []
            while len(hist) < draws:
                s = sum(rnd.sample(range(n), k)) % n; t = len(hist) + 1
                if rnd.random() < (1 + kappa0 * COSINE[(ring_place(h0 * s % n, n) - m0 * t - f0) % STEPS] / 10 ** 6) / (1 + kappa0): hist.append(s)
            if kind == 'scrambled': rnd.shuffle(hist)
            wealth = {b: [F(1)] * 3 for b in out}; peak = {b: 0.0 for b in out}; bits = {b: 0.0 for b in out}
            for T in range(104, draws):
                lags = np.arange(1, T + 1, dtype=np.int64); ms = np.array(candidates(T), dtype=np.int64)
                for h in (1, 2, 3):
                    pl = np.array([ring_place(h * s % n, n) for s in hist[:T][::-1]], dtype=np.int64)
                    idx = (pl[None, :] + ms[:, None] * lags[None, :]) % STEPS
                    zc = C[idx].sum(axis=1); zs = C[(idx - QUARTER) % STEPS].sum(axis=1); power = zc * zc + zs * zs
                    pick = min((int(i) for i in np.nonzero(power == power.max())[0]), key=lambda i: (abs(int(ms[i])), int(ms[i]) < 0))
                    for b, bet in (('full', (1, 1)), ('half', (1, 2))):
                        W = weights(T, n, int(zc[pick]), int(zs[pick]), bet)
                        Z = sum(N[s] * W[h * s % n] for s in range(n))
                        wealth[b][h - 1] *= F(W[h * hist[T] % n] * sets, Z)
                for b in out:
                    mix = sum(wealth[b]) / 3; bits[b] = math.log2(mix.numerator) - math.log2(mix.denominator); peak[b] = max(peak[b], bits[b])
            for b in out: out[b].append((bits[b], peak[b]))
        return out
    for n, draws in ((35, 450), (47, 238)):
        if only and str(n) != only: continue
        for kind, kappa0 in (('fair', 0.0), ('wave', 0.3), ('wave', 0.5), ('wave', 1.0), ('static', 0.5), ('scrambled', 0.5)):
            out = run(n, 7, draws, kind, kappa0)
            for b in ('full', 'half'):
                finals = sorted(x[0] for x in out[b]); peaks = [x[1] for x in out[b]]
                print(f'7 of {n}, {draws} draws ({draws - 104} forecasts), {kind} {kappa0}, bet {b}: final bits lowest {finals[0]:.1f} median {finals[len(finals) // 2]:.1f} highest {finals[-1]:.1f}; peak reached 10 bits in {sum(p >= 10 for p in peaks)}, 20 bits in {sum(p >= 20 for p in peaks)} of {worlds}', flush=True)
