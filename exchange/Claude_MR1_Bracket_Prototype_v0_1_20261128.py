"""A prototype of the MR1 bracket (RAT-74 A5.3; the code plan v0.2 section 4, with the reviewer's C01 and C02).

What this file is
    A prototype and a benchmark, kept for the chat that writes slice S2 of the reporting work and for the
    reviewer. It is NOT part of the living system and is replaced by src/reporting/fair_laws.py when S2 is
    written. It shows the method that gave the figures of the code plan: for every track, a lower and an upper
    bound of the two inclusive tails of MR1, the total "bits of surprise" of the prize divisions won, under
    fair draws; and how long that takes.

    The tracks here are INVENTED (drawn from the fair law with a fixed seed), so that this file holds no real
    result. The figures of the code plan (decision log entry 425) came from the same code run on the n and the
    division counts of PROD's 80 Powerball tracks through draw 1593, read from the league table the owner
    attached to the chat: grid 0.0001 bit, 10.3 s for both roundings and every n to 449, all 80 brackets
    agreeing to two decimals; grid 0.001 bit, 0.5 s, 65 of 80.

The method
    Each scored draw gives a track one of D + 1 outcomes: no prize, or a win in division d with the fixed chance
    p_d (the same for every ticket; R3 v0.5 section 17.4.2). A win in division d weighs b_d = -log2(p_d) bits.
    MR1's total over n draws is S = sum of b_d x W_d, where W_d is how often division d was won.
      1. Round every b_d DOWN to a multiple of the grid g (weights L_d) and UP (U_d = L_d + 1 grid step). In grid
         steps these are whole numbers, so the law of the rounded total after n draws is an exact convolution:
         an array indexed by the total, advanced one draw at a time. One pass serves every n.
      2. The array is as long as the greatest upper total asked about plus one; all chance that would fall beyond
         it is kept in one number, the lump. The lump lies wholly in every upper tail asked for and in no lower
         one (C02: every boundary asked about is inside the array; asserted).
      3. For a track with counts w: l_obs = sum L_d w_d and u_obs = sum U_d w_d bound its true total. Then
             P(L >= u_obs) <= P_up <= P(U >= l_obs)        and        P(U <= l_obs) <= P_lo <= P(L <= u_obs).
      4. The tightening (C01): when l_obs < u_obs (a prize was won) the track's own outcome is in both true
         tails but in neither lower bound, so its exact multinomial chance is added to both lower bounds. When
         l_obs = u_obs (no prize) it is already counted and nothing is added.
      5. Z from each tail by the logarithm of the tail (scipy.special.ndtri_exp), signed Z = Z_plus - Z_minus;
         the bracket of Z is [Z at the upper bound of P_up and the lower of P_lo, Z at the opposite ends].
    Not done here, and owed in S2 (C02): binomial tails in logarithms; the check that a convolved law holds all
    its chance; a tail below what ordinary arithmetic holds shown as a bound; bounded figures never used as
    exact ranking keys; the tests against full enumeration on a small invented game.

To run it (about 15 seconds):  python -I Claude_MR1_Bracket_Prototype_v0_1_20261128.py
"""
import math
import random
import time
from fractions import Fraction as F

import numpy as np
from scipy.special import gammaln, ndtri_exp

# The exact chance of each Powerball division for one entry (R3 v0.5 section 17.4.2).
P = {1: F(1, 134490400), 2: F(19, 134490400), 3: F(49, 33622600), 4: F(931, 33622600), 5: F(3969, 67245200),
     6: F(5733, 6724520), 7: F(75411, 67245200), 8: F(28665, 5379616), 9: F(51597, 3362260)}
p = {d: float(q) for d, q in P.items()}
p0 = 1.0 - float(sum(P.values()))
BITS = {d: -math.log2(p[d]) for d in P}
# Invented tracks: 80 of them, with histories like the living system's (242 to 449 scored draws).
HISTORIES = (449, 449, 398, 398, 398, 346, 346, 346, 242, 242)


def invented_tracks(seed: int = 20261128) -> list:
    """80 invented tracks as (n, {division: wins}), each drawn from the fair law."""
    rng = random.Random(seed)
    divisions, chances = list(p), [p[d] for d in p]
    tracks = []
    for index in range(80):
        n = HISTORIES[index % len(HISTORIES)]
        wins = {}
        for _ in range(n):
            if rng.random() >= p0:
                d = rng.choices(divisions, chances)[0]
                wins[d] = wins.get(d, 0) + 1
        tracks.append((n, wins))
    return tracks


def sigma(log_tail: float) -> float:
    """The sigma of a tail given by its logarithm: 0 when the tail is a half or more."""
    return max(0.0, -ndtri_exp(log_tail)) if log_tail < math.log(0.5) else 0.0


def signed_z(up: float, lo: float) -> float:
    """Signed Z from the two inclusive tails: Z_plus - Z_minus."""
    return sigma(math.log(up)) - sigma(math.log(lo))


def brackets(tracks: list, grid: float) -> tuple:
    """(seconds, array length, [(P_up low, P_up high, P_lo low, P_lo high, Z low, Z high) for each track])."""
    scale = round(1 / grid)
    down = {d: math.floor(BITS[d] * scale) for d in P}
    up = {d: down[d] + 1 for d in P}
    need = {}
    for index, (n, _) in enumerate(tracks):
        need.setdefault(n, []).append(index)
    observed = [(sum(down[d] * k for d, k in w.items()), sum(up[d] * k for d, k in w.items())) for _, w in tracks]
    size = max(u for _, u in observed) + 2
    assert all(u < size for _, u in observed), 'every boundary asked about is inside the array'
    out = [None] * len(tracks)
    started = time.time()

    def laws(weights: dict) -> dict:
        """{n: (the law of the rounded total after n draws, up to the array's length; the lump beyond it)}."""
        law = np.zeros(size)
        law[0] = 1.0
        lump, kept = 0.0, {}
        for draws in range(1, max(need) + 1):
            new = law * p0
            for d in P:
                step = weights[d]
                new[step:] += law[:size - step] * p[d]
                lump = lump + law[size - step:].sum() * p[d]
            law = new
            assert abs(law.sum() + lump - 1.0) < 1e-9, 'the law holds all its chance'
            if draws in need:           # the prototype keeps a copy; S2 answers as it goes and keeps none
                kept[draws] = (law.copy(), lump)
        return kept

    low, high = laws(down), laws(up)
    for n, indexes in need.items():
        (law_l, lump_l), (law_u, lump_u) = low[n], high[n]
        upper_l, upper_u = np.cumsum(law_l[::-1])[::-1], np.cumsum(law_u[::-1])[::-1]   # summed from the far end
        lower_l, lower_u = np.cumsum(law_l), np.cumsum(law_u)
        for index in indexes:
            _, wins = tracks[index]
            l_obs, u_obs = observed[index]
            own = 0.0
            if l_obs < u_obs:           # C01: only then is the track's own outcome in neither lower bound
                prizes = sum(wins.values())
                own = math.exp(gammaln(n + 1) - gammaln(n - prizes + 1) - sum(gammaln(k + 1) for k in wins.values())
                               + (n - prizes) * math.log(p0) + sum(k * math.log(p[d]) for d, k in wins.items()))
            up_low = upper_l[u_obs] + lump_l + own      # P(L >= u_obs), and the own outcome
            up_high = upper_u[l_obs] + lump_u           # P(U >= l_obs)
            lo_low = lower_u[l_obs] + own               # P(U <= l_obs), and the own outcome
            lo_high = lower_l[u_obs]                    # P(L <= u_obs)
            assert up_low <= up_high * (1 + 1e-9) and lo_low <= lo_high * (1 + 1e-9), 'the bounds are in order'
            z_low, z_high = signed_z(up_high, lo_low), signed_z(up_low, lo_high)   # a larger P_up: a lower Z
            assert z_low <= z_high + 1e-12, 'the bracket of Z is in order'
            out[index] = (up_low, up_high, lo_low, lo_high, z_low, z_high)
    return time.time() - started, size, out


if __name__ == '__main__':
    invented = invented_tracks()
    for g in (1e-3, 1e-4):
        seconds, length, results = brackets(invented, g)
        agree = sum(1 for r in results if f'{r[4]:.2f}' == f'{r[5]:.2f}')
        widest = max(r[5] - r[4] for r in results)
        print(f'grid {g} bit: {seconds:.1f} s for both roundings; array {length}; {agree} of {len(results)} '
              f'brackets agree to 2 decimals; widest bracket of Z {widest:.5f}')
