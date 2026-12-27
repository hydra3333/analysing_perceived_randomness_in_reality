"""AV, step 1: run the 9,999 fair histories of each game, batch by batch, and make the chance files.

    python3 -B make_chance.py RUN <av_fair, built> <a folder for the batches>      about an hour on two cores
    python3 -B make_chance.py JOIN <av_fair, built> <the folder>                   writes DB/AV/chance_<GAME>.csv
    python3 -B make_chance.py RUN_LATER <av_fair, built> <a folder of its own>     two to three hours on two cores
    python3 -B make_chance.py JOIN_LATER <av_fair, built> <that folder>            writes DB/AV/chance_<GAME>_by_length.csv

The LATER two go on with the same histories for 104 draws past 1597 and 1714 (the owner's wish of 28 December, that
every draw there is be used whenever he runs the study), and count every total as it stood after each last draw.

RUN makes one file for each batch and gives it its name only when it is whole, so a run that is cut off goes on from
the first batch that is not there. A history depends on its own number alone (av_fair.c), so how they are batched
changes nothing. WORST is worked out for the first 999 histories only (decision K). INVENTED draws only."""
import hashlib
import subprocess
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
AV = HERE.parents[2] / 'a_p_r_i_r_DEV/DB/AV'
sys.path.insert(0, str(AV))
import av_chance        # noqa: E402
import av_games         # noqa: E402
import av_walk          # noqa: E402

FURTHER = 104
BATCHES = [(first, first + 110) for first in range(1, 1000, 111)] + [(first, min(first + 249, 9999)) for first in range(1000, 10000, 250)]
what, program, folder = sys.argv[1], sys.argv[2], Path(sys.argv[3])
folder.mkdir(parents=True, exist_ok=True)


LATER = what.endswith('_LATER')


def name(game, batch):
    return folder / f'{game}_{batch[0]:05d}_{batch[1]:05d}.txt'


def run(game):
    begun = time.time()
    for batch in BATCHES:
        if name(game, batch).exists():
            continue
        working = name(game, batch).with_suffix('.working')
        with open(working, 'wb') as file:
            how = ['LATER', str(FURTHER)] if LATER else ['SUMMARY']
            subprocess.run([program, game, str(batch[0]), str(batch[1]), str(av_chance.WITH_WORST), *how], stdout=file, check=True)
        if not working.read_bytes().endswith(b'END\n'):
            raise SystemExit(f'{working} is not whole')
        working.rename(name(game, batch))
        print(f'{game} {batch[0]} to {batch[1]} done, {time.time() - begun:.0f} s', flush=True)


def join(game):
    lines, sums, squares, order = [], Counter(), Counter(), []
    for batch in BATCHES:
        text = name(game, batch).read_text().splitlines()
        assert text[-1] == 'END'
        lines += [line for line in text if line[0].isdigit()]
        for line in text:
            if line.startswith('PLACE'):
                _, setting, stage, place, total, square = line.split(',')
                if batch == BATCHES[0]:
                    order.append((setting, stage, place))
                sums[setting, stage, place] += int(total)
                squares[setting, stage, place] += int(square)
    assert [int(line.split(',')[0]) for line in lines] == list(range(1, 10000)) and len(sums) == len(order)
    digest = hashlib.sha256((HERE / 'av_fair.c').read_bytes()).hexdigest()
    path = AV / av_chance.file_name(game)
    path.write_bytes(av_chance.text_of_file(av_games.GAMES[game], digest, lines, [(*key, sums[key], squares[key]) for key in order]))
    print(f'{path.name}: {len(lines):,} histories, {len(order):,} places, {path.stat().st_size:,} bytes, SHA-256 {hashlib.sha256(path.read_bytes()).hexdigest()}')


def join_later(game):
    """The file by length; and two things shown: its first length is what chance_<GAME>.csv holds, and where forecasts fell over
    the longest is what av_chance.usual_place says of it from the first part alone."""
    base, names = av_games.GAMES[game], av_walk.TOTALS + av_walk.WORST_TOTALS
    counts, sums, squares = {}, Counter(), Counter()
    for batch in BATCHES:
        text = name(game, batch).read_text().splitlines()
        assert text[-1] == 'END'
        for line in text:
            if line.startswith('COUNT'):
                total, further, value, times = map(int, line.split(',')[1:])
                counts.setdefault((names[total], base.last + further), Counter())[value] += times
            elif line.startswith('PLACE'):
                _, setting, stage, place, total, square = line.split(',')
                sums[setting, stage, place] += int(total)
                squares[setting, stage, place] += int(square)
    order = [(total, last) for total in names for last in range(base.last, base.last + FURTHER + 1)]
    assert set(order) == set(counts)
    assert all(sum(counts[key].values()) == (999 if key[0].startswith('worst') else 9999) for key in order)
    digest = hashlib.sha256((HERE / 'av_fair.c').read_bytes()).hexdigest()
    path = AV / av_chance.file_name(game, by_length=True)
    path.write_bytes(av_chance.text_by_length(base, digest, {key: counts[key] for key in order}))
    made = hashlib.sha256(path.read_bytes()).hexdigest()
    print(f'{path.name}: {len(order):,} lines, {path.stat().st_size:,} bytes, SHA-256 {made}')
    av_chance.AGREED[path.name] = made
    first, longest = av_chance.read(base), av_chance.read(base.through(base.last + FURTHER))
    # In order of size, over all the histories together: not history by history, which compare_later.py shows for five of each game.
    # (The output kept beside this file was printed when the line below still said "history for history"; the figures are right.)
    same = [total for total in names if np.array_equal(np.sort(first.histories[total]), first.totals[total])]
    print(f'  through {base.last}: {len(same)} of {len(names)} totals have, over all the histories together, exactly the values of {av_chance.file_name(game)}')
    assert len(same) == len(names)
    usual, spread = [], []
    for key in sums:
        found = sums[key] / 9999, (squares[key] / 9999 - (sums[key] / 9999) ** 2) ** .5
        told = longest.usual_place(*key)
        if found[1] > 1:                                # leave out the places hardly anything falls in
            usual.append((told[0] - found[0]) / found[1])
            spread.append(told[1] / found[1])
    usual, spread = np.abs(usual), np.array(spread)
    print(f'  where forecasts fell through {base.last + FURTHER}, told from the draws through {base.last}: {len(usual):,} places; the average is out '
          f'by {np.median(usual):.3f} spreads in the middle, {usual.max():.3f} at most; the spread told is {np.median(spread):.3f} times that found in the '
          f'middle, 95 in 100 from {np.quantile(spread, .025):.3f} to {np.quantile(spread, .975):.3f}')


if what.startswith('RUN'):
    with ThreadPoolExecutor(2) as both:
        list(both.map(run, av_games.GAMES))
else:
    for game in av_games.GAMES:
        (join_later if LATER else join)(game)
