"""R-062 (PCF), the owner's settings of 29 December 2026, 17:00, on FAIR INVENTED DRAWS ONLY: how it behaves, never how well it forecasts.

A field: chance 100% at the centre, falling in a straight line to 0% at its radius. Radii: 10% to 100% of the circle through a box's
corners (the outer circle, 0.707 of a box; the inner circle, touching its sides, is 71% of that). Asked once a field, at the closest
point. The number a particle starts from is left alone at the start: at 100% it would always catch it. Edges: WRAPPED (BOUNCED for one
line).
THREE LAUNCHES, all from earlier draws only:
  MOVES    the last draw's seven, in exit order; direction: that exit place's last two moves, the newer counting double.
  HABIT    the same starts; direction: one of the moves made the other times that number came, to what came next in the same exit place,
           picked by chance for each simulated seven.
  RANKED   the seven most drawn in the last 25 draws, most drawn first; direction as HABIT.
Run from a_p_r_i_r_DEV, PYTHONPATH=src:src/methods:DB/system:DB/AV:<this folder>:   python3 -B radii_and_launches.py"""
from functools import lru_cache
from math import gcd

import numpy as np

import av_games
import av_invented
from design_questions import BOARDS, boxes

GAME, TICKETS, TARGETS, WINDOW, OUTER, FAR = 'POWERBALL', 500, 50, 25, .5 ** .5, 60.
AT, SIZE = boxes(GAME), np.array(BOARDS[GAME], dtype=float)
NUMBERS = len(AT)


@lru_cache(maxsize=None)
def fields(start: int, down: int, across: int, radius: float, edge: str) -> tuple:
    """The fields met, in order, from a number's centre in a direction: (numbers, chances, how far along)."""
    way, reach = np.array([down, across]) / np.hypot(down, across), int(FAR / SIZE.min()) + 2
    tiles = np.stack(np.meshgrid(np.arange(-reach, reach + 1), np.arange(-reach, reach + 1), indexing='ij'), axis=-1).reshape(-1, 1, 2)
    away = np.where((tiles % 2 == 1) & (edge == 'BOUNCED'), SIZE - 1 - AT, AT) + tiles * SIZE - AT[start]
    along = away @ way
    off = np.sqrt(np.maximum((away ** 2).sum(axis=2) - along ** 2, 0))
    off[off < 1e-6] = 0
    met = (off < radius) & (along > 1e-9) & (along < FAR)
    order = np.argsort(along[met], kind='stable')
    return np.broadcast_to(np.arange(NUMBERS), met.shape)[met][order], (1 - off[met] / radius)[order], along[met][order]


def simulate(starts, choices, radius: float, edge: str, rng) -> tuple:
    """((TICKETS, 7) numbers caught, mean fields asked, mean boxes flown, share caught dead centre). choices[k]: particle k's moves."""
    free, taken = np.ones((TICKETS, NUMBERS), dtype=bool), np.full((TICKETS, 7), -1)
    asked, flown, dead, caught_all = 0., 0., 0, 0
    for turn, (start, moves) in enumerate(zip(starts, choices, strict=True)):
        picks = rng.integers(len(moves), size=TICKETS)
        for pick in np.unique(picks):
            rows, (down, across) = np.flatnonzero(picks == pick), moves[pick]
            if (down, across) == (0, 0):                                  # it does not move: caught where it is, if that is free
                stay = rows[free[rows, start]]
                taken[stay, turn] = start
                rows = np.setdiff1d(rows, stay)
                (down, across) = [(0, 1), (1, 0), (0, -1), (-1, 0)][rng.integers(4)]
            if len(rows):
                part = gcd(int(down), int(across))
                who, chance, along = fields(int(start), int(down) // part, int(across) // part, radius, edge)
                open_to = free[np.ix_(rows, who)]
                hit = (rng.random(open_to.shape) < chance) & open_to
                ok, first = hit.any(axis=1), hit.argmax(axis=1)
                taken[rows[ok], turn] = who[first[ok]]
                asked += np.cumsum(open_to, axis=1)[np.flatnonzero(ok), first[ok]].sum()
                flown += along[first[ok]].sum()
                dead += (chance[first[ok]] == 1).sum()
                caught_all += ok.sum()
        lost = np.flatnonzero(taken[:, turn] < 0)
        for one in lost:                                                  # nothing free on its whole round: any free number
            taken[one, turn] = rng.choice(np.flatnonzero(free[one]))
        free[np.arange(TICKETS), taken[:, turn]] = False
    return taken, asked / caught_all, flown / caught_all, dead / caught_all


def launches(draws: np.ndarray, target: int) -> dict:
    """{launch: (starts, the moves each may make)} from the draws before the target."""
    place = AT.astype(int)
    three = place[draws[target - 3:target]]
    onward = {number: [] for number in range(NUMBERS)}
    for one, two in zip(draws[:target - 1], draws[1:target], strict=True):
        for number, after in zip(one, two, strict=True):
            onward[number].append(tuple(place[after] - place[number]))
    counts = np.bincount(draws[target - WINDOW:target].ravel(), minlength=NUMBERS)
    ranked = np.argsort(-counts, kind='stable')[:7]
    last = draws[target - 1]
    return {'MOVES': (last, [[tuple(2 * (three[2][k] - three[1][k]) + three[1][k] - three[0][k])] for k in range(7)]),
            'HABIT': (last, [onward[number] or [(0, 1)] for number in last]),
            'RANKED': (ranked, [onward[number] or [(0, 1)] for number in ranked])}


def main() -> None:
    print(f'FAIR INVENTED DRAWS ONLY. {GAME} 7x5, two histories, the last {TARGETS} targets one after another, '
          f'{TICKETS} simulated sevens each.')
    print('                    asked  flown  dead    numbers  commonest   TOP like  TOP like    TOP changed from')
    print('launch  radius      fields boxes  centre  reached  seven       LAST      frequency   one draw to the next')
    for launch, edge in (('MOVES', 'WRAPPED'), ('HABIT', 'WRAPPED'), ('RANKED', 'WRAPPED'), ('MOVES', 'BOUNCED')):
        for tenth in range(1, 11):
            kept, radius = [], OUTER * tenth / 10
            for history in (1, 2):
                draws, before = np.array(av_invented.history(av_games.GAMES[GAME], history)[0]) - 1, None
                for target in range(len(draws) - TARGETS, len(draws)):
                    starts, moves = launches(draws, target)[launch]
                    taken, asked, flown, dead = simulate(starts, moves, radius, edge, np.random.default_rng([history, target, tenth]))
                    count = np.bincount(taken.ravel(), minlength=NUMBERS)
                    top = set(np.argsort(-count, kind='stable')[:7].tolist())
                    often = set(np.argsort(-np.bincount(draws[:target].ravel(), minlength=NUMBERS), kind='stable')[:7].tolist())
                    same = np.unique(np.sort(taken, axis=1), axis=0, return_counts=True)[1].max() / TICKETS
                    kept.append((asked, flown, 100 * dead, (count > 0).sum(), 100 * same, len(top & set(draws[target - 1].tolist())),
                                 len(top & often), 7 - len(top & before) if before else np.nan))
                    before = top
            m = np.nanmean(kept, axis=0)
            print(f'{launch:<7} {10 * tenth:3d}% {edge[0]}     {m[0]:5.1f} {m[1]:6.1f} {m[2]:6.0f}% {m[3]:8.1f} '
                  f'{m[4]:8.0f}% {m[5]:12.2f} {m[6]:9.2f} {m[7]:14.2f}')
    print('(W wrapped, B bounced. By luck a seven shares 1.40 with another. LAST itself changes 5.6 of 7 from draw to draw.)')
    print('The seven most drawn, by how many draws are looked back on: how many of the seven change from one draw to the next')
    draws = np.array(av_invented.history(av_games.GAMES[GAME], 1)[0]) - 1
    for window in (5, 10, 25, 50, 100, 250):
        sevens = [set(np.argsort(-np.bincount(draws[max(0, target - window):target].ravel(), minlength=NUMBERS), kind='stable')[:7].tolist())
                  for target in range(260, 454)]
        print(f'  the last {window:3d}: {np.mean([7 - len(a & b) for a, b in zip(sevens, sevens[1:], strict=False)]):.2f} of 7')


if __name__ == '__main__':
    main()
