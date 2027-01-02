"""PCF (R-062), step 7a, part 4: invented worlds with a pattern put in, and what the whole program makes of them (T-4 of the open items).

Two worlds, named before either was looked at. In both, each number of a draw is with chance 1 in 5 the one that the pattern points to,
and otherwise any that is still free, all alike; so a history always exists.
  DIRECTION: at each exit place, the first free number met along the average move of that place, the latest moves counting most, from the
    number that came there last, with a circle of 60% of the large one. That is what the recipes with LAST_DRAW, RECENT,
    EXIT_PLACE_AVERAGE and large_radius_unweighted at 60% look for. If none is met within 60 boxes, any free number.
  FREQUENCY: the number drawn most often so far that is still free. Direction means nothing there.
On each the real command is run whole, with the whole lists and two workers, and its report is made. What is printed is the report's own
text: the figure named beforehand, the choices by their averages, and the first five entries of each list; and from its page the pairs of
section 5. A world whose report is in the folder already is not run again: what is printed is read from that report.
THIS IS AN ILLUSTRATION: one history of each world says that such a pattern shows, not how often it would (JDG-9).
In the cloud, with gcc.   Run from anywhere, with 2 GB of disk to spare:   python3 -B part4_worlds.py [a folder for the two reports]"""
import json
import re
import shutil
import sys
import tempfile
import zipfile
from dataclasses import replace
from pathlib import Path
from unittest import mock

import numpy as np

TREE = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
sys.path[:0] = [str(TREE / 'tests')]
import pcf_fixtures                                                     # noqa: E402,F401  (it builds the C file and sets the paths)
import pcf_report                                                       # noqa: E402
import pcf_rules as rules                                               # noqa: E402
import pcf_run                                                          # noqa: E402
import pcf_source                                                       # noqa: E402
from part2_windows_rehearsal import tree                                # noqa: E402

WORLDS = {'DIRECTION': 1, 'FREQUENCY': 2}
CHANCE, FARTHEST, CIRCLE = 0.2, 60, rules.LARGE * 0.6
SEARCHED = rules.Way(rules.LAST_DRAW, rules.RECENT, rules.AVERAGE)
FAIR = pcf_source.invented                                              # the real one, before the worlds take its place


def first_met(board: rules.Board, number: int, heading: rules.Heading, free: set) -> int | None:
    """The first free number whose circle a particle from a number's box passes through; None if there is none near enough."""
    row, col = board.box(number)
    cells = {(round(heading.down * far / 2) + down, round(heading.across * far / 2) + across)
             for far in range(2 * FARTHEST + 1) for down in (-1, 0, 1) for across in (-1, 0, 1)}
    met = sorted((down * heading.down + across * heading.across, down, across) for down, across in cells
                 if abs(down * heading.across - across * heading.down) < CIRCLE)
    for along, down, across in met:
        its = (row + down) % board.rows * board.cols + (col + across) % board.cols
        if along > 1e-6 and its in free:
            return its
    return None


def world(game: str, which: int) -> pcf_source.Source:
    """A history of a world, with the draws' numbers and the supplementaries' places of an ordinary invented one."""
    name = next(name for name, number in WORLDS.items() if number == which)
    fair, chance = FAIR(game, 1), np.random.default_rng([62, which, len(game)])
    many, history = len(fair.history[rules.MAIN]), {board.name: [] for board in rules.BOARDS[game]}
    for at in range(many):
        for board in rules.BOARDS[game]:
            earlier, free, draw = history[board.name], set(range(board.numbers)), []
            known = rules.Before(board, earlier, range(1, board.numbers + 1)) if at > 1 else None
            starts = known.starts(SEARCHED) if known else None
            for place in range(board.particles):
                its = None
                if known and chance.random() < CHANCE:
                    its = first_met(board, starts[place].number, starts[place].heading, free) if name == 'DIRECTION' else max(
                        sorted(free), key=lambda number: known.times[number])
                draw.append(int(chance.choice(sorted(free))) if its is None else its)
                free.remove(draw[-1])
            earlier.append(draw)
    extra = [sorted(int(one) + 1 for one in chance.choice([one for one in range(47) if one not in draw], 3, replace=False))
             if game == rules.OZLOTTO else [] for draw in history[rules.MAIN]]
    return replace(fair, words=f'invented world {name}', history=history, extra=extra)


def parts_of(text: str) -> str:
    """Of the report's text: for each game section 1, section 3, and the first five entries of each list of section 4."""
    found = []
    for game in text.split('=' * 118 + '\r\n')[1:]:
        for words in re.split(r'\r\n\r\n(?=\d\. |TWO VERY)', game.replace('\r\n', '\n').replace('\n', '\r\n')):
            lines = words.split('\r\n')
            if words.startswith('4. '):
                lines = lines[:14]
            if words.startswith(('1. ', '3. ', '4. ')) or 'the 200 test draws' in lines[0]:
                found += ['', *lines]
    return '\n'.join(found).strip()


def pairs_of(page: str) -> str:
    """Of the report's page: section 5 of each game, the pairs that are alike but for one thing."""
    lines = []
    for game in json.JSONDecoder().raw_decode(page, page.index('{"games":'))[0]['games']:
        lines += ['', f"5. {game['shown']}: THE SAME RECIPES BUT FOR ONE THING",
                  '   this, against that; how many pairs; the hits of each; the difference in usual spreads']
        lines += [f'  {this:<28}{other:<30}{end:<6}{many:>4}{one:>8.2f}{two:>8.2f}{lead:>+7.2f}'
                  for this, other, end, many, one, two, lead, _ in game['pairs']]
    return '\n'.join(lines)


def run(made: Path, which: str) -> tuple:
    """Run the real command on a world: (its report, what it said of the run)."""
    banner, said = f'AN INVENTED WORLD WITH A PATTERN PUT IN: {which}.', []
    with mock.patch.object(pcf_source, 'invented', world), mock.patch.object(pcf_report, 'banner_of', lambda games: banner):
        code = pcf_run.main(['INVENTED', str(WORLDS[which])], made, said.append)
    return Path(re.search(r'(?m)^REPORT: (.*\.zip), ', '\n'.join(said))[1]), f'exit code {code}; {said[-1].splitlines()[0]}'


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    with tempfile.TemporaryDirectory() as name:
        made = tree(Path(name), 'worlds_DEV', 2)
        for which in WORLDS:
            there = sorted(folder.glob(f'{which}_*.zip')) if folder else []
            report, said = (there[-1], f'read from {there[-1].name}') if there else run(made, which)
            with zipfile.ZipFile(report) as its:
                text, page = (its.read(next(one for one in its.namelist() if one.endswith(end))).decode('utf-8')
                              for end in ('report.txt', 'report.html'))
            print(f'######## {which}: {said}\n{parts_of(text)}\n{pairs_of(page)}\n', flush=True)
            if folder and not there:
                shutil.copy(report, folder / f'{which}_{report.name}')


if __name__ == '__main__':
    main()
