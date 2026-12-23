"""A game's own rows in its results database: the game, its barrels, what fair draws give, and the reports' registry.

What this file is for
    A game's results database (R-052) begins with what is true of the game whatever was drawn: its definition
    (first draw, barrels, count of supplementaries), what fair draws give (the chance of each count of main hits,
    of each division, of any prize, of each kind of success of MR16; luck's figures a draw), and the registry of
    the reports' measures, sorts and events. This file makes those rows. Every chance is the reviewed laws' own
    exact fraction, stored twice: as an ordinary number and, beside it, as the exact text 'p/q'. Nothing here is
    fitted to any result, and nothing needs a report to have been made. It reads the game's definition and the
    reviewed code, and no stored result.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.1 step 6 (the game and its
    fair reference); exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md, section 2.1: each value
    of the workbook's Fair reference sheet mapped once, from the same reviewed functions that sheet uses.

Which of the project's own modules it uses
    game_profiles (src/methods/_common)   get_profile: the game's definition
    reporting.fair_laws         laws_of_game: the exact chances of one draw
    reporting.measures          the registry of measures and sorts; binomial_chance: an event's fair chance
    reporting.method_reports    expected_of, pair_chances_of: luck's figures for the whole-method measures
    reporting.hit_rates         events_of: the kinds of success of MR16
    db_report_fields (DB/system)   stem_of: a measure's or a sort's part of a field's name

What uses it
    db_build.py (the build), db_fit.py (the names of the measures it tries) and tests/test_research_db_reference.py.
"""
from __future__ import annotations

from fractions import Fraction

import db_report_fields
from _common.game_profiles import get_profile
from reporting import fair_laws, hit_rates, measures, method_reports

MAIN, POWERBALL = 'MAIN', 'POWERBALL'
TRACK, METHOD = 'TRACK', 'METHOD'
# The whole-method measures of each barrel whose luck is the same for every method: MR5's mean rank, MR11's pair.
MEAN_RANK_MEASURE = {MAIN: 'MR5.MAIN', POWERBALL: 'MR5.PB'}
PAIR_MEASURE = {MAIN: 'MR11.MAIN', POWERBALL: 'MR11.PB'}


def exact(chance: Fraction) -> str:
    """An exact fraction as the text the database keeps beside its number, for example '7/5'."""
    return f'{chance.numerator}/{chance.denominator}'


def reference_rows(game_id: str) -> dict:
    """The rows of a game's definition, fair reference and registry.

    game_id: 'POWERBALL' or 'OZLOTTO'.
    Returns {'game': [one], 'barrel': [...], 'main_hit_chance': [...], 'division': [...], 'measure': [...],
    'sort': [...], 'event': [...]}, each row {field: value}, parents before children (a sort and an event refer
    to a measure). The game's dates and times, its old holdout and the results website's details are not stored.
    """
    profile, laws = get_profile(game_id), fair_laws.laws_of_game(game_id)
    any_prize = 1 - laws.no_prize
    rows = {'game': [{'gam_id': game_id, 'gam_profile_version': profile.version, 'gam_era_id': profile.era_id,
                      'gam_first_drw_number': profile.first_draw,
                      'gam_supplementary_count': profile.raw_supplementary_count,
                      'gam_fair_any_prize': float(any_prize), 'gam_fair_any_prize_FRACTION': exact(any_prize),
                      'gam_fair_bits_a_draw': laws.expected_bits_a_draw}],
            'barrel': []}
    for barrel in profile.barrels:
        hits = laws.main_mean if barrel.barrel_id == MAIN else laws.powerball
        wins, losses, ties = method_reports.pair_chances_of(laws, PAIR_MEASURE[barrel.barrel_id])
        rows['barrel'].append({
            'bar_id': barrel.barrel_id, 'bar_low': barrel.low, 'bar_high': barrel.high,
            'bar_drawn_count': barrel.selected, 'bar_fair_hits_a_draw': float(hits),
            'bar_fair_hits_a_draw_FRACTION': exact(hits),
            'bar_fair_mean_rank': float(method_reports.expected_of(laws, MEAN_RANK_MEASURE[barrel.barrel_id])),
            'bar_fair_top_wins': float(wins), 'bar_fair_top_wins_FRACTION': exact(wins),
            'bar_fair_worst_wins': float(losses), 'bar_fair_worst_wins_FRACTION': exact(losses),
            'bar_fair_tie': float(ties), 'bar_fair_tie_FRACTION': exact(ties)})
    rows['main_hit_chance'] = [{'mhc_hits': hits, 'mhc_fair_chance': float(chance),
                                'mhc_fair_chance_FRACTION': exact(chance)} for hits, chance in enumerate(laws.main)]
    rows['division'] = [{'dvn_number': number, 'dvn_fair_chance': float(chance),
                         'dvn_fair_chance_FRACTION': exact(chance), 'dvn_fair_bits': laws.division_bits[number - 1]}
                        for number, chance in enumerate(laws.division_chances, 1)]
    rows['measure'] = [{'mea_id': measure.identity, 'mea_level': TRACK, 'mea_title': measure.title,
                        'mea_is_tested': int(measure.tested), 'mea_is_approximate': 0,
                        'mea_field_stem': db_report_fields.stem_of(measure.identity)}
                       for measure in measures.measures_of(laws)]
    rows['measure'] += [{'mea_id': measure.identity, 'mea_level': METHOD, 'mea_title': measure.title,
                         'mea_is_tested': int(measure.tested),
                         'mea_is_approximate': int(measure.identity.rsplit('.', 1)[0]
                                                   in measures.APPROXIMATE_METHOD_MEASURES),
                         'mea_field_stem': db_report_fields.stem_of(measure.identity)}
                        for measure in measures.method_measures_of(laws)]
    rows['sort'] = [{'srt_id': sort.identity, 'srt_mea_id': sort.measure, 'srt_title': sort.title,
                     'srt_field_stem': db_report_fields.stem_of(sort.identity)}
                    for sort in tuple(measures.sorts_of(laws)) + tuple(measures.method_sorts_of(laws))]
    rows['event'] = []
    for event in hit_rates.events_of(laws):
        chance = measures.binomial_chance(laws, event.measure)
        rows['event'].append({'evt_id': event.identity, 'evt_title': event.title,
                              'evt_same_test_as_mea_id': event.measure, 'evt_fair_rate': float(chance),
                              'evt_fair_rate_FRACTION': exact(chance)})
    return rows
