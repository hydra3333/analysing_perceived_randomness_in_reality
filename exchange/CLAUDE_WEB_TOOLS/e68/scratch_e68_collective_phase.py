# Scratch calculation for the E_68 design note v0.1 (2 December 2026): the two-wave ("collective phase") law on
# configurations, P(S) proportional to 1 + kappa cos(Theta_S - tau), Theta_S the sum of the phases of the numbers in S.
# Invented draws only; it reads no file of the project's results. It is not a method's code and decides nothing.
# Run: python -I -B scratch_e68_collective_phase.py        ("worlds" as an argument adds the evidence table; a minute)
import cmath, math, random, sys
from fractions import Fraction as F
from itertools import combinations
from math import comb
def esp(zs, k):
    """Elementary symmetric polynomials e_0..e_k of a list (any number type)."""
    e = [1] + [0] * k
    for z in zs:
        for r in range(k, 0, -1): e[r] = e[r] + z * e[r - 1]
    return e
def ring(n, h=1): return [cmath.exp(2j * math.pi * h * j / n) for j in range(n)]
def law_parts(z, k, kappa, tau):
    """Z and every number's chance of inclusion, in closed form: Z = C(n,k) + kappa Re(e^(-i tau) e_k(z))."""
    n = len(z); rot = cmath.exp(-1j * tau); Z = comb(n, k) + kappa * (rot * esp(z, k)[k]).real
    p = [(comb(n - 1, k - 1) + kappa * (rot * z[i] * esp(z[:i] + z[i + 1:], k - 1)[k - 1]).real) / Z for i in range(n)]
    return Z, p
def hits_law(z, k, kappa, tau, ticket):
    """P(hits = m) for a ticket, closed form: sets with m of the ticket and k - m of the rest."""
    n = len(z); A = [z[i] for i in ticket]; B = [z[i] for i in range(n) if i not in ticket]; rot = cmath.exp(-1j * tau)
    eA, eB = esp(A, k), esp(B, k); Z = law_parts(z, k, kappa, tau)[0]
    return [(comb(len(A), m) * comb(len(B), k - m) + kappa * (rot * eA[m] * eB[k - m]).real) / Z for m in range(k + 1)]
if __name__ == '__main__':
    rnd = random.Random(68)
    # 1. The closed forms against listing every set (4 of 9, arbitrary phases).
    z = [cmath.exp(1j * rnd.uniform(0, 2 * math.pi)) for _ in range(9)]; k, kappa, tau = 4, 0.8, 1.1
    w = {S: 1 + kappa * math.cos(sum(cmath.phase(z[i]) for i in S) - tau) for S in combinations(range(9), k)}
    Z, p = law_parts(z, k, kappa, tau)
    print('4 of 9: Z closed form equals listing:', abs(Z - sum(w.values())) < 1e-9, '; chances equal:', all(abs(p[i] - sum(v for S, v in w.items() if i in S) / Z) < 1e-12 for i in range(9)), '; chances sum to k:', abs(sum(p) - k) < 1e-12)
    # 2. How far a number's chance can be from k/n (7 of 35, kappa = 1, the worst phase).
    for name, z in (('ring places (h = 1)', ring(35)), ('ring places (h = 3)', ring(35, 3)), ('random phases', [cmath.exp(1j * rnd.uniform(0, 2 * math.pi)) for _ in range(35)])):
        worst = max(abs(esp(z[:i] + z[i + 1:], 6)[6]) for i in range(35)) / comb(34, 6)
        print(f'7 of 35, {name}: a number\'s chance differs from fair by at most {worst:.2e} of itself')
    # 3. The best ticket's hits (the seven-set the law favours most) against a fair ticket's.
    z = [cmath.exp(1j * rnd.uniform(0, 2 * math.pi)) for _ in range(35)]; ticket = list(range(7)); tau = sum(cmath.phase(z[i]) for i in ticket)
    hl = hits_law(z, 7, 1.0, tau, ticket); fair = [comb(7, m) * comb(28, 7 - m) / comb(35, 7) for m in range(8)]
    print('kappa = 1, the favoured ticket: P(3 or more hits)', round(sum(hl[3:]), 5), 'fair', round(sum(fair[3:]), 5), '; P(all seven)', f'{hl[7]:.3e}', 'fair', f'{fair[7]:.3e}')
    if 'worlds' in sys.argv:
        # 4. Evidence: a walk-forward bet against fair draws. From the earlier draws, Zsum = sum of e^(i(Theta + m lag)); the
        # law for the next draw has kappa e^(i tau) = 2 Zsum / T turned on one draw (kappa capped at 0.9); the evidence is the product of
        # P_model(S)/P_fair(S), a test martingale: under fair draws the chance it ever passes 2^b is at most 2^-b (Ville).
        n, k, T0, T1 = 35, 7, 104, 450; zr = ring(n); steps = [2 * math.pi * m / 512 for m in range(-255, 257) if abs(m) >= 3]
        ek = esp(zr, k)[k]
        def world(kappa0, step):
            out = []; t = 0
            while len(out) < T1:
                S = rnd.sample(range(n), k); th = 2 * math.pi * sum(S) / n
                if rnd.random() < (1 + kappa0 * math.cos(th - step * len(out) - 0.7)) / (1 + kappa0): out.append(th)
            return out
        for name, kappa0 in (('fair', 0.0), ('collective wave, kappa 0.5', 0.5), ('collective wave, kappa 1', 1.0)):
            finals, peaks = [], []
            for _ in range(60):
                true = rnd.choice(steps); th = world(kappa0, true); ph = [cmath.exp(1j * x) for x in th]
                sums = {w: 0j for w in steps}; logs = 0.0; peak = 0.0
                for T in range(T1):
                    if T >= T0:
                        best = max(steps, key=lambda w: abs(sums[w]))       # chosen on the earlier draws only
                        c = 2 * sums[best] * cmath.exp(1j * best) / T      # turned on one draw more: the draw at time T
                        c = c / max(1.0, abs(c) / 0.9)                     # kappa e^(i tau), kappa capped at 0.9
                        Zn = comb(n, k) + (c.conjugate() * ek).real
                        logs += math.log2((1 + (c.conjugate() * ph[T]).real) * comb(n, k) / Zn); peak = max(peak, logs)
                    for w in steps: sums[w] = sums[w] * cmath.exp(1j * w) + ph[T]   # turn the old sum on by one draw, add the new
                finals.append(logs); peaks.append(peak)
            finals.sort(); print(name, ': bits of evidence after 346 forecasts, median', round(finals[30], 1), 'lowest', round(finals[0], 1), 'highest', round(finals[-1], 1), '; worlds whose evidence ever passed 10 bits:', sum(p >= 10 for p in peaks), 'of 60')
