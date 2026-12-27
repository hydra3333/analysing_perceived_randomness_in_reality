"""Design check only. Invented goal coordinates, no histories or project data.
Linux: python -I -B check_worst_options.py (NumPy and SciPy).
Timings exclude original assignment, ranking, tie handling, evaluation and I/O.
"""
from time import perf_counter
import platform

import numpy as np
import scipy
from scipy.optimize import linear_sum_assignment

def penalty(d, assigned):
    # d[case, origin, label]. Seven matched labels known from a minimum assignment.
    b = np.arange(len(d))[:, None]
    cost = d[b, np.arange(7), assigned]
    delta = d - cost[:, :, None]
    # switch[k,i] is the cost change if k takes i's released label.
    switch = np.take_along_axis(delta, assigned[:, None, :], axis=2)
    extra = np.zeros_like(cost)
    for _ in range(6):
        extra = np.minimum(extra, (switch + extra[:, :, None]).min(axis=1))
    answer = (delta + extra[:, :, None]).min(axis=1)
    # Only an unused label can start this path. A matched one already costs zero extra.
    answer[b, assigned] = 0
    return answer

def density(d):
    # One cell standard deviation. Use unnormalised intensity for ranking.
    return np.exp(-.5 * d**2).sum(axis=1)

def reference(d, label):
    # Direct constrained optimisation by trying each origin in the named cell.
    without = np.delete(d, label, axis=1)
    answer = float('inf')
    for i in range(7):
        rest = np.delete(without, i, axis=0)
        answer = min(answer, d[i, label] + rest[linear_sum_assignment(rest)].sum())
    return answer - d[linear_sum_assignment(d)].sum()

def benchmark(fn, *args):
    times = []
    for _ in range(5):
        start = perf_counter()
        result = fn(*args)
        times.append(perf_counter()-start)
    return result, np.median(times)*1000

print(platform.system(), platform.python_version(), 'numpy', np.__version__, 'scipy', scipy.__version__)
rng = np.random.default_rng(2742)
for n, cols in ((35, 5), (47, 7), (35, 35), (47, 12)):
    rows = (n + cols - 1)//cols
    cases = 1024
    pos = np.array([(j%cols, j//cols) for j in range(n)])
    goals = rng.uniform(-.5, (cols-.5, rows-.5), (cases,7,2))
    if rows == 1:
        goals[:,:,1] = 0
    goals[::4] = np.rint(2*goals[::4])/2
    goals[::5,1:4] = goals[::5,:1]
    goals[0] = 0
    d = np.linalg.norm(goals[:,:,None,:] - pos, axis=3)
    given = np.array([linear_sum_assignment(cost)[1] for cost in d])
    penalty_result, cost_ms = benchmark(penalty, d, given)
    field, density_ms = benchmark(density, d)
    assert np.min(penalty_result) >= -1e-10
    assert np.abs(np.take_along_axis(penalty_result,given,axis=1)).max() < 1e-10
    assert np.all(np.isfinite(field))
    error = max(abs(reference(cost, j)-penalty_result[k,j])
                for k,cost in enumerate(d[:32]) for j in range(n))
    assert error < 1e-10
    print(f'{rows}x{cols} n={n}, {32*n} constrained costs checked, max abs error {error:.2g}; '
          f'{cases} cases, median ms: penalties {cost_ms:.2f}, field {density_ms:.2f}')
print('PASS. No AV histories, ticket ranking or installed commands run.')
