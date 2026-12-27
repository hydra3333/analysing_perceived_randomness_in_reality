"""The two games as the study AV takes them: their numbers, their draws, and what a forecast earns.

What this file is for
    A run takes every draw there is on the day, from each game's first: "all available draws in each game whenever I
    run it" (the owner, 28 December 2026). What luck gives has been worked out for every length from the draws there
    were when the study was approved, GAMES, to FURTHER draws past them. A forecast of
    seven main numbers earns HITS, the main numbers it has right, and the owner's POINTS: those of the highest division
    it reaches, the lowest division worth 1, the next 2 and so on, Division 1 double. A Powerball is not forecast; for
    points it is taken as won. Points are not money.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 2.5 and 3.2 (decision log, entries
    1514, 1515, 1519 and 1525).

Which of the project's own modules it uses
    evaluation.divisions    division, DIVISION_COUNT: the project's one classifier of a prize

What uses it
    Every other file of the study.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

SOURCE_FOLDER = Path(__file__).resolve().parents[2] / 'src'
if str(SOURCE_FOLDER) not in sys.path:
    sys.path.insert(0, str(SOURCE_FOLDER))

from evaluation.divisions import DIVISION_COUNT, division      # noqa: E402

POWERBALL, OZLOTTO = 'POWERBALL', 'OZLOTTO'
# Main numbers in a draw, and in a forecast.
SEVEN = 7
# The first draw forecast is the 7th of the range, for every setting alike: five arrows need six draws before it. The
# two followers begin once this many forecasts have been scored.
FIRST_TARGET_PLACE, SCORED_BEFORE_FOLLOWING = 6, 50
# How many draws past GAMES' last ones what luck gives has been worked out for: about two years of them.
FURTHER = 104


@dataclass(frozen=True)
class Game:
    """One game. id: as the project writes it.  shown: as a reader sees it.  numbers: in the main barrel.
    supplementaries: drawn from the same barrel, 0 for none.  first, last: the draws of a run, both included."""
    id: str
    shown: str
    numbers: int
    supplementaries: int
    first: int
    last: int

    def through(self, last: int) -> Game:
        """The same game with its draws to another last one."""
        return replace(self, last=last)

    @property
    def draws(self) -> int:
        """How many draws there are: Powerball 454, Oz Lotto 241, in GAMES."""
        return self.last - self.first + 1

    @property
    def targets(self) -> int:
        """How many draws are forecast, the same for every setting: Powerball 448, Oz Lotto 235, in GAMES."""
        return self.draws - FIRST_TARGET_PLACE

    @property
    def first_target(self) -> int:
        """The first draw forecast: Powerball 1150, Oz Lotto 1480."""
        return self.first + FIRST_TARGET_PLACE

    @property
    def first_followed(self) -> int:
        """The first draw for which the followers choose: Powerball 1200, Oz Lotto 1530."""
        return self.first_target + SCORED_BEFORE_FOLLOWING

    @property
    def powerball_assumed(self) -> bool:
        """Whether points are counted as if the Powerball had been won."""
        return self.id == POWERBALL

    def division_table(self) -> np.ndarray:
        """[hits][supplementaries matched] -> the highest division reached, 0 for none; what cannot be is 0 too."""
        table = np.zeros((SEVEN + 1, self.supplementaries + 1), dtype=np.int64)
        for hits in range(SEVEN + 1):
            for more in range(min(self.supplementaries, SEVEN - hits) + 1):
                table[hits, more] = (division(self.id, hits, powerball_match=1) if self.powerball_assumed else
                                     division(self.id, hits, supplementary_matches=more))
        return table

    def points_table(self) -> np.ndarray:
        """[division] -> points: 0 for none, 1 for the lowest division, one more for each above it, Division 1 double.
        Powerball: [0, 18, 8, 7, 6, 5, 4, 3, 2, 1]."""
        lowest = DIVISION_COUNT[self.id]
        return np.array([0, 2 * lowest] + [lowest + 1 - prize for prize in range(2, lowest + 1)])


# The games with the draws there were when the study was approved. A run goes on from there to the last draw there is.
GAMES = {POWERBALL: Game(POWERBALL, 'Powerball', 35, 0, 1144, 1597),
         OZLOTTO: Game(OZLOTTO, 'Oz Lotto', 47, 3, 1474, 1714)}
