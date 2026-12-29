"""R-062 (PCF), the owner's two loops (29 December 2026, 17:30): for circle type in (inner, outer), for the field's radius in 10% to 100% of
that circle. FAIR INVENTED DRAWS ONLY. How unlike are the 20 settings; and what do they cost in plain Python with NumPy, as on his PC?
Launch: from the centre, along the line from the exit place's fading average place. Wrapped.   Run as any_angle.py."""
import time

import numpy as np

import av_games
import av_invented
from any_angle import moves_of, simulate
from design_questions import BOARDS, boxes

CIRCLES = {'inner': .5, 'outer': .5 ** .5}
SETTINGS = sorted((size * tenth / 10, circle, 10 * tenth) for circle, size in CIRCLES.items() for tenth in range(1, 11))


def clipped(name: str, start: int, move, radius: float, least: float = 1e-6) -> tuple:
    """The circles a path clips in order, wrapped: (numbers, chances), until all but `least` of the particles would have been caught."""
    (rows, cols), numbers = BOARDS[name], av_games.GAMES[name].numbers
    way = np.array(move) / np.hypot(*move)
    long, short = (0, 1) if abs(way[0]) >= abs(way[1]) else (1, 0)
    size, who, chance, left, begun = (rows, cols), [], [], 1., 0
    from_ = divmod(start, cols)
    while left > least and begun < 4000:
        a = np.arange(begun + 1, begun + 201)
        across = a * abs(way[short] / way[long])
        near = np.stack([np.floor(across), np.floor(across) + 1], axis=1)
        off = np.abs((near - across[:, None]) * way[long])
        box = [None, None]
        box[long] = (from_[long] + np.sign(way[long]) * a[:, None] + 0 * near).astype(int) % size[long]
        box[short] = (from_[short] + np.sign(way[short]) * near).astype(int) % size[short]
        number = box[0] * cols + box[1]
        met = (off < radius) & (number < numbers)
        who.append(number[met])
        chance.append(1 - off[met] / radius)
        left *= np.prod(1 - chance[-1])
        begun += 200
    who, chance = np.concatenate(who), np.concatenate(chance)
    keep = np.searchsorted(-np.cumprod(1 - chance), -least) + 40        # and some to spare, for numbers already taken
    return who[:keep], chance[:keep]


def in_numpy(name: str, starts, moves, radius: float, rng, tickets: int) -> np.ndarray:
    """The same simulation without C: (tickets, 7) numbers."""
    free, taken = np.ones((tickets, av_games.GAMES[name].numbers), dtype=bool), np.empty((tickets, 7), dtype=int)
    every = np.arange(tickets)
    for turn, start in enumerate(starts):
        who, chance = clipped(name, int(start), moves[turn][0], radius)
        waiting, first = every, 0
        while len(waiting) and first < len(who):                       # a few circles at a time: most are caught early
            part = slice(first, first + 6)
            hit = (rng.random((len(waiting), len(who[part]))) < chance[part]) & free[np.ix_(waiting, who[part])]
            caught = hit.any(axis=1)
            taken[waiting[caught], turn] = who[part][hit[caught].argmax(axis=1)]
            waiting, first = waiting[~caught], first + 6
        for one in waiting:
            taken[one, turn] = rng.choice(np.flatnonzero(free[one]))
        free[every, taken[:, turn]] = False
    return taken


def main() -> None:
    name = 'POWERBALL'
    draws = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
    tops = {setting: [] for setting in SETTINGS}
    for target in range(394, 454):
        moves = moves_of(name, draws, target, 'FADING')
        for setting in SETTINGS:
            found = simulate(name, draws[target - 1], moves, setting[0], False, 1000003 * target)[0]
            tops[setting].append(set(np.argsort(-np.bincount(found.ravel(), minlength=35), kind='stable')[:7].tolist()))
    print('FAIR INVENTED DRAWS ONLY. Powerball, 60 targets. The 20 settings by the size of the field in boxes, and how many of the TOP')
    print('seven each shares with the setting above it, and with the largest')
    before = None
    for setting in SETTINGS:
        shared = np.mean([len(a & b) for a, b in zip(tops[setting], tops[before], strict=True)]) if before else np.nan
        largest = np.mean([len(a & b) for a, b in zip(tops[setting], tops[SETTINGS[-1]], strict=True)])
        print(f'   {setting[0]:.3f} boxes = {setting[2]:3d}% of the {setting[1]} circle   '
              f'{"" if before is None else f"{shared:.2f}":>5}   {largest:.2f}')
        before = setting
    print('Two programs written apart, fly.c and NumPy alone: the greatest difference in how often a number is in 200,000 sevens')
    for setting in (SETTINGS[0], SETTINGS[9], SETTINGS[16], SETTINGS[-1]):
        apart = []
        for target in range(394, 414):
            moves = moves_of(name, draws, target, 'FADING')
            one = simulate(name, draws[target - 1], moves, setting[0], False, 7 * target, tickets=200000)[0]
            two = in_numpy(name, draws[target - 1], moves, setting[0], np.random.default_rng(target), 200000)
            apart.append(np.abs(np.bincount(one.ravel(), minlength=35) - np.bincount(two.ravel(), minlength=35)).max() / 200000)
        print(f'   {setting[0]:.3f} boxes: {max(apart):.4f} in 20 targets and 35 numbers; chance alone gives up to about 0.005')
        assert max(apart) < .007, 'the two programs do not agree'
    print('NumPy alone, one core here: the time')
    for setting in (SETTINGS[0], SETTINGS[9], SETTINGS[-1]):
        alike, spent = [], 0.
        for target in range(394, 414):
            moves, began = moves_of(name, draws, target, 'FADING'), time.perf_counter()
            found = in_numpy(name, draws[target - 1], moves, setting[0], np.random.default_rng([1, target]), 10000)
            spent += time.perf_counter() - began
            top = set(np.argsort(-np.bincount(found.ravel(), minlength=35), kind='stable')[:7].tolist())
            alike.append(len(top & tops[setting][target - 394]))
        print(f'   {setting[0]:.3f} boxes: {spent / 20:.3f} seconds for 10,000 sevens; TOP shares {np.mean(alike):.2f} of 7 with fly.c\'s')


if __name__ == '__main__':
    main()
