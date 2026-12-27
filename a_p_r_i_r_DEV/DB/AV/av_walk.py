"""The whole experiment of the study AV on one history: every setting at every draw, the scores, and the two followers.

What this file is for
    walk() forecasts every draw of the range by every setting (av_rules), scores each forecast after the draw, adds the
    scores up, and then plays the two make-believe followers: before each draw a follower looks at the scores so far,
    takes the combination in front, and earns what that one earns on that one draw. Nothing scored ever reaches a
    forecast: the scores are worked out from the finished forecasts.
    summary() gives the few totals of a history that are laid beside luck, and place_counts() how often forecasts fell
    in each box and each kind of box. Both are the same for a real history and an invented one.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 2.5, 3, 4.5, 5.3 and 6.1.

Which of the project's own modules it uses
    av_games         a game's range, divisions and points
    av_rules         settings, links, forecasts, History; the two rules of WORST

What uses it
    av_database.py (the database of a history), av_run.py, the cloud's comparison with av_fair.c, and the tests.
"""
from __future__ import annotations

import time
from collections import Counter
from dataclasses import dataclass, field

import numpy as np

import av_games
import av_rules

# The two followers, by the score each goes by first.
FOLLOW_HITS, FOLLOW_POINTS = 'FOLLOW_HITS', 'FOLLOW_POINTS'
FOLLOWERS = (FOLLOW_HITS, FOLLOW_POINTS)
# The totals of a history that are laid beside luck: those of every history, then those of WORST. LAST is the draw
# before, simply repeated; LAST_FOLLOWED is LAST over the followers' draws alone.
TOTALS = ('best_hits', 'best_points', 'lowest_hits', 'lowest_points', 'follow_hits_hits', 'follow_hits_points',
          'follow_points_hits', 'follow_points_points', 'last_hits', 'last_points', 'last_followed_hits',
          'last_followed_points', 'followers_same_combination', 'followers_same_seven')
WORST_RULES = (av_rules.BY_COST, av_rules.BY_DENSITY)
WORST_TOTALS = tuple(f'worst_{rule.lower()}_{score}_{end}' for rule in WORST_RULES for score in ('hits', 'points')
                     for end in ('low', 'high'))
# Where forecasts fell, stage by stage. For a matrix: the numbers forecast from, and those drawn next. For a setting:
# the box wanted, the box given, and those of the given that were drawn; and of the goals before the edge rule, how
# many passed each side, any side, or lay exactly on the matrix's outer edge.
FROM, NEXT, WANTED, GIVEN, HIT, RAW = 'FROM', 'NEXT', 'WANTED', 'GIVEN', 'HIT', 'RAW'
# Kinds of box: at the end of no side, of one, of two (inside, edge, corner; in a line, inside and end); and, apart
# from those, next to an empty box. Each kind is added up within a history, since boxes do not vary by themselves.
KINDS = ('K0', 'K1', 'K2', 'KE')
SIDES = ('LEFT', 'RIGHT', 'TOP', 'BOTTOM', 'ANY', 'SEAM')


@dataclass
class Scores:
    """How forecasts did. Each array is (settings, draws forecast). hits: main numbers right.  supplementaries: matched
    (Oz Lotto).  division: the highest reached, 0 for none.  points: that division's."""
    hits: np.ndarray
    supplementaries: np.ndarray
    division: np.ndarray
    points: np.ndarray


@dataclass
class Walk:
    """The whole experiment on one history.

    game: av_games.Game.  settings: every Setting, in the published order.  history: av_rules.History.
    top: the Scores of every forecast.  sevens: (settings, draws forecast), each seven as one whole number, bit n for
    the number n + 1.  worst: {rule: its Scores}, empty if WORST was left out.  last: the Scores of LAST, one row.
    chosen: {follower: (draws followed,) the setting taken}.  level: {follower: (draws followed, 2) how many were level
    on its first score, and how many of those on its second}.  seconds: {part: how long it took}.
    """
    game: av_games.Game
    settings: list
    history: av_rules.History
    top: Scores
    sevens: np.ndarray
    worst: dict
    last: Scores
    chosen: dict = field(default_factory=dict)
    level: dict = field(default_factory=dict)
    seconds: Counter = field(default_factory=Counter)


class Scorer:
    """Scores sevens against the draws they were made for. mains, supplementaries: the draws', from 1."""

    def __init__(self, game: av_games.Game, mains, supplementaries) -> None:
        targets = range(av_games.FIRST_TARGET_PLACE, game.draws)
        self.main, self.extra = np.zeros((2, len(targets), game.numbers), dtype=bool)
        for row, place in enumerate(targets):
            self.main[row, np.array(mains[place]) - 1] = True
            self.extra[row, np.array(supplementaries[place], dtype=int) - 1] = True
        self.divisions, self.points = game.division_table(), game.points_table()

    def score(self, sevens: np.ndarray) -> tuple:
        """(hits, supplementaries, division, points), an array each, one for a draw forecast. sevens: (draws forecast,
        7) numbers from 0."""
        each = np.arange(len(sevens))[:, None]
        hits, more = self.main[each, sevens].sum(axis=1), self.extra[each, sevens].sum(axis=1)
        division = self.divisions[hits, more]
        return hits, more, division, self.points[division]


def _empty_scores(rows: int, columns: int) -> Scores:
    """Scores with nothing in them yet."""
    return Scores(*(np.zeros((rows, columns), dtype=np.int64) for _ in range(4)))


def _put(scores: Scores, row: int, found: tuple) -> None:
    """Keep one setting's scores (Scorer.score's) in its row."""
    scores.hits[row], scores.supplementaries[row], scores.division[row], scores.points[row] = found


def as_one_number(sevens: np.ndarray) -> np.ndarray:
    """Each seven as a whole number with a bit for each of its numbers, so that two sevens can be compared at once."""
    return (np.int64(1) << sevens).sum(axis=1)


def walk(game: av_games.Game, mains, supplementaries, with_worst: bool = True, keep=None) -> Walk:
    """The whole experiment on one history.

    mains: every draw's seven, in the order published.  supplementaries: every draw's, empty for Powerball.
    with_worst: False to leave WORST out; nothing else changes.
    keep: called with each setting's place and its Forecasts as they are made, for whoever wants the paths and landings
    too, which are not kept here; and with each matrix and pairing's links, as keep(None, (layout, way, links()'s
    answer)).
    """
    history, settings = av_rules.History(mains, game.numbers), av_rules.settings(game.numbers)
    origins = np.arange(av_games.FIRST_TARGET_PLACE - 1, game.draws - 1)
    scorer, seconds = Scorer(game, mains, supplementaries), Counter()
    top = _empty_scores(len(settings), len(origins))
    worst = {rule: _empty_scores(len(settings), len(origins)) for rule in WORST_RULES} if with_worst else {}
    sevens, back = np.zeros((len(settings), len(origins)), dtype=np.int64), {}
    for place, setting in enumerate(settings):
        begun, pairing = time.perf_counter(), (setting.layout, setting.way)
        if setting.way != av_rules.TOGETHER and pairing not in back:
            back = {pairing: av_rules.links(history, *pairing)}
            if keep:
                keep(None, (*pairing, back[pairing]))
            seconds['pairing'] += time.perf_counter() - begun
            begun = time.perf_counter()
        found = av_rules.forecasts(history, setting, origins, back.get(pairing, (None,))[0], with_worst)
        seconds['forecasts, WORST among them' if with_worst else 'forecasts'] += time.perf_counter() - begun
        begun = time.perf_counter()
        sevens[place] = as_one_number(found.given)
        _put(top, place, scorer.score(found.given))
        for rule, scores in worst.items():
            _put(scores, place, scorer.score(found.worst[rule]))
        seconds['scoring'] += time.perf_counter() - begun
        if keep:
            keep(place, found)
    last = _empty_scores(1, len(origins))
    _put(last, 0, scorer.score(history.mains[origins]))
    whole = Walk(game, settings, history, top, sevens, worst, last, seconds=seconds)
    begun = time.perf_counter()
    for follower in FOLLOWERS:
        whole.chosen[follower], whole.level[follower] = follow(top, follower)
    seconds['followers'] += time.perf_counter() - begun
    return whole


def follow(top: Scores, follower: str) -> tuple:
    """What a follower chose before each draw it followed: the combination with the most of its own score so far; of
    equals the most of the other score; of equals the first in the published order.

    Returns (chosen, level): (draws followed,) places of settings; (draws followed, 2) how many were level on the first
    score, and how many of those on the second.
    """
    scored = av_games.SCORED_BEFORE_FOLLOWING
    before = [np.cumsum(score, axis=1)[:, scored - 1:-1] for score in (top.hits, top.points)]
    first, second = before if follower == FOLLOW_HITS else before[::-1]
    in_front = first == first.max(axis=0)
    second = np.where(in_front, second, -1)
    still = second == second.max(axis=0)
    return still.argmax(axis=0), np.stack([in_front.sum(axis=0), still.sum(axis=0)], axis=1)


def earned(whole: Walk, follower: str, score: str) -> np.ndarray:
    """What a follower earned at each draw it followed: its choice's 'hits' or 'points' (or another score) on that one
    draw."""
    followed = getattr(whole.top, score)[:, av_games.SCORED_BEFORE_FOLLOWING:]
    return followed[whole.chosen[follower], np.arange(followed.shape[1])]


def summary(whole: Walk) -> dict:
    """The totals of one history that are laid beside luck: {'best_hits': 683, ...}, by TOTALS, and by WORST_TOTALS
    too unless WORST was left out."""
    hits, points = whole.top.hits.sum(axis=1), whole.top.points.sum(axis=1)
    wait = av_games.SCORED_BEFORE_FOLLOWING
    one, two = (whole.chosen[follower] for follower in FOLLOWERS)
    each = np.arange(len(one)) + wait
    values = [hits.max(), points.max(), hits.min(), points.min()]
    values += [earned(whole, follower, score).sum() for follower in FOLLOWERS for score in ('hits', 'points')]
    values += [whole.last.hits.sum(), whole.last.points.sum(), whole.last.hits[0, wait:].sum(),
               whole.last.points[0, wait:].sum(), (one == two).sum(),
               (whole.sevens[one, each] == whole.sevens[two, each]).sum()]
    found = dict(zip(TOTALS, map(int, values), strict=True))
    for rule, scores in whole.worst.items():
        for score in ('hits', 'points'):
            totals = getattr(scores, score).sum(axis=1)
            found[f'worst_{rule.lower()}_{score}_low'] = int(totals.min())
            found[f'worst_{rule.lower()}_{score}_high'] = int(totals.max())
    return found


def box_kinds(layout: av_rules.Layout) -> np.ndarray:
    """(4, numbers): for each of KINDS, which boxes are of that kind. A side counts only where the matrix is more than
    one box long that way, so a line has two ends and no edges."""
    box = np.arange(layout.numbers)
    col, row = box % layout.cols, box // layout.cols
    ends = sum(((place == 0) | (place == length - 1)).astype(int)
               for place, length in ((col, layout.cols), (row, layout.rows)) if length > 1)
    empty = np.arange(layout.numbers, layout.rows * layout.cols)
    beside = ((np.abs(col[:, None] - empty % layout.cols) <= 1)
              & (np.abs(row[:, None] - empty // layout.cols) <= 1)).any(axis=1)
    return np.stack([ends == 0, ends == 1, ends == 2, beside])


def box_counts(boxes: np.ndarray, layout: av_rules.Layout) -> dict:
    """How often each box, and each kind of box, is among some boxes. boxes: any array of them from 0, -1 for an empty
    one. Returns {'0': times empty, '1': times the first box, ..., 'K0': ..., 'KE': ...}."""
    times = np.bincount(np.asarray(boxes).ravel() + 1, minlength=layout.numbers + 1)
    return dict(zip([str(place) for place in range(layout.numbers + 1)] + list(KINDS),
                    [*times.tolist(), *(box_kinds(layout) @ times[1:]).tolist()], strict=True))


def matrix_places(history: av_rules.History, layout: av_rules.Layout) -> dict:
    """{FROM: box_counts of the numbers forecast from, NEXT: of the numbers drawn next}, for one matrix."""
    first = av_games.FIRST_TARGET_PLACE
    return {FROM: box_counts(history.mains[first - 1:-1], layout), NEXT: box_counts(history.mains[first:], layout)}


def setting_places(found: av_rules.Forecasts, main: np.ndarray) -> dict:
    """Where one setting's forecasts fell, stage by stage: {WANTED, GIVEN, HIT: box_counts, RAW: how many positions
    passed each side}. main: Scorer.main."""
    layout, middle = found.setting.layout, found.setting.divisor
    right, bottom = middle * (2 * layout.cols - 1), middle * (2 * layout.rows - 1)      # the outer edges, in goal units
    sides = [found.raw_across <= -middle, found.raw_across >= right,
             found.raw_down <= -middle, found.raw_down >= bottom]
    seam = [found.raw_across == -middle, found.raw_across == right,
            found.raw_down == -middle, found.raw_down == bottom]
    drawn = main[np.arange(len(found.given))[:, None], found.given]
    return {WANTED: box_counts(found.wanted, layout), GIVEN: box_counts(found.given, layout),
            HIT: box_counts(found.given[drawn], layout),
            RAW: dict(zip(SIDES, [int(side.sum()) for side in sides] + [int(np.any(sides, axis=0).sum()),
                                                                        int(np.any(seam, axis=0).sum())], strict=True))}
