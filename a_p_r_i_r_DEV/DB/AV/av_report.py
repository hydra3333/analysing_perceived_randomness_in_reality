"""The report of the study AV: one page to open in a browser, and the same in short as text.

What this file is for
    make() reads the finished databases of a run, READ-ONLY, and writes two files in the DB folder, afresh each time:
    AV_REPORT_<KIND>.html, which holds everything of every forecast, so that any combination and draw can be looked at
    step by step; and AV_REPORT_<KIND>.txt, the findings, rules, settings and times in words, with no drawn number in
    it, which can be kept as the evidence of a run. KIND is REAL or INVENTED, and both say everywhere which they are.
    What is said of the one main question follows from the numbers by the rule fixed before any real draw was used:
    verdict(). Every other result stands beside its own luck and raises no claim.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 3.3, 6.1 and 6.2, with the reviewer's
    corrections of 27 December (decision log, entry 1520).

Which of the project's own modules it uses
    av_chance, av_games, av_rules    the exact law of fair draws; the games; the ways, arrows and edge rules
    av_database                      REAL, INVENTED, OFF
    research.windows_text            text_of, line_feeds_only, text_bytes

What uses it
    av_run.py and the tests.
"""
from __future__ import annotations

import base64
import json
import sqlite3
import textwrap
from pathlib import Path

import numpy as np

import av_chance
import av_database
import av_games
import av_rules
from research.windows_text import line_feeds_only, text_bytes, text_of

# The page as it is before a run's facts are in it, and the one place in it that they take.
TEMPLATE = Path(__file__).resolve().parent / 'av_page.txt'
PLACE = '/*THE GAMES*/null'
PAGE_NAME, TEXT_NAME = 'AV_REPORT_{kind}.html', 'AV_REPORT_{kind}.txt'
# The two tests of the main question, one for each game: the smaller chance must be no more than the first mark, and
# only then is the other tried against the second (Holm's rule), so that a false alarm in either of these two tests
# comes at most 1 time in 20.
FIRST_MARK, SECOND_MARK = .025, .05
WIDTH = 118
FOLLOWER_NAMES = {'FOLLOW_HITS': 'FOLLOW THE MOST HITS', 'FOLLOW_POINTS': 'FOLLOW THE MOST POINTS'}
ONE_IN_TWENTY = av_database.ONE_IN_TWENTY


class NotReported(Exception):
    """The report is not made. The words say why."""


def _open(path: Path):
    """A database, opened so that nothing in it can change, its rows read by the names of their columns."""
    database = sqlite3.connect(f'{Path(path).resolve().as_uri()}?mode=ro', uri=True)
    database.row_factory = sqlite3.Row
    return database


def _dicts(database, query: str, *values) -> list:
    """A query's rows, each {column: value}."""
    return [dict(row) for row in database.execute(query, values)]


def facts_of(path: Path) -> dict:
    """What the report says of one game, read from its database: its run, totals beside luck, times, followers, and the
    rest that both the page and the text use."""
    database = _open(path)
    try:
        run = _dicts(database, 'SELECT * FROM run')[0]
        game = av_games.GAMES[run['run_game']]
        targets, followed = game.targets, game.last - game.first_followed + 1
        facts = {
            'run': run, 'database': Path(path).name, 'shown': game.shown, 'numbers': game.numbers,
            'first_target': game.first_target, 'targets': targets, 'followed': followed,
            'parts': _dicts(database, 'SELECT * FROM run_part'),
            'beside': {row['bes_total']: row for row in _dicts(database, 'SELECT * FROM beside_luck')},
            'settings': database.execute('SELECT count(*) FROM combination').fetchone()[0],
            'best': [row['cmb_key'] for row in _dicts(database, 'SELECT cmb_key FROM v_final WHERE place_by_hits = 1')],
            'best_points': [row['cmb_key'] for row in
                            _dicts(database, 'SELECT cmb_key FROM v_final WHERE place_by_points = 1')],
            'lowest': [row['cmb_key'] for row in _dicts(
                database, 'SELECT cmb_key FROM v_final WHERE hits = (SELECT min(hits) FROM v_final)')],
            'lowest_points': [row['cmb_key'] for row in _dicts(
                database, 'SELECT cmb_key FROM v_final WHERE points = (SELECT min(points) FROM v_final)')],
            'no_points_in_luck': database.execute('SELECT avg(luk_lowest_points = 0) FROM luck').fetchone()[0],
            'one': {score: _one_setting(game, score, targets) for score in ('hits', 'points')},
            'above': {score: database.execute(
                f'SELECT count(*) FROM v_final WHERE {score} >= ?',
                (av_chance.law_cutoff(av_chance.fair_law(game, score, targets), ONE_IN_TWENTY)[0],)).fetchone()[0]
                for score in ('hits', 'points')},
            'followers': {rule: _follower(database, game, rule) for rule in FOLLOWER_NAMES},
            'same_combination': database.execute(
                "SELECT count(*) FROM follower_choice a JOIN follower_choice b ON b.fol_target = a.fol_target AND "
                "b.fol_rule = 'FOLLOW_POINTS' WHERE a.fol_rule = 'FOLLOW_HITS' AND a.fol_cmb_id = b.fol_cmb_id"
            ).fetchone()[0],
            'same_seven': database.execute(
                "SELECT count(*) FROM v_follower a JOIN v_follower b ON b.fol_target = a.fol_target AND b.fol_rule = "
                "'FOLLOW_POINTS' WHERE a.fol_rule = 'FOLLOW_HITS' AND a.seven_followed = "
                "b.seven_followed").fetchone()[0],
            'examples': _examples(database),
            'repeats_last': _dicts(database, 'SELECT cmb_arrows, 100.0 * avg(repeats_last) AS in_100 FROM v_forecast '
                                             'JOIN combination USING (cmb_key) GROUP BY cmb_arrows'),
            'worst_alike': _worst_alike(database) if run['run_worst'] != av_database.OFF else None,
            'worst_ties': _dicts(database, 'SELECT wst_rule, 100.0 * avg(wst_was_equal) AS equal_in_100, 100.0 * '
                                           'avg(wst_by_number) AS by_number_in_100 FROM worst GROUP BY wst_rule'),
            'where_most': _where_most(database),
            'centre': _dicts(database, 'SELECT centre_look.* FROM centre_look JOIN layout ON lay_id = clk_lay_id ORDER '
                                       'BY lay_place, clk_direction')}
    except (sqlite3.Error, IndexError, KeyError) as fault:
        raise NotReported(f'{path} cannot be read for the report: {type(fault).__name__}: {fault}') from None
    finally:
        database.close()
    return facts


def _one_setting(game: av_games.Game, score: str, draws: int) -> dict:
    """What luck gives one combination by itself, worked out exactly: {'usual', 'cutoff', 'chance'}: its average, and
    the least total that comes no more than 1 time in 20, with how often it does."""
    law = av_chance.fair_law(game, score, draws)
    cutoff, chance = av_chance.law_cutoff(law, ONE_IN_TWENTY)
    return {'usual': float((law * np.arange(len(law))).sum()), 'cutoff': cutoff, 'chance': chance}


def _follower(database, game: av_games.Game, rule: str) -> dict:
    """What a follower did, in totals: what it earned, by division, how often it changed whom it followed, how its "
    "choice
    was settled, and what the last draw repeated earned over the same draws."""
    draws = game.last - game.first_followed + 1
    totals = _dicts(database, 'SELECT sum(hits_earned) AS hits, sum(points_earned) AS points, count(*) AS draws FROM '
                              'v_follower WHERE fol_rule = ?', rule)[0]
    changes = database.execute('SELECT count(*) FROM (SELECT fol_cmb_id <> lag(fol_cmb_id) OVER (ORDER BY fol_target) '
                               'AS changed FROM follower_choice WHERE fol_rule = ?) WHERE '
                               'changed', (rule,)).fetchone()[0]
    return {**totals, 'changes': changes, 'first': game.first_followed, 'last': game.last,
            'divisions': _dicts(database, 'SELECT division_earned AS division, count(*) AS times FROM v_follower WHERE '
                                          'fol_rule = ? GROUP BY 1 ORDER BY 1 DESC', rule),
            'settled': _dicts(database, 'SELECT settled_by, count(*) AS times FROM v_follower WHERE fol_rule = ? GROUP '
                                        'BY 1 ORDER BY 1', rule),
            'law': {score: _one_setting(game, score, draws) for score in ('hits', 'points')}}


def _examples(database) -> dict:
    """Draws that show how the followers work: 'differ', the first on which they took different combinations and earned
    differently (or only took different ones); 'nothing', the first on which a tie went to the published order and
    nothing was won. Each {'target', 'FOLLOW_HITS': its row, 'FOLLOW_POINTS': its row}, or None if there is none."""
    def both(target):
        """Both followers' rows for one draw."""
        return target and {'target': target, **{row['fol_rule']: row for row in _dicts(
            database, 'SELECT * FROM v_follower WHERE fol_target = ?', target)}}
    differ = database.execute(
        "SELECT a.fol_target FROM v_follower a JOIN v_follower b ON b.fol_target = a.fol_target AND b.fol_rule = "
        "'FOLLOW_POINTS' WHERE a.fol_rule = 'FOLLOW_HITS' AND a.followed <> b.followed ORDER BY a.hits_earned = "
        "b.hits_earned, a.fol_target LIMIT 1").fetchone()
    nothing = database.execute("SELECT fol_target FROM v_follower WHERE settled_by = 'THE PUBLISHED ORDER' AND "
                               'points_earned = 0 ORDER BY fol_target LIMIT 1').fetchone()
    return {'differ': both(differ and differ[0]), 'nothing': both(nothing and nothing[0])}


def _worst_alike(database) -> float:
    """How many of their seven numbers the two WORST sevens share, on average."""
    return database.execute(
        "SELECT avg((SELECT count(*) FROM (VALUES (1), (4), (7), (10), (13), (16), (19)) p WHERE instr(d.wst_seven, "
        "substr(c.wst_seven, p.column1, 2)) > 0)) FROM worst c JOIN worst d ON d.wst_cmb_id = c.wst_cmb_id AND "
        "d.wst_target = c.wst_target AND d.wst_rule = 'DENSITY' WHERE c.wst_rule = 'COST'").fetchone()[0]


def _where_most(database) -> list:
    """The combination drawn most, and the one drawn least, to corners (ends, in a line): how the calculation itself "
    "leans
    by the average of the invented histories, and what this history gave."""
    order = 'SELECT * FROM v_where WHERE kind = \'CORNER\' ORDER BY luck_share_of_fair {}, cmb_key LIMIT 1'
    return [_dicts(database, order.format(way))[0] for way in ('DESC', 'ASC')]


def chance_words(chance: float) -> str:
    """A chance as a reader takes it: 0.0412 is '4.1 in 100', 0.0009 is '0.9 in 1,000'."""
    return f'{100 * chance:.1f} in 100' if chance >= .01 else f'{1000 * chance:.1f} in 1,000'


def verdict(chances: dict) -> tuple:
    """What the one main question comes to, by the rule fixed beforehand.

    chances: {game shown: its chance}, of one game or of both. Returns (words, {game shown: 'STANDS OUT', 'NOT BEYOND
    LUCK' or 'PENDING'}). With both games the smaller chance is held to FIRST_MARK, and only if it passes the other to
    SECOND_MARK; a failure there leaves the first as it is. With one, nothing can be said yet.
    """
    if len(chances) < 2:
        game, chance = next(iter(chances.items()))
        return (f'PENDING. The rule was fixed for the two games together, and only {game} has been run here. By itself '
                f'its chance is {chance_words(chance)}.', {game: 'PENDING'})
    (first, small), (second, large) = sorted(chances.items(), key=lambda item: item[1])
    if small > FIRST_MARK:
        return ('NOT BEYOND LUCK, in either game. This search did not stand out in this many draws, and no more than '
                'that is said: weak movement of the kinds tried on invented draws was often missed.',
                {first: 'NOT BEYOND LUCK', second: 'NOT BEYOND LUCK'})
    if large > SECOND_MARK:
        return (f'{first.upper()} STANDS OUT; {second} does not. A result this good comes by luck in fewer than 1 '
                f'history in 40.', {first: 'STANDS OUT', second: 'NOT BEYOND LUCK'})
    return ('BOTH GAMES STAND OUT, beyond what the rule allows for luck.', {first: 'STANDS OUT', second: 'STANDS OUT'})


# What the two tests protect, said beside the verdict every time.
WHAT_IT_MEANS = (
    'What this protects: a false alarm in either of these two tests comes at most 1 time in 20. It does not cover the '
    'movies watched before, other studies, the choice of this idea, or anything looked at afterwards. These draws had '
    'been seen already, so this compares known draws with a model of chance and is not a fresh trial. "Chance" means: '
    'every draw independent; seven different numbers in a random order; Oz Lotto\'s supplementaries from the rest. If '
    'a result stands out, an oddity in the order published or in how often some numbers came could be the reason, and '
    'not movement. The next step would then be the same search on the real draws in shuffled orders, with a go-ahead '
    'of its own: it tests whether the draws are compatible with any order being as good as another, and cannot say '
    'what the cause is.')


def beside_words(row: dict, what: str) -> str:
    """One total beside luck, in a sentence: what it is, luck's usual, the value luck reaches 1 time in 20, the "
    "count."""
    low = row['bes_side'] == 'LOW'
    reach = 'or fewer' if low else 'or more'
    rare = (f'{row["bes_cutoff"]:,} {reach} comes no more than 1 time in 20' if row['bes_cutoff'] is not None else
            f'there is no value so {"low" if low else "high"} that luck reaches it only 1 time in 20')
    return (f'{what}: {row["bes_value"]:,}. Luck: usually {row["bes_usual"]:,.0f}; {rare}. {row["bes_as_extreme"]:,} '
            f'of {row["bes_histories"]:,} invented histories gave {row["bes_value"]:,} {reach}: a chance of (1 + '
            f'{row["bes_as_extreme"]:,}) / {row["bes_histories"] + 1:,}, {chance_words(row["bes_chance"])}, give or '
            f'take {100 * row["bes_uncertainty"]:.1f}. ' + ('OUT OF THE ORDINARY, by '
            'itself.' if row['bes_chance'] <= ONE_IN_TWENTY
                                                       else 'Ordinary.'))


def follower_rule(rule: str) -> str:
    """A follower's rule, for a reader who has read nothing else."""
    own, other = ('main hits', 'prize points') if rule == 'FOLLOW_HITS' else ('prize points', 'main hits')
    return (f'Before each draw it compared all the combinations of this game, using only the earlier draws. It took '
            f'the one with the most {own} so far. If several were level, the one of those with the most {other}; if '
            f'still level, the first in the published order. It earned only what that one got on this ONE draw, and '
            f'never anyone\'s past. Then it chose again.')


def example_words(example: dict, shown: str) -> list:
    """One draw told in words: whom each follower took, why, and what it earned."""
    lines = [f'{shown}, draw {example["target"]}. Both had seen every draw up to {example["target"] - 1}, and no later '
        f'one.']
    why = {'LED ALONE': 'it led alone', 'THE OTHER SCORE': 'several were level, and it had the most of the other score',
           'THE PUBLISHED ORDER': 'several were level on both scores, and it is the first of them in the published '
           'order'}
    for rule in FOLLOWER_NAMES:
        row = example[rule]
        prize = f'Division {row["division_earned"]}' if row['division_earned'] else 'no prize'
        lines.append(f'{FOLLOWER_NAMES[rule]} took {row["followed"]}, which had {row["its_hits_before"]:,} hits and '
                     f'{row["its_points_before"]:,} points by then: {why[row["settled_by"]]}. On this draw it earned '
                     f'{_many(row["hits_earned"], "hit")} and {_many(row["points_earned"], "point")} ({prize}).')
    return lines


def _many(count: int, word: str) -> str:
    """A count and its word: '1 hit', '2 hits'."""
    return f'{count:,} {word}{"" if count == 1 else "s"}'


def _wrap(line: str, first: str = '', after: str | None = None) -> list:
    """A line of the text report, broken at WIDTH."""
    return textwrap.wrap(line, WIDTH, initial_indent=first, subsequent_indent=first if after is None else after,
                         break_long_words=False, break_on_hyphens=False)


def text_of_report(games: list) -> str:
    """The report in short. games: facts_of each. It holds no drawn number, so that it can be kept as evidence."""
    kind, out = games[0]['run']['run_kind'], []

    def say(line: str = '', first: str = '', after: str | None = None) -> None:
        """Add a line, broken where it is too long; an empty one is an empty line."""
        out.extend(_wrap(line, first, after) if line else [''])

    def head(words: str) -> None:
        """A heading."""
        out.extend(['', words, '-' * len(words)])
    out += ['AVERAGE VECTORS IN THE MOVIES: THE REPORT IN SHORT', '=' * 50]
    say('INVENTED DRAWS: PURE CHANCE. This shows how the report looks. It says nothing about any lottery.'
        if kind == av_database.INVENTED else 'REAL DRAWS. Everything here is a comparison of known draws with chance.')
    head('1. THE ONE MAIN QUESTION')
    say('Did the best of all combinations get more hits than luck gives the best of as many?')
    words, _ = verdict({game['shown']: game['beside']['best_hits']['bes_chance'] for game in games})
    say(words)
    for game in games:
        say(f'{game["shown"]}: ' + beside_words(game['beside']['best_hits'], f'the best of {game["settings"]} '
                                                f'combinations, over {game["targets"]} draws, got this many '
                                                f'hits'), '- ', '  ')
        say(f'Best: {", ".join(game["best"])}.', '  ')
    say(WHAT_IT_MEANS)
    head('2. EVERYTHING ELSE IS SECOND, AND RAISES NO CLAIM')
    for game in games:
        others = [row for row in game['beside'].values() if not row['bes_is_main']]
        odd = sum(row['bes_chance'] <= ONE_IN_TWENTY for row in others)
        say(f'{game["shown"]}: {len(others)} results of this kind are laid beside luck, here and below. By luck alone '
            f'about 1 in 20 of them would be "out of the ordinary, by itself", though they are not independent of one '
            f'another; here {odd} {"is" if odd == 1 else "are"}.', '- ', '  ')
    for game in games:
        beside, assumed = game['beside'], ' (Powerball assumed won)' if game['run']['run_powerball_assumed'] else ''
        out.append('')
        say(game['shown'].upper())
        say(beside_words(beside['best_points'], f'The most points of any combination{assumed}'), '- ', '  ')
        say(f'By itself, one combination usually gets {game["one"]["hits"]["usual"]:.0f} hits, and '
            f'{game["one"]["hits"]["cutoff"]} or more {chance_words(game["one"]["hits"]["chance"])}. So luck alone '
            f'would put about {game["settings"] * game["one"]["hits"]["chance"]:.0f} of the {game["settings"]} there; '
            f'here {game["above"]["hits"]} are. By points: {game["one"]["points"]["cutoff"]} or more, about '
            f'{game["settings"] * game["one"]["points"]["chance"]:.0f} by luck, {game["above"]["points"]} '
            f'here.', '- ', '  ')
        say(beside_words(beside['last_hits'], 'LAST, the draw before simply repeated, hits'), '- ', '  ')
        say(beside_words(beside['lowest_hits'], 'LOWEST, the fewest hits of any combination')
            + f' {_some(game["lowest"])}.', '- ', '  ')
        say(beside_words(beside['lowest_points'], f'LOWEST, the fewest points{assumed}')
            + f' {_some(game["lowest_points"])}. '
            + f'In {100 * game["no_points_in_luck"]:.0f} of 100 invented histories some combination ends with no '
              f'points at all.', '- ', '  ')
    head('3. WHAT IF I HAD FOLLOWED THE LEADER? Two make-believe followers, apart from the experiment')
    for game in games:
        beside, assumed = game['beside'], ' (Powerball assumed won)' if game['run']['run_powerball_assumed'] else ''
        for rule, name in FOLLOWER_NAMES.items():
            found = game['followers'][rule]
            out.append('')
            say(f'{game["shown"].upper()}: {name}')
            say(follower_rule(rule), '  ')
            say(f'The first 50 forecasts were only scored, so that there was a record to go by. It followed from draw '
                f'{found["first"]} to {found["last"]}: {found["draws"]} draws.', '  ')
            say(beside_words(beside[f'{rule.lower()}_hits'], 'Hits earned'), '  ')
            say(f'The last draw repeated instead, on the same draws: {beside["last_followed_hits"]["bes_value"]:,} '
                f'hits, {beside["last_followed_points"]["bes_value"]:,} points.', '  ')
            say(beside_words(beside[f'{rule.lower()}_points'], f'Points earned{assumed}'), '  ')
            say(f'Worked out exactly, with no simulation, luck gives {found["law"]["hits"]["cutoff"]} hits or more '
                f'{chance_words(found["law"]["hits"]["chance"])}, and {found["law"]["points"]["cutoff"]} points or '
                f'more {chance_words(found["law"]["points"]["chance"])}.', '  ')
            say('What it won: ' + '; '.join(f'Division {row["division"]}, '
                f'{_many(row["times"], "time")}' if row['division'] else
                                            f'no prize, {_many(row["times"], "time")}' for row in found['divisions'])
                + '. Points are not money.', '  ')
            say('How its choice was settled: ' + '; '.join(f'{row["settled_by"].lower()}, {_many(row["times"], "time")}'
                                                           for row in found['settled'])
                + f'. It changed whom it followed {_many(found["changes"], "time")}.', '  ')
        out.append('')
        say(f'{game["shown"]}: the two took the same COMBINATION on {game["same_combination"]} of {game["followed"]} '
            f'draws, and held the same SEVEN NUMBERS on {game["same_seven"]}.', '  ')
        for words, example in (('A draw on which they chose differently.', game['examples']['differ']),
                               ('A draw on which a tie went to the published order, and nothing was won.',
                                game['examples']['nothing'])):
            if example:
                say(words, '  ')
                for line in example_words(example, game['shown']):
                    say(line, '    ', '      ')
        if game['run']['run_game'] == av_games.OZLOTTO:
            say('In Oz Lotto, past supplementaries count in the points, so they can change whom a follower follows. '
                'They never change what any combination forecasts.', '  ')
    head('4. WHERE THE FORECASTS FELL (the start of the study AV-EDGE)')
    say('1.00 is a fair share for a kind of box. The first figure is this history; the second is the average of the '
        'invented ones, which is what the calculation itself does. In fair draws no box is better than another.')
    for game in games:
        for row, words in zip(game['where_most'], ('drawn most to corners', 'drawn least to corners')):
            say(f'{game["shown"]}, the combination {words}: {row["cmb_key"]}: corners {row["share_of_fair"]:.2f}; '
                f'{row["luck_share_of_fair"]:.2f}.', '- ', '  ')
    head('5. WORST: the seven numbers each combination would choose last')
    if games[0]['worst_alike'] is None:
        say('Not made in this run (--worst off).')
    else:
        say('TOP is the forecast. After those seven, every other number is ranked by one of two rules, and the last '
            'seven are WORST. By cost: how much longer the least total distance would be if one of the seven had to go '
            'to that box, equal costs settled by density. By density: how little that box is crowded by the seven '
            'goals. Luck here is the first 999 invented histories. It describes, and raises no claim.')
        for game in games:
            say(f'{game["shown"]}: the two rules share {game["worst_alike"]:.1f} of their 7 numbers, partly because '
                f'the first settles its ties by the second. ' + ' '.join(
                    f'By {row["wst_rule"].lower()}, the last place was equal with the next in '
                    f'{row["equal_in_100"]:.0f} '
                    f'of 100, and the higher number had to decide in {row["by_number_in_100"]:.0f}.'
                    for row in game['worst_ties']), '- ', '  ')
            for rule in ('cost', 'density'):
                for end, what in (('low', 'fewest'), ('high', 'most')):
                    say(beside_words(game['beside'][f'worst_{rule}_hits_{end}'],
                                     f'{game["shown"]}, WORST by {rule}, the {what} hits of any '
                                     f'combination'), '- ', '  ')
    head('6. DOES ONE MOVEMENT OF THE CENTRE AGREE WITH THE NEXT? A description, not a test')
    say('Under chance the figure is near -0.50, because a centre that went far one way comes back; movements that '
        'carried on would bring it nearer nought, or above. Beside it, what 95 of 100 shuffled orders of the same '
        'draws give.')
    for game in games:
        outside = [row for row in game['centre'] if row['clk_figure'] is not None
                   and not row['clk_shuffled_low'] < row['clk_figure'] < row['clk_shuffled_high']]
        say(f'{game["shown"]}: {len(outside)} of {len(game["centre"])} figures lie outside; about 1 in 20 would by '
            f'luck, and they are not independent of one another.' + ''.join(
                f' {row["clk_lay_id"]} {row["clk_direction"].lower()}: {row["clk_figure"]:.2f} '
                f'({row["clk_shuffled_low"]:.2f} '
                f'to {row["clk_shuffled_high"]:.2f}).' for row in outside), '- ', '  ')
    head('7. HOW TO LOOK FURTHER')
    say('Every table, view and column is explained in the table dictionary of each database. For example:')
    out += ['  DB_QUERY.bat ' + games[0]['database'] + ' my_query.sql', '  with, in my_query.sql, one of:',
            '    SELECT dic_object, dic_means FROM dictionary WHERE dic_column = \'\';',
            '    SELECT * FROM v_final ORDER BY place_by_hits LIMIT 10;',
            '    SELECT * FROM v_landing WHERE cmb_key = \'7x5_DIST_X3_COMES_BACK\' AND lnd_target = 1500;'
            if games[0]['numbers'] == 35 else
            '    SELECT * FROM v_landing WHERE cmb_key = \'7x7_DIST_X3_COMES_BACK\' AND lnd_target = 1600;',
            f'    SELECT * FROM v_follower WHERE fol_target = {games[0]["followers"]["FOLLOW_HITS"]["first"]};']
    head('8. WHAT WAS RUN')
    for game in games:
        run = game['run']
        say(f'{game["shown"]}: draws {run["run_first_draw"]} to {run["run_last_draw"]}, forecasts from draw '
            f'{run["run_first_target"]}, from {run["run_source"]}.', '- ', '  ')
        say(f'Fingerprint of the draws: {run["run_draws_sha256"]}', '  ')
        say(f'Fingerprint of the chance file: {run["run_chance_sha256"]}', '  ')
        say(f'Rules {run["run_rules"]}; WORST shown first: {run["run_worst"]}; {run["run_python"]}.', '  ')
        say(f'Database: {game["database"]}', '  ')
        say('Times on this PC: ' + '; '.join(f'{part["prt_name"]} {part["prt_seconds"]:.1f} '
            f's' for part in game['parts'])
            + '.', '  ')
    return '\n'.join(out) + '\n'


def _some(keys: list) -> str:
    """Which combinations are level at a place, not more than three of them by name."""
    return ', '.join(keys[:3]) + (f' and {len(keys) - 3} more level with them' if len(keys) > 3 else '')


def _packed(numbers) -> str:
    """Whole numbers below 256 as a page can hold them: one byte each, in base 64."""
    return base64.b64encode(np.asarray(numbers, dtype=np.uint8).tobytes()).decode('ascii')


def page_facts(path: Path, facts: dict) -> dict:
    """What the page is given of one game: facts_of's, and every forecast's boxes, the paths, the followers' choices and
    where forecasts fell, small enough to hold."""
    game = av_games.GAMES[facts['run']['run_game']]
    database = _open(path)
    try:
        landing = np.array(database.execute('SELECT ifnull(lnd_wanted, 0), lnd_given FROM landing ORDER BY lnd_cmb_id, '
                                            'lnd_target, lnd_number').fetchall(), dtype=np.uint8)
        links = np.array(database.execute(
            'SELECT lnk_companion, lnk_had_equal FROM link JOIN layout ON lay_id = lnk_lay_id ORDER BY lay_place, CASE '
            "lnk_pairing WHEN 'DIST' THEN 0 WHEN 'SQUARES' THEN 1 WHEN 'DRAWN' THEN 2 ELSE 3 END, lnk_drw_number, "
            'lnk_number').fetchall(), dtype=np.uint8)
        worst = {rule: _packed([[int(number) for number in seven.split()] for seven, in database.execute(
            'SELECT wst_seven FROM worst WHERE wst_rule = ? ORDER BY wst_cmb_id, wst_target', (rule,))])
            for rule in ((av_rules.BY_COST, av_rules.BY_DENSITY) if facts['worst_alike'] is not None else ())}
        draws = [[draw, *map(int, seven.split())] for draw, seven in database.execute(
            "SELECT dwn_drw_number, group_concat(dwn_number, ' ' ORDER BY dwn_order) FROM drawn GROUP BY 1 ORDER BY 1")]
        more = {}
        for draw, number in database.execute('SELECT * FROM scoring_only ORDER BY 1, 2'):
            more.setdefault(draw, []).append(number)
        where = [list(row) for row in database.execute(
            'SELECT plc_cmb_id, plc_stage, plc_place, plc_boxes, plc_times, round(plc_usual, 2), round(plc_spread, 3) '
            'FROM '
            "place WHERE plc_cmb_id >= 0 AND (plc_stage = 'RAW' OR plc_place IN ('INSIDE', 'EDGE', 'CORNER', 'END', "
            "'BESIDE_EMPTY', 'EMPTY')) ORDER BY 1, 2, 3")]
        choices = {rule: [list(row) for row in database.execute(
            'SELECT fol_cmb_id, fol_level_first, fol_level_second FROM follower_choice WHERE fol_rule = ? ORDER BY '
            'fol_target', (rule,))] for rule in FOLLOWER_NAMES}
        layouts = [list(row) for row in database.execute('SELECT lay_id, lay_rows, lay_cols FROM layout ORDER BY '
            'lay_place')]
        luck = {name: np.unique(np.array(database.execute(f'SELECT luk_{name} FROM luck').fetchall()).ravel(),
                                return_counts=True) for name in ('best_hits', 'best_points')}
    finally:
        database.close()
    return {**facts, 'draws': draws, 'supplementaries': [more.get(draw[0], []) for draw in draws],
            'layouts': layouts, 'ways': list(av_rules.WAYS), 'edges': list(av_rules.EDGES),
            'wanted': _packed(landing[:, 0]), 'given': _packed(landing[:, 1]), 'companion': _packed(links[:, 0]),
            'had_equal': _packed(links[:, 1]), 'worst': worst, 'where': where, 'choices': choices,
            'division_table': game.division_table().tolist(), 'points_table': game.points_table().tolist(),
            'luck': {name: [values.tolist(), times.tolist()] for name, (values, times) in luck.items()},
            'words': {'beside': {name: beside_words(row, '').removeprefix(': ') for name,
                row in facts['beside'].items()},
                      'rules': {rule: follower_rule(rule) for rule in FOLLOWER_NAMES},
                      'examples': {name: example_words(example, facts['shown']) for name, example in
                                   facts['examples'].items() if example}}}


def make(paths: list, folder: Path, kind: str) -> tuple:
    """Make the page and the text from a run's databases. Returns their two paths. Refuses (NotReported) a database that
    cannot be read, or a template without its place; what lay under those names before is replaced only by whole files.

    paths: the databases of the run, one or both games.  folder: the DB folder.  kind: REAL or INVENTED.
    """
    games = [facts_of(path) for path in paths]
    template = line_feeds_only(text_of(TEMPLATE.read_bytes(), str(TEMPLATE)))
    if template.count(PLACE) != 1:
        raise NotReported(f'{TEMPLATE} does not have the one place the facts go in. Install a release that carries DB '
                          f'again (in DEV: take it from Git)')
    words, each = verdict({game['shown']: game['beside']['best_hits']['bes_chance'] for game in games})
    held = {'kind': kind, 'verdict': words, 'each': each, 'means': WHAT_IT_MEANS,
            'games': [page_facts(path, facts) for path, facts in zip(paths, games)]}
    page = template.replace(PLACE, json.dumps(held, separators=(',', ':')).replace('</', '<\\/'))
    made = []
    for name, text in ((PAGE_NAME, page), (TEXT_NAME, text_of_report(games))):
        path = Path(folder) / name.format(kind=kind)
        working = path.with_name(path.name + '.writing')
        working.write_bytes(text_bytes(text))
        working.replace(path)
        made.append(path)
    return tuple(made)
