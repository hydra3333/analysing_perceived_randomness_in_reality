"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: can the number of repeats be any number, and what does it cost?

1. The repeats flown in batches must give the same rows as all at once: each batch begins its own row of each block of random numbers, by
   PCG64's own way of jumping ahead. So a large number needs no more memory than one batch.
2. The time of one draw, all of B's work, for several numbers of repeats, in plain Python and in C, in batches of 10,000.
Cloud, one core. Run as b_whole_speed.py:   python3 -B b_repeats.py"""
import hashlib
import sys
import tempfile
from pathlib import Path

import numpy as np

import b_whole_speed as speed
import pcf_design_trial as trial

old = trial.old


class Batch(trial.Rows):
    """Rows begin + 1 to begin + repeats of a run of random numbers, without the rows before them."""

    def __init__(self, name: tuple, begin: int, repeats: int) -> None:
        self.begin = begin
        super().__init__(name, repeats)

    def more(self) -> None:
        words = '|'.join(str(word) for word in ('PCF', *self.name, 'block', self.values.shape[1] // old.BLOCK))
        source = np.random.PCG64(int.from_bytes(hashlib.sha256(words.encode('ascii')).digest(), 'big'))
        source.advance(old.BLOCK * self.begin)
        raw = source.random_raw(old.BLOCK * self.repeats)
        self.values = np.hstack([self.values, ((raw >> np.uint64(11)) * 2. ** -53).reshape(self.repeats, old.BLOCK)])


def in_batches(size: int, inner):
    """speed.many, for `size` repeats at a time; what the batches give is put together or added up."""
    def many(pieces, turn, radius, dice) -> tuple:
        caught, bins, tally = [], np.zeros((11, 4)), (0, 0, 1, 0)
        for begin in range(0, dice.repeats, size):
            some = min(size, dice.repeats - begin)
            if (dice.name, begin) not in kept:
                kept[dice.name, begin] = Batch(dice.name, begin, some)
            one = kept[dice.name, begin]
            its = speed.many(pieces, None if turn is None else turn[begin:begin + some], radius, one, inner)
            caught.append(its[0])
            bins = bins + its[1]
            tally = tally[0] + its[2][0], tally[1] + its[2][1], max(tally[2], its[2][2]), tally[3] + its[2][3]
        return np.concatenate(caught), bins, tally
    kept = {}
    return many


def made(game: str, repeats: int, many) -> tuple:
    """(the rows of one draw, the seconds it took)."""
    trial.many, trial.turned = many, speed.shifted
    book = trial.Book(Path(tempfile.mkdtemp()) / 'b.sqlite', game, 'R062B', repeats)
    last = len(book.numbers) - 1
    did = book.run(trial.WHOLE, last, last)
    assert not did['faults'], did['faults']
    return {name: book.base.execute(f'SELECT * FROM {name} ORDER BY {order}').fetchall() for name, order in (
        ('capture_count', '1, 2, 3'), ('flight_tally', '1, 2'), ('ticket', '1, 2'), ('example_ticket', '1, 2'),
        ('chance_bin', '1, 2, 3, 4, 5, 6, 7'))}, did['seconds']


def alike(a: dict, b: dict) -> bool:
    bins = all(one[:9] + one[10:] == two[:9] + two[10:] and abs(one[9] - two[9]) < 1e-6
               for one, two in zip(a['chance_bin'], b['chance_bin'], strict=True))
    return bins and all(a[name] == b[name] for name in a if name != 'chance_bin')


def main() -> None:
    for game in old.BOARDS:
        whole, _ = made(game, 5000, lambda *given: speed.many(*given, speed.in_c))
        for size in (5000, 2000, 777):
            some, _ = made(game, 5000, in_batches(size, speed.in_c))
            print(f'{game}, 5,000 repeats all at once and in batches of {size:,}: {"the same rows" if alike(whole, some) else "DIFFERENT"}',
                  flush=True)
    for repeats in (1000, 10000, 50000):
        took = {form: sum(made(game, repeats, in_batches(10000, inner))[1] for game in old.BOARDS)
                for form, inner in (('plain Python', speed.in_numpy), ('C', speed.in_c)) if form == 'C' or repeats <= 10000}
        print(f'{repeats:,} repeats, a draw of both games, one worker: ' + ', '.join(f'{form} {one:.0f} s' for form, one in took.items()),
              flush=True)


if __name__ == '__main__':
    sys.exit(main())
