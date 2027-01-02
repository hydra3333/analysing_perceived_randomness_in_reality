"""R-062A (PCF), on FAIR INVENTED DRAWS ONLY: the project's own worker scheme (src/research/work_pool.py, unchanged) with A's real work.

One draw of one game is one task. A worker works it out whole and sends back the rows; the main program alone writes, one draw at a time and
in the order of the draws. Each key is made from the draw's own number and never from a running count, so the rows cannot depend on who made
them or when. Shown: that the database is the same, table by table, whatever the number of workers; how long it takes; and how much of the
time the main program is busy taking in and writing, which no number of workers can shorten.
The work is the preview's (exchange/PCF/PREVIEW/pcf_preview.py), the history one draw longer than it needs. Cloud.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:../exchange/PCF/PREVIEW:../exchange/CLAUDE_WEB_TOOLS/pcf_r062:
    python3 -B ../exchange/CLAUDE_WEB_TOOLS/pcf_r062/a_with_workers.py <folder for the samples> <draws> <workers> [<workers> ...]"""
import hashlib
import json
import pickle
import random
import sqlite3
import sys
from pathlib import Path
from time import perf_counter

import numpy as np

import av_games
import av_invented
import pcf_preview as preview
from research.work_pool import Task, Workers, shared

THOUSANDS = 100_000                # a draw's keys: its number times this, and the key within the draw
HELD = {}


class Rows:
    """Takes the place of the database in a worker: what would be written, kept in order."""

    def __init__(self) -> None:
        self.said = []

    def execute(self, words: str, row: tuple) -> None:
        self.said.append((words, [row]))

    def executemany(self, words: str, rows) -> None:
        self.said.append((words, list(rows)))


def history(game: str) -> dict:
    """All that the work on any draw of a game needs."""
    game_ = av_games.GAMES[game].through(av_games.GAMES[game].last + preview.SINCE)
    mains, more = av_invented.history(game_, preview.HISTORY[game])
    mains = np.array(mains) - 1
    balls = [int(20 * one) for one in preview.first(len(mains), 'INVENTED POWERBALLS', preview.HISTORY[game])]
    seeds = [(one['timeStamp'], one['outputValue']) for one in json.loads(preview.SEEDS.read_text())['seeds']]
    return {'numbers': list(range(game_.first, game_.last + 1)), 'mains': mains, 'more': more, 'balls': balls, 'seeds': seeds}


def one_draw(game: str, target: int) -> list:
    """The task: everything of one draw, as [(SQL, rows), ...]. target: its place in the history."""
    its = shared(game)
    if game not in HELD:
        HELD[game] = [preview.Board(game, facts, its['mains'] if facts[0] == 1 else np.array(its['balls'])[:, None])
                      for facts in preview.BOARDS[game]]
    rows, start = Rows(), (its['numbers'][0] + target) * THOUSANDS
    keys = {'path': start, 'set': start, 'prediction': start}
    preview.one_target(rows, game, HELD[game], target, its['numbers'], its['mains'], its['more'], its['balls'], its['seeds'], keys, {},
                       random.Random(1))
    return rows.said


def contents(base: sqlite3.Connection) -> dict:
    """{table: a fingerprint of all its rows}, but for the times of day."""
    found = {}
    for table, in base.execute("SELECT name FROM sqlite_schema WHERE type = 'table' ORDER BY 1").fetchall():
        names = [one[1] for one in base.execute(f'PRAGMA table_info({table})') if not one[1].endswith(('_made', '_begun'))]
        if table != 'run':
            total = hashlib.sha256()
            for row in base.execute(f'SELECT {", ".join(names)} FROM {table} ORDER BY {", ".join(names)}'):
                total.update(repr(row).encode())
            found[table] = total.hexdigest()
    return found


def main(folder: Path, draws: int, counts: list) -> None:
    for game in preview.BOARDS:
        its, first = history(game), None
        targets = list(range(len(its['numbers']) + 1))[-draws:]
        for count in counts:
            file = folder / f'A_WITH_{count}_WORKERS_{game}.sqlite'
            file.unlink(missing_ok=True)
            base = sqlite3.connect(file)
            preview.begin(base, game, its['numbers'], its['seeds'])
            base.execute("INSERT INTO run VALUES (1,'invented',?,'','','',NULL)", (its['numbers'][-1],))
            base.executemany('INSERT INTO draw VALUES (?,?)', [(number, None) for number in its['numbers']])
            base.commit()
            writing = taking = size = 0.
            begun = perf_counter()
            with Workers(count) as workers:
                workers.share(game, its)
                started = perf_counter() - begun
                tasks = [Task('a_with_workers', 'one_draw', (game, target), f'{game} draw {its["numbers"][0] + target}')
                         for target in targets]
                for task, reply in workers.run(tasks, game, len(tasks)):
                    if not reply.ok:
                        raise SystemExit(reply.error_trace)
                    now = perf_counter()
                    for words, rows in reply.value:
                        base.executemany(words, rows)
                    base.commit()
                    writing += perf_counter() - now
                    if task is tasks[0]:
                        data = pickle.dumps(reply, pickle.HIGHEST_PROTOCOL)
                        size, now = len(data) / 1e6, perf_counter()
                        pickle.loads(data)
                        taking = perf_counter() - now
            took = perf_counter() - begun
            there = contents(base)
            first = first or there
            differ = [table for table in there if there[table] != first[table]]
            print(f'{game}, {draws} draws, {count} worker{"s" if count > 1 else ""}: {took:.1f} s, {took / draws:.2f} s a draw; starting '
                  f'{started:.1f} s; the main program writing {writing / draws:.2f} s a draw; a draw\'s answer {size:.1f} MB, '
                  f'{taking:.2f} s to unpack')
            print(f'  {len(there)} tables beside those of {counts[0]} worker: '
                  f'{"all the same, row for row" if not differ else "DIFFERENT: " + ", ".join(differ)}')
            base.close()


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]), [int(one) for one in sys.argv[3:]])
