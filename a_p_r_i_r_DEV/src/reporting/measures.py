"""The measures and the sorts of the ranking reports: the registry, each track's figures, and the ranks.

What this file is for
    The ranking reports order a game's tracks by many criteria. This file holds the registry of them and works
    them out for a track table:
      - a measure is one statistic of a track (MR1 prize rarity, MR7.MAIN main hits, each MR4 division event,
        ...). Most are tested against luck: they have a fair-draw law, two tails and a signed Z. MR0 and MR1-T
        are descriptions without a chance;
      - a sort is one ordering of the table by a measure: by its signed Z, by its rate a draw above luck, by its
        total above luck, or by the measure's own value. Several sorts of one measure are one test;
      - every measure is always computed and every sort is always ranked. Which sorts get a text file is a
        setting of the reports (slice S3) and changes nothing here, so the yardsticks never move.
    The registry is made from the game's laws, so the same code serves both games (nine divisions and a
    Powerball barrel; seven divisions and none). It computes no chance itself: every tail comes from
    reporting/fair_laws.py, asked once for all the tracks and draws of a run.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A4 (the measures
    of phase 1 and their sorts), A5.3 (the order of bracketed figures), A6 (ranks) and A7 (the yardsticks);
    the phase 2 design, RAT-92 (doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md), section 2.2: MR16's
    three new events, at least 2, 3 and 4 main hits at a draw, each a test of its own (its other events are MR4's
    and MR7.PB's, counted once);
    Part B section 4 (what becomes of each R3 measure); the code plan v0.2 sections 2 and 4, with the reviewer's
    C02 (a bounded figure is never an exact ranking key or a falsely resolved order) and S2-C02 (figures that
    are equal in exact arithmetic are made equal as floats, by reducing the exact fraction before any float is
    taken; no tolerance decides a tie; between distinct tracks with equal keys the order is the order of the
    list given). The definitions are R3 v0.5 section 17.6 (MR0, MR1, MR1-T, MR4, MR7, MR12, MR16); MR17 is defined
    in A4. The phase 3 amendment, RAT-105 (doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md), adds
    MR12, the main barrel only (section 3), and MR8, the longest run of draws with three or more main hits
    (section 4): each a test of its own with one sort by its Z.

Which of the project's own modules it uses
    reporting.fair_laws     the game's laws, the requests, the tails and sigma

What uses it
    The tests. The ranking reports of slice S3 will (reporting/ranking_reports.py).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache

from reporting import fair_laws
from reporting.fair_laws import EXACT, GameLaws, Tails

# The kinds of sort (A4): by signed Z; by the rate a draw above luck; by the total above luck; by the measure's
# own value a draw (a description); by the division vector, best division first (MR0).
BY_Z, BY_RATE, BY_TOTAL, BY_VALUE, BY_DIVISIONS = 'Z', 'RATE', 'RAW', 'VALUE', 'DIVISIONS'
# The unit every measure of phase 1 is taken on: one readout of one method (A3; R3 17.3.4A). Phase 2 adds measures
# of a method's whole ranking and of its TOP and WORST pair, which get tables of their own.
TRACK = 'track'
# The unit of the measures of phase 2's method table: one method's whole ranking, or its TOP and WORST pair, one
# row a method (RAT-92 section 3). Never doubled into two track rows.
METHOD = 'method'
# The method sorts that have a text file by default (RAT-92 section 2.6).
METHOD_DEFAULT_ON = frozenset(('MR5.MAIN.Z', 'MR5.FROZEN.MAIN.Z', 'MR5.FROZEN.PB.Z', 'MR10.MAIN.Z',
                               'MR10.BOTTOM.MAIN.Z', 'MR11.MAIN.Z', 'MR11.PB.Z'))
# The owner's weights of the three top divisions in MR1-T (MRD-14; R3 17.6): a declared preference.
OWNER_WEIGHTS = (Fraction(90, 100), Fraction(7, 100), Fraction(3, 100))
# The share of chance the conditional yardsticks spread over the tests in scope (A7).
YARDSTICK_SHARE = 0.05
# The tags a place in a list can carry (A5.3; C02).
ORDER_NOT_RESOLVED = 'order not resolved'
PROVISIONAL_KEY = 'provisional key'
# The division event the owner's original band names, when the game has at least three divisions (MR4.B.2-3).
OWNER_BAND = (2, 3)
# The sorts that have a text file by default (A4: the owner's sixteen for Powerball and eleven for Oz Lotto; RAT-92:
# MR16.M3.Z; RAT-105 P3-5: MR12.Z and MR8.Z).
DEFAULT_ON = frozenset((
    'MR0', 'MR1.RAW', 'MR1.Z', 'MR1-T', 'MR4.ANY.Z', 'MR4.C.3.Z', 'MR4.X.3.Z', 'MR4.B.2-3.Z', 'MR7.MAIN.RATE',
    'MR7.MAIN.RAW', 'MR7.MAIN.Z', 'MR7.PB.RATE', 'MR7.PB.RAW', 'MR7.PB.Z', 'MR17.SUM.Z', 'MR17.EQ.Z',
    'MR16.M3.Z', 'MR12.Z', 'MR8.Z'))
# MR16's events that are tests of their own: at least this many main hits at a draw (RAT-92 section 2.2). Each has
# the same chance for every ticket, so the count of such draws is binomial under fair draws, exactly.
MAIN_HIT_EVENTS = (2, 3, 4)


@dataclass(frozen=True)
class Measure:
    """One statistic of a track.

    identity: for example 'MR7.MAIN' or 'MR4.C.3'.  title: a few words, for example 'main hits'.
    meaning: one or two plain sentences for a report's legend.
    tested: True if it has a fair-draw law, tails and Z (it then counts as one test in the yardsticks).
    division_numbers: for a division event of MR4, the divisions it counts; () otherwise.
    aliases: other identities of exactly the same event, for example ('MR4.X.1',) for 'MR4.C.1'.
    unit: what it is a measure of; TRACK for every measure of phase 1.
    A report's worked example is not kept here: it is worked from the first ranked line of that report (A8.4).
    """
    identity: str
    title: str
    meaning: str
    tested: bool
    division_numbers: tuple = ()
    aliases: tuple = ()
    unit: str = TRACK


@dataclass(frozen=True)
class Sort:
    """One ordering of the track table.

    identity: for example 'MR7.MAIN.Z'.  measure: the identity of the measure it orders by.
    kind: BY_Z, BY_RATE, BY_TOTAL, BY_VALUE or BY_DIVISIONS.  title: a few words for a heading.
    file_title: the same in a form for a file name, for example 'main_hits_against_luck'.
    default_on: whether it has a text file unless the report settings say otherwise.
    """
    identity: str
    measure: str
    kind: str
    title: str
    file_title: str
    default_on: bool


@dataclass(frozen=True)
class Figure:
    """One tested measure of one track: what was observed, what fair draws expect, and the two tails.

    measure: the measure's identity.  observed: the total observed (a whole number; MR1's bits and MR17.EQ's E
    are floats).  expected: fair draws' expectation of it (an exact fraction; a float for MR1; 0.0 for E).
    tails: both inclusive tails under fair draws.  request: what was asked of the laws; two tracks with the
    same request have, demonstrably, the same law and the same observed statistic.
    """
    measure: str
    observed: object
    expected: object
    tails: Tails
    request: tuple

    @property
    def excess(self):
        """Observed minus expected: the secondary key of a Z sort (A6), for example Fraction(6)."""
        return self.observed - self.expected


@dataclass(frozen=True)
class Measured:
    """Every measure of one track at one draw.

    row: the TrackRow.  figures: {measure identity: Figure} for the tested measures; empty for a track with no
    scored draw.  values: the other figures, by name: 'MR0.best_division' (or None), 'MR0.side_reference' (the
    Tails of "its best division or better at least once", or None), 'MR1.bits', 'MR1.bits_a_draw',
    'MR1.win_rates' (each division's wins a draw, exact), 'MR1.expected_bits_a_draw', 'MR1-T', 'MR8.run_first_draw'
    and 'MR8.run_last_draw' (the first longest run's draws, or None), 'MR8.stretches' (how many stretches), and for
    Powerball 'MR17.EQ.main_part', 'MR17.EQ.powerball_part' and 'MR17.EQ.exact_parts' (the two parts' signed
    squares, exact).
    """
    row: object
    figures: dict
    values: dict


@dataclass(frozen=True)
class Placing:
    """One line of a sorted list.

    row_index: which of the rows given it is.  rank: its competition rank (1, 1, 3), or None if the sort is
    undefined for the track or its order could not be given at all (it is then listed last).
    tags: ORDER_NOT_RESOLVED and PROVISIONAL_KEY where they apply.
    """
    row_index: int
    rank: int | None
    tags: tuple


# ---------------------------------------------------------------- the registry

def _file_form(words: str) -> str:
    """Words in a form for a file name: lower case, apostrophes dropped, every run of other characters one
    underscore; for example _file_form('Division 3 or better') is 'division_3_or_better'."""
    kept = ''.join(character.lower() if character.isalnum() else ' ' for character in words.replace("'", ''))
    return '_'.join(kept.split())


@lru_cache(maxsize=None)
def division_events(laws: GameLaws) -> tuple:
    """The division events of MR4 for a game, each a Measure, identical events once (A4).

    For Powerball: MR4.C.1 to MR4.C.8 (Division d or better; MR4.C.1 is also MR4.X.1), MR4.ANY (any prize; also
    MR4.C.9), MR4.X.2 to MR4.X.9 (exactly Division d) and MR4.B.2-3: eighteen. For Oz Lotto: fourteen.
    The registry of a game is made once and kept: it holds texts and identities, no law and no result.
    """
    count = len(laws.division_chances)
    candidates = [(f'MR4.C.{number}', f'Division {number} or better', tuple(range(1, number + 1)))
                  for number in range(1, count)]
    candidates.append(('MR4.ANY', 'prizes of any division', tuple(range(1, count + 1))))
    candidates.append((f'MR4.C.{count}', '', tuple(range(1, count + 1))))
    candidates += [(f'MR4.X.{number}', f'exactly Division {number}', (number,)) for number in range(1, count + 1)]
    if count >= max(OWNER_BAND):
        candidates.append(('MR4.B.2-3', 'Division 2 or 3', OWNER_BAND))
    first_of, aliases = {}, {}
    for identity, title, numbers in candidates:
        if numbers in first_of:
            aliases[first_of[numbers][0]].append(identity)
        else:
            first_of[numbers] = (identity, title)
            aliases[identity] = []
    return tuple(Measure(identity=identity, title=title, tested=True, division_numbers=numbers,
                         aliases=tuple(aliases[identity]),
                         meaning=f'How often the ticket won {title}, against the exact chance of that many wins or '
                                 f'more, and of that many or fewer, under fair draws over the same number of draws.')
                 for numbers, (identity, title) in first_of.items())


@lru_cache(maxsize=None)
def event_chances(laws: GameLaws) -> tuple:
    """Each division event with its exact chance a draw, as ((identity, division numbers, chance), ...); for
    example ('MR4.B.2-3', (2, 3), Fraction(43, 26898080)) for Powerball."""
    return tuple((event.identity, event.division_numbers, laws.division_set_chance(event.division_numbers))
                 for event in division_events(laws))


@lru_cache(maxsize=None)
def main_hit_events() -> tuple:
    """MR16's three events that are tests of their own (RAT-92 section 2.2), each a Measure: MR16.M2, MR16.M3 and
    MR16.M4, the draws with at least 2, 3 and 4 main hits. The same in both games."""
    return tuple(Measure(f'MR16.M{hits}', f'draws with {hits} or more main hits', tested=True,
                         meaning=f'How many of the ticket\'s scored draws had at least {hits} of its main numbers '
                                 f'drawn, against the exact chance of that many such draws or more, and of that many '
                                 f'or fewer, under fair draws over the same number of draws. Every ticket has the '
                                 f'same chance of it at every draw.')
                 for hits in MAIN_HIT_EVENTS)


def main_hit_chance(laws: GameLaws, hits: int) -> Fraction:
    """The exact chance a draw of at least `hits` main hits for any ticket, for example Fraction(41971, 336226)
    for Powerball and 3 or more (0.124830, as R3 17.4.4 gives it)."""
    return sum(laws.main[hits:], Fraction(0))


def draws_with_main_hits(row, hits: int) -> int:
    """How many of a track's scored draws had at least `hits` main hits, from its counts of main hits.

    Refuses (ValueError) counts that do not agree with the row (they must add up to its scored draws, and their
    weighted sum must be its main hits): a figure would otherwise be worked from counts that are not its own.
    """
    counts = row.main_hit_counts
    if (len(counts) != len(range(8)) or sum(counts) != row.scored_count
            or sum(number * count for number, count in enumerate(counts)) != row.main_hits):
        raise ValueError(f'{row.identity} {row.readout}: its counts of main hits {counts!r} do not agree with its '
                         f'{row.scored_count} scored draws and {row.main_hits} main hits. The reporting part is at '
                         f'fault; report it.')
    return sum(counts[hits:])


def binomial_chance(laws: GameLaws, identity: str) -> Fraction | None:
    """The exact chance a draw of the event a binomial measure counts: an MR4 division event, MR7.PB or an MR16
    event; None for a measure that is not a count of one event. For example binomial_chance(laws, 'MR7.PB') is
    Fraction(1, 20) for Powerball."""
    if identity == 'MR7.PB':
        return laws.powerball
    if identity.startswith('MR16.M') and identity[len('MR16.M'):].isdigit():
        return main_hit_chance(laws, int(identity[len('MR16.M'):]))
    return next((chance for event, _, chance in event_chances(laws) if event == identity), None)


@lru_cache(maxsize=None)
def measures_of(laws: GameLaws) -> tuple:
    """Every measure of a game, in the registry's order (A4, then MR16's events, MR12 and MR8 after MR7.MAIN): 23
    for Oz Lotto, 30 for Powerball (MR0 and MR1-T, which are descriptions, and 21 or 28 tested against luck)."""
    found = [
        Measure('MR0', 'prizes by division', tested=False,
                meaning='How often the ticket would have won each prize division, Division 1 first. The list is '
                        'ordered by Division 1 wins, then Division 2 wins, and so on. A description, not a chance.'),
        Measure('MR1', 'prize rarity', tested=True,
                meaning='Each prize is worth the bits of surprise of its division under fair draws (about 6 bits '
                        'for the commonest prize, 26 or 27 for Division 1); MR1 is their total, shown a draw. Its Z '
                        'says how unusual that total is under fair draws, and is given as a bracket where the '
                        'two bounds differ.'),
        Measure('MR1-T', 'the owner\'s top-division score', tested=False,
                meaning='(0.90 x Division 1 wins + 0.07 x Division 2 wins + 0.03 x Division 3 wins) a draw: the '
                        'owner\'s declared preference among the three top divisions. It is not a chance and has '
                        'no Z.')]
    found += list(division_events(laws))
    found.append(Measure('MR7.MAIN', 'main hits', tested=True,
                         meaning='Every main-barrel number of the ticket that was drawn, prize or not, in total; '
                                 'against the exact fair-draw law of that total over the same number of draws.'))
    found += list(main_hit_events())
    found.append(Measure('MR12', 'main-hit information', tested=True,
                         meaning='Each scored draw is worth the bits of surprise of its count of main hits under fair '
                                 'draws, -log2 of the chance of at least that many: 0 bits for none, about 3 bits for '
                                 'three hits and 23 for seven in Powerball (4 and 26 in Oz Lotto), prize or not. MR12 '
                                 'is their total. It weights the draws with many hits far more than main hits (MR7) '
                                 'does, and mostly follows it. Its Z says how unusual that total is under fair draws, '
                                 'given as a bracket where the two bounds differ. The main barrel only: the Powerball '
                                 'form would repeat MR7.PB.'))
    found.append(Measure('MR8', 'longest run of good draws', tested=True,
                         meaning=f'The longest run of consecutive draws, by draw number, at each of which the ticket '
                                 f'had {fair_laws.LONGEST_RUN_HITS} or more main hits; a draw without a score ends a '
                                 f'run. Against the exact chance under fair draws of a longest run at least (or at '
                                 f'most) this long over the track\'s own stretches of scored draws, each draw taken '
                                 f'as independent. It sees bursts that totals miss; it assumes no period and says '
                                 f'nothing of whether a run will go on. It is coarse: only a striking burst stands '
                                 f'out. A negative Z means an unusually short longest run, not by itself inverse '
                                 f'skill. Its "luck" is fair draws\' mean longest run over the same stretches.'))
    if laws.powerball is not None:
        found += [
            Measure('MR7.PB', 'Powerball hits', tested=True,
                    meaning='How often the ticket\'s Powerball was the one drawn, against the exact chance of that '
                            'under fair draws.'),
            Measure('MR17.SUM', 'whole-ticket hits', tested=True,
                    meaning='Main hits plus Powerball hits, each hit counted once. The main barrel supplies about '
                            '95 per cent of its fair-draw variance, so it mostly follows main hits.'),
            Measure('MR17.EQ', 'both barrels with an equal say', tested=True,
                    meaning='E: each barrel\'s total on its own fair-draw scale, the two added, so that each '
                            'barrel contributes equally to the fair-draw variance. That is not equal hits, '
                            'prizes or information. E itself is not Z.')]
    return tuple(found)


@lru_cache(maxsize=None)
def sorts_of(laws: GameLaws) -> tuple:
    """Every sort of a game, in the order of A4's table with MR16's, MR12's and MR8's after MR7.MAIN's: 38 for
    Powerball and 27 for Oz Lotto, of which nineteen and fourteen have a text file by default."""
    by_identity = {measure.identity: measure for measure in measures_of(laws)}
    wanted = [('MR0', 'MR0', BY_DIVISIONS), ('MR1.RAW', 'MR1', BY_VALUE), ('MR1.Z', 'MR1', BY_Z),
              ('MR1-T', 'MR1-T', BY_VALUE), ('MR4.ANY.RATE', 'MR4.ANY', BY_RATE)]
    events = [measure.identity for measure in division_events(laws)]
    wanted += [(f'{identity}.Z', identity, BY_Z) for identity in ['MR4.ANY'] + [e for e in events if e != 'MR4.ANY']]
    for identity in ('MR7.MAIN', 'MR7.PB'):
        wanted += [(f'{identity}.{kind}', identity, kind) for kind in (BY_RATE, BY_TOTAL, BY_Z)]
        if identity == 'MR7.MAIN':
            wanted += [(f'{event.identity}.Z', event.identity, BY_Z) for event in main_hit_events()]
            wanted += [('MR12.Z', 'MR12', BY_Z), ('MR8.Z', 'MR8', BY_Z)]
    wanted += [('MR17.SUM.RATE', 'MR17.SUM', BY_RATE), ('MR17.SUM.Z', 'MR17.SUM', BY_Z),
               ('MR17.EQ.RAW', 'MR17.EQ', BY_TOTAL), ('MR17.EQ.Z', 'MR17.EQ', BY_Z)]
    found = []
    for identity, measure, kind in wanted:
        if measure not in by_identity:
            continue                        # a Powerball measure, in a game without that barrel
        words = by_identity[measure].title
        title = {BY_Z: f'{words} against luck', BY_RATE: f'{words} a draw above luck',
                 BY_TOTAL: f'{words} in total above luck', BY_VALUE: f'{words} a draw',
                 BY_DIVISIONS: f'{words}, best division first'}[kind]
        if identity == 'MR17.EQ.RAW':
            title = 'the equal-say score E'
        found.append(Sort(identity=identity, measure=measure, kind=kind, title=title, file_title=_file_form(title),
                          default_on=identity in DEFAULT_ON))
    return tuple(found)


@lru_cache(maxsize=None)
def method_measures_of(laws: GameLaws) -> tuple:
    """Every measure of the method table (RAT-92 sections 2.3 to 2.5), in the order its columns stand: ten for
    Powerball (each for both barrels), five for Oz Lotto. Each is a test of its own; MR5 and MR10 (both ends)
    have approximate figures, MR5.FROZEN and MR11 exact ones."""
    main_barrel = [
        ('MR5', 'mean rank of the drawn numbers',
         'Where the numbers drawn stood in the method\'s whole ranking: the mean of their places, 1 being the '
         'method\'s favourite; numbers it scored equally share the middle of their places. Lower is better; '
         'positive Z means the drawn numbers stood nearer the top than luck gives. Approximate: a normal figure, '
         'not calibrated (R3\'s simulation reference for it is not built).'),
        ('MR5.FROZEN', 'mean place of the drawn numbers, frozen order',
         'The same in the frozen ranking as stored, in which ties were put in an order before the draw by the '
         'ratified tie rule: the places of the numbers drawn are then a fair draw of places, the same law at '
         'every draw, so the figure is exact. Lower is better; positive Z means nearer the top.'),
        ('MR10', 'top-weighted gain',
         'Each place r counts 1 / log2(1 + r), so the very top counts far more (place 1 counts 1.0, place 35 '
         'about 0.19); a draw\'s gain is the count of the numbers drawn. Positive Z means the drawn numbers stood '
         'nearer the very top than luck gives. Approximate: a normal figure, not calibrated.'),
        ('MR10.BOTTOM', 'bottom-weighted gain',
         'The same counted from the bottom of the ranking. Positive Z means the drawn numbers stood nearer the '
         'very bottom than luck gives: an inverse placement. Approximate: a normal figure, not calibrated.'),
        ('MR11', 'TOP against WORST',
         'At each draw both tickets are scored, the TOP ticket\'s hits less the WORST ticket\'s. Under fair draws '
         'neither is likelier to win a draw, so the count of TOP\'s wins among the draws that are not tied is an '
         'exact sign test. Positive Z: the favoured numbers beat the least favoured more often than luck gives; '
         'negative: an inverse signal.')]
    barrels = ('MAIN', 'PB') if laws.powerball is not None else ('MAIN',)
    found = []
    for base, title, meaning in main_barrel:
        for barrel in barrels:
            words = title if barrel == 'MAIN' else f'{title}, the Powerball'
            found.append(Measure(f'{base}.{barrel}', words, meaning=meaning, tested=True, unit=METHOD))
    return tuple(found)


@lru_cache(maxsize=None)
def method_sorts_of(laws: GameLaws) -> tuple:
    """Every sort of the method table (RAT-92 section 2.6), in the order of its measures: seventeen for Powerball
    and nine for Oz Lotto, of which seven and five have a text file by default."""
    kinds = {'MR5': (BY_TOTAL, BY_Z), 'MR5.FROZEN': (BY_Z,), 'MR10': (BY_RATE, BY_Z), 'MR10.BOTTOM': (BY_RATE, BY_Z),
             'MR11': (BY_TOTAL, BY_Z)}
    found = []
    for measure in method_measures_of(laws):
        base = measure.identity.rsplit('.', 1)[0]
        for kind in kinds[base]:
            if base == 'MR11' and kind == BY_TOTAL and measure.identity.endswith('.PB'):
                continue                    # R3 and RAT-92 2.6 give MR11.PB its Z sort alone
            words = measure.title
            title = {BY_Z: f'{words} against luck', BY_RATE: f'{words} a draw above luck',
                     BY_TOTAL: (f'{words}, least first' if base == 'MR5' else f'{words}, the mean difference')}[kind]
            identity = f'{measure.identity}.{kind}'
            found.append(Sort(identity=identity, measure=measure.identity, kind=kind, title=title,
                              file_title=_file_form(title), default_on=identity in METHOD_DEFAULT_ON))
    return tuple(found)


# The method measures whose figures are approximate: a normal figure, not calibrated (RAT-92 2.1, P2-D05).
APPROXIMATE_METHOD_MEASURES = ('MR5', 'MR10', 'MR10.BOTTOM')


def approximate_method_tests(laws: GameLaws) -> int:
    """How many of a method's tests have approximate figures: 6 for Powerball (MR5, MR10 and MR10.BOTTOM, each
    barrel) and 3 for Oz Lotto."""
    return sum(1 for measure in method_measures_of(laws)
               if measure.identity.rsplit('.', 1)[0] in APPROXIMATE_METHOD_MEASURES)


def distinct_method_tests(laws: GameLaws) -> int:
    """How many distinct tests against luck one method has in the method table: 10 for Powerball and 5 for Oz
    Lotto (RAT-92 section 7). The approximate tests are counted: they are looked at, so they count."""
    return sum(1 for measure in method_measures_of(laws) if measure.tested)


def canonical_measure(laws: GameLaws, identity: str) -> str:
    """The identity a measure is registered under, for an identity or one of its aliases; for example
    'MR4.C.1' for 'MR4.X.1', and for Powerball 'MR4.ANY' for 'MR4.C.9'. Refuses (KeyError) an unknown one."""
    for measure in measures_of(laws):
        if identity == measure.identity or identity in measure.aliases:
            return measure.identity
    raise KeyError(f'{laws.game_id} has no measure {identity!r}.')


def distinct_tests(laws: GameLaws) -> int:
    """How many distinct tests against luck one track has in a game (A7): 28 for Powerball and 21 for Oz Lotto.
    Identical events count once and several sorts of one measure count once; it does not depend on which sorts
    are switched on, because every measure is always computed."""
    return sum(1 for measure in measures_of(laws) if measure.tested)


# ---------------------------------------------------------------- each track's figures

def requests_of_row(laws: GameLaws, row) -> dict:
    """What one track asks of the game's laws: {measure identity: request}, with 'MR0.side_reference' where the
    track has a prize and 'MR8.luck' (MR8's mean longest run); {} for a track with no scored draw. Refuses
    (ValueError) a row whose counts or runs do not agree with it (draws_with_main_hits, check_runs).

    row: a TrackRow.  For example {'MR7.MAIN': ('MAIN', 291, 420), 'MR1': ('MR1', 291, (0, ..., 5)),
    'MR12': ('MR12', 291, (120, 90, 30, 8, 1, 0, 0)), ...}.
    """
    draws, wins = row.scored_count, row.division_wins
    if draws < 1:
        return {}
    asked = {'MR1': fair_laws.rarity_request(draws, wins),
             'MR7.MAIN': fair_laws.main_request(draws, row.main_hits)}
    for hits in MAIN_HIT_EVENTS:
        asked[f'MR16.M{hits}'] = fair_laws.binomial_request(draws, main_hit_chance(laws, hits),
                                                            draws_with_main_hits(row, hits))
    draws_with_main_hits(row, 0)            # the counts are checked against the row before MR12 is asked of them
    asked['MR12'] = fair_laws.information_request(draws, row.main_hit_counts[1:])
    check_runs(row)
    asked['MR8'] = fair_laws.longest_run_request(row.stretch_lengths, row.longest_run)
    asked['MR8.luck'] = fair_laws.run_luck_request(row.stretch_lengths)
    for identity, numbers, chance in event_chances(laws):
        asked[identity] = fair_laws.binomial_request(draws, chance, sum(wins[number - 1] for number in numbers))
    if laws.powerball is not None:
        asked['MR7.PB'] = fair_laws.binomial_request(draws, laws.powerball, row.powerball_hits)
        asked['MR17.SUM'] = fair_laws.sum_request(draws, row.main_hits + row.powerball_hits)
        asked['MR17.EQ'] = fair_laws.equal_say_request(draws, row.main_hits, row.powerball_hits)
    best = best_division(wins)
    if best is not None:
        asked['MR0.side_reference'] = fair_laws.binomial_request(
            draws, laws.division_set_chance(range(1, best + 1)), 1)
    return asked


def check_runs(row) -> None:
    """Refuse (ValueError) a row whose MR8 figures cannot be its own: stretches that do not add up to its scored
    draws, a longest run longer than its longest stretch or than its draws with enough hits, or a run's last draw
    given for a run of nought (or missing for a run). For example a row of 40 scored draws in stretches (30, 10)
    with a longest run of 2 ending at draw 1190 passes."""
    stretches, longest, last = row.stretch_lengths, row.longest_run, row.longest_run_last_draw
    successes = sum(row.main_hit_counts[fair_laws.LONGEST_RUN_HITS:]) if row.main_hit_counts else 0
    if (sum(stretches) != row.scored_count or any(type(length) is not int or length < 1 for length in stretches)
            or type(longest) is not int or not 0 <= longest <= min(max(stretches, default=0), successes)
            or (last is None) != (longest == 0)):
        raise ValueError(f'{row.identity} {row.readout}: its stretches {stretches!r}, longest run {longest!r} ending '
                         f'at {last!r} do not agree with its {row.scored_count} scored draws and {successes} draws '
                         f'with {fair_laws.LONGEST_RUN_HITS} or more main hits. The reporting part is at fault; '
                         f'report it.')


def requests_of(laws: GameLaws, rows) -> set:
    """Everything a run asks of the game's laws for all its rows, of every draw it reports: one set, so that
    fair_laws.answer walks each law once."""
    return {request for row in rows for request in requests_of_row(laws, row).values()}


def best_division(wins) -> int | None:
    """The best division a track has won, for example 7 for (0, 0, 0, 0, 0, 0, 1, 2, 5); None for no prize."""
    return next((number for number, count in enumerate(wins, start=1) if count), None)


def signed_square(excess: Fraction, variance: Fraction) -> Fraction:
    """A total's excess over its fair-draw mean, squared, over its fair-draw variance, with the excess's sign:
    exact, and reduced, so that equal values are the same fraction. For example Fraction(765, 784) for an
    excess of 6 and a variance of 40 x 392/425."""
    square = excess * excess / variance
    return square if excess >= 0 else -square


def equal_say_parts(laws: GameLaws, draws: int, main_hits: int, powerball_hits: int) -> tuple:
    """The two parts of MR17.EQ's E (A4): each barrel's total, less its fair-draw mean, over its fair-draw
    standard deviation; and the same two as exact signed squares.

    Returns (main part, Powerball part, (main signed square, Powerball signed square)). For example for
    Powerball, 40 draws, 62 main hits and 3 Powerball hits the parts are 6 / sqrt(40 x 392/425) = 0.98780 and
    1 / sqrt(40 x 0.0475) = 0.72548; E is their sum. Each part is the square root of its exact signed square,
    taken once, so that two tracks whose parts are equal in exact arithmetic (say 2 over 20 draws and 6 over 180)
    have the same floats (the reviewer's S2-C02).
    """
    squares = (signed_square(main_hits - draws * laws.main_mean, draws * laws.main_variance),
               signed_square(powerball_hits - draws * laws.powerball, draws * laws.powerball_variance))
    main_part, powerball_part = (math.copysign(math.sqrt(abs(float(square))), float(square)) for square in squares)
    return main_part, powerball_part, squares


def measure_row(laws: GameLaws, row, answers: dict) -> Measured:
    """Every measure of one track, from its row and the laws' answers.

    row: a TrackRow.  answers: fair_laws.answer's result for (at least) requests_of_row(laws, row).
    Returns a Measured; for a track with no scored draw its figures and values are empty, and every sort is then
    undefined for it. Refuses (KeyError) if an answer the row needs is not among the answers.
    """
    asked = requests_of_row(laws, row)
    if not asked:
        return Measured(row=row, figures={}, values={})
    draws, wins = row.scored_count, row.division_wins
    bits = math.fsum(count * weight for count, weight in zip(wins, laws.division_bits))
    # Bits a draw are made from each division's exact wins a draw, reduced before any float is taken: 3 wins in
    # 29 draws and 9 in 87 are then the same number, as they are in exact arithmetic (the reviewer's S2-C02).
    win_rates = tuple(Fraction(count, draws) for count in wins)
    bits_a_draw = math.fsum(float(rate) * weight for rate, weight in zip(win_rates, laws.division_bits))
    expected_bits = laws.expected_bits_a_draw
    figures = {'MR1': Figure('MR1', bits, draws * expected_bits, answers[asked['MR1']], asked['MR1']),
               'MR7.MAIN': Figure('MR7.MAIN', row.main_hits, draws * laws.main_mean, answers[asked['MR7.MAIN']],
                                  asked['MR7.MAIN'])}
    for identity, _, chance in event_chances(laws):
        request = asked[identity]
        figures[identity] = Figure(identity, request[3], draws * chance, answers[request], request)
    for hits in MAIN_HIT_EVENTS:
        identity = f'MR16.M{hits}'
        request = asked[identity]
        figures[identity] = Figure(identity, request[3], draws * main_hit_chance(laws, hits), answers[request],
                                   request)
    # MR12's bits are summed from the counts, so two tracks with the same counts have the same float.
    main_bits = math.fsum(count * bits for count, bits in zip(row.main_hit_counts, laws.main_hit_bits))
    figures['MR12'] = Figure('MR12', main_bits, draws * laws.expected_main_bits_a_draw, answers[asked['MR12']],
                             asked['MR12'])
    figures['MR8'] = Figure('MR8', row.longest_run, answers[asked['MR8.luck']], answers[asked['MR8']], asked['MR8'])
    values = {'MR0.best_division': best_division(wins),
              'MR0.side_reference': answers[asked['MR0.side_reference']] if 'MR0.side_reference' in asked else None,
              'MR1.bits': bits, 'MR1.bits_a_draw': bits_a_draw, 'MR1.win_rates': win_rates,
              'MR1.expected_bits_a_draw': expected_bits,
              'MR1-T': sum((weight * count for weight, count in zip(OWNER_WEIGHTS, wins)), Fraction(0)) / draws,
              'MR8.run_first_draw': row.longest_run_first_draw, 'MR8.run_last_draw': row.longest_run_last_draw,
              'MR8.stretches': len(row.stretch_lengths)}
    if laws.powerball is not None:
        figures['MR7.PB'] = Figure('MR7.PB', row.powerball_hits, draws * laws.powerball, answers[asked['MR7.PB']],
                                   asked['MR7.PB'])
        figures['MR17.SUM'] = Figure('MR17.SUM', row.main_hits + row.powerball_hits,
                                     draws * (laws.main_mean + laws.powerball), answers[asked['MR17.SUM']],
                                     asked['MR17.SUM'])
        main_part, powerball_part, exact_parts = equal_say_parts(laws, draws, row.main_hits, row.powerball_hits)
        figures['MR17.EQ'] = Figure('MR17.EQ', main_part + powerball_part, 0.0, answers[asked['MR17.EQ']],
                                    asked['MR17.EQ'])
        values['MR17.EQ.main_part'], values['MR17.EQ.powerball_part'] = main_part, powerball_part
        values['MR17.EQ.exact_parts'] = exact_parts
    return Measured(row=row, figures=figures, values=values)


def measure_rows(laws: GameLaws, rows, answers: dict) -> list:
    """measure_row for each row of a table, in the rows' order."""
    return [measure_row(laws, row, answers) for row in rows]


# ---------------------------------------------------------------- the ranks

@dataclass(frozen=True)
class Key:
    """What a track (or, in the method table, a method) is ordered by in one sort.

    order: the keys, greatest first, for example (1.80, Fraction(6)).
    low, high: the bounds of its signed Z in a Z sort (equal for an exact figure); None in another sort.
    exact: False for a bracket or a bound: its key is then only a provisional place.
    same: what must be equal for a true tie. For a bracket or a bound: the request (the same law and the same
    observed statistic). For a key made of floats from exact figures (bits a draw; E): those exact figures. For
    any other key: the keys themselves. No tolerance is ever used.
    """
    order: tuple
    low: float | None
    high: float | None
    exact: bool
    same: object


def sort_key(sort: Sort, measured: Measured):
    """A track's key in a sort (A5.3, A6), or None where the sort is undefined for it or no order can be given.

    Z sorts: the signed Z, then observed minus expected. A bracket or a bound is placed by A5.3's provisional
    key (the midpoint of two finite bounds; the finite bound when the other is unbounded) and has no key at all
    when neither bound is finite. Rate and total sorts: the rate or the total above luck. MR1.RAW and MR1-T:
    their value a draw. MR0: the division wins, Division 1 first, then MR1's bits a draw.
    """
    if not measured.figures:
        return None
    same = None                             # None: the keys themselves decide a tie
    if sort.kind == BY_DIVISIONS:
        order = tuple(measured.row.division_wins) + (measured.values['MR1.bits_a_draw'],)
        same = (measured.row.division_wins, measured.values['MR1.win_rates'])
    elif sort.kind == BY_VALUE and sort.measure == 'MR1':
        order, same = (measured.values['MR1.bits_a_draw'],), measured.values['MR1.win_rates']
    elif sort.kind == BY_VALUE:
        order = (measured.values[sort.measure],)
    else:
        figure = measured.figures[sort.measure]
        if sort.kind == BY_RATE:
            order = (figure.excess / measured.row.scored_count,)
        elif sort.kind == BY_TOTAL:
            order = (figure.excess,)
            same = measured.values.get(f'{sort.measure}.exact_parts')
        else:
            low, high = figure.tails.signed_z_bounds
            if figure.tails.kind == EXACT:
                return Key(order=(low, figure.excess), low=low, high=high, exact=True, same=(low, figure.excess))
            provisional = figure.tails.provisional_z
            if provisional is None:
                return None
            return Key(order=(provisional, figure.excess), low=low, high=high, exact=False, same=figure.request)
    return Key(order=order, low=None, high=None, exact=True, same=order if same is None else same)


def rank(sort: Sort, measured_rows) -> list:
    """One sort of a table: every track's place, rank and tags (A5.3, A6; the reviewer's C02).

    measured_rows: the table's Measured, in method order with TOP before WORST.
    Returns a list of Placing in listing order: the ranked tracks, greatest key first, then the unranked ones.
    Ranks are competition ranks (1, 1, 3). A rank is shared only by a true tie: equal keys of exact figures, or
    the same request for a bracket or a bound (the same law and the same observed statistic). Tracks whose
    bounds overlap without being a true tie keep the order of their provisional keys, then of the secondary key,
    then of the list given, and are each tagged ORDER_NOT_RESOLVED, however far apart in the list they stand.
    Distinct tracks whose keys are equal without a true tie stand in the order of the list given; the tracks of a
    true tie stand together, where the first of them stands. A key that is one finite end of an unbounded
    bracket is tagged PROVISIONAL_KEY. A bracket with neither end finite is not placed at all: it is listed
    after the ranked tracks, unranked and tagged ORDER_NOT_RESOLVED, and its place there says nothing of its
    order.
    """
    keyed, unranked = [], []
    for row_index, measured in enumerate(measured_rows):
        key = sort_key(sort, measured)
        if key is None:
            figure = measured.figures.get(sort.measure) if sort.kind == BY_Z else None
            unranked.append(Placing(row_index, None, (ORDER_NOT_RESOLVED,) if figure is not None else ()))
        else:
            keyed.append((key, row_index))
    return placings_of(keyed, unranked)


def placings_of(keyed: list, unranked: list) -> list:
    """The places of one sort from its keys, by rank()'s rule, for the track table and the method table alike.

    keyed: [(Key, row index)], in the list's own order.  unranked: the Placings of the rows with no key.
    Returns the ranked Placings, greatest key first, then the unranked ones.
    """
    keyed = list(keyed)
    # Greatest key first; then the order of the list given, the tracks of a true tie standing with their first.
    first_of_tie = {}
    for key, row_index in keyed:
        first_of_tie.setdefault((key.exact, key.same), row_index)
    keyed.sort(key=lambda entry: (tuple(-value for value in entry[0].order),
                                  first_of_tie[(entry[0].exact, entry[0].same)], entry[1]))
    unresolved = set()
    for position, (key, _) in enumerate(keyed):
        if key.exact:
            continue                        # two exact figures are always in order, or tied
        for other_position, (other, _) in enumerate(keyed):
            if other_position != position and key.same != other.same and (
                    key.low <= other.high and other.low <= key.high):
                unresolved.update((position, other_position))
    placings, rank_now = [], 0
    for position, (key, row_index) in enumerate(keyed):
        if position == 0 or key.same != keyed[position - 1][0].same or key.exact != keyed[position - 1][0].exact:
            rank_now = position + 1
        tags = (ORDER_NOT_RESOLVED,) if position in unresolved else ()
        if not key.exact and not (math.isfinite(key.low) and math.isfinite(key.high)):
            tags += (PROVISIONAL_KEY,)
        placings.append(Placing(row_index, rank_now, tags))
    return placings + unranked


def rank_all(laws: GameLaws, measured_rows) -> dict:
    """Every sort of the game for one table: {sort identity: [Placing, ...]}, switched on or off alike."""
    return {sort.identity: rank(sort, measured_rows) for sort in sorts_of(laws)}


# ---------------------------------------------------------------- the yardsticks (A7)

def sigma_for_share(tests: int) -> float:
    """The Z at which YARDSTICK_SHARE, spread evenly over `tests` one-sided tests, puts each test's tail: for
    example 3.23 for 80 tests, 3.42 for 160 and 4.20 for 3680. A reference line, never an error bound."""
    return fair_laws.sigma_of(math.log(YARDSTICK_SHARE / tests))


def typical_greatest_of(tests: int) -> float:
    """The median of the greatest of `tests` ideal independent one-sided tests, as a Z: 2.38 for 80. It is an
    illustration, not an estimate for tracks, which depend on each other."""
    return fair_laws.sigma_of(math.log(-math.expm1(math.log(0.5) / tests)))


def tests_in_scope(laws: GameLaws, rows) -> int:
    """How many distinct tests the game's reports hold: the distinct tests of a track, for every track that has a
    scored draw, and the distinct tests of a method, for every method that has one (its TOP row stands for it).
    For example 28 x 80 + 10 x 40 = 2640 for Powerball's forty methods (RAT-92 section 7; RAT-105). It counts what is
    computed, whether or not its sort has a text file."""
    tracks = sum(1 for row in rows if row.scored_count > 0)
    methods = sum(1 for row in rows if row.scored_count > 0 and row.readout == 'TOP')
    return distinct_tests(laws) * tracks + distinct_method_tests(laws) * methods


def yardsticks(tracks_in_list: int, tests_in_game: int) -> dict:
    """The reference lines a report states (A7), worked out from what is actually in scope.

    tracks_in_list: how many tracks the list ranks.  tests_in_game: tests_in_scope for the game's table.
    Returns {'illustrative': the typical greatest of that many ideal independent tests, 'list_one_end' and
    'list_both_ends': the share spread over the list's tracks at one end and at both, 'game_both_ends': the share
    spread over every test of the game at both ends}; for example for 80 tracks and 1840 tests
    {'illustrative': 2.38, 'list_one_end': 3.23, 'list_both_ends': 3.42, 'game_both_ends': 4.20}.
    A count of nought gives None for the lines that need it: no line is stated for an empty list.
    """
    return {'illustrative': typical_greatest_of(tracks_in_list) if tracks_in_list else None,
            'list_one_end': sigma_for_share(tracks_in_list) if tracks_in_list else None,
            'list_both_ends': sigma_for_share(2 * tracks_in_list) if tracks_in_list else None,
            'game_both_ends': sigma_for_share(2 * tests_in_game) if tests_in_game else None}
