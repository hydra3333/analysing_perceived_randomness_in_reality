"""The method table of phase 2: one row a method, for the measures of a method's whole ranking and of its pair.

What this file is for
    A track is one ticket of a method; but MR5, MR10 and MR10.BOTTOM ask where the numbers drawn stood in the
    method's whole ranking of every number, and MR11 sets its TOP ticket against its own WORST. Those belong to
    the method, so they stand in a table of their own, one row a method, never doubled into its two track rows.

    The measures (R3 v0.5 section 17.6; RAT-92 sections 2.3 to 2.5):
      MR5          the mean mid-rank of the numbers drawn in the method's ranking (numbers it scored equally
                   share the middle of their places). A normal figure, approximate and not calibrated.
      MR5.FROZEN   the mean place of the numbers drawn in the frozen ranking as stored (ties put in order before
                   the draw by the ratified tie rule). Exact: the places drawn are a fair draw of places.
      MR10         each place r counts 1 / log2(1 + r); a draw's gain is the count of the numbers drawn.
                   MR10.BOTTOM counts the places from the bottom. Normal figures, approximate, not calibrated.
      MR11         TOP's main hits (or Powerball hit) less WORST's, at each draw both are scored: the count of
                   TOP's wins among the draws not tied, against a fair coin. An exact sign test.
    Each for the main barrel, and for Powerball's Powerball barrel too.

    Where the figures come from. The research job's records keep each forecast's TOP and WORST sets but not every
    number's score or the frozen ranking, which the forecast lines hold. So the method history reads each method's
    forecast list again, read-only, through the engine's own reading code, and takes every line it uses only if
    its content digest is the one the records hold for that draw (the records were checked against the science
    identity before any report was made). The numbers drawn and the hits come from the score lines in the records.
    A method's scored draws are exactly those of its tracks: the method row's n is checked against its TOP track's.
    Each method's figures are kept as running totals over its scored draws, in exact arithmetic (a float is taken
    in as its exact value), so a table through any draw reads its totals at once, and the same draws always give
    the same figures to the last bit, whatever else a run asks.

Which part of the design it carries out
    The phase 2 design, RAT-92 (doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md), sections 2.3 (MR5
    and MR5.FROZEN, with the reviewer's P2-D02 and C4), 2.4 (MR10, MR10.BOTTOM; P2-D03), 2.5 (MR11 on paired
    scored draws; P2-D04), 2.6 (the method sorts, their keys and directions; P2-D07), 3 (the method table) and 7
    (its tests, counted in the yardsticks); R3 v0.5 sections 2.4 (mid-ranks), 3.1, 4.3 and 17.6.

Which of the project's own modules it uses
    research.variant_lists     read_list, FORECASTS_KIND: a method's forecast list, read only
    _common.contract_records   score_groups: the engine's own grouping of equal scores, best first
    reporting.fair_laws        places_request, binomial_request, exact_tails, sigma_of: the exact figures
    reporting.measures         method_measures_of, method_sorts_of, the kinds of sort, Placing, the yardsticks
    reporting.track_table      TOP, WORST, TableFault

What uses it
    reporting/report_job.py (the method CSV and text reports), reporting/workbook.py (the Methods sheet), the tests.
"""
from __future__ import annotations

import bisect
import math
from dataclasses import dataclass, field
from fractions import Fraction

from _common.contract_records import score_groups
from reporting import fair_laws, measures
from reporting.measures import BY_RATE, BY_Z, Placing
from reporting.track_table import TOP, WORST, TableFault
from research import variant_lists as lists

# The barrels of a forecast as its lines name them, and the measures' names for them.
MAIN, POWERBALL = 'MAIN', 'POWERBALL'
CHANNEL = {MAIN: 'MAIN', POWERBALL: 'PB'}
# The words of a figure's kind, as the method table prints them beside it.
EXACT_WORDS, APPROXIMATE_WORDS = 'exact', 'approximate'
# What a figure that cannot be given says (R3's NULL_VARIANCE_ZERO; P2-D04).
NO_VARIANCE = 'no variance: every number was scored equally'
NO_PAIRED_DRAW = 'no paired scored draw'


class MethodFault(TableFault):
    """A method's stored forecasts are not what its records hold, or do not agree with themselves. The message
    says which method and draw, and what to do."""


def mid_ranks(scores, low: int) -> dict:
    """{number: its mid-rank} in a method's ranking from its scores (R3 2.4): numbers scored exactly equally share
    the middle of the places they occupy, best (highest score) first; for example scores (5, 3, 5) of numbers 1 to
    3 give {1: 1.5, 3: 1.5, 2: 3}. Exact halves."""
    ranks, place = {}, 0
    for group in score_groups(scores, low):
        middle = Fraction(2 * place + len(group) + 1, 2)
        for number in group:
            ranks[number] = middle
        place += len(group)
    return ranks


def gain_weights(ranks: dict, size: int, bottom: bool) -> dict:
    """{number: its MR10 weight}: 1 / log2(1 + r) of its mid-rank r, or of size + 1 - r for MR10.BOTTOM."""
    return {number: 1.0 / math.log2(1.0 + float(size + 1 - rank if bottom else rank))
            for number, rank in ranks.items()}


def population_variance(values) -> float:
    """The variance of a list of numbers about their own mean, for example 2.0 for (1, 3, 1, 3, 5, ...)."""
    mean = math.fsum(values) / len(values)
    return math.fsum((value - mean) ** 2 for value in values) / len(values)


@dataclass(frozen=True)
class BarrelDraw:
    """What one scored draw gives one barrel of one method's measures.

    rank_total, rank_variance: the total of the mid-ranks of the numbers drawn and its fair variance (exact).
    place_total: the total of their places in the frozen ranking.
    gains: {False: (gain, fair mean, fair variance) of MR10, True: the same of MR10.BOTTOM}, floats.
    difference: TOP's hits less WORST's at this draw.
    """
    rank_total: Fraction
    rank_variance: Fraction
    place_total: int
    gains: dict
    difference: int


def barrel_draw(record: dict, drawn, hits_top: int, hits_worst: int, where: str) -> BarrelDraw:
    """One barrel's figures at one draw, from the forecast's stored record of the barrel (its 'label_low',
    'label_high', 'selected_count', 'scores', 'ranking', 'top', 'worst') and the numbers drawn.

    Refuses (MethodFault) a record whose ranking is not every number once, does not run from the highest score
    to the lowest, whose TOP and WORST are not its two ends, or whose numbers drawn are not in the barrel: the
    figure would otherwise rest on a ranking that is not the one the tickets were read from.

    A ranking whose numbers were all scored equally (flat) has every weight equal, so MR10's gain is exactly its
    expectation with no spread: it is set so, exactly, rather than left to rounding (the reviewer's P2-S2-C02).
    """
    low, high, picked = record['label_low'], record['label_high'], record['selected_count']
    size = high - low + 1
    scores, ranking = record['scores'], record['ranking']
    if (len(scores) != size or sorted(ranking) != list(range(low, high + 1))
            or any(scores[a - low] < scores[b - low] for a, b in zip(ranking, ranking[1:]))
            or set(ranking[:picked]) != set(record['top']) or set(ranking[size - picked:]) != set(record['worst'])
            or not set(drawn) <= set(ranking) or len(set(drawn)) != len(drawn)):
        raise MethodFault(f'{where}: the stored ranking does not agree with its own scores, tickets or the numbers '
                          f'drawn. The reporting part refuses it; run Run_Research.bat, and report it if it recurs.')
    ranks = mid_ranks(scores, low)
    drawn_count = len(drawn)
    all_ranks = list(ranks.values())
    mean_rank = sum(all_ranks, Fraction(0)) / size
    spread = sum(((rank - mean_rank) ** 2 for rank in all_ranks), Fraction(0)) / size
    rank_variance = drawn_count * spread * Fraction(size - drawn_count, size - 1)
    places = {number: place for place, number in enumerate(ranking, start=1)}
    gains = {}
    flat = len(set(ranks.values())) == 1
    for bottom in (False, True):
        weights = gain_weights(ranks, size, bottom)
        values = list(weights.values())
        if flat:                            # every weight the same: no excess and no spread, exactly
            gain = drawn_count * values[0]
            gains[bottom] = (gain, gain, 0.0)
            continue
        gains[bottom] = (math.fsum(weights[number] for number in sorted(drawn)),
                         drawn_count * math.fsum(values) / size,
                         drawn_count * (size - drawn_count) / (size - 1) * population_variance(values))
    return BarrelDraw(rank_total=sum((ranks[number] for number in drawn), Fraction(0)), rank_variance=rank_variance,
                      place_total=sum(places[number] for number in drawn), gains=gains,
                      difference=hits_top - hits_worst)


# The running totals of one barrel of one method, in this order (see MethodHistory): the mid-rank total and its
# variance; the frozen place total; MR10's gain, fair mean and variance; MR10.BOTTOM's; TOP's wins, WORST's wins and
# the total difference of MR11.
TOTALS = ('rank_total', 'rank_variance', 'place_total', 'gain', 'gain_mean', 'gain_variance', 'bottom_gain',
          'bottom_mean', 'bottom_variance', 'wins', 'losses', 'difference')


def totals_of(item: BarrelDraw) -> tuple:
    """One draw's contribution to a barrel's running totals, in the order of TOTALS, every one exact."""
    top, bottom = item.gains[False], item.gains[True]
    return (item.rank_total, item.rank_variance, Fraction(item.place_total), *map(Fraction, top),
            *map(Fraction, bottom), Fraction(item.difference > 0), Fraction(item.difference < 0),
            Fraction(item.difference))


class MethodHistory:
    """Every method's scored draws and running totals, worked once for a run from its stored lines.

    by_method: {method identity: (its scored draws, rising; {barrel: [the totals over its first i draws, for i =
    0 .. n]})}.  items: {method identity: [{barrel: BarrelDraw} of each of its scored draws, in the same order]}
    (for the Draw detail sheet of methods).  sizes: {barrel: (barrel size, numbers drawn at a draw)}.
    """

    def __init__(self, records) -> None:
        """records: the game's GameRecords, read and checked by reporting/report_inputs.py. Each method's forecast
        list is read again here, read only. Refuses (MethodFault) a forecast line whose recorded content digest is
        not the one the records hold for its draw, and a score whose recorded forecast digest is not that one. The
        digests are compared as recorded, not worked out again: reading the list checks its own form."""
        self.game_id = records.game_id
        self.by_method, self.items, self.sizes = {}, {}, {}
        for state in records.workable:
            identity = state.variant.identity
            draws, running, items = [], {}, []
            if state.forecasts is not None and state.score_contents:
                listed = lists.read_list(state.forecasts.path, lists.FORECASTS_KIND)
                lines = {} if listed is None else {line['content']['target']: line for line in listed.lines}
                for draw, score in sorted(state.score_contents.items()):
                    facts, line = state.targets.get(draw), lines.get(draw)
                    where = f'{self.game_id}: {identity} draw {draw}'
                    if (facts is None or line is None or line['content_digest'] != facts.content_digest
                            or score.get('forecast_content_digest') != facts.content_digest):
                        raise MethodFault(f'{where}: the forecast line read again is not the one the records hold '
                                          f'for that draw. Run Run_Research.bat; if it recurs, report it.')
                    draws.append(draw)
                    items.append(self.figures_of(line['content'], score, where))
                    for barrel, item in items[-1].items():
                        sums = running.setdefault(barrel, [tuple(Fraction(0) for _ in TOTALS)])
                        sums.append(tuple(a + b for a, b in zip(sums[-1], totals_of(item))))
            self.by_method[identity] = (draws, running)
            self.items[identity] = items

    def figures_of(self, content: dict, score: dict, where: str) -> dict:
        """{barrel: BarrelDraw} of one scored forecast, from its line's content and its score line's content."""
        found = {}
        for barrel in (MAIN, POWERBALL):
            if barrel not in content['barrels']:
                continue
            record = content['barrels'][barrel]
            matches = score['matches'][barrel]
            found[barrel] = barrel_draw(record, score['drawn'][barrel], matches['top'], matches['worst'], where)
            self.sizes.setdefault(barrel, (record['label_high'] - record['label_low'] + 1,
                                           len(score['drawn'][barrel])))
        return found


@dataclass(frozen=True)
class MethodFigure:
    """One method measure of one method through one draw.

    measure: its identity, for example 'MR5.FROZEN.MAIN'.  kind: EXACT_WORDS or APPROXIMATE_WORDS.
    observed, expected: a draw (the mean rank or place, the gain, the difference), luck's beside it.
    excess: the total above luck in the measure's favourable direction (the secondary key of its Z sort).
    z: the signed Z (positive favourable), or None where it is undefined (with why in `undefined`). For a tail
    known only to lie below the reporting limit it is the finite end of its bounds, its provisional key (A5.3);
    its bounds are the tails' signed_z_bounds.
    tails: the exact Tails (None for an approximate figure).  request: what was asked of the laws, or None.
    extra: what else it shows, by name (MR11's wins and ties).
    """
    measure: str
    kind: str
    observed: object
    expected: object
    excess: object
    z: float | None
    tails: object = None
    request: tuple | None = None
    undefined: str | None = None
    extra: dict = field(default_factory=dict)


@dataclass(frozen=True)
class MethodRow:
    """One method through one draw: its TOP track's row (its draws, missing targets, tags), its WORST track's
    main hits, and its figures {measure identity: MethodFigure} (empty for a method with no scored draw)."""
    top: object
    worst_main_hits: int
    figures: dict


def method_rows(history: MethodHistory, laws, rows: list, answers: dict | None) -> list:
    """The method table's rows through a draw, in method order, from the track table's rows at that draw.

    rows: the track table's rows (TrackTable.through), a TOP and a WORST row for each method.  answers: the laws'
    answers to requests_of(...), or None to work out only the figures that need no law (requests_of does that).
    Refuses (MethodFault) a method whose scored draws in the history are not its TOP track's count.
    """
    found = []
    for top in (row for row in rows if row.readout == TOP):
        worst = next(row for row in rows if row.identity == top.identity and row.readout == WORST)
        count = method_count(history, top)
        totals = {barrel: sums[count] for barrel, sums in history.by_method[top.identity][1].items()}
        found.append(MethodRow(top=top, worst_main_hits=worst.main_hits,
                               figures=figures_of(history, count, totals, answers) if count else {}))
    return found


def method_count(history: MethodHistory, top) -> int:
    """How many of a method's scored draws its figures are taken over through its TOP row's draw: those up to
    that draw and before its retirement, exactly as its tracks count them. Refuses (MethodFault) a count that is
    not the track's."""
    draws = history.by_method.get(top.identity, ([], {}))[0]
    last = top.endpoint_draw if top.retired_from_draw is None else min(top.endpoint_draw, top.retired_from_draw - 1)
    count = bisect.bisect_right(draws, last)
    if count != top.scored_count:
        raise MethodFault(f'{history.game_id}: {top.identity}: {count} scored draws in its forecast list, but '
                          f'{top.scored_count} in its tracks, through draw {top.endpoint_draw}. The reporting part '
                          f'is at fault; report it.')
    return count


def figures_of(history: MethodHistory, count: int, totals: dict, answers: dict | None) -> dict:
    """Every method figure of one method over its first `count` scored draws, from its running totals ({barrel:
    a tuple in the order of TOTALS}); with answers None the figures that need a law have no tails or Z."""
    found = {}
    for barrel, sums in totals.items():
        total = dict(zip(TOTALS, sums))
        channel = CHANNEL[barrel]
        size, picked = history.sizes[barrel]
        # MR5: the total of the mid-ranks against luck's total, picked x (size + 1) / 2 a draw (R3 4.3).
        expected = count * picked * Fraction(size + 1, 2)
        observed, variance = total['rank_total'], total['rank_variance']
        found[f'MR5.{channel}'] = MethodFigure(
            f'MR5.{channel}', APPROXIMATE_WORDS, observed / (count * picked), Fraction(size + 1, 2),
            expected - observed, None if variance == 0 else float(expected - observed) / math.sqrt(variance),
            undefined=NO_VARIANCE if variance == 0 else None)
        # MR5.FROZEN: the total of the frozen places, against its exact law (favourable: a low total).
        places = int(total['place_total'])
        request = fair_laws.places_request(size, picked, count, places)
        tails = answers[request] if answers is not None else None
        found[f'MR5.FROZEN.{channel}'] = MethodFigure(
            f'MR5.FROZEN.{channel}', EXACT_WORDS, Fraction(places, count * picked), Fraction(size + 1, 2),
            expected - places, None if tails is None else tails.provisional_z, tails, request)
        # MR10 and MR10.BOTTOM: each total is exact, so the figures are the same whatever else a run asks.
        for prefix, name in (('gain', f'MR10.{channel}'), ('bottom', f'MR10.BOTTOM.{channel}')):
            gain = total['gain' if prefix == 'gain' else 'bottom_gain']
            mean, spread = total[f'{prefix}_mean'], total[f'{prefix}_variance']
            excess = float(gain - mean)
            found[name] = MethodFigure(name, APPROXIMATE_WORDS, float(gain) / count, float(mean) / count, excess,
                                       None if spread <= 0 else excess / math.sqrt(float(spread)),
                                       undefined=NO_VARIANCE if spread <= 0 else None)
        # MR11: TOP's wins among the draws that are not tied, against a fair coin (an exact sign test).
        wins, losses = int(total['wins']), int(total['losses'])
        untied = wins + losses
        request = fair_laws.binomial_request(untied, Fraction(1, 2), wins) if untied else None
        if untied:
            tails = answers[request] if answers is not None else None
        else:
            tails = fair_laws.exact_tails(0.0, 0.0)     # every paired draw tied: Z is 0, both sigmas nought
        found[f'MR11.{channel}'] = MethodFigure(
            f'MR11.{channel}', EXACT_WORDS, total['difference'] / count, Fraction(0), wins - losses,
            None if tails is None else tails.provisional_z, tails, request,
            extra={'top_wins': wins, 'worst_wins': losses, 'ties': count - untied})
    return found


def requests_of(history: MethodHistory, laws, tables_rows) -> set:
    """Everything the method tables of a run ask of the game's laws: their MR5.FROZEN and MR11 requests, for the
    track rows of every draw of the run (a list of lists)."""
    asked = set()
    for rows in tables_rows:
        for method in method_rows(history, laws, rows, None):
            asked |= {figure.request for figure in method.figures.values() if figure.request is not None}
    return asked


# ---------------------------------------------------------------- the ranks

def sort_key(sort, method: MethodRow):
    """A method's key in a method sort (RAT-92 section 2.6), as measures.Key, or None where it is undefined.
    Z sorts: the signed Z, then the total above luck in the favourable direction; a tail known only as a bound is
    placed by its provisional key and is tied only with the same request (A5.3), as a track's is. MR5's
    descriptive sort: the mean rank, least first. MR10's: gain a draw above luck. MR11's: the mean difference."""
    figure = method.figures.get(sort.measure)
    if figure is None:
        return None
    if sort.kind == BY_Z:
        if figure.z is None:
            return None
        if figure.tails is not None and figure.tails.kind != fair_laws.EXACT:
            low, high = figure.tails.signed_z_bounds
            return measures.Key(order=(figure.z, float(figure.excess)), low=low, high=high, exact=False,
                                same=figure.request)
        order = (figure.z, float(figure.excess))
        return measures.Key(order=order, low=figure.z, high=figure.z, exact=True, same=order)
    if sort.kind == BY_RATE:
        order = (float(figure.observed - figure.expected),)
    elif sort.measure.startswith('MR5'):
        order = (-float(figure.observed),)
    else:
        order = (float(figure.observed),)
    return measures.Key(order=order, low=None, high=None, exact=True, same=order)


def rank(sort, methods: list) -> list:
    """One method sort: every method's place and rank, by the track table's own rule (measures.placings_of; A6):
    competition ranks, greatest key first, a rank shared only by a true tie, methods with equal keys in method
    order, undefined ones last and unranked. A bound is placed by its provisional key and tagged so; bounds that
    overlap are tagged "order not resolved"."""
    keyed, unranked = [], []
    for index, method in enumerate(methods):
        key = sort_key(sort, method)
        if key is None:
            unranked.append(Placing(index, None, ()))
        else:
            keyed.append((key, index))
    return measures.placings_of(keyed, unranked)


def rank_all(laws, methods: list) -> dict:
    """Every method sort of the game: {sort identity: [Placing, ...]}, switched on or off alike."""
    return {sort.identity: rank(sort, methods) for sort in measures.method_sorts_of(laws)}


@dataclass(frozen=True)
class MethodTable:
    """Everything a draw's method reports need: the laws, the records, the draw, the methods in method order,
    every method sort's placings, the tests in scope of the game (the same as the track table's), and the
    MethodHistory they were worked from (for the Draw detail sheet of methods; None for a table of no methods)."""
    laws: object
    records: object
    draw: int
    methods: list
    placings: dict
    tests_in_scope: int
    history: object = None

    @property
    def methods_with_scores(self) -> int:
        """How many methods have at least one scored draw: the methods a sort can rank."""
        return sum(1 for method in self.methods if method.figures)


def make_table(history: MethodHistory, track_table, answers: dict) -> MethodTable:
    """The method table of a track table's draw (ranking_reports.Table), from the laws' answers of the run."""
    laws = track_table.laws
    rows = [item.row for item in track_table.measured]
    methods = method_rows(history, laws, rows, answers)
    return MethodTable(laws=laws, records=track_table.records, draw=track_table.draw, methods=methods,
                       placings=rank_all(laws, methods), tests_in_scope=track_table.tests_in_scope, history=history)


# ---------------------------------------------------------------- what fair draws give (the Fair reference)

def top_against_worst_chances(size: int, picked: int) -> tuple:
    """Under fair draws, the chance at one draw that TOP's hits exceed WORST's, that WORST's exceed TOP's, and of
    a tie, for two disjoint tickets of `picked` numbers from `size` with `picked` drawn: exact fractions, the
    first two equal by symmetry; for example about (0.3717, 0.3717, 0.2566) for 35 and 7."""
    law = {}
    for top in range(picked + 1):
        for worst in range(picked + 1 - top):
            ways = (math.comb(picked, top) * math.comb(picked, worst)
                    * math.comb(size - 2 * picked, picked - top - worst))
            law[top - worst] = law.get(top - worst, 0) + Fraction(ways, math.comb(size, picked))
    return (sum(chance for difference, chance in law.items() if difference > 0),
            sum(chance for difference, chance in law.items() if difference < 0), law.get(0, Fraction(0)))
