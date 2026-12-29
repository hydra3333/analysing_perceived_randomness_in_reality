"""PCF timing illustration only. Run python -B pcf_timing.py with NumPy.
No project imports, files, scoring or real draws. CPU times vary by machine.
"""
import platform
import statistics
import sys
import time

import numpy as np


def weights(grid, prior, frequency, rule):
    # Coordinates in exit order. Straight segments, no wrapping or clipping.
    a, b, c = grid[prior]
    v = ((b - a) + 2 * (c - b)) / 3
    offset = grid[None, :, :] - c[:, None, :]
    dot = (offset * v[:, None, :]).sum(axis=2)
    length2 = (v * v).sum(axis=1)[:, None]
    radius2 = (offset * offset).sum(axis=2)
    if rule == 'closest':
        u = np.clip(dot / np.where(length2 == 0, 1, length2), 0, 1)
        d2 = radius2 - 2 * u * dot + u * u * length2
        w = np.exp(-0.5 * d2)
    else:
        u = (np.arange(50) + 0.5) / 50
        d2 = radius2[..., None] - 2 * dot[..., None] * u + length2[..., None] * u**2
        w = np.exp(-0.5 * d2).mean(axis=2)
    return w * (1 + .1 * (frequency - 7 / len(grid)))


def tickets(w, rng, repeats):
    # Each row starts empty and fills sequentially. Sites cannot capture twice.
    free = np.ones((repeats, w.shape[1]), dtype=bool)
    picked = np.empty((repeats, 7), dtype=int)
    for slot in range(7):
        cumulative = np.cumsum(w[slot] * free, axis=1)
        thresholds = rng.random((repeats, 1)) * cumulative[:, -1:]
        chosen = (cumulative <= thresholds).sum(axis=1)
        free[np.arange(repeats), chosen] = False
        picked[:, slot] = chosen
    counts = repeats - free.sum(axis=0)
    return picked, counts


def one_trial(n, cols, rule, repeats, targets):
    history = np.array([np.random.default_rng(100000*n + j).choice(n, 7, replace=False)
                        for j in range(targets + 2)])
    grid = np.array([divmod(i, cols) for i in range(n)], dtype=float)
    rng = np.random.default_rng(20261229)
    freq = np.zeros(n)
    np.add.at(freq, history[:2].ravel(), 1)
    results = []
    start = time.perf_counter()
    for j in range(targets):
        freq[history[j+2]] += 1
        w = weights(grid, history[j:j+3], freq / (j+3), rule)
        picked, counts = tickets(w, rng, repeats)
        top = np.argsort(-counts, kind='stable')[:7]
        results.append((picked, counts, top))
    elapsed = time.perf_counter() - start
    for picked, counts, top in results:
        assert (np.diff(np.sort(picked, axis=1), axis=1) > 0).all()
        assert counts.sum() == 7 * repeats
        assert np.array_equal(counts, np.bincount(picked.ravel(), minlength=n))
    return elapsed, results


print('INVENTED ONLY. One process, Python', sys.version.split()[0], platform.system(), np.__version__)
print('Same invented inputs and uniform variates for both rules. 30 targets, median of 3 timings.')
print('Includes field, captures and ranking. Excludes input generation, checks, scoring, disk and reports.')
for repeats in (100, 1000):
    total = 0
    for n, cols, scale in ((35, 5, 448), (47, 7, 235)):
        ranked = []
        for rule in ('exposure', 'closest'):
            one_trial(n, cols, rule, repeats, 2)
            runs = [one_trial(n, cols, rule, repeats, 30) for _ in range(3)]
            seconds = statistics.median(x[0] for x in runs)
            results = runs[0][1]
            ranked.append([set(r[2]) for r in results])
            projected = seconds * scale / 30
            total += projected
            print(f'N={n}, repeats={repeats}, {rule}: median {seconds:.4f}s for 30; '
                  f'projected {scale} targets {projected:.3f}s')
            if n == 35 and repeats == 1000:
                picked, counts, top = results[0]
                print('  target 1 first and last simulated tickets in capture order:',
                      (picked[0]+1).tolist(), (picked[-1]+1).tolist())
                print('  top seven (label, inclusions):', [(int(i+1), int(counts[i])) for i in top])
        shared = [len(a & b) for a, b in zip(*ranked)]
        print(f'  ranked sevens share {np.mean(shared):.2f}/7; identical on {shared.count(7)}/30 targets')
    print(f'Both rules, both games serial projection: {total:.2f}s per pair of histories; '
          f'999 pairs {total*999/3600:.2f} hours. No full histories timed.')
print('PASS: all simulated rows had seven distinct labels and inclusion counts reconciled.')
