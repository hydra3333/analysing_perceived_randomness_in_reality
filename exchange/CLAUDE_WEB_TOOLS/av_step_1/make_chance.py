"""AV, step 1: run the 9,999 fair histories of each game, batch by batch, and make the two chance files.

    python3 -B make_chance.py RUN <av_fair, built> <a folder for the batches>      about an hour on two cores
    python3 -B make_chance.py JOIN <av_fair, built> <the folder>                   writes DB/AV/chance_<GAME>.csv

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

HERE = Path(__file__).resolve().parent
AV = HERE.parents[2] / 'a_p_r_i_r_DEV/DB/AV'
sys.path.insert(0, str(AV))
import av_chance        # noqa: E402
import av_games         # noqa: E402

BATCHES = [(first, first + 110) for first in range(1, 1000, 111)] + [(first, min(first + 249, 9999)) for first in range(1000, 10000, 250)]
what, program, folder = sys.argv[1], sys.argv[2], Path(sys.argv[3])
folder.mkdir(parents=True, exist_ok=True)


def name(game, batch):
    return folder / f'{game}_{batch[0]:05d}_{batch[1]:05d}.txt'


def run(game):
    begun = time.time()
    for batch in BATCHES:
        if name(game, batch).exists():
            continue
        working = name(game, batch).with_suffix('.working')
        with open(working, 'wb') as file:
            subprocess.run([program, game, str(batch[0]), str(batch[1]), str(av_chance.WITH_WORST), 'SUMMARY'], stdout=file, check=True)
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


if what == 'RUN':
    with ThreadPoolExecutor(2) as both:
        list(both.map(run, av_games.GAMES))
else:
    for game in av_games.GAMES:
        join(game)
