"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: the owner's variation (29 December 2026, 17:49), "the seven drawn most often in the draws 0..x
where x+1 is the draw being predicted", and the like for the vectors. How much do the forecasts repeat themselves?

RECENT: the last 25 draws for the starts; for the vectors, each move counting half of the one three later. WHOLE: every draw before the
target, all counting alike. Moves are measured the shorter way round; wrapped; fields 60% of the outer circle.   Run as any_angle.py."""
import numpy as np

import av_games
import av_invented
from any_angle import OUTER, simulate
from design_questions import BOARDS, boxes
from methods_example import fading

TARGETS = 200


def starts_of(draws: np.ndarray, target: int, kind: str, numbers: int) -> tuple:
    """(the seven to start from, the exit place each last came in)."""
    if kind == 'LAST':
        return draws[target - 1], np.arange(7)
    counts = np.bincount(draws[target - 25 if kind == 'MOST recent' else 0:target].ravel(), minlength=numbers)
    seven = np.argsort(-counts, kind='stable')[:7]
    return seven, np.array([np.argwhere(draws[:target] == one)[-1][1] for one in seven])


def main() -> None:
    print('FAIR INVENTED DRAWS ONLY. One history a game, the last 200 targets. Numbers of the TOP seven that change from one draw to the '
          'next,\nand how many it shares with the last draw. (By luck two sevens share 1.40 and 1.04. LAST itself changes 5.6 and 6.0.)')
    for name, (rows, cols) in BOARDS.items():
        numbers, place, size = av_games.GAMES[name].numbers, boxes(name), np.array([rows, cols], dtype=float)
        draws = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
        steps = place[draws[1:]] - place[draws[:-1]]
        steps = steps - size * np.round(steps / size)
        print(name)
        for start in ('LAST', 'MOST recent', 'MOST whole'):
            for memory in ('recent', 'whole') if start == 'LAST' else (start.split()[1],):
                average = fading if memory == 'recent' else (lambda moves: moves.mean(axis=0))
                for vector in ('ONWARD', 'BACK', 'OWN', 'ANY') if memory == start.split()[-1] or start == 'LAST' and memory == 'recent' \
                        else ('ONWARD', 'BACK', 'OWN'):
                    kept, before, begun = [], None, None
                    for target in range(len(draws) - TARGETS, len(draws)):
                        seven, came = starts_of(draws, target, start, numbers)
                        past = steps[:target - 1]
                        if vector == 'ANY':
                            turn = np.random.default_rng(target).random(360) * 2 * np.pi
                            moves = [np.stack([np.sin(turn), np.cos(turn)], axis=1)] * 7
                        elif vector == 'OWN':
                            earlier = [past[draws[:target - 1] == one] for one in seven]
                            moves = [[average(one) if len(one) else np.zeros(2)] for one in earlier]
                        else:
                            moves = [[(1 if vector == 'ONWARD' else -1) * average(past[:, one])] for one in came]
                        found = simulate(name, seven, moves, OUTER * .6, False, target)[0]
                        top = set(np.argsort(-np.bincount(found.ravel(), minlength=numbers), kind='stable')[:7].tolist())
                        kept.append((7 - len(top & before) if before else np.nan, len(top & set(draws[target - 1].tolist())),
                                     7 - len(set(seven.tolist()) & begun) if begun else np.nan))
                        before, begun = top, set(seven.tolist())
                    m = np.nanmean(kept, axis=0)
                    print(f'   start {start:<12} vector {vector:<7} {"" if vector == "ANY" else memory:<7} changes {m[0]:.1f} of 7 '
                          f'(its starts {m[2]:.1f}); shares {m[1]:.2f} with LAST')


if __name__ == '__main__':
    main()
