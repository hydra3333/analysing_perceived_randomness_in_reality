"""Does the database software fit the tree it is building in: the reports' columns, and what the reviewed code answers.

What this file is for
    The loader of a results database (R-052) is one part of a tree and the reporting part is another; each is
    installed and recorded by itself, and two records that each match do not show that the two fit. So a build asks
    two things before it loads anything, and stops on either:
      - the columns the tree's own reporting part gives each ranking CSV of this game, against the fields the
        database's definition has for them: compared as sets, whatever their order, with their types;
      - each reviewed function whose answers the loader stores, tried on a small invented input (or on the game's
        own rules) whose answer is known without it: a function can keep its name and its arguments and change what
        it returns.
    A difference means that the software does not fit, not that a file is bad: nothing is loaded, and the remedy is
    a release that carries a matching DB, installed.

    What is not tried here, and why: reporting.report_inputs.load_game reads a whole tree, so no small invented
    input exists for it; what it gives is held against the stored lines by the loader's own reading and by the
    checks on the finished database.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.1 step 4 and N1 (section
    7.2A: what stops the build), and the Delivery design's section 9 (the reviewer's B8: after any copy).

Which of the project's own modules it uses
    db_report_fields                      the rule for a CSV's headings, and the reporting part's columns
    reporting.fair_laws                   laws_of_game: tried against the game's own rules
    reporting.method_reports, measures, hit_rates    the fair figures of the reference rows: tried likewise
    reporting.method_table                barrel_draw: tried on an invented barrel of four numbers
    game_profiles (src/methods/_common)   get_profile: the game's barrels

What uses it
    db_build.py (the build), and the tests.
"""
from __future__ import annotations

import math
from fractions import Fraction

from _common.game_profiles import get_profile
from reporting import fair_laws, hit_rates, measures, method_reports, method_table

import db_report_fields as fields
from db_reference import MAIN, MEAN_RANK_MEASURE, PAIR_MEASURE

# The remedy, in the design's words, said once after the differences found.
REMEDY = ('The database software and this tree\'s reporting part do not fit. Nothing was loaded. Install a release '
          'that carries a matching DB; in DEV, bring the definition up to the reporting part under a new version '
          '(infrastructure\\deploy\\db_definitions.py says what differs).')
# The most names said of one kind of difference; the count is always given.
NAMES_SHOWN = 6
# The invented barrel the reviewed figures of a draw are tried on: numbers 1 to 4, two picked and two drawn; numbers
# 1 and 2 scored equally, so that they share the middle of places 1 and 2. TOP is {1, 2} and WORST {3, 4}; the
# numbers drawn are 2 and 3, one hit each.
TRIAL_RECORD = {'label_low': 1, 'label_high': 4, 'selected_count': 2, 'scores': [3.0, 3.0, 1.0, 0.0],
                'ranking': [1, 2, 3, 4], 'top': [1, 2], 'worst': [3, 4]}
TRIAL_DRAWN = (2, 3)
# How closely a figure that is a float must agree with its known answer.
CLOSE = 1e-12


def some(names) -> str:
    """A few of some names and how many there are, for example '3: trk_a, trk_b, trk_c'."""
    names = sorted(names)
    return f'{len(names)}: {", ".join(names[:NAMES_SHOWN])}{" ..." if len(names) > NAMES_SHOWN else ""}'


def column_faults(database, game_id: str) -> list:
    """Where the tree's reporting part and the database's definition differ on a ranking CSV's columns.

    database: a connection to a database made from the game's definition.  game_id: the game.
    Returns each difference in plain words, [] if they agree: a field the reporting part's columns give and the
    table lacks; a field the table has and the columns no longer give; a field of another type; a fact of the
    file whose own field the definition lacks; and the rule itself refusing the columns.
    """
    found = []
    things = database.execute("SELECT name FROM sqlite_master WHERE type IN ('table', 'view')").fetchall()
    every = {row[1] for name, in things for row in database.execute(f'PRAGMA table_info({name})')}
    try:
        laws = fair_laws.laws_of_game(game_id)
        for kind in fields.KINDS:
            table = fields.ROW_TABLE[kind][0]
            headings = fields.headings_of(kind, fields.report_columns(laws, kind))
            due = {item.field: item.sql_type for item in headings if item.disposition == fields.ROW}
            keys = {item.field for item in headings if item.disposition == fields.KEY}
            held = {row[1]: row[2] for row in database.execute(f'PRAGMA table_info({table})')
                    if row[1] not in fields.LOADER_FIELDS}
            lacking, extra = (set(due) | keys) - set(held), set(held) - set(due) - keys
            other = {name for name in set(due) & set(held) if due[name] != held[name]}
            elsewhere = {item.field for item in headings if item.disposition == fields.ONCE} - every
            if lacking:
                found.append(f'{game_id} {table}: the reporting part gives columns whose fields the definition '
                             f'lacks ({some(lacking)}).')
            if extra:
                found.append(f'{game_id} {table}: the definition has fields the reporting part\'s columns no '
                             f'longer give ({some(extra)}).')
            if other:
                found.append(f'{game_id} {table}: fields whose type is not the one their column has now '
                             f'({some(other)}).')
            if elsewhere:
                found.append(f'{game_id} {kind}: facts of the file whose own fields the definition lacks '
                             f'({some(elsewhere)}).')
    except Exception as fault:              # the rule or the reporting part refusing: the software does not fit
        found.append(f'{game_id}: the reporting part\'s columns could not be read by the database\'s rule '
                     f'({type(fault).__name__}: {fault}).')
    return found


def hypergeometric(size: int, picked: int, hits: int) -> Fraction:
    """The chance that `picked` numbers of a barrel of `size`, drawn fairly, hold exactly `hits` of a ticket's
    `picked` numbers; for example hypergeometric(35, 7, 7) is 1/6724520."""
    return Fraction(math.comb(picked, hits) * math.comb(size - picked, picked - hits), math.comb(size, picked))


def law_trials(game_id: str) -> list:
    """The reviewed fair laws of a game against the game's own rules: [(what, answer, known answer), ...]."""
    profile, laws = get_profile(game_id), fair_laws.laws_of_game(game_id)
    trials = []
    for barrel in profile.barrels:
        size = barrel.high - barrel.low + 1
        if barrel.barrel_id == MAIN:
            chances = [hypergeometric(size, barrel.selected, hits) for hits in range(barrel.selected + 1)]
            trials.append(('the chance of each count of main hits', list(laws.main), chances))
            trials.append(('luck\'s main hits a draw', laws.main_mean, Fraction(barrel.selected ** 2, size)))
            top = chances[-1]
        else:
            trials.append(('luck\'s Powerball hits a draw', laws.powerball, Fraction(barrel.selected, size)))
            top = top * Fraction(barrel.selected, size)
        trials.append((f'luck\'s mean rank, {barrel.barrel_id}',
                       Fraction(method_reports.expected_of(laws, MEAN_RANK_MEASURE[barrel.barrel_id])),
                       Fraction(size + 1, 2)))
        wins, losses, ties = method_reports.pair_chances_of(laws, PAIR_MEASURE[barrel.barrel_id])
        trials.append((f'TOP against WORST, {barrel.barrel_id}: the three chances are all there is, and TOP is no '
                       f'likelier to win than WORST', (wins + losses + ties, wins - losses), (1, 0)))
    trials.append(('the chance of division 1', laws.division_chances[0], top))
    trials.append(('any prize and no prize', sum(laws.division_chances) + laws.no_prize, 1))
    for event in hit_rates.events_of(laws):
        chance = measures.binomial_chance(laws, event.measure)
        trials.append((f'the fair rate of {event.identity} is an exact fraction between 0 and 1',
                       type(chance) is Fraction and 0 < chance < 1, True))
    return trials


def figure_trials() -> list:
    """The reviewed figures of one barrel at one draw (reporting.method_table.barrel_draw), on the invented barrel
    of four numbers: [(what, answer, known answer), ...]. The known answers are worked here by hand: the mid-ranks
    are 3/2, 3/2, 3 and 4, so the two numbers drawn total 9/2; the ranks' spread is 9/8, so the fair variance of
    that total is 2 * 9/8 * (4 - 2)/(4 - 1) = 3/2; the places are 2 and 3."""
    item = method_table.barrel_draw(TRIAL_RECORD, TRIAL_DRAWN, 1, 1, 'the loader\'s trial')
    top = {1: 1 / math.log2(2.5), 2: 1 / math.log2(2.5), 3: 1 / math.log2(4.0), 4: 1 / math.log2(5.0)}
    bottom = {1: 1 / math.log2(4.5), 2: 1 / math.log2(4.5), 3: 1 / math.log2(3.0), 4: 1 / math.log2(2.0)}
    trials = [('the total of the mid-ranks drawn', item.rank_total, Fraction(9, 2)),
              ('its fair variance', item.rank_variance, Fraction(3, 2)),
              ('the total of the frozen places drawn', item.place_total, 5),
              ('TOP\'s hits less WORST\'s', item.difference, 0)]
    for which, weights, name in ((False, top, 'MR10'), (True, bottom, 'MR10.BOTTOM')):
        gain, fair, _ = item.gains[which]
        known = (weights[2] + weights[3], 2 * sum(weights.values()) / 4)
        trials.append((f'{name}: the gain and luck\'s',
                       math.isclose(gain, known[0], rel_tol=CLOSE) and math.isclose(fair, known[1], rel_tol=CLOSE),
                       True))
    return trials


def function_faults(game_id: str) -> list:
    """Each reviewed function whose answer is not the known one, in plain words; [] if every one is.

    game_id: the game. A function that fails, or answers in another shape, is a fault like a wrong answer."""
    found = []
    for name, trials_of in (('the fair laws', lambda: law_trials(game_id)), ('the method figures', figure_trials)):
        try:
            found += [f'{game_id}: the reviewed code\'s answer is not the known one: {what} (it gave {answer}; the '
                      f'known answer is {known}).' for what, answer, known in trials_of() if answer != known]
        except Exception as fault:
            found.append(f'{game_id}: the reviewed code for {name} failed, or answers in another shape than the '
                         f'loader was written for ({type(fault).__name__}: {fault}).')
    return found


def faults(database, game_id: str) -> list:
    """Every way in which the database software does not fit this tree, for a game: the columns, then the reviewed
    functions. [] if it fits; otherwise the differences, with REMEDY last."""
    found = column_faults(database, game_id) + function_faults(game_id)
    return found + [REMEDY] if found else found
