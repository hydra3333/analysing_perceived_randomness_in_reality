"""Where A's time goes: the preview program run on its last draws, with a clock around each of its parts. Cloud, invented draws.

From a_p_r_i_r_DEV: PYTHONPATH=src:DB/AV python3 -B ../exchange/PCF/PREVIEW/pcf_where_time_goes.py <folder for the samples> [draws]
Each part's time is its own, without the parts it calls. The clocks themselves cost a little, mostly in "flying".
"""
import hashlib
import io
import sqlite3
import sys
from contextlib import redirect_stdout
from pathlib import Path
from time import perf_counter

import numpy as np

import pcf_preview as preview

OWN, CALLS, INSIDE = {}, {}, []


def clocked(part: str, what):
    """`what`, with its own time added to its part."""
    def run(*args, **more):
        INSIDE.append(0.)
        begun = perf_counter()
        try:
            return what(*args, **more)
        finally:
            took = perf_counter() - begun
            OWN[part] = OWN.get(part, 0.) + took - INSIDE.pop()
            CALLS[part] = CALLS.get(part, 0) + 1
            if INSIDE:
                INSIDE[-1] += took
    return run


class Base(sqlite3.Connection):
    execute = clocked('writing the database', sqlite3.Connection.execute)
    executemany = clocked('writing the database', sqlite3.Connection.executemany)
    commit = clocked('writing the database', sqlite3.Connection.commit)


def block_of(name: str) -> list:
    raw = np.random.PCG64(int.from_bytes(hashlib.sha256(name.encode('ascii')).digest(), 'big')).random_raw(preview.BLOCK)
    return ((raw >> np.uint64(11)) * 2. ** -53).tolist()


def chances(*words):
    block = 0
    while True:
        yield from BLOCK_OF('|'.join(str(word) for word in ('PCF', *words, 'block', block)))
        block += 1


BLOCK_OF = clocked('making random numbers', block_of)


def main(folder: Path, draws: int) -> None:
    connect = sqlite3.connect
    preview.sqlite3.connect = lambda file: connect(file, factory=Base)
    preview.chances = chances
    preview.fly = clocked('flying', preview.fly)
    preview.Path_.piece = clocked('finding the boxes near a path', preview.Path_.piece)
    preview.Path_.kept = clocked('choosing the boxes to keep', preview.Path_.kept)
    preview.Board.before = clocked('reading the history', preview.Board.before)
    preview.Board.starts = clocked('reading the history', preview.Board.starts)
    preview.one_target = clocked('tickets, scores and the rest', preview.one_target)
    for game in preview.BOARDS:
        OWN.clear()
        CALLS.clear()
        with redirect_stdout(io.StringIO()) as said:
            preview.main(folder, game, draws)
        print(said.getvalue().strip().splitlines()[-1])
        whole = sum(OWN.values())
        print(f'{game}: {draws} draws, {whole:.1f} s, {whole / draws:.2f} s a draw '
              f'(the first 200 draws and 3 more: {203 * whole / draws:.0f} s)')
        for part, took in sorted(OWN.items(), key=lambda one: -one[1]):
            print(f'  {part:32} {took:7.1f} s {100 * took / whole:5.1f}%   {CALLS[part]:>10,} calls')
        print()


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 30)
