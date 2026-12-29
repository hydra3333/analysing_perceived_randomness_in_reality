"""R-062 (PCF): PATHS AT ANY ANGLE, as the owner pictures it (29 December 2026, 17:13). FAIR INVENTED DRAWS ONLY: how it behaves.

A draw tells which box a number is, not where in the box a ball lay. So LOOSE: a particle starts anywhere in its box and aims at anywhere in
the box its move goes to; any angle can come of it, and a path can clip any part of a circle. CENTRE: centre to centre, as tried before.
THE MOVES, all from earlier draws:
  HABIT   one of the moves made the other times the number came, to what came next in the same exit place, picked by chance
  MOVES   that exit place's last two moves, the newer counting double
  FADING  the average of all that exit place's moves, each counting half of the one three moves later: an angle of its own, one a draw
Every start is the last draw's seven. Radii are tenths of the outer circle (0.707 of a box); the inner circle is 71%. Wrapped.
Run from a_p_r_i_r_DEV, PYTHONPATH=src:src/methods:DB/system:DB/AV:<this folder>:   python3 -B any_angle.py"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

import numpy as np

import av_games
import av_invented
from design_questions import BOARDS, boxes

OUTER, TICKETS, TARGETS, FAR = .5 ** .5, 10000, 100, 2000.
HERE = Path(__file__).resolve().parent


def built():
    """fly.c, made ready."""
    made = Path(tempfile.mkdtemp()) / 'fly.so'
    subprocess.run(['gcc', '-O3', '-shared', '-fPIC', '-o', str(made), str(HERE / 'fly.c'), '-lm'], check=True)
    return ctypes.CDLL(str(made)).fly


FLY = built()


def simulate(name: str, starts, moves: list, radius, loose: bool, seed: int, bounce: bool = False, tickets: int = TICKETS) -> tuple:
    """radius: one for all, or each number's own.
    ((tickets, 7) numbers from 0; fields asked, boxes flown, part of the radius off the centre, dead centre, never caught)."""
    rows, cols = BOARDS[name]
    count = np.array([len(one) for one in moves], dtype=np.int32)
    first, flat = (np.cumsum(count) - count).astype(np.int32), np.array([move for one in moves for move in one], dtype=float).ravel()
    taken, told = np.empty((tickets, 7), dtype=np.int32), np.zeros(6)

    def of(array, kind):
        return array.ctypes.data_as(ctypes.POINTER(kind))
    each = np.broadcast_to(np.asarray(radius, dtype=float), av_games.GAMES[name].numbers).copy()
    FLY(tickets, rows, cols, av_games.GAMES[name].numbers, of(np.array(starts, dtype=np.int32), ctypes.c_int), of(first, ctypes.c_int),
        of(count, ctypes.c_int), of(flat, ctypes.c_double), of(each, ctypes.c_double),
        int(bounce), int(loose), ctypes.c_double(FAR), ctypes.c_uint64(seed), of(taken, ctypes.c_int), of(told, ctypes.c_double))
    return taken, told[0] / told[3], told[1] / told[3], told[2] / told[3], told[4] / told[3], told[5] / (7 * tickets)


def moves_of(name: str, draws: np.ndarray, target: int, kind: str) -> list:
    """For each of the last draw's seven, the moves it may make (down, across), from the draws before the target."""
    place, last = boxes(name), draws[target - 1]
    if kind == 'HABIT':
        before, after = draws[:target - 1], draws[1:target]
        return [place[after[before == number]] - place[number] if (before == number).any() else np.zeros((1, 2)) for number in last]
    steps = place[draws[1:target]] - place[draws[:target - 1]]
    if kind == 'MOVES':
        return [[(2 * steps[-1, k] + steps[-2, k]) / 3] for k in range(7)]
    weigh = 2. ** (-np.arange(len(steps))[::-1] / 3)
    return [[(weigh[:, None] * steps[:, k]).sum(axis=0) / weigh.sum()] for k in range(7)]


def main() -> None:
    name, held = 'POWERBALL', {}
    draws = {history: np.array(av_invented.history(av_games.GAMES[name], history)[0]) - 1 for history in (1, 2)}
    print(f'FAIR INVENTED DRAWS ONLY. {name} 7x5, wrapped, two histories, the last {TARGETS} targets, {TICKETS:,} simulated sevens each.')
    print('                       fields  boxes  dead    off the   commonest  TOP like  TOP changed    two seeds')
    print('move    path   radius  asked   flown  centre  centre    seven      LAST      draw to draw   agree on')
    for kind, loose in (('HABIT', False), ('HABIT', True), ('MOVES', True), ('FADING', False), ('FADING', True)):
        for tenth in (1, 2, 3, 5, 7, 10):
            kept = []
            for history, one in draws.items():
                before = None
                for target in range(len(one) - TARGETS, len(one)):
                    moves, tops = moves_of(name, one, target, kind), []
                    for seed in (1, 2):
                        found = simulate(name, one[target - 1], moves, OUTER * tenth / 10, loose,
                                         1000003 * target + 101 * history + seed)
                        tops.append(set(np.argsort(-np.bincount(found[0].ravel(), minlength=35), kind='stable')[:7].tolist()))
                    same = np.unique(np.sort(found[0][:1000], axis=1), axis=0, return_counts=True)[1].max() / 10
                    kept.append((*found[1:5], same, len(tops[0] & set(one[target - 1].tolist())),
                                 7 - len(tops[0] & before) if before else np.nan, len(tops[0] & tops[1]), found[5]))
                    before = tops[0]
            m = held[kind, loose, tenth] = np.nanmean(kept, axis=0)
            print(f'{kind:<7} {"loose" if loose else "centre":<6} {10 * tenth:3d}%  {m[0]:6.1f} {m[1]:7.1f} '
                  f'{100 * m[3]:6.0f}% {100 * m[2]:7.0f}% '
                  f'{m[4]:9.0f}% {m[5]:10.2f} {m[6]:11.2f} {m[7]:13.2f}' + (f'   never caught {100 * m[8]:.2f}%' if m[8] else ''))
    print('(off the centre: how far from it the path passed the field that caught it, as a part of the radius. By luck a seven shares 1.40')
    print(' with LAST; LAST itself changes 5.6 of 7 from draw to draw.)')
    one, place = draws[1][:400], boxes(name)
    weigh = 2. ** (-np.arange(399)[::-1] / 3)
    usual = (weigh[:, None, None] * place[one[:-1]]).sum(axis=0) / weigh.sum()
    apart = np.array([move[0] for move in moves_of(name, one, 400, 'FADING')]) * weigh.sum() - (place[one[-1]] - usual)
    print(f'FADING is the line from where that exit place has been of late (the same fading average, of its earlier places) through where '
          f'it is\nnow, carried on: the two differ by {np.abs(apart).max():.0e} of a box.')


if __name__ == '__main__':
    main()
