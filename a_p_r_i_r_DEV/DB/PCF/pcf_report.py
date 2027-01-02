"""The report of PCF's A (R-062A, the single prediction): a page to open, the same in short as plain text, and its ZIP.

What this file is for
    It reads the databases of a run and forecasts nothing. facts_of() works out what the page shows for one game and
    what cannot be worked out on the page; the page itself (pcf_page.txt) adds up the scores in any order he chooses.
    text_of_report() says the same in short. make() puts both into one ZIP, with what the screen said.
    Everything but the forecast for the next draw and the later draws is of the marked 200 test draws. Only recipes with
    a ticket for every one of them are set against each other; any others are told apart, as a number.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, section 6; of exchange/PCF/PCF_BASELINE.md REP-1 to REP-20 and JDG-1 to JDG-8
    (RAT-206), and T-20 of the open items.

Which of the project's own modules it uses
    pcf_rules      the loops and their values, the two games
    pcf_draw       the kinds of recipe and of ticket, and how keys are made
    pcf_source, pcf_database    the kinds of a history and of its seeds
    research.windows_text    text_of, line_feeds_only

What uses it
    pcf_run.py and the tests.
"""
from __future__ import annotations

import json
import sqlite3
import zipfile
from collections import Counter
from datetime import datetime
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np

import pcf_source                                           # it sets the import path
import pcf_database
import pcf_rules as rules
from pcf_draw import COMBINATION, FREQUENCY, PER_DRAW, PER_TARGET, PER_WAY, TOP, WORST
from research.windows_text import line_feeds_only, text_of

TEMPLATE = Path(__file__).resolve().parent / 'pcf_page.txt'
# Where the facts go in the page. It stands there once.
PLACE = '@FACTS@'
SHOWN = {rules.POWERBALL: 'Powerball', rules.OZLOTTO: 'Oz Lotto'}
ENDS = (TOP, WORST)
# The columns of v_recipe that say a recipe, in the order of the loops; and the loops' names in the lists.
LEVELS = ('starting_numbers', 'history', 'vector', 'circle', 'share', 'seed')
START, HISTORY, VECTOR, CIRCLE, SHARE, SEED = range(6)
LOOPS = dict(zip(LEVELS, (rules.START, rules.LENGTH, rules.VECTOR, rules.CIRCLE, rules.SHARE, rules.SEED)))
# The whole grid that was agreed: every value of each loop, and for the share of the circle these three.
WHOLE = {rules.START: rules.STARTING_NUMBERS_TYPES, rules.LENGTH: rules.PRIOR_HISTORY_LENGTHS,
         rules.VECTOR: rules.INITIAL_VECTOR_TYPES, rules.CIRCLE: tuple(rules.CIRCLES), rules.SHARE: (20, 60, 100),
         rules.SEED: tuple(rules.SEEDS)}
# The three vectors that go by history.
BY_HISTORY = tuple(one for one in rules.INITIAL_VECTOR_TYPES if one != rules.ANY)
# The figure named beforehand (JDG-7): for each seed so many threes of recipes, one with each of those vectors: 3 starts
# x 2 histories x the 2 weighted circles x 3 shares.
THREES_FOR_EACH_SEED = 36
# The look back at the leaders' favourites is always done in one way (T-20): so many draws before it begins, and so many
# leaders.
WAIT, LEADERS = 50, 100
# A score at one draw as one character on the page: 4 x the hits + the extra. '.' stands for no ticket.
CODE = '0123456789ABCDEFGHIJKLMNOPQRSTUV'
# What a ticket holds and a draw has.
SEVEN = 7
# A lead of so many usual spreads is ordinary, and of so many unusual; beyond that very unusual.
ORDINARY, UNUSUAL = 2, 3
# What luck alone did when the whole of A was made on HISTORIES invented fair histories, 20 for each game: of so many
# results side by side, how many were more than ordinary on average, the most in one history, and the largest lead in
# any, in usual spreads. 'levels' are the averages of section 3, each choice by itself, and 'pairs' the differences of
# section 5. Counted on 3 January 2027 by exchange/PCF/BUILD/part4_fair_histories.py, and true only where as many
# results stand side by side.
HISTORIES = 40
BY_LUCK = {'levels': (44, 3.6, 24, 3.5), 'pairs': (22, 1.3, 5, 3.5)}
# How many entries the text shows, and how wide it is.
IN_THE_TEXT, WIDE = 20, 118
# The ZIP's folder, and the endings of a file that is still being written.
REPORTS, WORKING = 'REPORTS', '.being_made'
# The last line of the screen's words in the ZIP. They hold paths, so they may have any letter, and are in UTF-8.
SCREEN_ENDS = '(This ZIP was made here. What the screen said after that is not in it.)'


# ----------------------------------------------------------------------------------------------- what luck gives

def one_draw(game: str, numbers: int, prizes: dict) -> dict:
    """What luck gives any ticket at one draw, counted exactly: the chances of 0, 1, 2 ... hits; of 0, 1, 2 ... points,
    and of points as if the Powerball were right; of each division; and the average of the extra (Powerballs or
    supplementaries right). numbers: in the barrel.  prizes: {(hits, extra): (division, points)}."""
    most = max(points for _, points in prizes.values())
    found = {'hits': np.zeros(SEVEN + 1), 'points': np.zeros(most + 1), 'asif': np.zeros(most + 1),
             'division': np.zeros(1 + max(division for division, _ in prizes.values())), 'extra': 0.0}
    for (right, extra), (division, points) in prizes.items():
        mains = comb(SEVEN, right) * comb(numbers - SEVEN, SEVEN - right) / comb(numbers, SEVEN)
        if game == rules.POWERBALL:
            balls = rules.BOARDS[game][1].numbers
            chance = mains * (1 / balls if extra else 1 - 1 / balls)
            found['asif'][points] += mains if extra else 0
        else:
            others = numbers - 2 * SEVEN + right
            chance = mains * comb(SEVEN - right, extra) * comb(others, 3 - extra) / comb(numbers - SEVEN, 3)
            found['asif'][points] += chance
        found['hits'][right] += chance
        found['points'][points] += chance
        found['division'][division] += chance
        found['extra'] += extra * chance
    return found


def at_least(chances: np.ndarray, draws: int) -> np.ndarray:
    """The chances of a total of at least 0, 1, 2 ... over some draws. chances: those of 0, 1, 2 ... at one draw."""
    whole = np.ones(1)
    for _ in range(draws):
        whole = np.convolve(whole, chances)
    return np.cumsum(whole[::-1])[::-1]


def mean_and_spread(chances: np.ndarray, draws: int) -> tuple:
    """The average of the total over some draws, and its usual spread."""
    steps = np.arange(len(chances))
    mean = float((chances * steps).sum())
    return draws * mean, (draws * (float((chances * steps ** 2).sum()) - mean ** 2)) ** .5


def lead(shares: np.ndarray, drawn: np.ndarray) -> float | None:
    """How far an average of main hits, or a difference of two, is ahead of luck, in usual spreads (JDG-5). It holds
    whatever was learned from earlier draws. shares: for each draw and number, the part of the tickets that hold it.
    drawn: for each draw and number, 1 if it came. To two decimals; None where there is no spread to measure by: every
    number is held equally often, or two sets that are compared are the same."""
    numbers = drawn.shape[1]
    spread = (SEVEN * (numbers - SEVEN) / (numbers - 1) * shares.var(axis=1).sum()) ** .5
    if spread < 1e-9:
        return None
    return round(float(((shares * drawn).sum() - SEVEN * shares.mean(axis=1).sum()) / spread), 2)


# ----------------------------------------------------------------------------------------------- what the database has

class Held:
    """What the tickets and scores of one database are, laid out so that they can be added up quickly.

    base: the database, open.  ids, recipes: every recipe's ID and its values, the lowest ID first, which is the order
    of the loops' values, and the two controls last.  words: each in plain English.  combinations: how many there are
    before the controls.  targets, scored: every draw
    forecast, and how many of them are known.  marked: how many test draws.  its[end, recipe, draw, number]: whether a
    ticket holds a number.  balls[end, recipe, draw]: its Powerball, 0 for none.  hits, extra [end, recipe, draw]: its
    score, hits -1 where there is no ticket.  drawn[draw, number]: 1 if a main number came, for the known draws.
    whole: the places of the combinations with a ticket for every test draw.
    look: called when all of it is laid out, so that the memory can be looked at."""

    def __init__(self, base: sqlite3.Connection, look=lambda: None) -> None:
        self.base, ask = base, base.execute
        self.first, self.last, self.game = ask(
            'SELECT exp_first_marked, exp_last_marked, exp_game FROM experiment').fetchone()
        self.numbers = ask('SELECT brl_numbers FROM barrel WHERE brl_id = 1').fetchone()[0]
        self.prizes = {(hits, extra): its for hits, extra, *its in ask('SELECT * FROM prize')}      # division, points
        rows = ask(f'SELECT recipe, kind, words, {", ".join(LEVELS)} FROM v_recipe ORDER BY recipe').fetchall()
        self.ids, self.kinds, self.words = ([row[at] for row in rows] for at in range(3))
        self.recipes, self.combinations = [list(row[3:]) for row in rows], self.kinds.count(COMBINATION)
        self.targets = [one for one, in ask('SELECT tgt_number FROM target ORDER BY 1')]
        known = ask('SELECT MAX(drw_number) FROM draw').fetchone()[0]
        self.scored, self.marked = sum(one <= known for one in self.targets), self.last - self.first + 1
        shape = 2, len(self.ids), len(self.targets)
        self.its, self.balls = np.zeros((*shape, self.numbers), dtype=bool), np.zeros(shape, dtype=np.int16)
        which, ends, seven, balls = zip(*ask('SELECT tkt_prd_id, tkt_end, tkt_numbers, tkt_powerball FROM ticket'))
        at = self.places(np.array(which), ends)
        self.its[(*(one[:, None] for one in at), np.array([one.split() for one in seven], dtype=int) - 1)] = True
        self.balls[at] = [one or 0 for one in balls]
        self.hits, self.extra = np.full(shape, -1, dtype=np.int16), np.zeros(shape, dtype=np.int16)
        which, ends, hits, extra = zip(*ask('SELECT scr_prd_id, scr_end, scr_hits, scr_extra FROM score'))
        at = self.places(np.array(which), ends)
        self.hits[at], self.extra[at] = hits, extra
        self.drawn, self.came = np.zeros((self.scored, self.numbers)), np.zeros(self.scored, dtype=int)
        for draw, _, number in ask('SELECT * FROM drawn WHERE dwn_drw_number >= ?', (self.first,)):
            self.drawn[draw - self.first, number - 1] = 1
        for draw, ball in ask('SELECT * FROM draw WHERE drw_number >= ? AND drw_powerball IS NOT NULL', (self.first,)):
            self.came[draw - self.first] = ball
        self.whole = np.flatnonzero((self.hits[0, :self.combinations, :self.marked] >= 0).all(axis=1))
        self.points = np.zeros((SEVEN + 1, 4), dtype=int)
        self.division = np.zeros((SEVEN + 1, 4), dtype=int)
        for (right, extra), (division, points) in self.prizes.items():
            self.points[right, extra], self.division[right, extra] = points, division
        look()

    def places(self, predictions: np.ndarray, ends: tuple) -> tuple:
        """(end, recipe, draw) of some tickets, each as its place here. Every draw from the first test draw to the next
        one has its target, so a draw's place is its distance from the first."""
        draws, recipes = np.divmod(predictions, PER_TARGET)
        return (np.array(ends) == WORST).astype(int), np.searchsorted(self.ids, recipes), draws - self.first


def facts_of(base: sqlite3.Connection, size: int, look=lambda: None) -> dict:
    """Everything about one game that the page and the text need. base: its database, open.  size: its bytes.  look: as
    in Held."""
    held, ask = Held(base, look), base.execute
    game, marked = held.game, held.marked
    run = ask('SELECT run_id, run_source, run_last_draw, run_versions, run_started, run_program FROM run '
              'ORDER BY run_id DESC LIMIT 1').fetchone()
    kind, seeds = ask('SELECT exp_kind, exp_seeds FROM experiment').fetchone()
    asked = {}
    for number, loop, value in ask('SELECT * FROM asked WHERE ask_run_id IN (1, ?)', (run[0],)):
        asked.setdefault(number, {}).setdefault(loop, set()).add(value)
    known = {loop: {str(one[place]) for one in held.recipes[:held.combinations]} for place, loop in
             enumerate(LOOPS.values())}
    fresh = seeds != pcf_database.FIVE
    left = [[loop, [str(one) for one in values if str(one) not in asked[run[0]][loop]]]
            for loop, values in WHOLE.items() if not (fresh and loop == rules.SEED)]
    added = [[loop, sorted(known[loop] - asked[1][loop] - {rules.NOT_USED})] for loop in LOOPS.values()]
    last_target = held.targets[-1]
    return {
        'game': game, 'shown': SHOWN[game], 'kind': kind, 'fresh': fresh, 'first': held.first, 'last': held.last,
        'marked': marked, 'targets': held.targets, 'scored': held.scored, 'numbers': held.numbers,
        'prizes': [[*key, *one] for key, one in sorted(held.prizes.items())], 'ids': held.ids,
        'words': held.words,
        'recipes': [[f'CONTROL {its_kind}', *one[1:]] if its_kind != COMBINATION else one
                    for its_kind, one in zip(held.kinds, held.recipes)],
        'codes': codes_of(held), 'next': next_tickets(held), 'apart': held.combinations - len(held.whole),
        'luck': {key: one.tolist() if key != 'extra' else one for key, one in
                 one_draw(game, held.numbers, held.prizes).items()},
        'levels': leads_of_levels(held), 'bins': bins(base, held.first, held.last), 'flights': flights(held),
        'starts': flags_of_starts(held), 'behaviour': behaviour(held), 'pull': pull(held), **pairs(held, fresh),
        'favourites': look_back(held),
        'left': [one for one in left if one[1]], 'added': [one for one in added if one[1]],
        'later': ask('SELECT prd_tgt_number, SUM(run_last_draw < prd_tgt_number), COUNT(*) FROM prediction '
                     'JOIN made ON mad_id = prd_mad_id JOIN run ON run_id = mad_run_id '
                     'WHERE prd_id BETWEEN ? AND ? GROUP BY 1',
                     ((held.last + 1) * PER_TARGET, (held.first + held.scored) * PER_TARGET - 1)).fetchall(),
        'run': list(run), 'megabytes': round(size / 1e6),
        'before': ask('SELECT brl_name, nbf_number, nbf_times_recent, nbf_times, nbf_last_draw FROM number_before '
                      'JOIN barrel ON brl_id = nbf_brl_id WHERE nbf_tgt_number = ? ORDER BY brl_id, nbf_number',
                      (last_target,)).fetchall()}


def codes_of(held: Held) -> list:
    """For each recipe its scores of TOP and of WORST at every known draw, a character each: 4 x hits + extra; '.' where
    there is no ticket. For example ['5104...', '0140...']."""
    letters = np.array([*CODE, '.'])
    which = np.where(held.hits < 0, len(CODE), 4 * held.hits + held.extra)[:, :, :held.scored]
    return [[''.join(letters[which[end, recipe]]) for end in range(2)] for recipe in range(len(held.ids))]


def next_tickets(held: Held) -> list:
    """For each recipe its TOP and its WORST for the next draw, as '3 8 12 19 20 31 34 + 7'; '' where there is none."""
    found = []
    for recipe in range(len(held.ids)):
        its = []
        for end in range(2):
            seven, ball = np.flatnonzero(held.its[end, recipe, -1]) + 1, held.balls[end, recipe, -1]
            its.append(' '.join(map(str, seven)) + (f' + {ball}' if ball else ''))
        found.append(its)
    return found


def leads_of_levels(held: Held) -> dict:
    """{'vector|ANY': [TOP's lead over luck in usual spreads, WORST's], ...} for every value of every loop, over the
    test draws: the average of all its entries."""
    found = {}
    for level, name in enumerate(LEVELS):
        values = [held.recipes[one][level] for one in held.whole]
        for value in dict.fromkeys(values):
            who = held.whole[[one == value for one in values]]
            found[f'{name}|{value}'] = [lead(held.its[end, who, :held.marked].mean(axis=0), held.drawn[:held.marked])
                                        for end in range(2)]
    return found


def bins(base: sqlite3.Connection, first: int, last: int) -> list:
    """[board, TOP or WORST, tenth of the chance (10: exactly 100%), asked, caught, the chances added up, taken, gap in
    usual spreads]. Every recipe at a draw uses the same random numbers, so the spread is taken from draw to draw, where
    they are fresh, and not from the count of circles; a draw without such a circle counts as no gap. None: there is no
    spread to measure by."""
    sums, gaps = {}, {}
    for board, end, tenth, target, *its in base.execute(
            'SELECT brl_name, bin_end, bin_tenth, bin_tgt_number, SUM(bin_asked), SUM(bin_caught), SUM(bin_expected), '
            'SUM(bin_taken) FROM chance_bin JOIN barrel ON brl_id = bin_brl_id WHERE bin_tgt_number BETWEEN ? AND ? '
            'GROUP BY bin_brl_id, 2, 3, 4', (first, last)):
        key = board, end, tenth
        sums[key] = sums.get(key, np.zeros(4)) + its
        gaps.setdefault(key, np.zeros(last - first + 1))[target - first] = its[1] - its[2]
    rows = []
    for (board, end, tenth), (asked, caught, expected, taken) in sorted(sums.items()):
        gap = gaps[board, end, tenth]
        spread = gap.std(ddof=1) * len(gap) ** .5 if len(gap) > 1 else 0
        rows.append([board, end, tenth, int(asked), int(caught), round(expected, 1), int(taken),
                     round(float(gap.sum() / spread), 2) if spread > 1e-6 else None])
    return rows


def flights(held: Held) -> list:
    """[board, 1 for the flights that made TOP and 0 for those that went on, how many, how many were launched again, the
    most launches of one flight], over the test draws."""
    return held.base.execute(
        'SELECT brl_name, flt_order <= brl_particles, COUNT(*), SUM(flt_launch > 1), MAX(flt_launch) FROM flight '
        'JOIN barrel ON brl_id = flt_brl_id WHERE flt_prd_id BETWEEN ? AND ? GROUP BY flt_brl_id, 2 '
        'ORDER BY flt_brl_id, 2 DESC', (held.first * PER_TARGET, (held.last + 1) * PER_TARGET - 1)).fetchall()


def flags_of_starts(held: Held) -> dict:
    """How many starts there were over the test draws, and how many had something out of the ordinary."""
    names = 'all', 'borrowed', 'no_direction', 'never_drawn'
    return dict(zip(names, held.base.execute(
        'SELECT COUNT(*), SUM(stt_borrowed), SUM(stt_no_direction), SUM(nbf_times = 0) FROM start '
        'JOIN path ON pth_id = stt_pth_id JOIN number_before ON nbf_tgt_number = pth_tgt_number AND nbf_brl_id = '
        'pth_brl_id AND nbf_number = pth_number WHERE stt_lcs_id BETWEEN ? AND ?',
        (held.first * PER_DRAW, (held.last + 1) * PER_DRAW - 1)).fetchone()))


# ----------------------------------------------------------------------------------------------- how the tickets behave

def behaviour(held: Held) -> list:
    """How the tickets behave, by starting numbers, TOP and WORST apart, averages for one ticket of seven: [starting
    numbers, TOP or WORST, how many are among the seven that the particles started from, how many are of the draw just
    before, how many of those came again, what luck gives for that, how many of its others came, what luck gives for
    that, how many changed since the ticket before, how many two seeds share (None with one seed)].
    What luck gives, if a ticket took k of the draw before and r of that came again: k x r / 7 among them, and
    (7 - k) x (7 - r) / (N - 7) among the others (JDG-8)."""
    marked, base = slice(0, held.marked), held.base
    began = np.zeros((held.marked, 1 + max(base.execute('SELECT MAX(way_id) FROM way').fetchone()), held.numbers), bool)
    for launches, number in base.execute(
            'SELECT stt_lcs_id, pth_number FROM start JOIN path ON pth_id = stt_pth_id WHERE stt_brl_id = 1 AND '
            'stt_lcs_id BETWEEN ? AND ?', (held.first * PER_DRAW, (held.last + 1) * PER_DRAW - 1)):
        draw, launches = divmod(launches, PER_DRAW)
        began[draw - held.first, launches // PER_WAY, number - 1] = True
    before = np.zeros((held.marked, held.numbers))
    for draw, _, number in base.execute('SELECT * FROM drawn WHERE dwn_drw_number BETWEEN ? AND ?',
                                        (held.first - 1, held.last - 1)):
        before[draw - held.first + 1, number - 1] = 1
    drawn = held.drawn[marked]
    again = (before * drawn).sum(axis=1)                                            # of the last draw, drawn again
    ways = dict(base.execute('SELECT rcp_id, rcp_way_id FROM recipe'))
    way = np.array([ways[held.ids[one]] for one in held.whole])
    rows = []
    for start in dict.fromkeys(held.recipes[one][START] for one in held.whole):
        here = [place for place, one in enumerate(held.whole) if held.recipes[one][START] == start]
        who = held.whole[here]
        groups = {}
        for one in who:
            groups.setdefault(tuple(held.recipes[one][:SEED]), []).append(one)
        for end, name in enumerate(ENDS):
            its = held.its[end][who][:, marked]
            kept, right = (its & (before > 0)).sum(axis=2), (its & (drawn > 0)).sum(axis=2)
            right_again = (its & (before * drawn > 0)).sum(axis=2)
            alike = [float((held.its[end, a, marked] & held.its[end, b, marked]).sum(axis=1).mean())
                     for group in groups.values() for at, a in enumerate(group) for b in group[:at]]
            rows.append([start, name, *(round(float(one), 2) for one in (
                (its & began[:, way[here]].transpose(1, 0, 2)).sum(axis=2).mean(), kept.mean(), right_again.mean(),
                (kept * again / SEVEN).mean(), (right - right_again).mean(),
                ((SEVEN - kept) * (SEVEN - again) / (held.numbers - SEVEN)).mean(),
                SEVEN - (its[:, 1:] & its[:, :-1]).sum(axis=2).mean() if held.marked > 1 else 0)),
                round(float(np.mean(alike)), 2) if alike else None])
    return rows


def pull(held: Held) -> list:
    """Whether weighted circles only pull the tickets towards the numbers drawn most: [small or large, TOP or WORST, how
    many of a ticket's seven are among the seven drawn most often until then, with weighted circles, and with unweighted
    ones], averages over the test draws and over recipes alike in all else."""
    most, rows = held.its[0, held.kinds.index(FREQUENCY), :held.marked], []
    for size in ('small', 'large'):
        on, off = matched(held, CIRCLE, f'{size}_radius_weighted', f'{size}_radius_unweighted')
        for end, name in enumerate(ENDS):
            if on:
                both = (held.its[end][who][:, :held.marked] & most for who in (on, off))
                rows.append([size, name, *(round(float(one.sum(axis=2).mean()), 2) for one in both)])
    return rows


def matched(held: Held, level: int, this: str, other: str) -> tuple:
    """Recipes in pairs that are alike in all but one loop: ([those with this value], [the same with the other])."""
    index, left, right = {tuple(held.recipes[one]): one for one in held.whole}, [], []
    for its, one in index.items():
        if its[level] != this:
            continue
        other_one = [*its[:level], other, *its[level + 1:]]
        if other == rules.ANY and other_one[START] == rules.LAST_DRAW:
            other_one[HISTORY] = rules.NOT_USED                             # LAST_DRAW's one ANY serves for both
        if tuple(other_one) in index:
            left.append(one)
            right.append(index[tuple(other_one)])
    return left, right


def pairs(held: Held, fresh: bool) -> dict:
    """{'pairs': two values of one loop against each other, all else alike: [this, other, TOP or WORST, how many pairs,
    hits of each, the difference's lead over luck in usual spreads, how many numbers the two tickets share];
    'named': the figure named beforehand with its match against ANY (JDG-7), see named_figure()}. Hits are the average
    total over the test draws."""
    marked, found = slice(0, held.marked), []
    drawn, total = held.drawn[marked], np.where(held.hits < 0, 0, held.hits)[:, :, marked].sum(axis=2)
    sides = [(f'weighted circles ({size})', f'unweighted circles ({size})', CIRCLE, f'{size}_radius_weighted',
              f'{size}_radius_unweighted') for size in ('small', 'large')]
    sides += [(rules.AVERAGE, rules.REVERSED, VECTOR, rules.AVERAGE, rules.REVERSED)]
    sides += [(one, 'ANY (a random direction)', VECTOR, one, rules.ANY) for one in BY_HISTORY]
    compared = [(this, other, *matched(held, *its)) for this, other, *its in sides]
    large = [matched(held, CIRCLE, f'large_radius_{one}', f'small_radius_{one}') for one in ('weighted', 'unweighted')]
    compared += [('large circles', 'small circles', *(a + b for a, b in zip(*large))),
                 ('RECENT history', 'ALL history', *matched(held, HISTORY, 'RECENT', 'ALL'))]
    compared += [(f'starting from {this}', f'starting from {other}', *matched(held, START, this, other))
                 for this, other in combinations(rules.STARTING_NUMBERS_TYPES, 2)]
    for this, other, left, right in compared:
        for end, name in enumerate(ENDS):
            if left:
                one, two = (held.its[end][who][:, marked] for who in (left, right))
                found.append([this, other, name, len(left), round(float(total[end, left].mean()), 2),
                              round(float(total[end, right].mean()), 2),
                              lead(one.mean(axis=0) - two.mean(axis=0), drawn),
                              round(float((one & two).sum(axis=2).mean()), 2)])
    return {'pairs': found, 'named': named_figure(held, total, drawn, 1 if fresh else len(rules.SEEDS))}


def named_figure(held: Held, total: np.ndarray, drawn: np.ndarray, seeds: int) -> list:
    """The figure named beforehand: TOP's hits with weighted circles and a vector that goes by history (JDG-7). Returns
    [how many of its recipes are there, how many there should be, their hits, their lead over luck, how many whole
    threes are there, how many there should be, the hits of ANY in their place, the lead of the difference].
    A whole three is the three vectors, all else alike, and the ANY that is their match; LAST_DRAW's one ANY is the
    match of both histories. The last two are given only with every three there, and are None otherwise: a part of them
    would not be the same recipes.
    total[end, recipe]: the hits over the test draws.  drawn: those draws.  seeds: how many there should be."""
    def average(who: list) -> np.ndarray:
        """For each test draw and number, the part of some recipes' TOP tickets that hold it."""
        return held.its[0][who][:, :held.marked].mean(axis=0)
    named = [one for one in held.whole if 'unweighted' not in held.recipes[one][CIRCLE]
             and held.recipes[one][VECTOR] != rules.ANY and held.recipes[one][SHARE] in WHOLE[rules.SHARE]]
    wanted, threes = set(named), {}
    for vector in BY_HISTORY:
        for one, other in zip(*matched(held, VECTOR, vector, rules.ANY)):
            if one in wanted:
                start, history, _, *rest = held.recipes[one]
                threes.setdefault((start, history, *rest), []).append((one, other))
    threes, due = [its for its in threes.values() if len(its) == len(BY_HISTORY)], THREES_FOR_EACH_SEED * seeds
    found = [len(named), due * len(BY_HISTORY),
             *((round(float(total[0, named].mean()), 2), lead(average(named), drawn)) if named else (None, None)),
             len(threes), due]
    if len(threes) != due:
        return [*found, None, None]
    those, any_ = zip(*(pair for its in threes for pair in its))
    return [*found, round(float(total[0, list(any_)].mean()), 2),
            lead(average(list(those)) - average(list(any_)), drawn)]


# ---------------------------------------------------------------------------------------------- the leaders' favourites

def leaders_pick(by: np.ndarray, then: np.ndarray, its: np.ndarray, balls: np.ndarray) -> tuple:
    """What the leaders' tickets for one draw hold most often: (the seven main numbers, from 0, and the Powerball, None
    where there is none). by, then: each entry's total over the draws before, of what it leads by and of what settles
    equal ones; still equal ones go by their place. its[entry, number], balls[entry]: their tickets for the draw."""
    order = np.lexsort((-then, -by))[:LEADERS]                              # equal ones keep their places
    seven = np.argsort(-its[order].sum(axis=0), kind='stable')[:SEVEN]      # the lower number first among equals
    counts = np.bincount(balls[order])
    return seven, int(counts[1:].argmax()) + 1 if len(counts) > 1 else None


def look_back(held: Held) -> dict:
    """Would the leaders' favourite numbers have done well (T-20)? At each test draw after the first WAIT: the LEADERS
    entries that led over the test draws before it, by hits and then points, and by points and then hits; equal ones TOP
    before WORST, then the lowest ID. Their tickets for that draw pick the seven main numbers, and the Powerball, that
    they hold most often.
    Returns {'draws', 'wait', 'leaders': how many there were, at most LEADERS, and 'hits' and 'points' (by which they
    led): {'hits', 'extra', 'points': the totals of those tickets, 'won': [how many draws won no division, Division 1,
    2, ...]}}."""
    draws = held.marked - WAIT
    found = {'draws': max(draws, 0), 'leaders': min(LEADERS, 2 * len(held.whole)), 'wait': WAIT}
    if draws <= 0 or not len(held.whole):
        return found | {'draws': 0}

    def entries(table: np.ndarray) -> np.ndarray:
        """TOP's rows of the whole recipes, then WORST's, over the test draws."""
        return np.concatenate([table[end][held.whole][:, :held.marked] for end in range(2)])
    hits, its, balls = entries(held.hits), entries(held.its), entries(held.balls)
    so_far = {'hits': np.cumsum(hits, axis=1), 'points': np.cumsum(held.points[hits, entries(held.extra)], axis=1)}
    extras = scored_only(held)
    for by, then in (('hits', 'points'), ('points', 'hits')):
        total = {'hits': 0, 'extra': 0, 'points': 0, 'won': [0] * (1 + int(held.division.max()))}
        for at in range(WAIT, held.marked):
            seven, ball = leaders_pick(so_far[by][:, at - 1], so_far[then][:, at - 1], its[:, at], balls[:, at])
            right = int(held.drawn[at, seven].sum())
            extra = int(ball == held.came[at]) if ball else len(set((seven + 1).tolist()) & extras[at])
            total['hits'] += right
            total['extra'] += extra
            total['points'] += int(held.points[right, extra])
            total['won'][int(held.division[right, extra])] += 1
        found[by] = total
    return found


def scored_only(held: Held) -> list:
    """Of each test draw, the supplementaries: a set of numbers."""
    found = [set() for _ in range(held.marked)]
    for draw, number in held.base.execute('SELECT * FROM scoring_only WHERE sco_drw_number BETWEEN ? AND ?',
                                          (held.first, held.last)):
        found[draw - held.first].add(number)
    return found


# ----------------------------------------------------------------------------------------------- the same as plain text

def a_lot(spreads: float | None) -> str:
    """Whether a lead is more than luck commonly gives, in words, for example 'ordinary (-0.31)'. The page says it in
    the same way."""
    if spreads is None:
        return 'no difference to measure'
    size = abs(spreads)
    return f'{"ordinary" if size <= ORDINARY else "unusual" if size <= UNUSUAL else "very unusual"} ({spreads:+.2f})'


def so_many(average: float) -> str:
    """How many entries luck gives on average, as short as it can be said."""
    if average < .01:
        return 'under 0.01'
    return f'{average:,.0f}' if average >= 10 else f'{average:.1f}' if average >= 1 else f'{average:.2f}'


def won_words(won: list) -> str:
    """Division wins in short, for example '8x4 9x2'. won: how many draws won no division, Division 1, 2, ..."""
    return ' '.join(f'{division}x{many}' for division, many in enumerate(won) if division and many) or '-'


def entries_of(one: dict) -> list:
    """Every entry with a score at all the test draws: [(its values, TOP or WORST, hits, points, its division wins, its
    recipe's ID), ...] in the order that settles equal ones: TOP before WORST, then the lowest ID. one: what facts_of()
    gave."""
    prize = {(hits, extra): (division, points) for hits, extra, division, points in one['prizes']}
    rows, divisions = [], 1 + max(division for division, _ in prize.values())
    for end, name in enumerate(ENDS):
        for number, recipe, codes in zip(one['ids'], one['recipes'], one['codes']):
            code = codes[end][:one['marked']]
            if '.' in code:
                continue
            got = [divmod(CODE.index(each), 4) for each in code]
            won = np.bincount([prize[each][0] for each in got], minlength=divisions).tolist()
            rows.append((recipe, name, sum(each[0] for each in got), sum(prize[each][1] for each in got), won, number))
    return rows


def wrapped(line: str, first: str = '  ', after: str = '  ') -> list:
    """One paragraph in lines that are not too wide."""
    lines, now = [], first
    for word in line.split():
        if len(now) + 1 + len(word) > WIDE and now.strip():
            lines.append(now.rstrip())
            now = after
        now += word + ' '
    return [*lines, now.rstrip()]


HEAD = """PCF EXPERIMENT A: DO EARLIER DRAWS HELP US PICK? (R-062A, single prediction)

{banner}
Seven particles fly over the board of numbers until circles round the numbers catch them. Where they start, and which
way they fly, comes from earlier draws; only the recipes with ANY fly any way at all, by pure chance, to compare with.
The first seven numbers to catch one are a ticket, TOP. The particles fly on until seven numbers are left: a second
ticket, WORST. We expect neither to do better than blind luck.

WORDS
  Hit: one main number right.   Recipe: one full set of choices, the seed included.
  Entry: one recipe's TOP, or its WORST, followed through all the test draws.
  ID: a recipe's number, the same in both games and in every database: ask the database WHERE recipe = it. Its eight
  figures are its settings in the order in which they are named here; the page says what each figure means.
  8x4 9x2: Division 8 four times and Division 9 twice.   Points: a score for wins, not money; bigger wins score more.
  Ordinary: luck often gives as much. The figure in brackets counts usual spreads; beyond 2 is unusual, beyond 3 very
  unusual. They are guides and no tests: among many results side by side some pass them by luck.

This text has every order of sections 1, 3, 4 and 7 in short. The page beside it has the whole, explains each part, and
can put the rest in other orders."""


def text_of_report(games: list, banner: str, limits: dict) -> str:
    """The report in short. games: what facts_of() gave for each.  banner: what kind of draws they are; '' for real
    ones.  limits: the [REPORT] part of the lists' file."""
    out = HEAD.format(banner=banner + '\n' if banner else '').split('\n')
    for one in games:
        out += text_of_game(one, limits)
    return '\n'.join(out) + '\n'


def text_of_game(one: dict, limits: dict) -> list:
    """The lines of one game. one: what facts_of() gave.  limits: as in text_of_report()."""
    draws, law = one['marked'], np.array(one['luck']['hits'])
    mean, spread = mean_and_spread(law, draws)
    rows = entries_of(one)
    ours = [row for row in rows if not row[0][0].startswith('CONTROL')]
    out = ['', '=' * WIDE, *wrapped(
        f'{one["shown"].upper()}: the {draws} test draws, {one["first"]} to {one["last"]}. Blind luck gives an entry '
        f'{mean:.1f} hits, commonly within {spread:.0f} either way.', '', ''), '=' * WIDE, '']
    out += [line for words in cover(one) for line in wrapped(words)]
    out += ['', '1. DID EARLIER DRAWS HELP?', *(line for words in named_words(one) for line in wrapped(words)), '',
            'TWO VERY SIMPLE CHOICES, TO COMPARE']
    names = {('CONTROL LAST', TOP): 'the last draw again', ('CONTROL FREQUENCY', TOP): 'the most drawn',
             ('CONTROL FREQUENCY', WORST): 'the least drawn'}
    out += [f'  {names[recipe[0], end]:<22}{hits:>4} hits {points:>3} points   {won_words(won)}'
            for recipe, end, hits, points, won, _ in rows if recipe[0].startswith('CONTROL')]
    if not ours:
        return [*out, '', *wrapped('No recipe has a ticket for every test draw yet, so there is nothing to rank.')]
    out += ['', '3. WHICH CHOICES DID BEST ON AVERAGE?', *levels_lines(one, ours, mean)]
    tails = {'hits': at_least(law, draws), 'points': at_least(np.array(one['luck']['points']), draws)}
    for words, by, then in (('hits', 2, 3), ('points', 3, 2)):
        out += ['', f'4. WHICH ENTRIES DID BEST OF ALL {len(ours):,}, BY {words.upper()}?', *wrapped(
            f'The first {IN_THE_TEXT}; the page has more. They look good, but they are the best of so many. The last '
            f'figure of a line says how many entries with as many {words}, or more, luck alone gives among so many, '
            'on average. "=" marks equal ones, which share a place.')]
        ranked = sorted(ours, key=lambda its: (-its[by], -its[then]))
        keys = [(row[by], row[then]) for row in ranked]
        level = Counter(keys)
        for key, row in list(zip(keys, ranked))[:IN_THE_TEXT]:
            (*values, share, seed), end, hits, points, won, name = row
            place = '=' * (level[key] > 1) + str(keys.index(key) + 1)
            out.append(f'  {place:>3} {end:<6}{hits:>4} hits {points:>3} points  {won_words(won):<16} '
                       f'{so_many(tails[words][row[by]] * len(ours)):>10}')
            out.append(f'      {name}: {", ".join(values)}, {share}%, seed {seed}')
        if keys[IN_THE_TEXT:].count(keys[:IN_THE_TEXT][-1]):
            out.append(f'      {keys[IN_THE_TEXT:].count(keys[IN_THE_TEXT - 1]):,} more level with the last one shown')
    return out + ['', *favourites_lines(one, ours, limits['FAVOURITES_OF_THE_BEST'])]


def cover(one: dict) -> list:
    """What the page says at its top of how much is there: a list of sentences."""
    found = ['Each test draw was predicted from the draws before it alone. The database\'s own checks were all sound '
             'when it was finished.']
    if one['later']:
        found.append('The draws after the test draws are kept apart. ' + ' '.join(
            f'Draw {draw}: its {many:,} predictions were made '
            + ('when its result was in the database already.' if not early else
               'before its result was in the database.' if early == many else
               f'before its result was in the database, but for {many - early:,} that were made later.')
            for draw, early, many in one['later']))
    if one['left']:
        found.append('The lists did not ask for the whole grid in this run. Left out: ' + '; '.join(
            f'{loop} {", ".join(values)}' for loop, values in one['left']) + '. What was made of it before is in this '
            'report all the same.')
    if one['added']:
        found.append('Added to the lists after the first run, so chosen after looking (a star marks them on the page): '
                     + '; '.join(f'{loop} {", ".join(values)}' for loop, values in one['added']) + '.')
    if one['apart']:
        found.append(f'{one["apart"]:,} recipes have no ticket for some of the test draws, since a run was stopped and '
                     'the lists were then changed. They are in no comparison over all the test draws.')
    return found


def named_words(one: dict) -> list:
    """The figure that was named beforehand, in sentences."""
    many, whole, hits, ahead, threes, threes_due, other, gap = one['named']
    if not many:
        return ['The recipes we named beforehand (weighted circles, direction from earlier draws) are not there.']
    found = ['For the five agreed seeds we named a figure beforehand. Here it is for one fresh seed: for looking, and '
             'not that figure.'] if one['fresh'] else []
    found += [] if many == whole else [f'INCOMPLETE: {many:,} of the {whole:,} recipes that it takes are there.']
    found += [f'The {many:,} recipes {"like those " if one["fresh"] else ""}we named beforehand (weighted circles, '
              f'direction from earlier draws) average {hits:.2f} hits with TOP.',
              f'Against blind luck: {a_lot(ahead)}.',
              f'The same recipes with random directions (ANY) average {other:.2f}. The difference: {a_lot(gap)}.'
              if threes == threes_due else
              f'Their match with random directions (ANY) is not whole, so it is not given here: it needs {threes_due} '
              f'threes of recipes, and {threes} are there. Section 5 of the page has the pairs there are.']
    return [*found, 'The figure puts many kinds of recipe together, so a pattern that only one kind can use may hardly '
                    'show in it: section 3 has the kinds, and the page more.']


def levels_lines(one: dict, ours: list, mean: float) -> list:
    """Each loop by itself: its values by the average of their entries."""
    out = [f'{"":<40}{"hits":>8}{"points":>8}{"against luck":>14}   {"is that a lot?":<23}{"entries":>8}']
    for level, loop in enumerate(LEVELS):
        groups = {}
        for row in ours:
            groups.setdefault((row[0][level], row[1]), []).append(row)
        if len(groups) == 2:
            continue                                                                # one value alone: nothing to rank
        out.append(f'  {loop.replace("_", " ")}')
        means = [(key, len(its), *(float(np.mean([row[at] for row in its])) for at in (2, 3)))
                 for key, its in groups.items()]
        for (value, end), many, hits, points in sorted(means, key=lambda each: (-each[2], -each[3])):
            spreads = one['levels'][f'{loop}|{value}'][ENDS.index(end)]
            out.append(f'    {str(value):<30}{end:<6}{hits:8.2f}{points:8.2f}{hits - mean:+14.2f}   '
                       f'{a_lot(spreads):<23}{many:>8,}')
    there, average, most, largest = BY_LUCK['levels']
    if len(ENDS) * len(one['levels']) != there:
        return out
    return out + wrapped(f'Several can stand out at once by luck, since their tickets are much alike. In {HISTORIES} '
                         f'invented fair histories {average} of these {there} were more than ordinary on average, and '
                         f'{most} in one of them; none went beyond {largest}.')


def favourites_lines(one: dict, ours: list, limit: int) -> list:
    """The numbers that the leaders pick most for the next draw, and how such tickets would have done. one: what
    facts_of() gave.  ours: its entries, as entries_of() gives them.  limit: how many leaders to take, of those that
    have a ticket for that draw; the page begins with the same."""
    draw, back = one['targets'][-1], one['favourites']
    tickets = {(name, end): its[at] for name, its in zip(one['ids'], one['next']) for at, end in enumerate(ENDS)}
    able = [row for row in ours if tickets[row[-1], row[1]]]
    leaders, gone = min(limit, len(able)), len(ours) - len(able)
    out = [f'7. THE NUMBERS THE LEADERS PICK MOST FOR THE NEXT DRAW, {draw}' + (
        f' (of the {leaders} best, how many pick each)' if able else '')]
    if gone:
        out += wrapped(f'{gone:,} {"entry has" if gone == 1 else "entries have"} no ticket for it: a value of theirs '
                       f'was not on the lists then. {"It is" if gone == 1 else "They are"} left out here.')
    for name, by, then in (('hits', 2, 3), ('points', 3, 2)):
        first = sorted(able, key=lambda row: (-row[by], -row[then]))[:leaders]
        if not first:
            continue
        its = [tickets[row[-1], row[1]].split(' + ') for row in first]
        picked = Counter(int(number) for main, *_ in its for number in main.split())
        seven = sorted(picked, key=lambda number: (-picked[number], number))[:SEVEN]
        balls = Counter(int(ball) for _, *extra in its for ball in extra)
        ball = min(balls, key=lambda number: (-balls[number], number)) if balls else None
        out.append(f'  the best on {name:<7} {"  ".join(f"{number} ({picked[number]})" for number in sorted(seven))}'
                   + (f'   Powerball {ball} ({balls[ball]})' if balls else ''))
    if able:
        out += wrapped(f'Blind tickets would give a number about {leaders * SEVEN / one["numbers"]:.0f} picks. Draw '
                       f'{draw} was still to come when these tickets were made.')
    if not back['draws']:
        return out
    more = 'Powerballs' if one['game'] == rules.POWERBALL else 'supplementaries'
    luck = {key: mean_and_spread(np.array(one['luck'][key]), back['draws'])[0] for key in ('hits', 'points')}
    return out + wrapped(
        f'Such tickets, tried on the last {back["draws"]} test draws, each made from the {back["leaders"]} leaders of '
        'that moment: ' + '; '.join(
            f'the best on {name} {back[name]["hits"]} hits, {back[name]["extra"]} {more} right and '
            f'{back[name]["points"]} points' + (f' ({won_words(back[name]["won"])})' if back[name]['points'] else '')
            for name in ('hits', 'points'))
        + f'. Blind luck averages {luck["hits"]:.1f} hits, {back["draws"] * one["luck"]["extra"]:.1f} {more} and '
          f'{luck["points"]:.1f} points.')


# ----------------------------------------------------------------------------------------------- the page and the ZIP

def banner_of(games: list) -> str:
    """What is said first where the draws are not the real ones, or the seed is a fresh one; '' otherwise."""
    if games[0]['kind'] == pcf_source.INVENTED:
        return 'INVENTED DRAWS: EVERY LEAD HERE IS LUCK.'
    return 'ONE FRESH SEED: FOR LOOKING, APART FROM THE FIVE.' if games[0]['fresh'] else ''


def page_of(games: list, limits: dict) -> str:
    """The page, whole. limits: the [REPORT] part of the lists' file. Refuses (Stopped) a template without the one place
    for the facts."""
    template = line_feeds_only(text_of(TEMPLATE.read_bytes(), str(TEMPLATE)))
    if template.count(PLACE) != 1:
        raise rules.Stopped(f'{TEMPLATE} does not have the one place the facts go in. Take it from Git.')
    its = {'games': [one | {'cover': cover(one)} for one in games], 'banner': banner_of(games), 'limits': limits,
           'figures': [list(rules.FIGURES[loop].items()) for loop in rules.FIGURES],
           'by_luck': BY_LUCK | {'histories': HISTORIES}}
    return template.replace(PLACE, json.dumps(its, separators=(',', ':')).replace('</', '<\\/'))


def mark_of(one: dict) -> str:
    """What kind of draws a report is of, for its name: REAL or INVENTED_6202, and with _FRESH if the seed is a fresh
    one. It goes by what the database recorded, not by its name. one: what facts_of() gave for a game."""
    number = one['run'][1].split()[-1]                                          # 'invented fair history 6202'
    invented = pcf_source.INVENTED + (f'_{number}' if number.isdecimal() else '')
    return (invented if one['kind'] == pcf_source.INVENTED else pcf_source.REAL) + '_FRESH' * one['fresh']


def make(databases: list, folder: Path, limits: dict, screen, look=lambda: None) -> Path:
    """Make a run's report: one ZIP with the page, the text and what the screen said, in the folder REPORTS. It gets its
    name only when it is whole. Returns its path.

    databases: [(its path, its open database), ...], one for each game.  folder: where the databases lie.
    limits: the [REPORT] part of the lists' file.  screen: gives what the screen has said, as a list of lines; asked for
    when the page and the text are made.  look: called at the heaviest places, so that the memory can be looked at."""
    games = [facts_of(base, path.stat().st_size, look) for path, base in databases]
    now = datetime.now()
    last = '_'.join(f'd{one["first"] + one["scored"] - 1}' for one in games)
    name = f'{now:%Y%m%d}-R062A_SINGLE_{mark_of(games[0])}_{last}_{now:%Y%m%d_%H%M%S}{now.microsecond // 1000:03}'
    files = {'report.html': page_of(games, limits), 'report.txt': text_of_report(games, banner_of(games), limits),
             'screen.txt': '\n'.join([*screen(), SCREEN_ENDS]) + '\n'}
    path = folder / REPORTS / f'{name}.zip'
    path.parent.mkdir(exist_ok=True)
    making = path.with_name(path.name + WORKING)
    try:
        with zipfile.ZipFile(making, 'w', zipfile.ZIP_DEFLATED) as its:
            for ending, text in files.items():
                its.writestr(f'{name}_{ending}', text.replace('\n', '\r\n').encode('utf-8', 'backslashreplace'))
        making.replace(path)
    except BaseException:
        making.unlink(missing_ok=True)                                              # half a ZIP is of no use to anyone
        raise
    return path
