"""Tests of the check queries of each game's results database (R-052) and of their reader and runner.

A small sound database of invented rows is made for each game, in memory, from the game's own definition: three
draws with results and one pending, two variants, their forecasts, tickets, scores and method figures, and one
line of an OV-1 series. The sound database must trip no check. Then each check is shown a fault planted for it,
one at a time, each on a fresh sound database, and must return a row
(doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, RAT-193, section 7.2 and section 12: "each check
of 7.2 with a planted fault"). No real tree, result or database is read. The barrels here are invented and small
(12 main numbers, 3 Powerballs): the checks read the barrels' own rows, so they do not care.

Which of the project's own modules it uses
    db_checks (DB/system/)                  the reader and the runner under test
    file_form (deploy/)                     the project's checker of a file's form
    test_research_db_definitions (tests/)   what the two test files share: the keywords, the header's parts

What uses it
    The project's test suite.
"""
import re
import sqlite3
import sys
import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_checks                                            # noqa: E402  (after the path lines above)
import file_form                                            # noqa: E402
from test_research_db_definitions import (GAMES, HEADER_PARTS, KEYWORDS, RULE_LINE, VERSION,      # noqa: E402
                                          code_of, definition_text, text_of)

# The invented game: draws FIRST to LAST have results and LAST + 1 is pending.
FIRST, LAST = 1144, 1146
PENDING = LAST + 1
# Each game's barrels as (low, high, how many are drawn), and its count of supplementaries.
BARRELS = {'POWERBALL': {'MAIN': (1, 12, 7), 'POWERBALL': (1, 3, 1)}, 'OZLOTTO': {'MAIN': (1, 12, 7)}}
SUPPLEMENTARIES = {'POWERBALL': 0, 'OZLOTTO': 3}
# The two variants: ONE is due from the game's first draw; TWO asks for one earlier draw, and its first line is a
# NO_FORECAST.
ONE, TWO = 'fam_a/one', 'fam_b/two'
MINIMUM = {ONE: 0, TWO: 1}
NO_FORECAST_AT = (FIRST + 1, TWO)
DIGEST = 'a' * 64


def check_text(game: str) -> str:
    return text_of(f'check_{game}.sql')


def checks_of(game: str) -> list:
    return db_checks.read_checks(check_text(game))


def drawn(game: str, draw: int) -> dict:
    """The invented result of a draw: {'MAIN': [seven numbers in drawn order], 'SUPPLEMENTARY': [three, in Oz
    Lotto], 'POWERBALL': [one, in Powerball]}; every main and supplementary number is different."""
    spread = [(draw * 5 + place * 5) % 12 + 1 for place in range(10)]
    found = {'MAIN': spread[:7]}
    if SUPPLEMENTARIES[game]:
        found['SUPPLEMENTARY'] = spread[7:]
    if 'POWERBALL' in BARRELS[game]:
        found['POWERBALL'] = [draw % 3 + 1]
    return found


def ranking(game: str, draw: int, variant: str, barrel: str) -> list:
    """An invented ranking of every number of a barrel, best first, different for each draw and variant."""
    low, high, _ = BARRELS[game][barrel]
    size = high - low + 1
    return [(draw * 7 + len(variant) * 3 + place * 5) % size + low for place in range(size)]


def score_of(size: int, place: int) -> float:
    """The invented score of the number in a place (1 is the best): never rising, and equal in pairs, so that the
    mid-ranks are not the places."""
    return float((size - place) // 2)


def insert(database, table: str, **values) -> None:
    """Add one row, naming its fields."""
    database.execute(f'INSERT INTO {table} ({", ".join(values)}) VALUES ({", ".join("?" * len(values))})',
                     list(values.values()))


def add_forecast(database, game: str, draw: int, variant: str) -> None:
    """Add a variant's line for a draw, with everything that belongs beneath it."""
    is_forecast = (draw, variant) != NO_FORECAST_AT
    content = format(draw * 100 + len(variant), '064d')
    insert(database, 'forecast', fct_drw_number=draw, fct_var_identity=variant,
           fct_status='FORECAST' if is_forecast else 'NO_FORECAST',
           fct_reason=None if is_forecast else 'METHOD_FAILED',
           fct_failure_detail=None if is_forecast else 'invented', fct_view_digest=DIGEST,
           fct_content_digest=content, fct_var_fingerprint=DIGEST, fct_rsv_version=1, fct_results_sha256=DIGEST,
           fct_computed_role='DEV', fct_computed_tree_root='invented', fct_computed_pc='PC',
           fct_result_was_on_file=0)
    if not is_forecast:
        return
    result = drawn(game, draw) if draw <= LAST else None
    matches = {'TOP': {}, 'WORST': {}}
    if result:
        insert(database, 'scoring', scg_drw_number=draw, scg_var_identity=variant, scg_fct_content_digest=content,
               scg_rsv_version=1, scg_results_sha256=DIGEST, scg_computed_role='DEV',
               scg_computed_tree_root='invented', scg_computed_pc='PC')
    for barrel, (low, high, count) in BARRELS[game].items():
        order = ranking(game, draw, variant, barrel)
        size = len(order)
        scores = [score_of(size, place) for place in range(1, size + 1)]
        for place, number in enumerate(order, 1):
            insert(database, 'forecast_number', fnm_drw_number=draw, fnm_var_identity=variant, fnm_bar_id=barrel,
                   fnm_number=number, fnm_forecast_score=scores[place - 1], fnm_frozen_place=place)
        tickets = {'TOP': order[:count], 'WORST': order[::-1][:count]}
        for kind, numbers in tickets.items():
            for position, number in enumerate(numbers, 1):
                insert(database, 'ticket_number', tkn_drw_number=draw, tkn_var_identity=variant, tkn_bar_id=barrel,
                       tkn_type=kind, tkn_position=position, tkn_number=number)
        if not result:
            continue
        own = result[barrel]
        for kind, numbers in tickets.items():
            matches[kind][barrel] = len(set(numbers) & set(own))
            if barrel == 'MAIN':
                matches[kind]['SUPPLEMENTARY'] = len(set(numbers) & set(result.get('SUPPLEMENTARY', ())))
        places = [order.index(number) + 1 for number in own]
        mid_ranks = [1 + sum(score > scores[place - 1] for score in scores)
                     + (scores.count(scores[place - 1]) - 1) / 2 for place in places]
        insert(database, 'method_draw_figure', mdf_drw_number=draw, mdf_var_identity=variant, mdf_bar_id=barrel,
               mdf_mid_rank_total=sum(mid_ranks), mdf_mid_rank_fair_variance=1.5,
               mdf_mid_rank_fair_variance_FRACTION='3/2', mdf_mean_mid_rank=sum(mid_ranks) / count,
               mdf_frozen_place_total=sum(places), mdf_mean_frozen_place=sum(places) / count, mdf_mr10_gain=0.5,
               mdf_mr10_fair_gain=0.25, mdf_mr10_fair_variance=0.125, mdf_mr10_bottom_gain=0.5,
               mdf_mr10_bottom_fair_gain=0.25, mdf_mr10_bottom_fair_variance=0.125,
               mdf_top_less_worst_hits=matches['TOP'][barrel] - matches['WORST'][barrel])
    if result:
        for kind in ('TOP', 'WORST'):
            insert(database, 'ticket_result', tkr_drw_number=draw, tkr_var_identity=variant, tkr_type=kind,
                   tkr_main_matches=matches[kind]['MAIN'], tkr_powerball_matches=matches[kind].get('POWERBALL'),
                   tkr_supplementary_matches=matches[kind]['SUPPLEMENTARY'] if SUPPLEMENTARIES[game] else None,
                   tkr_division=0)


def sound_database(test, game: str):
    """A small sound database of the game, of invented rows, in memory; closed when the test ends. References
    are enforced while it is made, so a row that pointed nowhere would stop here."""
    database = sqlite3.connect(':memory:')
    test.addCleanup(database.close)
    database.executescript(definition_text(game))
    insert(database, 'game', gam_id=game, gam_profile_version='P1', gam_era_id='ERA', gam_first_drw_number=FIRST,
           gam_supplementary_count=SUPPLEMENTARIES[game], gam_fair_any_prize=0.02, gam_fair_any_prize_FRACTION='1/50',
           gam_fair_bits_a_draw=0.1)
    for barrel, (low, high, count) in BARRELS[game].items():
        insert(database, 'barrel', bar_id=barrel, bar_low=low, bar_high=high, bar_drawn_count=count,
               bar_fair_hits_a_draw=0.5, bar_fair_hits_a_draw_FRACTION='1/2', bar_fair_mean_rank=(high - low + 2) / 2,
               bar_fair_top_wins=0.25, bar_fair_top_wins_FRACTION='1/4', bar_fair_worst_wins=0.25,
               bar_fair_worst_wins_FRACTION='1/4', bar_fair_tie=0.5, bar_fair_tie_FRACTION='1/2')
    for number in (1, 2):
        insert(database, 'division', dvn_number=number, dvn_fair_chance=0.01, dvn_fair_chance_FRACTION='1/100',
               dvn_fair_bits=6.6)
    insert(database, 'results_version', rsv_version=1, rsv_action='invented', rsv_master_sha256=DIGEST,
           rsv_first_drw_number=FIRST, rsv_last_drw_number=LAST, rsv_draw_count=LAST - FIRST + 1, rsv_is_latest=1)
    for draw in range(FIRST, PENDING + 1):
        insert(database, 'draw', drw_number=draw, drw_has_drawn_results=int(draw <= LAST))
        for role, numbers in (drawn(game, draw) if draw <= LAST else {}).items():
            for order, number in enumerate(numbers, 1):
                insert(database, 'drawn_number', dnm_drw_number=draw, dnm_role=role, dnm_drawn_order=order,
                       dnm_is_supplementary=int(role == 'SUPPLEMENTARY'), dnm_is_powerball=int(role == 'POWERBALL'),
                       dnm_bar_id='POWERBALL' if role == 'POWERBALL' else 'MAIN', dnm_number=number)
    insert(database, 'build', bld_id=1, bld_gam_id=game, bld_tree_role='DEV', bld_tree_root='invented', bld_pc='PC',
           bld_last_drw_number=LAST, bld_rsv_version=1, bld_results_sha256=DIGEST,
           bld_science_identity_sha256=DIGEST, bld_report_inventory_state='READ',
           bld_report_inventory_sha256=DIGEST, bld_engine_fingerprint='e',
           bld_reporting_fingerprint='r', bld_definition_version=VERSION, bld_loader_version='1',
           bld_stamp='20261224_010203004', bld_sqlite_version=sqlite3.sqlite_version, bld_database_fingerprint=DIGEST,
           bld_job_ending='invented')
    for variant, minimum in MINIMUM.items():
        family, name = variant.split('/')
        established = FIRST + 1 if variant == ONE else None
        insert(database, 'variant', var_identity=variant, var_family=family, var_name=name, var_title='invented',
               var_description='invented', var_observation_view='N-1', var_fingerprint=DIGEST, var_list_format='L',
               var_first_target_drw_number=FIRST + minimum, var_established_drw_number=established,
               var_in_place_fingerprint=DIGEST if established else None,
               var_counted_from_drw_number=established + 1 if established else None,
               var_last_target_drw_number=PENDING, var_last_scored_drw_number=LAST)
        insert(database, 'variant_game', vgm_var_identity=variant, vgm_game=game, vgm_minimum_earlier_draws=minimum)
        for draw in range(FIRST + minimum, PENDING + 1):
            add_forecast(database, game, draw, variant)
    insert(database, 'ov1_series', ovs_id='PREVAILING', ovs_kernel_version='K', ovs_bar='b')
    for index in range(1, 7):
        insert(database, 'ov1_lambda', ovd_ovs_id='PREVAILING', ovd_index=index, ovd_lambda=index / 8,
               ovd_lambda_FRACTION=f'{index}/8')
    insert(database, 'ov1_line', ovl_ovs_id='PREVAILING', ovl_drw_number=LAST, ovl_x=3, ovl_variance=0.5,
           ovl_variance_FRACTION='1/2', ovl_factor_is_one=0, ovl_z_text='0.1', ovl_score_lower_bound_text='0',
           ovl_crossed=0, ovl_counted_before_result=2, ovl_counted_after_result=0)
    for index in range(1, 7):
        insert(database, 'ov1_log', ovg_ovs_id='PREVAILING', ovg_drw_number=LAST, ovg_ovd_index=index,
               ovg_log_factor_text='1', ovg_running_log_text='1')
    low, high, _ = BARRELS[game]['MAIN']
    for number in range(low, high + 1):
        insert(database, 'ov1_weight', ovw_ovs_id='PREVAILING', ovw_drw_number=LAST, ovw_number=number, ovw_weight=1)
    add_reports(database)
    database.commit()
    return database


def filled(database, table: str, **values) -> dict:
    """The values given, with every other field of the table that may not be empty given a plain value of its
    type (0, 0.0 or 'x'): a wide table has many such fields, and the checks under test read few of them."""
    plain = {'INTEGER': 0, 'REAL': 0.0, 'TEXT': 'x'}
    for _, name, kind, not_null, _, in_key in database.execute(f'PRAGMA table_info({table})'):
        if (not_null or in_key) and name not in values:
            values[name] = plain[kind]
    return values


def add_reports(database) -> None:
    """The report rows of the sound database: every draw an endpoint with its three kinds; the last draw's three
    CSVs loaded, with one track, one method and one hit rate of the first variant, each agreeing with the fair
    reference (0.5 main hits and 0.02 prizes a draw; an event of rate 1/4)."""
    insert(database, 'measure', mea_id='M1', mea_level='TRACK', mea_title='invented', mea_is_tested=1,
           mea_is_approximate=0, mea_field_stem='M1')
    insert(database, 'event', evt_id='MR16.X', evt_title='invented', evt_same_test_as_mea_id='M1', evt_fair_rate=0.25,
           evt_fair_rate_FRACTION='1/4')
    for draw in range(FIRST, PENDING + 1):
        insert(database, 'report_endpoint', rep_drw_number=draw, rep_is_eligible=int(draw <= LAST),
               rep_is_held=int(draw == LAST), rep_is_pending=0, rep_workbook_was_asked=0)
        for kind in ('TRACKS', 'METHODS', 'HIT_RATES'):
            loaded = draw == LAST
            insert(database, 'report_coverage', rcv_drw_number=draw, rcv_kind=kind, rcv_file_is_present=int(loaded),
                   rcv_is_current=1 if loaded else None, rcv_is_valid=1 if loaded else None,
                   rcv_is_loaded=int(loaded), rcv_reason=None if loaded else 'none was kept')
    insert(database, 'track_ranking', **filled(database, 'track_ranking', trr_drw_number=LAST))
    insert(database, 'track_result', **filled(database, 'track_result', trk_drw_number=LAST, trk_var_identity=ONE,
                                              trk_type='TOP', trk_scored=2, trk_main_luck=1.0, trk_prize_luck=0.04))
    insert(database, 'method_ranking', **filled(database, 'method_ranking', mtr_drw_number=LAST))
    insert(database, 'method_result', **filled(database, 'method_result', mth_drw_number=LAST, mth_var_identity=ONE))
    insert(database, 'hit_rate', **filled(database, 'hit_rate', hit_drw_number=LAST, hit_var_identity=ONE,
                                          hit_type='TOP', hit_evt_id='MR16.X', hit_scored=2, hit_successes=1,
                                          hit_fair_rate=0.25, hit_expected=0.5, hit_k_3_is_attainable=0))


def tripped(database, game: str) -> list:
    """The names of the checks that return a row on a database, in the file's order."""
    return [check.name for check in checks_of(game) if db_checks.run_check(database, check).rows]


# Where one forecast of the first variant lies, for the faults below, and a number in a place of its ranking.
AT = f'= {FIRST + 1} AND {{0}}_var_identity = \'{ONE}\''
NUMBER_IN_PLACE = (f'(SELECT fnm_number FROM forecast_number WHERE fnm_drw_number {AT.format("fnm")} '
                   'AND fnm_bar_id = \'MAIN\' AND fnm_frozen_place = {0})')
DRAWN_FIELDS = ('dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, dnm_is_powerball, dnm_bar_id, '
                'dnm_number')
# The faults: the check each must trip, the games it is planted in, what it is, and the statement that plants it.
FAULTS = (
    ('one_build_row_and_one_game_row', GAMES, 'no build row', 'DELETE FROM build'),
    ('one_build_row_and_one_game_row', GAMES, 'the build names another game', "UPDATE build SET bld_gam_id = 'X'"),
    ('draw_numbers_run_unbroken', GAMES, 'a draw is missing', f'DELETE FROM draw WHERE drw_number = {FIRST + 1}'),
    ('draw_numbers_run_unbroken', GAMES, 'a draw beyond N + 1',
     f'INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES ({PENDING + 2}, 0)'),
    ('draw_result_flag', GAMES, 'the pending draw is flagged as drawn',
     f'UPDATE draw SET drw_has_drawn_results = 1 WHERE drw_number = {PENDING}'),
    ('draw_result_flag', GAMES, 'a drawn draw is flagged as pending',
     f'UPDATE draw SET drw_has_drawn_results = 0 WHERE drw_number = {FIRST}'),
    ('drawn_numbers_complete', GAMES, 'a draw lacks its seventh main number',
     f"DELETE FROM drawn_number WHERE dnm_drw_number = {FIRST} AND dnm_role = 'MAIN' AND dnm_drawn_order = 7"),
    ('drawn_numbers_complete', ('POWERBALL',), 'a supplementary in a game that has none',
     f"INSERT INTO drawn_number ({DRAWN_FIELDS}) VALUES ({FIRST}, 'SUPPLEMENTARY', 1, 1, 0, 'MAIN', "
     f'(SELECT min(fnm_number) FROM forecast_number WHERE fnm_bar_id = \'MAIN\' AND fnm_number NOT IN '
     f'(SELECT dnm_number FROM drawn_number WHERE dnm_drw_number = {FIRST} AND dnm_bar_id = \'MAIN\')))'),
    ('drawn_numbers_complete', ('OZLOTTO',), 'a draw lacks a supplementary',
     f"DELETE FROM drawn_number WHERE dnm_drw_number = {LAST} AND dnm_role = 'SUPPLEMENTARY' AND dnm_drawn_order = 3"),
    ('drawn_number_in_range', GAMES, 'a number outside its barrel',
     f"UPDATE drawn_number SET dnm_number = 99 WHERE dnm_drw_number = {FIRST} AND dnm_role = 'MAIN' "
     'AND dnm_drawn_order = 1'),
    ('pending_draw_has_no_number', GAMES, 'the pending draw has a number',
     f"INSERT INTO drawn_number ({DRAWN_FIELDS}) VALUES ({PENDING}, 'MAIN', 1, 0, 0, 'MAIN', 1)"),
    ('target_coverage', GAMES, 'a variant has no line at the pending draw',
     f'DELETE FROM forecast WHERE fct_drw_number = {PENDING} AND fct_var_identity = \'{TWO}\''),
    ('target_coverage', GAMES, 'a FORECAST through N has no score',
     f'DELETE FROM scoring WHERE scg_drw_number {AT.format("scg")}'),
    ('target_coverage', GAMES, 'a line before the first target',
     f'UPDATE forecast SET fct_drw_number = {FIRST} WHERE fct_drw_number = {FIRST + 1} '
     f'AND fct_var_identity = \'{TWO}\''),
    ('target_coverage', GAMES, 'a score for the pending draw',
     f'UPDATE scoring SET scg_drw_number = {PENDING} WHERE scg_drw_number {AT.format("scg")}'),
    ('first_target_is_declared', GAMES, 'the first target is not the declared one',
     f'UPDATE variant_game SET vgm_minimum_earlier_draws = 2 WHERE vgm_var_identity = \'{ONE}\''),
    ('first_target_is_declared', GAMES, 'no minimum is declared for this game',
     f'DELETE FROM variant_game WHERE vgm_var_identity = \'{TWO}\''),
    ('counted_from_follows_established', GAMES, 'counted from another draw than E + 1',
     f'UPDATE variant SET var_counted_from_drw_number = {LAST} + 5 WHERE var_identity = \'{ONE}\''),
    ('counted_from_follows_established', GAMES, 'the in-place fingerprint is not the variant\'s own',
     f'UPDATE variant SET var_in_place_fingerprint = \'{"e" * 64}\' WHERE var_identity = \'{ONE}\''),
    ('last_target_and_last_scored', GAMES, 'the recorded last scored draw is not the list\'s',
     f'UPDATE variant SET var_last_scored_drw_number = {FIRST} WHERE var_identity = \'{ONE}\''),
    ('last_target_and_last_scored', GAMES, 'no last target is recorded',
     f'UPDATE variant SET var_last_target_drw_number = NULL WHERE var_identity = \'{TWO}\''),
    ('forecast_numbers_complete', GAMES, 'a number of the barrel is missing',
     f"DELETE FROM forecast_number WHERE fnm_drw_number {AT.format('fnm')} AND fnm_bar_id = 'MAIN' "
     'AND fnm_frozen_place = 9'),
    ('forecast_numbers_complete', GAMES, 'a FORECAST with no number at all',
     f'DELETE FROM forecast_number WHERE fnm_drw_number {AT.format("fnm")}'),
    ('forecast_scores_never_rise', GAMES, 'a score rises along the places',
     f"UPDATE forecast_number SET fnm_forecast_score = 100.0 WHERE fnm_drw_number {AT.format('fnm')} "
     "AND fnm_bar_id = 'MAIN' AND fnm_frozen_place = 3"),
    ('tickets_complete', GAMES, 'a WORST ticket lacks its last number',
     f"DELETE FROM ticket_number WHERE tkn_drw_number {AT.format('tkn')} AND tkn_bar_id = 'MAIN' "
     "AND tkn_type = 'WORST' AND tkn_position = 7"),
    ('tickets_complete', GAMES, 'a FORECAST with no TOP ticket',
     f"DELETE FROM ticket_number WHERE tkn_drw_number {AT.format('tkn')} AND tkn_type = 'TOP'"),
    ('top_is_the_first_places', GAMES, 'a TOP ticket holds the number in place 9',
     f"UPDATE ticket_number SET tkn_number = {NUMBER_IN_PLACE.format(9)} WHERE tkn_drw_number {AT.format('tkn')} "
     "AND tkn_bar_id = 'MAIN' AND tkn_type = 'TOP' AND tkn_position = 1"),
    ('worst_is_the_last_places_from_the_back', GAMES, 'a WORST ticket begins with the number in place 3',
     f"UPDATE ticket_number SET tkn_number = {NUMBER_IN_PLACE.format(3)} WHERE tkn_drw_number {AT.format('tkn')} "
     "AND tkn_bar_id = 'MAIN' AND tkn_type = 'WORST' AND tkn_position = 1"),
    ('no_forecast_has_nothing_beneath', GAMES, 'a NO_FORECAST with a number beneath it',
     'INSERT INTO forecast_number (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number, fnm_forecast_score, '
     f"fnm_frozen_place) VALUES ({NO_FORECAST_AT[0]}, '{TWO}', 'MAIN', 1, 0.5, 1)"),
    ('scoring_names_its_forecast', GAMES, 'a score names another forecast',
     f'UPDATE scoring SET scg_fct_content_digest = \'{"d" * 64}\' WHERE scg_drw_number {AT.format("scg")}'),
    ('scoring_has_two_results', GAMES, 'a score with one result',
     f"DELETE FROM ticket_result WHERE tkr_drw_number {AT.format('tkr')} AND tkr_type = 'WORST'"),
    ('ticket_result_fields_fit_the_game', GAMES, 'a division the game has not',
     f"UPDATE ticket_result SET tkr_division = 9 WHERE tkr_drw_number {AT.format('tkr')} AND tkr_type = 'TOP'"),
    ('ticket_result_fields_fit_the_game', ('POWERBALL',), 'no Powerball matches in Powerball',
     f'UPDATE ticket_result SET tkr_powerball_matches = NULL WHERE tkr_drw_number {AT.format("tkr")}'),
    ('ticket_result_fields_fit_the_game', ('POWERBALL',), 'supplementary matches in Powerball',
     f'UPDATE ticket_result SET tkr_supplementary_matches = 0 WHERE tkr_drw_number {AT.format("tkr")}'),
    ('ticket_result_fields_fit_the_game', ('OZLOTTO',), 'Powerball matches in Oz Lotto',
     f'UPDATE ticket_result SET tkr_powerball_matches = 0 WHERE tkr_drw_number {AT.format("tkr")}'),
    ('ticket_result_fields_fit_the_game', ('OZLOTTO',), 'no supplementary matches in Oz Lotto',
     f'UPDATE ticket_result SET tkr_supplementary_matches = NULL WHERE tkr_drw_number {AT.format("tkr")}'),
    ('main_and_powerball_matches_agree_with_the_draw', GAMES, 'a count of main hits that is not so',
     'UPDATE ticket_result SET tkr_main_matches = (tkr_main_matches + 1) % 8 '
     f"WHERE tkr_drw_number {AT.format('tkr')} AND tkr_type = 'WORST'"),
    ('main_and_powerball_matches_agree_with_the_draw', ('POWERBALL',), 'a Powerball match that is not so',
     f"UPDATE ticket_result SET tkr_powerball_matches = 1 - tkr_powerball_matches WHERE tkr_drw_number {AT.format('tkr')} "
     "AND tkr_type = 'TOP'"),
    ('supplementary_matches_agree_with_the_draw', ('OZLOTTO',), 'a count of supplementary matches that is not so',
     'UPDATE ticket_result SET tkr_supplementary_matches = (tkr_supplementary_matches + 1) % 4 '
     f"WHERE tkr_drw_number {AT.format('tkr')} AND tkr_type = 'TOP'"),
    ('method_figures_complete', GAMES, 'a score with no figures for a barrel',
     f"DELETE FROM method_draw_figure WHERE mdf_drw_number {AT.format('mdf')} AND mdf_bar_id = 'MAIN'"),
    ('method_figure_means', GAMES, 'a mean mid-rank that is not its total over the count',
     f'UPDATE method_draw_figure SET mdf_mean_mid_rank = mdf_mean_mid_rank + 0.5 '
     f'WHERE mdf_drw_number {AT.format("mdf")}'),
    ('method_figure_means', GAMES, 'a mean frozen place that is not its total over the count',
     f'UPDATE method_draw_figure SET mdf_mean_frozen_place = mdf_mean_frozen_place + 1 '
     f'WHERE mdf_drw_number {AT.format("mdf")}'),
    ('mid_rank_total_agrees_with_the_view', GAMES, 'a stored total of mid-ranks that the view does not give',
     f'UPDATE method_draw_figure SET mdf_mid_rank_total = mdf_mid_rank_total + 1, '
     f'mdf_mean_mid_rank = (mdf_mid_rank_total + 1) / 7 WHERE mdf_drw_number {AT.format("mdf")} '
     "AND mdf_bar_id = 'MAIN'"),
    ('ov1_six_logs_a_line', GAMES, 'a line with five log entries', 'DELETE FROM ov1_log WHERE ovg_ovd_index = 6'),
    ('ov1_a_weight_for_each_main_number', GAMES, 'a main number with no weight',
     'DELETE FROM ov1_weight WHERE ovw_number = 5'),
    ('every_draw_is_a_report_endpoint_with_its_three_kinds', GAMES, 'a draw is no endpoint',
     f'DELETE FROM report_endpoint WHERE rep_drw_number = {FIRST}'),
    ('every_draw_is_a_report_endpoint_with_its_three_kinds', GAMES, 'a draw has two kinds only',
     f"DELETE FROM report_coverage WHERE rcv_drw_number = {FIRST} AND rcv_kind = 'METHODS'"),
    ('a_loaded_report_is_of_a_draw_that_is_eligible_held_and_not_pending', GAMES, 'a loaded draw is pending',
     f'UPDATE report_endpoint SET rep_is_pending = 1 WHERE rep_drw_number = {LAST}'),
    ('a_loaded_report_is_of_a_draw_that_is_eligible_held_and_not_pending', GAMES, 'a loaded draw is not eligible',
     f'UPDATE report_endpoint SET rep_is_eligible = 0 WHERE rep_drw_number = {LAST}'),
    ('a_loaded_report_is_of_a_draw_that_is_eligible_held_and_not_pending', GAMES, 'held is known for some draws only',
     f'UPDATE report_endpoint SET rep_is_held = NULL, rep_is_pending = NULL, rep_workbook_was_asked = NULL WHERE '
     f'rep_drw_number = {FIRST}'),
    ('a_report_has_rows_only_where_it_is_loaded', GAMES, 'a loaded track file has no facts of its own',
     'DELETE FROM track_ranking'),
    ('a_report_has_rows_only_where_it_is_loaded', GAMES, 'a method file\'s facts with no file loaded',
     f"UPDATE report_coverage SET rcv_is_loaded = 0, rcv_reason = 'x' WHERE rcv_drw_number = {LAST} AND rcv_kind = "
     f"'METHODS'"),
    ('a_report_has_rows_only_where_it_is_loaded', GAMES, 'hit rates of a draw whose file is not loaded',
     f"UPDATE report_coverage SET rcv_is_loaded = 0, rcv_reason = 'x' WHERE rcv_drw_number = {LAST} AND rcv_kind = "
     f"'HIT_RATES'"),
    ('the_fair_reference_agrees_with_the_hit_rate_files', GAMES, 'a file\'s fair rate is not the reference\'s',
     'UPDATE hit_rate SET hit_fair_rate = 0.2500001'),
    ('the_fair_reference_agrees_with_the_hit_rate_files', GAMES, 'a file\'s expectation is not n times the rate',
     'UPDATE hit_rate SET hit_expected = 0.6'),
    ('the_fair_reference_agrees_with_the_track_files_luck', GAMES, 'luck\'s main hits are not n times the mean',
     'UPDATE track_result SET trk_main_luck = 1.1'),
    ('the_fair_reference_agrees_with_the_track_files_luck', GAMES, 'luck\'s prizes are not n times the chance',
     'UPDATE track_result SET trk_prize_luck = 0.05'),
)


class TheSoundDatabase(unittest.TestCase):

    def test_a_sound_database_of_each_game_trips_no_check_and_breaks_no_reference(self):
        for game in GAMES:
            database = sound_database(self, game)
            with self.subTest(game=game):
                self.assertEqual(database.execute('PRAGMA foreign_key_check').fetchall(), [])
                self.assertEqual(database.execute('PRAGMA integrity_check').fetchall(), [('ok',)])
                self.assertEqual(tripped(database, game), [])
                counts = [database.execute(f'SELECT count(*) FROM {table}').fetchone()[0]
                          for table in ('forecast', 'scoring', 'ticket_result', 'method_draw_figure')]
                self.assertEqual(counts, [7, 4, 8, 4 * len(BARRELS[game])], 'the invented rows are as described')
                states = dict(database.execute('SELECT vtc_state, count(*) FROM v_target_coverage GROUP BY vtc_state'))
                self.assertEqual(states, {'FORECAST, scored': 4, 'FORECAST, pending: the draw has no result yet': 2,
                                          'NO_FORECAST: METHOD_FAILED': 1, 'not yet due': 1})

    def test_the_invented_rows_exercise_ties_and_hits_so_that_a_check_has_something_to_find(self):
        for game in GAMES:
            database = sound_database(self, game)
            tied = database.execute('SELECT count(*) FROM v_forecast_number_rank WHERE vfr_mid_rank <> '
                                    'vfr_frozen_place').fetchone()[0]
            hits = database.execute('SELECT sum(tkr_main_matches) FROM ticket_result').fetchone()[0]
            self.assertGreater(tied, 0, 'no ranking has a tie: the mid-rank check would prove nothing')
            self.assertGreater(hits, 0, 'no ticket has a hit')
            if SUPPLEMENTARIES[game]:
                found = database.execute('SELECT sum(tkr_supplementary_matches) FROM ticket_result').fetchone()[0]
                self.assertGreater(found, 0, 'no ticket holds a supplementary: that check would prove nothing')


class EachCheckWithAPlantedFault(unittest.TestCase):

    def test_every_check_has_a_planted_fault_in_each_game_it_applies_to(self):
        for game in GAMES:
            planted = {name for name, games, _, _ in FAULTS if game in games}
            every = {check.name for check in checks_of(game)}
            only_one_game = {'supplementary_matches_agree_with_the_draw'} if game == 'POWERBALL' else set()
            self.assertEqual(every - planted, only_one_game, game)
            self.assertEqual(planted - every, set(), 'a fault is planted for a check that is not in the file')

    def test_each_planted_fault_is_found_by_its_check(self):
        for name, games, words, statement in FAULTS:
            for game in games:
                database = sound_database(self, game)
                database.execute('PRAGMA foreign_keys = OFF')
                changed = database.execute(statement).rowcount
                with self.subTest(check=name, game=game, fault=words):
                    self.assertGreater(changed, 0, 'the fault was not planted: its statement changed no row')
                    self.assertIn(name, tripped(database, game))
                database.close()

    def test_a_fault_of_one_kind_is_not_blamed_on_the_checks_of_another(self):
        # Each of these faults touches one fact alone, so only its own check may speak. (A changed ticket is not one of
        # them: its count of hits changes with it.)
        alone = ('the_fair_reference_agrees_with_the_hit_rate_files',
                 'the_fair_reference_agrees_with_the_track_files_luck',
                 'a_loaded_report_is_of_a_draw_that_is_eligible_held_and_not_pending',
                 'first_target_is_declared', 'counted_from_follows_established',
                 'scoring_names_its_forecast',
                 'scoring_has_two_results', 'method_figures_complete', 'ov1_six_logs_a_line',
                 'ov1_a_weight_for_each_main_number')
        for name, games, words, statement in FAULTS:
            if name in alone:
                database = sound_database(self, games[0])
                database.execute('PRAGMA foreign_keys = OFF')
                database.execute(statement)
                with self.subTest(check=name, fault=words):
                    self.assertEqual(tripped(database, games[0]), [name])


class TheReaderAndTheRunner(unittest.TestCase):

    def test_a_check_file_is_read_into_its_checks_each_with_its_words_and_one_statement(self):
        for game in GAMES:
            checks = checks_of(game)
            self.assertEqual(len(checks), 31)
            self.assertEqual(checks[0].name, 'one_build_row_and_one_game_row', 'the two rows the others read come first')
            for check in checks:
                self.assertTrue(check.words.startswith(db_checks.FIRST_WORDS), check.name)
                self.assertTrue(check.sql.startswith(db_checks.STATEMENT_BEGINNINGS), check.name)
                self.assertEqual(code_of(check.sql).count(';'), 1, f'{check.name}: one statement')
                self.assertTrue(check.sql.endswith(';'), check.name)

    def test_every_column_a_check_returns_begins_chk(self):
        database = sound_database(self, 'OZLOTTO')
        for check in checks_of('OZLOTTO'):
            columns = db_checks.run_check(database, check).columns
            self.assertTrue(all(column.startswith('chk_') for column in columns), f'{check.name}: {columns}')
            self.assertEqual(len(set(columns)), len(columns), check.name)

    def test_a_file_not_in_its_form_is_refused_with_its_line(self):
        good = '-- a header\n\n-- CHECK one\n--   Must return no rows. A row is a fault.\nSELECT 1 AS chk_a\nWHERE 0;\n'
        self.assertEqual(db_checks.read_checks(good),
                         [db_checks.Check('one', 'Must return no rows. A row is a fault.', 'SELECT 1 AS chk_a\nWHERE 0;')])
        self.assertEqual(len(db_checks.read_checks(good.replace('\n', '\r\n'))), 1, 'either line ending')
        for text, words in (
                ('SELECT 1;\n' + good, 'line 1: SQL that belongs to no check'),
                (good + good, 'the check "one" is there twice'),
                (good.replace('Must return no rows. ', ''), 'line 3: the words of the check "one" do not begin'),
                (good.replace('SELECT 1 AS chk_a\nWHERE 0;', 'DELETE FROM t;'), 'does not begin SELECT or WITH'),
                (good.replace('WHERE 0;', 'WHERE 0'), 'line 3: the check "one" has no statement that ends'),
                (good.replace('WHERE 0;', 'WHERE 0') + '-- CHECK two\n', 'the check "one" (line 3) has no statement'),
                (good + '-- CHECK two\n--   Must return no rows.\n', 'line 7: the check "two" has no statement'),
                ('-- only a header\n', 'The file holds no check')):
            with self.subTest(words=words), self.assertRaisesRegex(db_checks.ChecksRefused, re.escape(words)):
                db_checks.read_checks(text)

    def test_a_check_returns_its_first_rows_and_says_whether_there_are_more(self):
        database = sqlite3.connect(':memory:')
        self.addCleanup(database.close)
        database.execute('CREATE TABLE t (a INTEGER) STRICT')
        database.executemany('INSERT INTO t (a) VALUES (?)', [(number,) for number in range(5)])
        check = db_checks.Check('many', 'Must return no rows.', 'SELECT a AS chk_a FROM t ORDER BY a;')
        self.assertEqual(db_checks.run_check(database, check, 3), db_checks.Finding(('chk_a',), ((0,), (1,), (2,)), True))
        self.assertEqual(db_checks.run_check(database, check, 5).more, False)
        none = db_checks.Check('none', 'Must return no rows.', 'SELECT a AS chk_a FROM t WHERE a > 9;')
        self.assertEqual(db_checks.run_check(database, none), db_checks.Finding(('chk_a',), (), False))
        with self.assertRaises(sqlite3.Error):
            db_checks.run_check(database, db_checks.Check('bad', 'Must return no rows.', 'SELECT b FROM t;'))


class TheCheckFilesOwnForm(unittest.TestCase):

    def test_each_check_file_opens_with_the_header_and_the_two_differ_in_it_alone(self):
        bodies = []
        for game in GAMES:
            text = check_text(game)
            self.assertTrue(text.startswith(RULE_LINE + '\n'))
            self.assertEqual(text.count(RULE_LINE + '\n'), 2)
            header = text.split(RULE_LINE + '\n')[1]
            for part in HEADER_PARTS:
                self.assertIn(f'-- {part}\n', header)
            self.assertIn(f'--   {game}. Version {VERSION}, the version of definition_{game}.sql', header)
            self.assertIn(f'check_{game}_v{VERSION:04d}.sql', header)
            bodies.append(text.split(RULE_LINE + '\n')[2])
        self.assertEqual(bodies[0], bodies[1])

    def test_the_projects_sql_practices_hold_in_the_checks(self):
        for game in GAMES:
            code = code_of(check_text(game))
            words = re.findall(r'[A-Za-z_][A-Za-z_0-9]*', code)
            self.assertEqual(sorted({word for word in words if word.upper() in KEYWORDS and word != word.upper()}), [])
            self.assertNotIn('"', code)
            self.assertIsNone(re.search(r'SELECT\s+(\w+\.)?\*', code))

    def test_the_files_of_the_checks_are_in_their_form_and_the_reader_changes_nothing(self):
        paths = ['DB/system/db_checks.py', 'DB/system/check_POWERBALL.sql', 'DB/system/check_OZLOTTO.sql',
                 'tests/test_research_db_checks.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, paths)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in paths:
            data = (REPOSITORY_ROOT / path).read_bytes()
            limit = 140 if path.startswith('tests/') else 120
            long = [number for number, line in enumerate(data.decode('utf-8').split('\r\n'), 1) if len(line) > limit]
            self.assertEqual(long, [], f'{path}: lines longer than {limit} characters')
            self.assertTrue(data.isascii(), path)
        source = (REPOSITORY_ROOT / 'DB/system/db_checks.py').read_bytes().decode('utf-8')
        self.assertFalse('open(' in source or '.write' in source or 'commit' in source,
                         'it opens no file and changes no database')


if __name__ == '__main__':
    unittest.main()
