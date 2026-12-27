"""Invented fair histories for the study AV, each made again exactly from its game and its number.

What this file is for
    What luck gives is found by running the whole experiment on invented draws. A fair history here is as many draws as
    the real one, every draw independent: seven different numbers in the order they come, each number still in the
    barrel as likely as any other; and for Oz Lotto three supplementaries from the rest. Nothing real is read.
    A history has a stream of random numbers of its own, begun from its game and its number and nothing else. So
    history 4,711 is the same whether it is made alone, in a batch, or by the other program (av_fair.c, in the cloud),
    which makes the same draws by the same rule and is compared with this one.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, section 4.5.

Which of the project's own modules it uses
    av_games         the game's numbers and range

What uses it
    av_run.py (the preview), and the tests.
"""
from __future__ import annotations

import av_games

# The random numbers: splitmix64 (Steele, Lea and Flood, 2014), in whole numbers of 64 bits. STEP is added at each
# number made; FIRST_MIX and SECOND_MIX stir it. START spreads the histories' beginnings over the whole cycle.
STEP, FIRST_MIX, SECOND_MIX = 0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9, 0x94D049BB133111EB
START = 0xD1342543DE82EF95
WHOLE = (1 << 64) - 1
# How many of the 64 bits a number of the barrel is made from.
BITS = 53


class Stream:
    """One history's random numbers. game: an av_games.Game.  number: the history's, from 1."""

    def __init__(self, game, number: int) -> None:
        self.state = (2 * number + (game.id == av_games.OZLOTTO)) * START & WHOLE

    def below(self, many: int) -> int:
        """The next random number, from 0 to many - 1, each as likely as another."""
        self.state = self.state + STEP & WHOLE
        mixed = (self.state ^ self.state >> 30) * FIRST_MIX & WHOLE
        mixed = (mixed ^ mixed >> 27) * SECOND_MIX & WHOLE
        return ((mixed ^ mixed >> 31) >> 64 - BITS) * many >> BITS

    def different(self, count: int, numbers: int, already=()) -> list:
        """count different numbers from 1 to numbers, in the order they come, none of them in already. One that is
        there already is put back and another taken."""
        taken = []
        while len(taken) < count:
            number = self.below(numbers) + 1
            if number not in taken and number not in already:
                taken.append(number)
        return taken


def history(game, number: int) -> tuple:
    """One invented history, over a game's draws: (mains, supplementaries), a list each, a draw's an inner list; the
    supplementaries' are empty for Powerball. For example ([[20, 3, 31, 7, 12, 1, 28], ...], [[], ...]).

    To the last draw of av_games.GAMES every draw's mains are made first, then every draw's supplementaries; past it
    each draw is made whole, one after another. So a longer history begins with the shorter one, draw for draw.
    """
    stream, first_part = Stream(game, number), min(game.draws, av_games.GAMES[game.id].draws)
    mains = [stream.different(av_games.SEVEN, game.numbers) for _ in range(first_part)]
    others = [stream.different(game.supplementaries, game.numbers, seven) for seven in mains]
    for _ in range(game.draws - first_part):
        mains.append(stream.different(av_games.SEVEN, game.numbers))
        others.append(stream.different(game.supplementaries, game.numbers, mains[-1]))
    return mains, others
