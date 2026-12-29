"""R-062 (PCF): the start and vector methods worked through on a FAIR INVENTED HISTORY, as shown to the owner (29 December 2026, 17:41).
Run as any_angle.py.   Angles are from straight right, turning towards the bottom of the board."""
import numpy as np

import av_games
import av_invented
from design_questions import boxes

draws, place = np.array(av_invented.history(av_games.GAMES['POWERBALL'], 1)[0]) - 1, boxes('POWERBALL')


def fading(rows: np.ndarray) -> np.ndarray:
    """The average of rows, oldest first, each counting half of the one three later."""
    weigh = 2. ** (-np.arange(len(rows))[::-1] / 3)
    return (weigh[:, None] * rows).sum(axis=0) / weigh.sum()


def angle(move: np.ndarray) -> float:
    """Degrees, 0 right, 90 down."""
    return float(np.degrees(np.arctan2(move[0], move[1])) % 360)


def vectors(target: int, number: int, exit_place: int, way_round: bool) -> dict:
    """ONWARD, BACK and OWN for a start, from the draws before the target: (down, across). way_round: moves the shorter way round."""
    past = draws[:target]
    steps = place[past[1:]] - place[past[:-1]]
    if way_round:
        steps = steps - np.array([7, 5]) * np.round(steps / np.array([7, 5]))
    onward = fading(steps[:, exit_place])
    return {'recent': steps[-5:, exit_place].astype(int).tolist(), 'onward': onward, 'back': -onward,
            'own': fading(steps[past[:-1] == number])}


if __name__ == '__main__':
    target = 420
    print('FAIR INVENTED DRAWS ONLY. The last draw, in exit order:', (draws[target - 1] + 1).tolist())
    counts = np.bincount(draws[target - 25:target].ravel(), minlength=35)
    ranked = np.argsort(-counts, kind='stable')[:7]
    print('The seven most drawn in the last 25, and how often:', [(int(one) + 1, int(counts[one])) for one in ranked])
    for way_round in (False, True):
        print('Moves measured', 'the shorter way round' if way_round else 'straight across the board')
        for turn in range(7):
            number = int(draws[target - 1, turn])
            found = vectors(target, number, turn, way_round)
            print(f'  exit place {turn + 1}: its last six numbers {(draws[target - 6:target, turn] + 1).tolist()}, '
                  f'moves (down, right) {found["recent"]};\n'
                  f'      starts at {number + 1}; onward {angle(found["onward"]):.0f}, back {angle(found["back"]):.0f}, '
                  f'own {angle(found["own"]):.0f} degrees ({(draws[:target - 1] == number).sum()} past moves)')
