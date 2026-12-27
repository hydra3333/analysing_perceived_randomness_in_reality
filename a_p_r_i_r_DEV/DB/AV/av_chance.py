"""What luck gives: the study AV's chance files, read whole or refused, and a result laid beside them.

What this file is for
    chance_<GAME>.csv holds what the whole experiment gave on 9,999 invented fair histories of the game, over the draws
    there were when the study was approved: every total of each history, WORST's for the first 999 only; and, over them
    all, how often forecasts fell in each box and each kind of box, with the squares, so that the spread is known.
    chance_<GAME>_by_length.csv holds the same histories gone on with, draw by draw, for 104 draws more: for each total
    and each last draw, how many histories had each value by then. So a run is laid beside luck over exactly as many
    draws as it has, whenever it is made. Both were made in Claude's cloud by the fast program (exchange/
    CLAUDE_WEB_TOOLS/av_step_1/av_fair.c), which was compared with this study's own Python number by number. They hold
    no real draw. They travel with the programs, because a result is nothing without them.

    read() takes the agreed files and no others, to the byte, and holds them to this program's own rules: laying a
    result beside another would compare unlike things. tail() gives the chance of doing as well (or as badly) by luck,
    the real history counted among the invented ones: (1 + those as extreme) / (1 + all of them). cutoff() gives the
    first value that luck reaches no more than so often, or None where no value does: a total that cannot go below
    nought, and is nearly always nought, has no rare low value.
    fair_law() is what one seven chosen by the past alone must earn in fair draws, worked out exactly from the chances
    of a single draw. A follower earns just that, however it chooses; so it checks the simulation.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 4.5 and 6.1; the reviewer's
    corrections of 27 December (decision log, entry 1520); every length, entries 1525 and 1526.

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
# The SHA-256 of each file, as agreed (decision log, entries 1521 and 1526). A result is laid beside no other file: one
# history changed by one hit could change what is said. New files, for new rules, change these too.
AGREED = {'chance_POWERBALL.csv': '994e0a7118404a65eb08339b52f9a2ef16608cad05a270de0a54b68accfad984',
          'chance_OZLOTTO.csv': 'b572992b4a9be206f310e20db837fed427c4f1526d6ed2c63168e31adaf3f3be',
          'chance_POWERBALL_by_length.csv': '4fceec6969cd69021bd2f07eba3a84f55aea95799aada747d6742cb8b967c3f7',
          'chance_OZLOTTO_by_length.csv': 'ddbe4f7e0a8dbf132b89ce1be238cd760c42a0b59f76f918886c9d8f39594b86'}
# What the first line of each kind of file says, and the word it ends with if it is whole.
FORM, FORM_BY_LENGTH, END = 'AV-CHANCE-1', 'AV-CHANCE-BY-LENGTH-1', 'END'
HOW_DRAWN = 'splitmix64: a stream for each history from its game and number (av_invented.py)'


class ChanceRefused(Exception):
    """The chance file cannot be used. The words say what was found and what to do."""


@dataclass(frozen=True)
class Chance:
    """A game's chance files, read for the draws of a run.

    game: av_games.Game, to the run's last draw.  facts: the first lines of the first file, {'rules': 'AV-1', ...}, and
    each file's 'sha256' and 'sha256_by_length'.
    totals: {'best_hits': an array of 9,999, ..., 'worst_cost_hits_low': an array of 999, ...}: what each invented
    history gave over as many draws as the run's, from the least to the most.
    histories: the same names, but over the draws of av_games.GAMES, and history by history: [0] is history 1's.
    places: {(setting, stage, place): (sum, sum of squares)} over all the histories and the draws of av_games.GAMES; a
    setting is its place in the published order, as text, or M and a matrix's place.
    """
    game: av_games.Game
    facts: dict
    totals: dict
    histories: dict
    places: dict

    def usual_place(self, setting: str, stage: str, at: str) -> tuple:
        """How often luck puts forecasts in a place, over the run's draws: (the average, the standard deviation).

        They were counted over the draws of av_games.GAMES. In fair draws every draw forecast is like every other, so
        the average grows as the number of them does. The spread is carried on as its square root, which is close and
        not exact, because neighbouring forecasts share some of the same earlier draws (make_chance.py lays both
        beside the longest histories). They describe; no test uses them.
        """
        total, squares = self.places[setting, stage, at]
        usual, longer = total / HISTORIES, self.game.targets / av_games.GAMES[self.game.id].targets
        return usual * longer, (max(squares / HISTORIES - usual * usual, 0.) * longer) ** .5


def file_name(game_id: str, by_length: bool = False) -> str:
    """For example 'chance_POWERBALL.csv': each history's totals over the draws of av_games.GAMES, and where forecasts
    fell. by_length: 'chance_POWERBALL_by_length.csv': the totals of all the histories together, after each last draw
    from there on."""
    return f'chance_{game_id}{"_by_length" if by_length else ""}.csv'


def facts_wanted(game: av_games.Game, form: str = FORM) -> dict:
    """What a chance file must say of itself to be used with this program and this game of av_games.GAMES."""
    return {'form': form, 'game': game.id, 'rules': av_rules.RULES, 'first_draw': str(game.first),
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


def text_by_length(game: av_games.Game, digest: str, counts: dict) -> bytes:
    """A chance file by length. digest: the SHA-256 of av_fair.c.  counts: {(total, last draw): {value: in how many of
    the histories}}. A line for each, 'best_hits,1598,640:1 641:3 ...', the least value first."""
    said = [f'{name},{value}' for name, value in {**facts_wanted(game, FORM_BY_LENGTH), 'further': av_games.FURTHER,
                                                  'made_by': f'av_fair.c {digest}'}.items()]
    said.append('TOTAL,last_draw,value:histories')
    said += [f'{name},{last},' + ' '.join(f'{value}:{times}' for value, times in sorted(found.items()))
             for (name, last), found in counts.items()]
    return text_bytes('\n'.join(said + [END]) + '\n')


def _lines_of(path: Path, wanted: dict, heading: str) -> tuple:
    """A chance file's lines, where its first heading is among them, and its SHA-256. wanted: what it must say of
    itself. Refuses (ChanceRefused) one that is missing, that is not the agreed file to the byte, or that was made for
    other rules or draws than this program's."""
    def refuse(why: str):
        """Say what is wrong with the file, and what to do."""
        raise ChanceRefused(f'{path}: {why}. Without it nothing can be laid beside luck. Install a release that '
                            f'carries DB again (in DEV: take the file from Git).')
    if not path.is_file():
        refuse('it is not there')
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != AGREED[path.name]:
        refuse(f'it is not the agreed file: its SHA-256 is {digest}, not {AGREED[path.name]}')
    lines = line_feeds_only(text_of(data, str(path))).split('\n')
    head = next(place for place, line in enumerate(lines) if line.startswith(heading))
    facts = dict(line.split(',', 1) for line in lines[:head])
    for name, value in wanted.items():
        if facts.get(name) != value:
            refuse(f'its {name} is {facts.get(name)}, and this program needs {value}')
    return lines, head, digest


def read(game: av_games.Game, folder: Path = Path(__file__).resolve().parent) -> Chance:
    """Read what luck gives over a game's draws, to its last one, from its two chance files. Refuses (ChanceRefused) as
    _lines_of does, and a last draw before those of av_games.GAMES or more than FURTHER past them."""
    base = av_games.GAMES[game.id]
    if not base.last <= game.last <= base.last + av_games.FURTHER:
        raise ChanceRefused(f'{game.id}: what luck gives has been worked out for the last draws {base.last} to '
                            f'{base.last + av_games.FURTHER}, and not for {game.last}. To go further, the file '
                            f'{file_name(game.id, True)} must first be made longer')
    lines, head, digest = _lines_of(Path(folder) / file_name(game.id), facts_wanted(base), 'HISTORY,')
    second = next(place for place, line in enumerate(lines) if line.startswith('PLACE,'))
    rows = [line.split(',') for line in lines[head + 1:second]]
    histories = {name: np.array([int(row[place]) for row in rows if row[place]])
                 for place, name in enumerate(lines[head].split(',')[1:], 1)}
    places = {tuple(line.split(',')[1:4]): tuple(map(int, line.split(',')[4:])) for line in lines[second + 1:-2]}
    facts = dict(line.split(',', 1) for line in lines[:head])
    lines, head, digest_by_length = _lines_of(Path(folder) / file_name(game.id, True),
                                              facts_wanted(base, FORM_BY_LENGTH), 'TOTAL,')
    totals = {}
    for line in lines[head + 1:-2]:
        name, last, counted = line.split(',')
        if int(last) == game.last:
            pairs = np.array([pair.split(':') for pair in counted.split(' ')], dtype=np.int64)
            totals[name] = np.repeat(pairs[:, 0], pairs[:, 1])
    return Chance(game, {**facts, 'sha256': digest, 'sha256_by_length': digest_by_length}, totals, histories, places)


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
