"""What luck gives: the study AV's chance files, read whole or refused, and a result laid beside them.

What this file is for
    chance_<GAME>.csv holds what the whole experiment gave on 9,999 invented fair histories of the game: every total of
    each history, WORST's for the first 999 only; and, over them all, how often forecasts fell in each box and each
    kind of box, with the squares, so that the spread is known. It was made in Claude's cloud by the fast program
    (exchange/CLAUDE_WEB_TOOLS/av_step_1/av_fair.c), which was compared with this study's own Python number by number.
    It holds no real draw. It travels with the programs, because a result is nothing without it.

    read() refuses a file that is not whole, or made by other rules or for other draws: laying a result beside it would
    compare unlike things. tail() gives the chance of doing as well (or as badly) by luck, the real history counted
    among the invented ones: (1 + those as extreme) / (1 + all of them). cutoff() gives the first value that luck
    reaches no more than so often, or None where no value does: a total that cannot go below nought, and is nearly
    always nought, has no rare low value.
    fair_law() is what one seven chosen by the past alone must earn in fair draws, worked out exactly from the chances
    of a single draw. A follower earns just that, however it chooses; so it checks the simulation.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 4.5 and 6.1; the reviewer's
    corrections of 27 December (decision log, entry 1520).

Which of the project's own modules it uses
    av_games                games, ranges, divisions and points
    av_rules, av_walk       the version of the rules; the names of the totals and places
    research.windows_text   text_of, line_feeds_only, text_bytes: the project's one form of text

What uses it
    av_database.py, av_report.py, the cloud's make_chance.py, and the tests.
"""
from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np

import av_games
import av_rules
import av_walk
from research.windows_text import line_feeds_only, text_bytes, text_of

# The histories of a chance file, numbered from 1; and how many of them, the first ones, have WORST worked out too.
HISTORIES, WITH_WORST = 9999, 999
# What a chance file's first line says, and the word it ends with if it is whole.
FORM, END = 'AV-CHANCE-1', 'END'
HOW_DRAWN = 'splitmix64: a stream for each history from its game and number (av_invented.py)'


class ChanceRefused(Exception):
    """The chance file cannot be used. The words say what was found and what to do."""


@dataclass(frozen=True)
class Chance:
    """A chance file, read. game: av_games.Game.  facts: its first lines, {'rules': 'AV-1', ...}.
    totals: {'best_hits': an array of 9,999, ..., 'worst_cost_hits_low': an array of 999, ...}.
    places: {(setting, stage, place): (sum, sum of squares)} over all the histories; a setting is its place in the
    published order, as text, or M and a matrix's place."""
    game: av_games.Game
    facts: dict
    totals: dict
    places: dict


def file_name(game_id: str) -> str:
    """For example 'chance_POWERBALL.csv'."""
    return f'chance_{game_id}.csv'


def facts_wanted(game: av_games.Game) -> dict:
    """What a chance file must say of itself to be used with this program and this game."""
    return {'form': FORM, 'game': game.id, 'rules': av_rules.RULES, 'first_draw': str(game.first),
            'last_draw': str(game.last), 'histories': str(HISTORIES), 'histories_with_worst': str(WITH_WORST),
            'draws_made_by': HOW_DRAWN}


def text_of_file(game: av_games.Game, digest: str, lines: list, places: list) -> bytes:
    """A chance file. digest: the SHA-256 of av_fair.c.  lines: each history's, 'number,total,...'.  places: (setting,
    stage, place, sum, sum of squares), in order."""
    said = [f'{name},{value}' for name, value in {**facts_wanted(game), 'made_by': f'av_fair.c {digest}'}.items()]
    said.append(','.join(('HISTORY',) + av_walk.TOTALS + av_walk.WORST_TOTALS))
    said += lines
    said.append('PLACE,setting,stage,place,sum,sum_of_squares')
    said += ['P,' + ','.join(map(str, place)) for place in places]
    return text_bytes('\n'.join(said + [END]) + '\n')


def read(game: av_games.Game, folder: Path = Path(__file__).resolve().parent) -> Chance:
    """Read a game's chance file. Refuses (ChanceRefused) one that is missing, not whole, made by other rules or for
    other draws, or in which a history is missing, doubled or out of its place."""
    path = Path(folder) / file_name(game.id)

    def refuse(why: str):
        """Say what is wrong with the file, and what to do."""
        raise ChanceRefused(f'{path}: {why}. Without it nothing can be laid beside luck. Install a release that '
                            f'carries DB again (in DEV: take the file from Git).')
    if not path.is_file():
        refuse('it is not there')
    lines = line_feeds_only(text_of(path.read_bytes(), str(path))).split('\n')
    if lines[-2:] != [END, '']:
        refuse('it does not end as a whole one does')
    heads = [place for place, line in enumerate(lines) if line.startswith(('HISTORY,', 'PLACE,'))]
    names = av_walk.TOTALS + av_walk.WORST_TOTALS
    if len(heads) != 2 or lines[heads[0]] != ','.join(('HISTORY',) + names):
        refuse('its headings are not the ones this program knows')
    facts = dict(line.split(',', 1) for line in lines[:heads[0]])
    for name, wanted in facts_wanted(game).items():
        if facts.get(name) != wanted:
            refuse(f'its {name} is {facts.get(name)}, and this program needs {wanted}')
    rows = [line.split(',') for line in lines[heads[0] + 1:heads[1]]]
    if [row[0] for row in rows] != [str(number) for number in range(1, HISTORIES + 1)]:
        refuse(f'its histories are not 1 to {HISTORIES}, each once and in order')
    if any(len(row) != len(names) + 1 or ('' in row) != (number > WITH_WORST) for number, row in enumerate(rows, 1)):
        refuse(f'a history does not have all its totals, or WORST is not there for exactly the first {WITH_WORST}')
    totals = {name: np.array([int(row[place]) for row in rows[:WITH_WORST if name in av_walk.WORST_TOTALS else None]])
              for place, name in enumerate(names, 1)}
    places = {tuple(line.split(',')[1:4]): tuple(map(int, line.split(',')[4:])) for line in lines[heads[1] + 1:-2]}
    if len(places) != len(lines) - heads[1] - 3 or set(places) != set(places_wanted(game)):
        refuse('its counts of where forecasts fell are not whole')
    facts['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    return Chance(game, facts, totals, places)


def places_wanted(game: av_games.Game) -> list:
    """Every (setting, stage, place) a chance file has: for each matrix, where the numbers forecast from and those drawn
    next lie; for each setting, each stage's boxes and kinds of box, and the sides passed."""
    boxes = [str(number) for number in range(1, game.numbers + 1)]
    found = [(f'M{place}', stage, at) for place in range(len(av_rules.layouts(game.numbers)))
             for stage in (av_walk.FROM, av_walk.NEXT) for at in (*boxes, *av_walk.KINDS)]
    for place in range(len(av_rules.settings(game.numbers))):
        found += [(str(place), av_walk.WANTED, at) for at in ('0', *boxes, *av_walk.KINDS)]
        found += [(str(place), stage, at) for stage in (av_walk.GIVEN, av_walk.HIT) for at in (*boxes, *av_walk.KINDS)]
        found += [(str(place), av_walk.RAW, side) for side in av_walk.SIDES]
    return found


def tail(invented: np.ndarray, value: int, low: bool = False) -> tuple:
    """How often luck does as well as a value, or as badly: (as_extreme, chance, uncertainty).

    invented: that total of each invented history.  low: True to count those at or below it.
    chance: (1 + as_extreme) / (1 + how many): the real history is one of them.  uncertainty: the chance's own standard
    error, since the histories are a sample.
    """
    as_extreme = int((invented <= value).sum() if low else (invented >= value).sum())
    chance = (1 + as_extreme) / (1 + len(invented))
    return as_extreme, chance, math.sqrt(chance * (1 - chance) / len(invented))


def cutoff(invented: np.ndarray, share: float, low: bool = False) -> int | None:
    """The nearest value to the usual that luck reaches no more often than a share, by tail()'s own reckoning; None if
    no value that luck gave does. For example the most hits' cutoff(.05) is the fewest hits that would be 1 in 20."""
    values = np.unique(invented)
    rare = [int(value) for value in values if tail(invented, value, low)[1] <= share]
    return (max(rare) if low else min(rare)) if rare else None


def fair_law(game: av_games.Game, score: str, draws: int) -> np.ndarray:
    """The exact chances of what one seven, chosen by the past alone, earns over so many fair draws: [total] -> chance.

    score: 'hits' or 'points'. Each draw's chances are the same whatever seven it holds, so they are combined draw by
    draw. It holds for one setting over every draw forecast, and for a follower over the draws it followed.
    """
    ways, rest = math.comb(game.numbers, av_games.SEVEN), game.numbers - av_games.SEVEN
    divisions, points, one = game.division_table(), game.points_table(), {}
    for hits in range(av_games.SEVEN + 1):
        for more in range(min(game.supplementaries, av_games.SEVEN - hits) + 1):
            missed = av_games.SEVEN - hits
            chance = (math.comb(av_games.SEVEN, hits) * math.comb(rest, missed) / ways * math.comb(missed, more)
                      * math.comb(rest - missed, game.supplementaries - more)
                      / math.comb(rest, game.supplementaries))
            earned = hits if score == 'hits' else int(points[divisions[hits, more]])
            one[earned] = one.get(earned, 0) + chance
    single = np.zeros(max(one) + 1)
    single[list(one)] = list(one.values())
    law = np.ones(1)
    for _ in range(draws):
        law = np.convolve(law, single)
    return law


def law_cutoff(law: np.ndarray, share: float) -> tuple:
    """(value, chance): the least total that chance reaches no more often than a share, and how often it does."""
    at_least = law[::-1].cumsum()[::-1]
    value = int(np.argmax(at_least <= share))
    return value, float(at_least[value])
