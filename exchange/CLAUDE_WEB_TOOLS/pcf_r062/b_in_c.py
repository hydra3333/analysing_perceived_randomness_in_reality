"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: would C help, and where? The flying of B in NumPy and in C, set beside each other.

Both are given the same paths, circles and random numbers (a row for each repeat, as in b_streams.py), so every number caught must be the
same, and every difference is counted. Two kinds: the fixed vectors (216 settings; all repeats share a path) and ANY (60 settings; every
particle of every repeat has one of 360 directions). Then the C again with two threads in the one program: Python lets go of its lock while
C works. A flight of ANY not caught within 60 boxes is counted and left out, as in any_in_b.py. Cloud, gcc, one core unless said.
Run as single_and_aggregated.py:   python3 -B b_in_c.py <targets>"""
import ctypes
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from a_whole import PARTS
from any_in_b import table
from b_streams import Rows, fly as fixed_numpy
from single_and_aggregated import BALL, MAIN, SEEDS, TARGETS, barrels, ready

REPEATS, HERE = 10000, Path(__file__).resolve().parent


def built():
    made = Path(tempfile.mkdtemp()) / 'b_fly.so'
    subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-o', str(made), str(HERE / 'b_fly.c')], check=True)
    return ctypes.CDLL(str(made)).fly


FLY = built()


def at(array: np.ndarray) -> ctypes.c_void_p:
    return array.ctypes.data_as(ctypes.c_void_p)


def in_c(near: list, number: list, way, radius: np.ndarray, dice: np.ndarray, who: np.ndarray, caught: np.ndarray, out: np.ndarray) -> None:
    """One call of b_fly.c."""
    steps = np.array([one.shape[-1] for one in near], dtype=np.int64)
    pointers = [(ctypes.c_void_p * len(near))(*(one.ctypes.data for one in some)) for some in (near, number)]
    FLY(ctypes.c_int64(len(who)), at(who), ctypes.c_int64(len(near)), at(steps), *pointers, None if way is None else at(way), at(radius),
        at(dice), ctypes.c_int64(dice.shape[1]), at(caught), at(out))


def boxes(path, parts: int) -> tuple:
    """(how near, number) of the boxes of a path's first parts, made once and kept with the path."""
    kept = path.__dict__.setdefault('as_arrays', {})
    if parts not in kept:
        some = [one for part in range(parts) for one in path.piece(part // PARTS, part % PARTS)]
        kept[parts] = np.array([one[1] for one in some], dtype=float), np.array([one[2] for one in some], dtype=np.int32)
    return kept[parts]


def fixed_c(paths: list, radius: np.ndarray, rows: Rows) -> np.ndarray:
    """(repeats, particles): the numbers caught. Repeats whose path or numbers were too short are flown again with more of both."""
    caught, out = np.empty((REPEATS, len(paths)), dtype=np.int32), np.empty(REPEATS, dtype=np.uint8)
    who, parts = np.arange(REPEATS), 4
    while len(who):
        near, number = zip(*(boxes(path, parts) for path in paths))
        in_c(near, number, None, radius, rows.values, who, caught, out)
        if (out[who] == 2).any():
            rows.reach(rows.values.shape[1])
        if (out[who] == 1).any():
            parts *= 2
        who = who[out[who] > 0]
    return caught


def any_numpy(near: np.ndarray, number: list, way: np.ndarray, radius: np.ndarray, rows: Rows) -> tuple:
    """(the numbers caught, 1 where a repeat had a flight beyond 60 boxes)."""
    particles, lines = len(number), np.arange(REPEATS)
    taken, used = np.zeros((REPEATS, len(radius)), dtype=bool), np.zeros(REPEATS, dtype=int)
    caught, out = np.zeros((REPEATS, particles), dtype=np.int32), np.zeros(REPEATS, dtype=np.uint8)
    for particle in range(particles):
        flying = lines[out == 0]
        for step in range(near.shape[1]):
            label, off = number[particle][way[flying, particle], step], near[way[flying, particle], step]
            met = np.flatnonzero((off < radius[label]) & ~taken[flying, label])
            if not len(met):
                continue
            who, what, one = flying[met], label[met], used[flying[met]]
            hit = rows.reach(one.max())[who, one] < 1 - off[met] / radius[what]
            used[who] += 1
            taken[who[hit], what[hit]], caught[who[hit], particle] = True, what[hit]
            flying = np.delete(flying, met[hit])
            if not len(flying):
                break
        out[flying] = 1
    return caught, out


def any_c(near: np.ndarray, number: list, way: np.ndarray, radius: np.ndarray, rows: Rows) -> tuple:
    caught, out = np.zeros((REPEATS, len(number)), dtype=np.int32), np.empty(REPEATS, dtype=np.uint8)
    in_c([near] * len(number), number, way, radius, rows.values, np.arange(REPEATS), caught, out)
    return caught, out


def main(targets: int) -> None:
    whole = {}
    for name in MAIN:
        spent, sets, differ, lost = {}, {'fixed': 0, 'ANY': 0}, {'fixed': 0, 'ANY': 0, 'threads': 0}, 0

        def clock(what: str, work):
            begun = time.perf_counter()
            found = work()
            spent[what] = spent.get(what, 0.) + time.perf_counter() - begun
            return found
        for which, barrel in enumerate(barrels(name)):
            board = BALL if which else MAIN[name]
            for target in range(len(barrel.draws) - TARGETS, len(barrel.draws), TARGETS // targets):
                paths, radii = ready(barrel, target, which)
                wide = {key: np.append(one, 0.) for key, one in radii.items()}
                sevens = {key[:2]: [path.launch[0] for path in its] for key, its in paths.items()
                          if key[2] == 'AVERAGE' and key[:2] != ('LAST_DRAW', 'ALL')}
                down, across, near = clock('ANY: the table of 360 paths', lambda: table(max(one.max() for one in radii.values())))
                labels = {}
                for number in {one for seven in sevens.values() for one in seven}:
                    there = (number // board[1] + down) % board[0] * board[1] + (number % board[1] + across) % board[1]
                    labels[number] = np.where(there < barrel.numbers, there, barrel.numbers).astype(np.int32)
                for seed in range(SEEDS):
                    rows = Rows([seed, target, which, 62], REPEATS)
                    clock('random numbers', lambda: rows.reach(0))
                    way = np.random.default_rng([seed, target, which, 63]).integers(0, 360, (REPEATS, barrel.places), dtype=np.int32)
                    fixed = [(its, one) for its in paths.values() for one in radii]
                    turned = [([labels[number] for number in seven], one) for seven in sevens.values() for one in radii]
                    lists = {key: one.tolist() for key, one in radii.items()}
                    slow = clock('fixed, NumPy', lambda: [fixed_numpy(its, lists[one], rows) for its, one in fixed])
                    fixed_one = fast = clock('fixed, C', lambda: [fixed_c(its, wide[one], rows) for its, one in fixed])
                    differ['fixed'] += sum(int((a != b).sum()) for a, b in zip(slow, fast))
                    slow = clock('ANY, NumPy', lambda: [any_numpy(near, some, way, wide[one], rows) for some, one in turned])
                    any_one = fast = clock('ANY, C', lambda: [any_c(near, some, way, wide[one], rows) for some, one in turned])
                    for (a, a_out), (b, b_out) in zip(slow, fast):
                        differ['ANY'] += int((a_out != b_out).sum()) + int((a[a_out == 0] != b[a_out == 0]).sum())
                        lost += int(a_out.sum())
                    with ThreadPoolExecutor(2) as pool:
                        fixed_two = clock('fixed, C, two threads',
                                          lambda: list(pool.map(lambda job: fixed_c(job[0], wide[job[1]], rows), fixed)))
                        any_two = clock('ANY, C, two threads',
                                        lambda: list(pool.map(lambda job: any_c(near, job[0], way, wide[job[1]], rows), turned)))
                    differ['threads'] += sum(int((a != b).sum()) for a, b in zip(fixed_one, fixed_two))
                    differ['threads'] += sum(int((a[a_out == 0] != b[b_out == 0]).sum()) if (a_out == b_out).all() else REPEATS
                                             for (a, a_out), (b, b_out) in zip(any_one, any_two))
                    sets['fixed'] += len(fixed)
                    sets['ANY'] += len(turned)
        print(f'{name}, {targets} targets, {REPEATS:,} repeats. Settings with a seed (each board by itself): fixed {sets["fixed"]:,}, '
              f'ANY {sets["ANY"]:,}.')
        print(f'  Numbers caught that differ between NumPy and C: fixed {differ["fixed"]}, ANY {differ["ANY"]}; '
              f'between C with one thread and with two: {differ["threads"]}')
        print(f'  Repeats of ANY left out, a path beyond 60 boxes or a row of random numbers too short: {lost:,} of '
              f'{sets["ANY"] * REPEATS:,}')
        for what, took in spent.items():
            minutes = took / targets * TARGETS / 60
            whole[what] = whole.get(what, 0.) + minutes
            print(f'  {what:28} {minutes:6.1f} minutes for all 200 targets', flush=True)
    print('BOTH GAMES, 200 targets, all settings, five seeds, 10,000 repeats: ' + '; '.join(f'{a} {b:.1f} min' for a, b in whole.items()))


if __name__ == '__main__':
    main(int(sys.argv[1]))
