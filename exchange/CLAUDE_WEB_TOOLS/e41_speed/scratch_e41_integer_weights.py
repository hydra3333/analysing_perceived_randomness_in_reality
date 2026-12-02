# Scratch for a possible faster exact form of E_41 (2 December 2026; the owner's side project, outside the living
# tree). Invented draws only; it reads no file of the project's results. It is not the method's code, decides
# nothing, and changes nothing in a_p_r_i_r_DEV.
#
# Idea: keep every node's weighted probability as one whole number over a known power of two and factorial, so that
# no fraction is ever reduced. With n = a + b symbols at a node, P_e = odd(a) odd(b) / (2^n n!), odd(a) = 1*3*...*(2a-1).
# If P_w(child) = W_c / (2^(n_c + K_c) n_c!), then for an inner node
#     P_w = [odd(a) odd(b) 2^(K0+K1) + W0 W1 C(n, n0)] / (2^(n + K0 + K1 + 1) n!),
# so W = odd(a) odd(b) 2^(K0+K1) + W0 W1 C(n, n0) and K = K0 + K1 + 1 (a leaf: W = odd(a) odd(b), K = 0; a node never
# visited: W = 1, n = 0, K = 0). A score is P_w'(root) / P_w(root) = W' 2^(K - K') / (2 (n + 1) W): one division at
# the end, correctly rounded by Python's int / int, with no gcd anywhere.
# Run: python -I -B scratch_e41_integer_weights.py
import os, random, sys, time
from fractions import Fraction
from math import comb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'a_p_r_i_r_DEV', 'src', 'methods'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'a_p_r_i_r_DEV', 'src'))
from E_041.core_v1 import context_tree_scores          # the built route 1, for comparison only

def integer_form(selections, low, high, depth, exact=False):
    sets = [frozenset(d) for d in selections]
    hist = {j: [1 if j in s else 0 for s in sets] for j in range(low, high + 1)}
    counts = {}
    for h in hist.values():
        for t in range(depth, len(h)):
            c = tuple(h[t - 1 - d] for d in range(depth))
            for L in range(depth + 1):
                node = counts.get(c[:L])
                if node is None:
                    node = counts[c[:L]] = [0, 0]
                node[h[t]] += 1
    top = (counts.get((), [0, 0])[0] + counts.get((), [0, 0])[1]) + 1
    odd = [1] * (top + 1)
    for i in range(1, top + 1):
        odd[i] = odd[i - 1] * (2 * i - 1)
    WK = {}
    def combine(node, ab, kid0, kid1):
        a, b = ab
        if len(node) == depth:
            return odd[a] * odd[b], 0
        (w0, k0), (w1, k1) = kid0, kid1
        n0 = sum(counts.get(node + (0,), (0, 0)))
        return odd[a] * odd[b] * (1 << (k0 + k1)) + w0 * w1 * comb(a + b, n0), k0 + k1 + 1
    for node in sorted(counts, key=len, reverse=True):
        WK[node] = combine(node, counts[node], WK.get(node + (0,), (1, 0)), WK.get(node + (1,), (1, 0)))
    if () not in counts:
        return {j: Fraction(1, 2) if exact else 0.5 for j in hist}
    W, K = WK[()]
    n = sum(counts[()])
    out, memo = {}, {}
    for j, h in hist.items():
        ctx = tuple(h[len(h) - 1 - d] for d in range(depth))
        if ctx not in memo:
            w, k, below = None, None, None
            for L in range(depth, -1, -1):
                node = ctx[:L]
                a, b = counts.get(node, (0, 0))
                ab = (a, b + 1)
                if L == depth:
                    w, k = odd[ab[0]] * odd[ab[1]], 0
                else:
                    other = node + (1 - ctx[L],)
                    mine = (w, k)
                    theirs = WK.get(other, (1, 0))
                    kid0, kid1 = (mine, theirs) if ctx[L] == 0 else (theirs, mine)
                    n0 = sum(counts.get(node + (0,), (0, 0))) + (1 if ctx[L] == 0 else 0)
                    w = odd[ab[0]] * odd[ab[1]] * (1 << (kid0[1] + kid1[1])) + kid0[0] * kid1[0] * comb(ab[0] + ab[1], n0)
                    k = kid0[1] + kid1[1] + 1
            num, den = w << max(K - k, 0), 2 * (n + 1) * W << max(k - K, 0)
            memo[ctx] = Fraction(num, den) if exact else num / den
        out[j] = memo[ctx]
    return out

if __name__ == '__main__':
    rnd = random.Random(41)
    for n, k, T in ((20, 7, 60), (12, 3, 80), (35, 7, 200), (6, 1, 120)):
        d = [rnd.sample(range(1, n + 1), k) for _ in range(T)]
        for D in (1, 2, 8, 12):
            assert integer_form(d, 1, n, D, exact=True) == context_tree_scores(d, 1, n, D), (n, T, D)
    print('exact agreement with the built route 1 on small invented histories: yes')
    for n, k, T in ((35, 7, 1145), (20, 1, 1145), (47, 7, 506)):
        d = [rnd.sample(range(1, n + 1), k) for _ in range(T)]
        for D in (8, 12):
            t = time.perf_counter(); f = integer_form(d, 1, n, D); t1 = time.perf_counter() - t
            t = time.perf_counter(); g = context_tree_scores(d, 1, n, D); t2 = time.perf_counter() - t
            same = all(f[j] == float(g[j]) for j in g)
            print(f'{n} numbers, {T} draws, depth {D}: integer form {t1:.3f} s, built route 1 {t2:.3f} s, same floats: {same}')
