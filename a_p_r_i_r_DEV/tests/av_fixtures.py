"""Invented things for the tests of the study AV (DB/AV): a short game, a stand-in for the chance file, one database.

The short game is Powerball with 61 draws, so that every matrix, setting, rule and follower is there and a database
is made in seconds. The stand-in chance file has the form of the real one and made-up counts: enough to lay a result
beside, and nothing more is claimed of it.

What uses it
    tests/test_av_rules.py, tests/test_av_walk.py and tests/test_av_database.py.
"""
import random
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', 'DB/system', 'DB/AV', 'deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import av_chance                                            # noqa: E402  (after the path lines above)
import av_database                                          # noqa: E402
import av_games                                             # noqa: E402
import av_invented                                          # noqa: E402
import av_walk                                              # noqa: E402

DRAWS = 61
SHORT = {game.id: replace(game, last=game.first + DRAWS - 1) for game in av_games.GAMES.values()}


def stand_in_chance(game: av_games.Game) -> av_chance.Chance:
    """A Chance of the right form for a game, its counts invented."""
    dice = np.random.default_rng(1)
    totals = {name: dice.integers(40, 90, av_chance.HISTORIES) for name in av_walk.TOTALS}
    totals.update({name: dice.integers(40, 90, av_chance.WITH_WORST) for name in av_walk.WORST_TOTALS})
    places = {key: (av_chance.HISTORIES * 10, av_chance.HISTORIES * 104) for key in av_chance.places_wanted(game)}
    return av_chance.Chance(game, {'rules': 'invented', 'sha256': 'c' * 64}, totals, places)


def invented_draws(game: av_games.Game, seed: int = 1) -> tuple:
    """(mains, supplementaries) of a game's range, by Python's own dice."""
    dice, mains, more = random.Random(seed), [], []
    for _ in range(game.draws):
        taken = dice.sample(range(1, game.numbers + 1), av_games.SEVEN + game.supplementaries)
        mains.append(taken[:av_games.SEVEN])
        more.append(taken[av_games.SEVEN:])
    return mains, more


def source(game: av_games.Game, number: int = 1) -> av_database.Source:
    """The draws of one invented history of a game, as a database is made from them."""
    mains, more = av_invented.history(game, number)
    return av_database.Source(game, av_database.INVENTED, f'invented fair history {number}', mains, more, 'd' * 64,
                              f'INVENTED_{number}')
