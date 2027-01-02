"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: how long is ALL of B's work on a draw, and what would C save?

b_in_c.py measured the flying alone. This measures the whole of it, as the design has it (exchange/PCF/DESIGN/pcf_design_trial.py):
preparing a draw, every flight of every repeat, the bins of the chances, the tally, the counts, the tickets, and putting it all in the
database. Four times, each with one more gain than the one before:
  1. the flying in NumPy, as the trial has it;
  2. the bins counted once at the end of each piece of path, not at every step;
  3. ANY's 360 paths made once for a board and draw, and shifted to each starting number: on a wrapped board they are alike;
  4. one piece at a time in C (b_whole.c), all else the same.
The four databases must hold the same rows; the chances added up, whose order of adding differs, are held to a millionth. Cloud, gcc, one
core.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:../exchange/PCF/PREVIEW:../exchange/PCF/DESIGN:
    python3 -B ../exchange/CLAUDE_WEB_TOOLS/pcf_r062/b_whole_speed.py <draws of each game> [repeats]"""
import ctypes
import subprocess
import sys
import tempfile
from pathlib import Path
from time import perf_counter

import numpy as np

import pcf_design_trial as trial

HERE, old = Path(__file__).resolve().parent, trial.old


def built():
    made = Path(tempfile.mkdtemp()) / 'b_whole.so'
    subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-o', str(made), str(HERE / 'b_whole.c')], check=True)
    piece = ctypes.CDLL(str(made)).piece
    piece.restype = ctypes.c_int64
    whole = ctypes.c_int64
    piece.argtypes = [whole, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, whole, ctypes.c_void_p, whole,
                      ctypes.c_void_p, whole] + [ctypes.c_void_p] * 4 + [whole, whole, ctypes.c_void_p]
    return piece


PIECE = built()


def many(pieces: list, turn, radius: np.ndarray, dice: trial.Rows, inner) -> tuple:
    """As pcf_design_trial.many, but that `inner` flies one piece of one particle's path."""
    repeats, particles = dice.repeats, len(pieces)
    taken, caught = np.zeros((repeats, len(radius)), dtype=bool), np.zeros((repeats, particles), dtype=np.int64)
    used, bins, again, most, passed = np.zeros(repeats, dtype=np.int64), np.zeros((11, 4)), 0, 1, 0
    for particle, piece in enumerate(pieces):
        flying, at, through = np.arange(repeats), 0, np.zeros(repeats, dtype=bool)
        way = turn[:, particle].copy() if turn is not None else np.zeros(repeats, dtype=np.int64)
        while len(flying):
            if at and at % old.PARTS == 0:
                again, most = again + (len(flying) if at == old.PARTS else 0), max(most, at // old.PARTS + 1)
            near, number = piece(at, np.unique(way) if turn is not None else None)
            while used[flying].max() + near.shape[1] > dice.values.shape[1]:
                dice.more()
            flying, way = inner(flying, way, near, number, radius, dice.values, used, taken, through, caught, particle, bins)
            at += 1
        passed += int(through.sum())
    return caught, bins, (repeats * particles, again, most, passed)


def in_numpy(flying, way, near, number, radius, dice, used, taken, through, caught, particle, bins) -> tuple:
    """One piece, every repeat a step at a time; the bins are counted once, at the end of the piece."""
    asked, those_hit, passed = [], [], []
    for step in range(near.shape[1]):
        if near.shape[0] == 1:
            what = number[0, step]
            if not near[0, step] < radius[what]:
                continue
            met, what = slice(None), np.full(len(flying), what)
            chance = np.full(len(flying), 1 - near[0, step] / radius[what[0]])
            who = flying
        else:
            off, label = near[way, step], number[way, step]
            met = np.flatnonzero(off < radius[label])
            if not len(met):
                continue
            who, what = flying[met], label[met]
            chance = 1 - off[met] / radius[what]
        gone = taken[who, what]
        if gone.any():
            passed.append(chance[gone])
            through[who[gone]] = True
            free = ~gone
            who, what, chance = who[free], what[free], chance[free]
            met = np.flatnonzero(free) if isinstance(met, slice) else met[free]
            if not len(who):
                continue
        hit = dice[who, used[who]] < chance
        used[who] += 1
        asked.append(chance)
        those_hit.append(chance[hit])
        caught[who[hit], particle], taken[who[hit], what[hit]] = what[hit], True
        keep = np.ones(len(flying), dtype=bool)
        keep[np.flatnonzero(hit) if isinstance(met, slice) else met[hit]] = False
        flying, way = flying[keep], way[keep]
        if not len(flying):
            break
    for column, some in ((0, asked), (1, those_hit), (3, passed)):
        if some:
            one = np.concatenate(some)
            tenth = np.where(one == 1, 10, (10 * one).astype(np.int64))
            bins[:, column] += np.bincount(tenth, minlength=11)
            if column == 0:
                bins[:, 2] += np.bincount(tenth, weights=one, minlength=11)
    return flying, way


def in_c(flying, way, near, number, radius, dice, used, taken, through, caught, particle, bins) -> tuple:
    left = PIECE(len(flying), flying.ctypes.data, way.ctypes.data, near.ctypes.data, number.ctypes.data, near.shape[1],
                 radius.ctypes.data, len(radius), dice.ctypes.data, dice.shape[1], used.ctypes.data, taken.ctypes.data,
                 through.ctypes.data, caught.ctypes.data, caught.shape[1], particle, bins.ctypes.data)
    return flying[:left], way[:left]


class Whole:
    """A board without empty boxes or a history: what old.Path_ needs to find the boxes along a path, empty ones too."""

    def __init__(self, board: old.Board) -> None:
        self.rows, self.cols, self.numbers = board.rows, board.cols, board.rows * board.cols


def shifted(tables: dict, board: old.Board, number: int, at: int, used: np.ndarray, rank: list, reach: float) -> tuple:
    """As pcf_design_trial.turned, but the paths are found once, from the first box, and then shifted to the starting number."""
    first = ('first', at)
    rows, cols, near, whole, made = tables.setdefault(first, (*(np.zeros((360, 1), dtype=np.int64) for _ in range(2)),
                                                              np.full((360, 1), 9.), np.full((360, 1), -1, dtype=np.int64), set()))
    wanted = set(used.tolist()) - made
    if wanted:
        found, blank = {}, Whole(board)
        for turn in wanted:
            down, across = trial.heading(turn)
            found[turn] = old.Path_(0, blank, 0, old.atan2(down, across), (down, across), [], reach, [0] * blank.numbers).piece(at)
        width = max(near.shape[1], max(map(len, found.values())))
        wide = [np.zeros((360, width), dtype=np.int64), np.zeros((360, width), dtype=np.int64), np.full((360, width), 9.),
                np.full((360, width), -1, dtype=np.int64)]
        for new, one in zip(wide, (rows, cols, near, whole)):
            new[:, :one.shape[1]] = one
        rows, cols, near, whole = wide
        for turn, its in found.items():
            for new, column in ((rows, 3), (cols, 4), (near, 6), (whole, 1)):
                new[turn, :len(its)] = [one[column] for one in its]
        tables[first] = rows, cols, near, whole, made | wanted
        for key in [key for key in tables if key[0] != 'first' and key[1] == at]:
            del tables[key]
    if (number, at) not in tables:
        label = (number // board.cols + rows) % board.rows * board.cols + (number % board.cols + cols) % board.cols
        off = np.where(label < board.numbers, near, 9.)
        label = np.where(label < board.numbers, label, 0)
        for turn in np.flatnonzero(((whole[:, 1:] == whole[:, :-1]) & (whole[:, 1:] >= 0)).any(axis=1)):  # met at the same instant
            order = np.lexsort((cols[turn], rows[turn], np.array(rank)[label[turn]], np.where(whole[turn] < 0, 1 << 60, whole[turn])))
            off[turn], label[turn] = off[turn, order], label[turn, order]
        tables[number, at] = np.ascontiguousarray(off), np.ascontiguousarray(label)
    return tables[number, at]


def main(draws: int, repeats: int) -> None:
    folder, whole = Path(tempfile.mkdtemp()), {}
    first, plain = trial.many, trial.turned
    forms = {'1. NumPy, as in the trial': (first, plain),
             '2. and the bins at the end of a piece': (lambda *given: many(*given, in_numpy), plain),
             "3. and ANY's paths made once": (lambda *given: many(*given, in_numpy), shifted),
             '4. and the flying in C': (lambda *given: many(*given, in_c), shifted)}
    for game in old.BOARDS:
        answers = {}
        for form, (work, paths) in forms.items():
            trial.turned, spent = paths, [0.]

            def timed(*given, work=work, spent=spent):
                begun = perf_counter()
                found = work(*given)
                spent[0] += perf_counter() - begun
                return found
            trial.many = timed
            book = trial.Book(folder / 'b.sqlite', game, 'R062B', repeats)
            last = len(book.numbers) - 1
            did = book.run(trial.WHOLE, last, last + 1 - draws)
            answers[form] = {name: book.base.execute(
                f"SELECT * FROM {name} ORDER BY 1, 2, 3{', 4, 5, 6, 7' if name == 'chance_bin' else ''}").fetchall()
                for name in ('capture_count', 'flight_tally', 'ticket', 'example_ticket', 'chance_bin')}
            each = did['seconds'] / draws
            whole[form] = whole.get(form, 0) + each
            base = answers['1. NumPy, as in the trial']
            same = all(answers[form][name] == base[name] for name in base if name != 'chance_bin')
            bins = len(answers[form]['chance_bin']) == len(base['chance_bin']) and all(
                a[:9] + a[10:] == b[:9] + b[10:] and abs(a[9] - b[9]) < 1e-6 for a, b in zip(answers[form]['chance_bin'],
                                                                                             base['chance_bin']))
            print(f'{game}, {repeats:,} repeats, {form}: {each:.1f} s a draw, of which flying {spent[0] / draws:.1f} s; rows '
                  f'{"the same" if same and bins else "DIFFERENT"}; checks {did["faults"] or "all sound"}', flush=True)
    for form, each in whole.items():
        print(f'BOTH GAMES, 201 draws, one worker, {form}: {each * 201 / 60:.0f} minutes; a new draw of each: {each:.0f} s')


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 10000)
