"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: the most memory a worker of B takes for one draw, with the one routine in C
(one_routine.py), if the random numbers of all five seeds are held at a time, or of one.
Run as b_whole_speed.py, a new program for each line:   python3 -B b_memory.py <POWERBALL or OZLOTTO> <all or one>   (not on Windows)"""
import resource
import sys
import tempfile
from pathlib import Path

import b_whole_speed as speed
import one_routine
import pcf_design_trial as trial


def most() -> int:
    return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)


if __name__ == '__main__':
    begun, (game, seeds) = most(), sys.argv[1:3]
    trial.turned, trial.many = speed.shifted, one_routine.ForB().many
    book = trial.Book(Path(tempfile.mkdtemp()) / 'b.sqlite', game, 'R062B', 10000)
    last = len(book.numbers) - 1
    book.learn(last)
    key = book.begin_run({**trial.WHOLE, 'SEED': (1,)} if seeds == 'one' else trial.WHOLE)
    book.one_draw(key, last, book.recipes, True)
    print(f'{game}, a draw, 10,000 repeats, the random numbers of {seeds} seed{"s" if seeds == "all" else ""} held: at most {most()} MB, '
          f'of which Python and NumPy {begun}')
