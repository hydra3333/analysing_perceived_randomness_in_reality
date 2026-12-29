"""R-062 (PCF): questions to settle before its design is written. FAIR AND PLANTED INVENTED DRAWS ONLY; no real draw is read.

The trial's settings as agreed so far: 200 targets, fields one box wide and equally strong, 1,000 simulated sevens a target, the step
((B - A) + 2 (C - B)) / 3 of each exit place's last three numbers A, B, C, no wrapping. The same random numbers for every arm.
Run from a_p_r_i_r_DEV, PYTHONPATH=src:src/methods:DB/system:DB/AV:   python3 -B design_questions.py"""
import numpy as np

import av_games
import av_invented

BOARDS, TICKETS, TARGETS = {'POWERBALL': (7, 5), 'OZLOTTO': (7, 7)}, 1000, 200
ARMS = ('exposure', 'closest', 'start only', 'end only')


def boxes(name: str) -> np.ndarray:
    """(numbers, 2): the row and column of each number's box."""
    numbers, cols = av_games.GAMES[name].numbers, BOARDS[name][1]
    return np.stack([np.arange(numbers) // cols, np.arange(numbers) % cols], axis=1).astype(float)


def step_of(three: np.ndarray, newer: float = 2 / 3) -> np.ndarray:
    """(7, 2): the step from the last three places, oldest first; newer: the newer movement's share."""
    return newer * (three[2] - three[1]) + (1 - newer) * (three[1] - three[0])


def weights_of(three: np.ndarray, at: np.ndarray, points: int = 50) -> np.ndarray:
    """(arms, 7, numbers): each arm's weight of each number for each particle."""
    start, step = three[2], step_of(three)
    along = start[:, None] + (np.arange(points)[:, None] + .5) / points * step[:, None]
    exposure = np.exp(-.5 * ((along[:, :, None] - at) ** 2).sum(axis=3)).mean(axis=1)
    away, length = at - start[:, None], (step ** 2).sum(axis=1)[:, None]
    part = np.clip((away * step[:, None]).sum(axis=2) / np.where(length > 0, length, 1), 0, 1)
    closest = np.exp(-.5 * ((away - part[:, :, None] * step[:, None]) ** 2).sum(axis=2))
    return np.stack([exposure, closest, np.exp(-.5 * (away ** 2).sum(axis=2)),
                     np.exp(-.5 * ((at - (start + step)[:, None]) ** 2).sum(axis=2))])


def capture(weights: np.ndarray, chances: np.ndarray) -> tuple:
    """Seven captures one after another for each row of chances (tickets, 7). ((tickets, 7) numbers taken; (tickets, numbers) the
    chance each number had, added over the seven turns: its average is the chance of being in the seven, with less noise)."""
    tickets, numbers = len(chances), weights.shape[1]
    free, taken, had = np.ones((tickets, numbers)), np.empty((tickets, 7), dtype=int), np.zeros((tickets, numbers))
    for turn in range(7):
        open_to = weights[turn] * free
        reach = np.cumsum(open_to, axis=1)
        whole = reach[:, -1:]
        had += open_to / whole
        aim = np.minimum(chances[:, turn, None] * whole, np.nextafter(whole, 0))
        taken[:, turn] = (reach <= aim).sum(axis=1)           # the first number whose reach is strictly above the aim
        free[np.arange(tickets), taken[:, turn]] = 0
    return taken, had


def first_seven(score: np.ndarray) -> set:
    """The seven highest; ties by the lower number (this trial only)."""
    return set(np.argsort(-score, kind='stable')[:7].tolist())


def check_capture() -> None:
    """The reviewer's edge cases."""
    rng = np.random.default_rng(1)
    weights = rng.random((7, 35)) + 1e-9
    weights[:, 0] = 5.
    taken, had = capture(weights, np.concatenate([np.zeros((3, 7)), np.full((3, 7), np.nextafter(1., 0)), rng.random((5000, 7))]))
    distinct = all(len(set(one)) == 7 for one in taken.tolist()) and taken.min() >= 0 and taken.max() < 35
    print('chances of exactly 0, of almost 1, and 5,000 others: seven different numbers every time, none taken twice:',
          'PASS' if distinct else 'FAIL')
    print('the zeros take the first free numbers in turn:', 'PASS' if taken[0].tolist() == [0, 1, 2, 3, 4, 5, 6] else 'FAIL',
          '  each seven begins with every number free:', 'PASS' if (taken[6:, 0] == 0).any() and (taken[0] == taken[1]).all() else 'FAIL')
    old = (np.cumsum(weights[1] * np.r_[0, np.ones(34)]) < 0).sum()
    print(f'the pilot\'s rule, chance 0 with number 1 already taken, takes number {old + 1} again: the reviewer is right')
    many = capture(np.ones((7, 35)), rng.random((40000, 7)))
    print(f'equal weights and no places: each number in {np.bincount(many[0].ravel(), minlength=35).min() / 40000:.3f} to '
          f'{np.bincount(many[0].ravel(), minlength=35).max() / 40000:.3f} of sevens; 7/35 = 0.200')


def steps() -> None:
    """What the step is made of."""
    rng = np.random.default_rng(2)
    three = rng.random((3, 100000, 2))
    swapped = three[[1, 0, 2]]
    print(f'swapping the two older places changes the 1 to 2 step by at most {np.abs(step_of(three) - step_of(swapped)).max():.0e}')
    base = np.sqrt((step_of(three) ** 2).sum(axis=1).mean())
    for newer in (.5, .6, 2 / 3, .8, 1.):
        size = np.sqrt((step_of(three, newer) ** 2).sum(axis=1).mean())
        print(f'  the newer step\'s share {newer:.2f}: places A, B, C weigh {newer - 1:+.2f} {1 - 2 * newer:+.2f} {newer:+.2f}; '
              f'usual length {size / base:.2f} of the 1 to 2 step\'s')


def walk(name: str, draws: np.ndarray, seed: int, tickets: int = TICKETS, full: bool = True) -> dict:
    """The last TARGETS draws of a history, forecast one after another from the draws before."""
    at, numbers, found = boxes(name), av_games.GAMES[name].numbers, []
    for target in range(len(draws) - TARGETS, len(draws)):
        three, last, drawn = at[draws[target - 3:target]], set(draws[target - 1].tolist()), set(draws[target].tolist())
        chances = np.random.default_rng([seed, target]).random((tickets, 7))
        counts = np.bincount(draws[:target].ravel(), minlength=numbers)
        one = {'LAST': last, 'frequency': first_seven(counts)}
        for arm, weights in zip(ARMS, weights_of(three, at), strict=True):
            taken, had = capture(weights, chances)
            count = np.bincount(taken.ravel(), minlength=numbers)
            one[arm] = first_seven(count)
            if full:
                half = tickets // 2
                parts = [np.bincount(some.ravel(), minlength=numbers) for some in (taken[:half], taken[half:])]
                order = np.sort(count)[::-1]
                smooth = np.sort(had.mean(axis=0))[::-1]
                one[arm, 'worst'] = set(np.argsort(count, kind='stable')[:7].tolist())
                one[arm, 'halves'] = len(first_seven(parts[0]) & first_seven(parts[1]))
                one[arm, 'halves, chances'] = len(first_seven(had[:half].mean(axis=0)) & first_seven(had[half:].mean(axis=0)))
                one[arm, 'tie'], one[arm, 'gap'] = order[6] == order[7], (order[6] - order[7]) / tickets
                one[arm, 'gap, chances'] = smooth[6] - smooth[7]
        end = three[2] + step_of(three)
        one['outside'] = ((end < -.5) | (end > np.array(BOARDS[name]) - .5)).any(axis=1).mean()
        one['drawn'] = drawn
        found.append(one)
    return found


def behaviour(name: str) -> None:
    """On two fair histories: steadiness, sameness, and how far luck moves a difference."""
    numbers, (rows, cols), at = av_games.GAMES[name].numbers, BOARDS[name], boxes(name)
    found = [one for history in (1, 2)
             for one in walk(name, np.array(av_invented.history(av_games.GAMES[name], history)[0]) - 1, history)]
    print(f'\n{name} {rows}x{cols}: two fair histories, {TARGETS} targets each. Paths ending off the board: '
          f'{100 * np.mean([one["outside"] for one in found]):.0f}%')
    print('  steadiness at 1,000: TOPs of the two halves of 500 share, by counting and by averaging the chances; ties at the 7th place')
    for arm in ARMS:
        mean = {key: np.mean([one[arm, key] for one in found]) for key in ('halves', 'halves, chances', 'tie', 'gap', 'gap, chances')}
        print(f'    {arm:<11} {mean["halves"]:.2f} and {mean["halves, chances"]:.2f} of 7; ties in {100 * mean["tie"]:.0f}% of targets; '
              f'7th less 8th {mean["gap"]:.3f}')
    print(f'  the spread of a difference in hits over {TARGETS} targets, if the draws are fair (reviewer\'s formula)')
    unit = 7 / numbers * (numbers - 7) / (numbers - 1)
    print(f'    one seven by itself: {(TARGETS * unit * 7 * (1 - 7 / numbers)) ** .5:.1f} about a mean of {TARGETS * 49 / numbers:.0f}')
    for one, two in (('exposure', 'closest'), ('exposure', 'start only'), ('exposure', 'end only'), ('exposure', 'LAST'),
                     ('exposure', 'frequency')):
        shared = np.array([len(some[one] & some[two]) for some in found])
        print(f'    {one} less {two:<11} share {shared.mean():.2f} of 7: spread {(TARGETS * 2 * (7 - shared).mean() * unit) ** .5:.1f}')
    ring = ((at == 0) | (at == np.array([rows - 1, cols - 1]))).any(axis=1)
    print(f'  boxes at the edge of the board: {100 * ring.mean():.0f}% of all;', '; '.join(
        f'{arm} TOP {100 * np.mean([ring[list(one[arm])].mean() for one in found]):.0f}%, '
        f'WORST {100 * np.mean([ring[list(one[arm, "worst"])].mean() for one in found]):.0f}%' for arm in ARMS[:2]))


def planted(kind: str, chance: float, seed: int, name: str = 'POWERBALL') -> np.ndarray:
    """An invented history in which each exit place's next number, by that chance, lies where the kind says; else it is drawn afresh.
    'goes on': the free box nearest the end of its step.  'stays near': a free box touching where it was."""
    rng, at, numbers = np.random.default_rng([99, seed]), boxes(name), av_games.GAMES[name].numbers
    draws = [rng.permutation(numbers)[:7] for _ in range(3)]
    while len(draws) < av_games.GAMES[name].draws:
        three, taken = at[np.array(draws[-3:])], []
        goal = three[2] + step_of(three)
        for place in range(7):
            free = np.setdiff1d(np.arange(numbers), taken)
            if rng.random() < chance:
                away = at[free] - (goal[place] if kind == 'goes on' else three[2][place])
                if kind == 'goes on':
                    free = free[[(away ** 2).sum(axis=1).argmin()]]
                else:
                    touching = np.abs(away).max(axis=1) == 1
                    free = free[touching] if touching.any() else free
            taken.append(int(rng.choice(free)))
        draws.append(np.array(taken))
    return np.array(draws)


def can_they_tell(histories: int = 12) -> None:
    """Whether the arms differ as they should when something is there. Hits above luck, in usual spreads of one seven."""
    spread, luck = (TARGETS * 7 * .2 * .8 * 28 / 34) ** .5, TARGETS * 1.4
    print(f'\nPLANTED WORLDS, Powerball, {histories} histories each, 300 simulated sevens a target: mean hits over 280, in usual spreads '
          f'of {spread:.1f}')
    print('  world' + ''.join(f'{arm:>12}' for arm in (*ARMS, 'LAST', 'frequency')))
    for what, kind, chance in (('fair', 'goes on', 0.), ('goes on, 1 in 10', 'goes on', .1), ('goes on, 1 in 5', 'goes on', .2),
                               ('stays near, 1 in 5', 'stays near', .2)):
        total = np.zeros(6)
        for seed in range(histories):
            for one in walk('POWERBALL', planted(kind, chance, seed), seed, 300, full=False):
                total += [len(one[arm] & one['drawn']) for arm in (*ARMS, 'LAST', 'frequency')]
        print(f'  {what:<20}' + ''.join(f'{(hits / histories - luck) / spread:>+12.1f}' for hits in total))
    print(f'  (the mean of {histories} fair histories itself strays by about {1 / histories ** .5:.1f})')


if __name__ == '__main__':
    print('INVENTED DRAWS ONLY.')
    check_capture()
    steps()
    for each in BOARDS:
        behaviour(each)
    can_they_tell()
