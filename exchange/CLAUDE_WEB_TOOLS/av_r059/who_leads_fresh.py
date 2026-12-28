"""AV, R-059: does pure chance let WORST fill the first 50 places more often than TOP? FRESH fair histories, INVENTED DRAWS ONLY.

Entry 1532 left it open: of the first 100 fair Powerball histories WORST by cost held 45 or more of the first 50 by hits in 18 and TOP in
7. The question came from those, so they cannot answer it: this counts later ones, by the same rule (worst_share.py).
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:DB/system:DB/AV:<av_step_1's folder> python3 -B <this file> GAME FIRST LAST"""
import sys
from multiprocessing import Pool

import numpy as np
from scipy.stats import binomtest

import worst_share

if __name__ == '__main__':
    name, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    with Pool(2) as pool:
        found = np.array(pool.map(worst_share.one, [(name, number) for number in range(first, last + 1)], chunksize=1))
    print(f'{name}: fair histories {first} to {last}, TOP with WORST by cost, the first {worst_share.FIRST}')
    for at, what in enumerate(('hits', 'points')):
        part = found[:, at]
        for least in (45, 40, 30):
            worst, top = int((part >= least).sum()), int((part <= worst_share.FIRST - least).sum())
            print(f'  by {what}: {least} or more held by WORST in {worst}, by TOP in {top}, of {len(part)}'
                  f'   (as uneven or more, if either were as likely: {binomtest(worst, worst + top).pvalue:.2f})')
        print(f'  by {what}: WORST holds {part.mean():.1f} on average, give or take {part.std(ddof=1) / len(part) ** .5:.1f}')
    print(f'  averages of all entries: TOP {found[:, 2].mean():.2f}, WORST {found[:, 3].mean():.2f}; swings {found[:, 2].std(ddof=1):.2f} and '
          f'{found[:, 3].std(ddof=1):.2f}; correlation {np.corrcoef(found[:, 2], found[:, 3])[0, 1]:.2f}; spread within {found[:, 4].mean():.2f} and {found[:, 5].mean():.2f}')
