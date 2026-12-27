"""AV: do the luck figures depend on the study's own random number generator? The fast program is built again with ANOTHER
generator (PCG32, seeded from the history's number by a different rule) and nothing else changed; it makes many fair histories
of each game, gone on with 104 draws past 1597 and 1714; and at three lengths each total is laid beside the chance
files: the averages, in standard errors, and the greatest gap between the two distributions (Kolmogorov and Smirnov).
INVENTED draws only. Run:  python3 -B other_dice.py <a scratch folder> <how many histories of each game>"""
import subprocess
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.stats import ks_2samp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'a_p_r_i_r_DEV/DB/AV'))
import av_chance        # noqa: E402
import av_games         # noqa: E402
import av_walk          # noqa: E402

folder, many = Path(sys.argv[1]), int(sys.argv[2])
source = (HERE / 'av_fair.c').read_text()
begin, end = source.index('static int below(int many) {'), source.index('static void make_mains(int t)')
other = '''static int below(int many) {                            /* PCG32, a number twice over rather than cut off unevenly */
    for (;;) {
        u64 old = state;
        state = old * 6364136223846793005ull + 1442695040888963407ull;
        uint32_t x = (uint32_t)(((old >> 18) ^ old) >> 27), turn = (uint32_t)(old >> 59);
        uint32_t r = (x >> turn) | (x << ((32 - turn) & 31)), limit = 0xFFFFFFFFu / many * many;
        if (r < limit) return (int)(r % many);
    }
}
'''
seeded = 'state = (2 * (u64)number + OZ) * 0xD1342543DE82EF95ull;'
assert source.count(seeded) == 1
source = (source[:begin] + other + source[end:]).replace(
    seeded, 'state = 0; below(2); state += (u64)number * 7919 + 104729 * (OZ + 1); below(2); EACH(i, 20) below(2);')
(folder / 'other.c').write_text(source)
subprocess.run(['gcc', '-O3', '-march=native', '-w', '-o', folder / 'other', folder / 'other.c', '-lm'], check=True)
NAMES = av_walk.TOTALS


def run(game):
    begun = time.time()
    said = subprocess.run([folder / 'other', game.id, '1', str(many), '0', 'LATER', '104'], check=True, capture_output=True, text=True).stdout
    found = {}
    for line in said.splitlines():
        if line.startswith('COUNT'):
            total, further, value, times = map(int, line.split(',')[1:])
            found.setdefault((NAMES[total], further), Counter())[value] = times
    return found, time.time() - begun


with ThreadPoolExecutor(2) as both:
    answers = list(both.map(run, av_games.GAMES.values()))
small, tried = 0, 0
for game, (found, seconds) in zip(av_games.GAMES.values(), answers):
    print(f'{game.id}: {many:,} histories by another generator, {seconds:.0f} s')
    for further in (0, 40, 104):
        chance = av_chance.read(game.through(game.last + further))
        for name in NAMES:
            ours, theirs = chance.totals[name], np.repeat(*map(np.array, zip(*sorted(found[name, further].items()))))
            apart = (theirs.mean() - ours.mean()) / (theirs.var() / len(theirs) + ours.var() / len(ours)) ** .5
            p = ks_2samp(ours, theirs).pvalue
            tried += 1
            small += p < .05
            if name in ('best_hits', 'best_points', 'lowest_hits', 'follow_hits_hits'):
                rare = av_chance.cutoff(ours, .05, name.startswith('lowest'))
                reached = (theirs <= rare).mean() if name.startswith('lowest') else (theirs >= rare).mean()
                print(f'  through {game.last + further}, {name:16s} averages {ours.mean():7.2f} and {theirs.mean():7.2f}: {apart:+.1f} standard errors; '
                      f'the 1 in 20 mark, {rare}, reached {100 * reached:.1f} in 100; gap p = {p:.2f}')
print(f'{small} of {tried} comparisons have a gap that luck gives less than 1 time in 20 (they are not independent)')
