"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: the whole grid of the first pass, as the owner settled it on 29 December 2026 (17:52),
tried for behaviour: does every setting work, how far do particles fly, are any never caught, and how unlike are the forecasts?

STARTS   LAST; MOST and LEAST drawn, RECENT (the last 25 draws) or WHOLE (every draw before the target)
VECTORS  ONWARD, BACK, OWN (recent: fading, half every three moves; whole: all alike), ANY (by chance)
Recent goes with recent and whole with whole; LAST is tried with both. FIELDS: inner and outer circle, 20, 60 and 100% of each. Wrapped,
moves the shorter way round. The project's tie rule is not used here: ties go to the lower number.   Run as any_angle.py."""
import sys

import numpy as np

import av_games
import av_invented
from any_angle import simulate
from design_questions import BOARDS, boxes
from methods_example import fading

FIELDS = {(circle, part): size * part / 100 for circle, size in (('inner', .5), ('outer', .5 ** .5)) for part in (20, 60, 100)}
PAIRS = [('LAST', memory, vector) for memory in ('recent', 'whole') for vector in ('ONWARD', 'BACK', 'OWN')] \
    + [('LAST', '-', 'ANY')] + [(start, memory, vector) for start in ('MOST', 'LEAST') for memory in ('recent', 'whole')
                                for vector in ('ONWARD', 'BACK', 'OWN', 'ANY')]


def launched(name: str, draws: np.ndarray, target: int) -> dict:
    """{pair: (the seven, each one's possible moves)} from the draws before the target alone."""
    draws = draws[:target]
    numbers, place, size = av_games.GAMES[name].numbers, boxes(name), np.array(BOARDS[name], dtype=float)
    steps = place[draws[1:]] - place[draws[:-1]]
    steps = steps - size * np.round(steps / size)
    starts, found = {('LAST', memory): (draws[-1], np.arange(7)) for memory in ('recent', 'whole', '-')}, {}
    for memory, some in (('recent', draws[-25:]), ('whole', draws)):
        counts = np.bincount(some.ravel(), minlength=numbers)
        for start, sign in (('MOST', -1), ('LEAST', 1)):
            seven = np.argsort(sign * counts, kind='stable')[:7]
            came = [np.argwhere(draws == one) for one in seven]
            starts[start, memory] = seven, np.array([one[-1][1] if len(one) else 0 for one in came])
    turn = np.random.default_rng(target).random((7, 360)) * 2 * np.pi
    for pair in PAIRS:
        start, memory, vector = pair
        (seven, came), average = starts[start, memory], fading if memory == 'recent' else (lambda moves: moves.mean(axis=0))
        if vector == 'ANY':
            moves = [np.stack([np.sin(one), np.cos(one)], axis=1) for one in turn]
        elif vector == 'OWN':
            earlier = [steps[draws[:-1] == one] for one in seven]
            moves = [[average(one) if len(one) else np.zeros(2)] for one in earlier]
        else:
            moves = [[(1 if vector == 'ONWARD' else -1) * average(steps[:, one])] for one in came]
        found[pair] = seven, moves
    return found


def main(targets: int) -> None:
    print(f'FAIR INVENTED DRAWS ONLY. {len(PAIRS)} pairs of start and vector, {len(FIELDS)} fields: {len(PAIRS) * len(FIELDS)} settings '
          f'a game; one history a game, the last {targets} targets.')
    for name in BOARDS:
        draws = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
        flown, lost, change = (np.zeros((len(PAIRS), len(FIELDS))) for _ in range(3))
        alike, before = np.zeros((len(PAIRS) * len(FIELDS),) * 2), None
        for target in range(len(draws) - targets, len(draws)):
            now = np.zeros((len(PAIRS), len(FIELDS), av_games.GAMES[name].numbers))
            for row, (seven, moves) in enumerate(launched(name, draws, target).values()):
                for col, radius in enumerate(FIELDS.values()):
                    found = simulate(name, seven, moves, radius, False, target, tickets=2000)
                    now[row, col, np.argsort(-np.bincount(found[0].ravel(), minlength=now.shape[2]), kind='stable')[:7]] = 1
                    flown[row, col] += found[2] / targets
                    lost[row, col] += 100 * found[5] / targets
            if before is not None:
                change += (7 - (now * before).sum(axis=2)) / (targets - 1)
            before, flat = now, now.reshape(-1, now.shape[2])
            alike += flat @ flat.T / targets
        print(f'\n{name}: boxes flown; of the TOP seven, how many change from draw to draw; never caught, in 100 (where any)')
        print(' ' * 24 + ''.join(f'{circle + " " + str(part) + "%":>17}' for circle, part in FIELDS))
        for row, (start, memory, vector) in enumerate(PAIRS):
            print(f'{start:<6}{memory:<7}{vector:<9}' + ''.join(
                f'{flown[row, col]:>8.1f}{change[row, col]:>5.1f}' + (f' {lost[row, col]:3.1f}' if lost[row, col] >= .05 else '    ')
                for col in range(len(FIELDS))))
        pairs = alike[np.triu_indices(len(alike), 1)]
        print(f'Any two of the {len(alike)} settings share {pairs.mean():.2f} of 7 on average; '
              f'{100 * (pairs > 5).mean():.1f}% of the pairs share more than 5')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 100)
