"""The report of the study AV: one page to open in a browser, and the same in short as text.

What this file is for
    make() reads the finished databases of a run, READ-ONLY, and writes two files in the DB folder: a page, which holds
    everything of every forecast, so that any combination and draw can be looked at step by step; and a text, the
    findings, rules, settings and times in words and the final rankings, which can be kept as the evidence of a run.
    Both say everywhere whether the draws are REAL or INVENTED. AV_REPORT_INVENTED.html and .txt are made afresh each
    time. A real run's have its last draws and its last database's stamp in their names, for example
    AV_REPORT_REAL_POWERBALL_d1597_OZLOTTO_d1714_20261228_090000000.html, so a new run gets a name of its own. Only a
    report made again from the very same databases would have the same one.
    What is said of the one main question follows from the numbers by the rule fixed before any real draw was used:
    verdict(), with both games' counts, chances, limits and outcomes beside it. Every other result stands beside its own
    luck and raises no claim, and every one that is counted is listed.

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
import hashlib
import json
import sqlite3
import textwrap
from collections import Counter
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
PAGE_NAME, TEXT_NAME = 'AV_REPORT_{name}.html', 'AV_REPORT_{name}.txt'
# The two tests of the main question, one for each game: the smaller chance must be at most the first limit, and only
# then is the other tried against the second (Holm's rule), so that a false alarm in either of these two tests comes at
# most 1 time in 20.
FIRST_LIMIT, SECOND_LIMIT = .025, .05
STANDS_OUT, MISSES = 'STANDS OUT', 'MISSES'
# How the answer begins: the limits are the first real run's, and hold for no other.
AGAINST = 'Against the first run\'s limits:'
NOT_TESTED, PENDING = 'NOT TESTED under this rule', 'PENDING: both games are needed'
# How sure a bound is, where none or all of the invented histories did as well: 95 in 100.
SURE = .95
WIDTH = 118
FOLLOWER_NAMES = {'FOLLOW_HITS': 'FOLLOW THE MOST HITS', 'FOLLOW_POINTS': 'FOLLOW THE MOST POINTS'}
# What each total laid beside luck is called in the list of them; WORST's by the rule, the end and the score.
TOTAL_NAMES = {
    'best_hits': 'BEST: the most hits', 'best_points': 'BEST: the most points',
    'lowest_hits': 'LOWEST: the fewest hits', 'lowest_points': 'LOWEST: the fewest points',
    'follow_hits_hits': 'FOLLOW THE MOST HITS: hits', 'follow_hits_points': 'FOLLOW THE MOST HITS: points',
    'follow_points_hits': 'FOLLOW THE MOST POINTS: hits', 'follow_points_points': 'FOLLOW THE MOST POINTS: points',
    'last_hits': 'LAST: hits', 'last_points': 'LAST: points',
    'last_followed_hits': "LAST, on the followers' draws: hits",
    'last_followed_points': "LAST, on the followers' draws: points",
    **{f'worst_{rule}_{score}_{end}': f'WORST by {rule}: the {word} {score}' for rule in ('cost', 'density')
       for score in ('hits', 'points') for end, word in (('low', 'fewest'), ('high', 'most'))}}
ONE_IN_TWENTY = av_database.ONE_IN_TWENTY
# What a report holds. It goes up by one when a report gains something that an earlier one of the same draws lacks, so
# that Run_Research.bat makes it again: 1, until 28 December 2026; 2, with every seven for the next draw; 3, with the
# divisions in the final rankings.
REPORT_FORM = 3
# The final rankings: how many entries are shown; what each selection is called, in the order that settles last ties.
RANKED = 100
SELECTIONS = {av_database.TOP: 'TOP', av_rules.BY_COST: 'WORST by cost', av_rules.BY_DENSITY: 'WORST by density'}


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
        game = av_games.GAMES[run['run_game']].through(run['run_last_draw'])
        targets, followed = game.targets, game.last - game.first_followed + 1
        facts = {
            'run': run, 'database': Path(path).name, 'shown': game.shown, 'numbers': game.numbers,
            'first_target': game.first_target, 'targets': targets, 'followed': followed,
            'parts': sorted(_dicts(database, 'SELECT * FROM run_part'),
                            key=lambda part: av_database.PARTS.index(part['prt_name'])),
            'beside': {row['bes_total']: row for row in _dicts(database, 'SELECT * FROM beside_luck')},
            'settings': database.execute('SELECT count(*) FROM combination').fetchone()[0],
            'best': [row['cmb_key'] for row in _dicts(database, 'SELECT cmb_key FROM v_final WHERE place_by_hits = 1')],
            'best_points': [row['cmb_key'] for row in
                            _dicts(database, 'SELECT cmb_key FROM v_final WHERE place_by_points = 1')],
            'lowest': [row['cmb_key'] for row in _dicts(
                database, 'SELECT cmb_key FROM v_final WHERE hits = (SELECT min(hits) FROM v_final)')],
            'lowest_points': [row['cmb_key'] for row in _dicts(
                database, 'SELECT cmb_key FROM v_final WHERE points = (SELECT min(points) FROM v_final)')],
            'no_points_in_luck': database.execute(
                "SELECT total(luk_times) FILTER (WHERE luk_value = 0) / total(luk_times) FROM luck WHERE luk_total = "
                "'lowest_points'").fetchone()[0],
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
            'examples': _examples(database), 'rules': _worst_rules(run['run_worst']),
            'repeats_last': _dicts(database, 'SELECT cmb_arrows, 100.0 * avg(repeats_last) AS in_100 FROM v_forecast '
                                             'JOIN combination USING (cmb_key) GROUP BY cmb_arrows'),
            'worst_alike': _worst_alike(database) if run['run_worst'] != av_database.OFF else None,
            'worst_ties': _dicts(database, 'SELECT wst_rule, 100.0 * avg(wst_was_equal) AS equal_in_100, 100.0 * '
                                           'avg(wst_by_number) AS by_number_in_100 FROM worst GROUP BY wst_rule'),
            'where_most': _where_most(database), 'final': _final_rankings(database),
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
    """What a follower did, in totals: what it earned, by division, how often it changed whom it followed, how its
    choice was settled, and what the last draw repeated earned over the same draws."""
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


def _worst_rules(shown_first: str) -> list:
    """The rules of WORST that were made, the one asked for first coming first."""
    rules = [av_rules.BY_COST, av_rules.BY_DENSITY]
    return [] if shown_first == av_database.OFF else sorted(rules, key=lambda rule: rule != shown_first)


def _worst_alike(database) -> float:
    """How many of their seven numbers the two WORST sevens share, on average."""
    return database.execute(
        "SELECT avg((SELECT count(*) FROM (VALUES (1), (4), (7), (10), (13), (16), (19)) p WHERE instr(d.wst_seven, "
        "substr(c.wst_seven, p.column1, 2)) > 0)) FROM worst c JOIN worst d ON d.wst_cmb_id = c.wst_cmb_id AND "
        "d.wst_target = c.wst_target AND d.wst_rule = 'DENSITY' WHERE c.wst_rule = 'COST'").fetchone()[0]


def _final_rankings(database) -> dict:
    """Every TOP and WORST ranked together at the end: {score: {'rows': the first RANKED entries, 'left_out': how many
    more are level with the last of them}, 'entries': how many there are, 'averages': [a row for each selection]}."""
    order = ' '.join(SELECTIONS)
    found = {'entries': 0, 'averages': _dicts(database, 'SELECT selection, avg(points) AS points, avg(hits) AS hits '
                                              'FROM v_ranking GROUP BY selection ORDER BY instr(?, selection)', order)}
    for score, other in (('points', 'hits'), ('hits', 'points')):
        rows = _dicts(database, f'SELECT place_by_{score} AS place, * FROM v_ranking ORDER BY {score} DESC, {other} '
                                f'DESC, cmb_id, instr(?, selection)', order)
        shown = rows[:RANKED]
        found |= {'entries': len(rows), score: {
            'rows': shown, 'left_out': sum(row[score] == shown[-1][score] for row in rows[RANKED:])}}
    return found


def _where_most(database) -> list:
    """The combination drawn most, and the one drawn least, to corners (ends, in a line): how the calculation itself
    leans by the average of the invented histories, and what this history gave."""
    order = 'SELECT * FROM v_where WHERE kind = \'CORNER\' ORDER BY luck_share_of_fair {}, cmb_key LIMIT 1'
    return [_dicts(database, order.format(way))[0] for way in ('DESC', 'ASC')]


def in_100(share: float) -> str:
    """A share as a reader takes it, always in the one unit: 0.0412 is '4.12 in 100', 0.0001 is '0.01 in 100'. Exact
    for a chance counted from 9,999 histories."""
    return f'{100 * share:.2f} in 100'


def verdict(chances: dict) -> tuple:
    """What the one main question comes to, by the rule fixed beforehand.

    chances: {game shown: its chance}, of one game or of both. Returns (words, [(game shown, the limit its chance is
    held to, or None; what comes of it), ...]), in the order they are tried. With both games the smaller chance is held
    to FIRST_LIMIT, and only if it passes is the other held to SECOND_LIMIT; a miss there leaves the first as it is.
    With one, nothing can be said yet.
    """
    if len(chances) < 2:
        game, chance = next(iter(chances.items()))
        return (f'PENDING. The rule was fixed for the two games together, and only {game} has been run here.',
                [(game, None, PENDING)])
    (first, small), (second, large) = sorted(chances.items(), key=lambda item: item[1])
    if small > FIRST_LIMIT:
        return (f'{AGAINST} NOT BEYOND LUCK, in either game. This search did not stand out in this many draws, and no '
                'more than that is said: weak movement of the kinds tried on invented draws was often missed.',
                [(first, FIRST_LIMIT, MISSES), (second, None, NOT_TESTED)])
    if large > SECOND_LIMIT:
        return (f'{AGAINST} {first.upper()} STANDS OUT; {second} does not. A result as good as {first}\'s comes by '
                f'luck in at most 1 history in 40.', [(first, FIRST_LIMIT, STANDS_OUT), (second, SECOND_LIMIT, MISSES)])
    return (f'{AGAINST} BOTH GAMES STAND OUT, beyond what the rule allows for luck.',
            [(first, FIRST_LIMIT, STANDS_OUT), (second, SECOND_LIMIT, STANDS_OUT)])


def decision(games: list) -> tuple:
    """verdict() on the games of a report: (words, rows), each row what a reader needs to work the outcome out again:
    [game, most hits, how many invented histories got as many or more, of how many, chance, limit, outcome]."""
    beside = {game['shown']: game['beside']['best_hits'] for game in games}
    words, outcomes = verdict({shown: row['bes_chance'] for shown, row in beside.items()})
    rows = [[shown, f'{beside[shown]["bes_value"]:,}', f'{beside[shown]["bes_as_extreme"]:,}',
             f'{beside[shown]["bes_histories"]:,}', f'{beside[shown]["bes_chance"]:.4f}',
             '-' if limit is None else f'at most {limit:.4f}', outcome] for shown, limit, outcome in outcomes]
    return words, rows


DECISION_HEAD = ['game', 'most hits', 'as many or more', 'of invented', 'chance', 'first run\'s limit', 'outcome']
HOW_DECIDED = (
    'The chance is (1 + as many or more) / (1 + all the invented histories). The smaller of the two is tried first, '
    'against 0.0250. Only if it is at most that is the other tried, against 0.0500. A value that comes "1 time in 20" '
    'for one game by itself, as below, is not yet a pass.')
# What the two tests protect, said beside the verdict every time.
WHAT_IT_MEANS = (
    'What this protects, in the first run of both games and in no other: these two tests were fixed beforehand, and '
    'if the draws are fair a false alarm in either comes at most 1 time in 20. It does not cover the movies watched '
    'before, other studies, the choice of this idea, or anything looked at afterwards. These draws had been seen '
    'already, so this compares known draws with a model of chance and is not a fresh trial. "Fair" means: every draw '
    'independent; seven different numbers in a random order; Oz Lotto\'s supplementaries from the rest. A miss leaves '
    'weak effects open. If a result stands out, that does not show movement, a use in forecasting, or a profit: an '
    'oddity in the order published or in how often some numbers came could be the reason. The next step would then be '
    'the same search on the real draws in shuffled orders, with a go-ahead of its own: it tests whether the draws are '
    'compatible with any order being as good as another, and cannot say what the cause is.')
FIRST_AND_LATER = (
    'Only the FIRST run of both games on real draws answers the question. In a later run these limits are no test, '
    'and what is said here only describes: nearly all its draws are the same ones, and each further look is another '
    'chance to be fooled by luck. This report cannot know which run it is; the draws it used are given under "What '
    'was run".')
GIVE_OR_TAKE = (
    '"Give or take" is the simulation\'s standard error: the invented histories are a sample, and as many others would '
    'move the figure by about that much.')


def beside_words(row: dict, what: str) -> str:
    """One total beside luck, in a sentence: what it is, luck's usual, the value luck reaches 1 time in 20, the count
    and the chance. The main question's is not called ordinary or not: that is for the two games together."""
    low, extreme, histories = row['bes_side'] == 'LOW', row['bes_as_extreme'], row['bes_histories']
    reach = 'or fewer' if low else 'or more'
    rare = (f'{row["bes_cutoff"]:,} {reach} comes at most 1 time in 20' if row['bes_cutoff'] is not None else
            f'there is no value so {"low" if low else "high"} that luck reaches it only 1 time in 20')
    if extreme in (0, histories):       # a standard error of nought would claim to be certain
        bound = (1 - SURE) ** (1 / histories)
        sure = (f'luck\'s own chance is below {in_100(1 - bound)}' if extreme == 0 else
                f'luck\'s own chance is above {in_100(bound)}') + f', said with {100 * SURE:.0f} in 100 confidence'
    else:
        sure = f'give or take {100 * row["bes_uncertainty"]:.2f}'
    ending = ('' if row['bes_is_main'] else ' UNUSUAL, by itself.' if row['bes_chance'] <= ONE_IN_TWENTY else
              ' Ordinary.')
    return (f'{what}: {row["bes_value"]:,}. Luck: usually {row["bes_usual"]:,.0f}; {rare}. {extreme:,} of '
            f'{histories:,} invented histories gave {row["bes_value"]:,} {reach}: a chance of (1 + {extreme:,}) / '
            f'{histories + 1:,}, {in_100(row["bes_chance"])}; {sure}.{ending}')


SECOND_HEAD = ['what', 'here', 'luck: usual', '1 in 20', 'as extreme', 'of', 'chance in 100', 'by itself']


def second_rows(facts: dict) -> list:
    """Every total beside luck but the main one, a row each under SECOND_HEAD: all that second_words counts."""
    names = [name for name in TOTAL_NAMES if name in facts['beside'] and not facts['beside'][name]['bes_is_main']]
    names.sort(key=lambda name: name.startswith('worst_') and not name.startswith(f'worst_{facts["rules"][0].lower()}'))
    rows = []
    for name in names:
        row, sign = facts['beside'][name], '<=' if facts['beside'][name]['bes_side'] == 'LOW' else '>='
        rows.append([TOTAL_NAMES[name], f'{row["bes_value"]:,}', f'{row["bes_usual"]:,.0f}',
                     'none' if row['bes_cutoff'] is None else f'{sign} {row["bes_cutoff"]:,}',
                     f'{row["bes_as_extreme"]:,}', f'{row["bes_histories"]:,}', f'{100 * row["bes_chance"]:.2f}',
                     'UNUSUAL' if row['bes_chance'] <= ONE_IN_TWENTY else 'ordinary'])
    return rows


def second_words(facts: dict) -> str:
    """How many results are second, how many of them are unusual by themselves, and what luck alone would give."""
    rows = second_rows(facts)
    odd = sum(row[-1] == 'UNUSUAL' for row in rows)
    return (f'{facts["shown"]}: {len(rows)} results of this kind are laid beside luck, all listed here. In fair draws '
            f'each of them comes out unusual, by itself, at most 1 time in 20 on average, many of them more seldom, '
            f'because whole numbers cannot be cut exactly there; and they are not independent of one another. Here '
            f'{odd} {"is" if odd == 1 else "are"}.')


# What is said of a run on invented draws.
OF_INVENTED = ('This shows how the report looks. It says nothing about any lottery. The history is itself one of those '
               'it is laid beside.')


def points_note(run: dict) -> str:
    """What is said beside points and divisions wherever they are read by themselves."""
    return ' (Powerball assumed matched)' if run['run_powerball_assumed'] else ''


def where_note(run: dict) -> str:
    """What must be said of luck's figures for where forecasts fell in a run past the draws of av_games.GAMES; nothing
    otherwise. They are told from those draws, and the spread only nearly."""
    counted = av_games.GAMES[run['run_game']].last
    if run['run_last_draw'] <= counted:
        return ''
    return (f'Luck\'s figures here were counted to draw {counted} and carried on to draw {run["run_last_draw"]}: the '
            f'average by the number of draws forecast, as it must be for fair draws; the spread by its square root, '
            f'which is close and not exact, because neighbouring forecasts share some of the same earlier draws.')


def mark_of(kind: str, worst: str, draws: list) -> str:
    """One line that stands in the text of a finished report and in no other: what it is of. Two reports have the same
    one only if they are of the same draws, by the same rules, with WORST made alike, and hold the same things.

    kind: REAL or INVENTED.  worst: the database's word for WORST.  draws: [(game, last draw, their SHA-256), ...].
    """
    of = repr((REPORT_FORM, kind, av_rules.RULES, worst, [tuple(one) for one in draws]))
    return f'Mark of this report: {hashlib.sha256(of.encode("ascii")).hexdigest()}'


def finished_report(mark: str, folder: Path) -> str | None:
    """The name of a finished real report in a folder that has this mark, its page beside it; None if there is none. The
    text is written last, so where it stands whole the databases and the page were made. Words put before the names of
    both, 20261228- for example, change nothing."""
    for text in sorted(Path(folder).glob('*' + TEXT_NAME.format(name=f'{av_database.REAL}_*')), reverse=True):
        try:
            whole = text.with_suffix('.html').stat().st_size and mark in text.read_text(encoding='ascii').split('\n')
        except (OSError, UnicodeError):     # a pair that cannot be read counts as none
            continue
        if whole:
            return text.name
    return None


def next_note(facts: dict) -> str:
    """What must be said beside the sevens for the next draw."""
    last = facts['run']['run_last_draw']
    return (f'What the same entries give for draw {last + 1}, the next after the last one used, by the same '
            f'calculation: from the draws up to {last} and nothing later. This raises no claim. In fair draws any '
            f'seven chosen beforehand gets {49 / facts["numbers"]:.2f} main numbers right on average, whoever stands '
            f'in front here; and many of these sevens are much alike.'
            + (' This history is invented, so that draw will never come.'
               if facts['run']['run_kind'] == av_database.INVENTED else ''))


def ranking_words(facts: dict, score: str) -> str:
    """What stands under a final ranking by a score: who holds the places shown, what a tie leaves out, and how far
    apart the whole selections are."""
    final, rows = facts['final'], facts['final'][score]['rows']
    held = Counter(row['selection'] for row in rows)
    words = f'{len(rows)} of {final["entries"]:,} entries: ' + ', '.join(
        f'{held[row["selection"]]} {SELECTIONS[row["selection"]]}' for row in final['averages']) + '.'
    if final[score]['left_out']:
        words += (f' The list stops in the middle of a tie: {final[score]["left_out"]:,} more with {rows[-1][score]:,} '
                  f'{score}, the same as the last one shown, are left out.')
    return words + f' The average {score} of ALL the entries of each: ' + ', '.join(
        f'{SELECTIONS[row["selection"]]} {row[score]:.1f}' for row in final['averages']) + (
        f'. Any one combination by itself usually gets {facts["one"][score]["usual"]:.1f}.')


def divisions_note(run: dict) -> str:
    """How the divisions of a final ranking are read, and what each is worth in points."""
    game = av_games.GAMES[run['run_game']]
    worth, lowest = game.points_table(), len(game.points_table()) - 1
    reached = sorted({int(one) for one in game.division_table().flat} - {0}, reverse=True)
    never = [str(one) for one in range(1, lowest + 1) if one not in reached]
    words = (f'Divisions: {lowest}x12 is Division {lowest} at 12 draws. A draw counts once, at the highest division it '
             f'reached; - is none. Points for each: Division {lowest} is worth {worth[lowest]}, ' + ', '.join(
                 f'{one} is {worth[one]}' for one in reached[1:]) + '.')
    if run['run_powerball_assumed']:
        words += (' The Powerball is taken as matched every time, so Divisions '
                  f'{", ".join(never[:-1])} and {never[-1]} cannot come, and these are not prizes that a real ticket '
                  'would have won.')
    return words


def game_note(run: dict) -> str:
    """What must be known of a game to read its points and divisions, in a line."""
    if run['run_powerball_assumed']:
        return ('Powerball: no Powerball number is forecast. Divisions and points are worked out as if it had been '
                'matched every time.')
    return ('Oz Lotto: supplementaries only score a seven, in divisions and points. They are never in a forecast, nor '
            'in the hits.')


def follower_rule(rule: str) -> str:
    """A follower's rule, for a reader who has read nothing else."""
    own, other = ('main hits', 'prize points') if rule == 'FOLLOW_HITS' else ('prize points', 'main hits')
    return (f'Before each draw it compared all the combinations of this game, using only the earlier draws. It took '
            f'the one with the most {own} so far. If several were level, the one of those with the most {other}; if '
            f'still level, the first in the published order (this study\'s fixed list of combinations, not the order '
            f'the balls came out). It earned only what that one got on this ONE draw, and never anyone\'s past. Then '
            f'it chose again.')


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


def example_title(name: str, example: dict) -> str:
    """What one of _examples' draws shows, naming the follower a tie left with nothing."""
    if name == 'differ':
        return 'A draw on which they chose differently'
    without = [FOLLOWER_NAMES[rule] for rule in FOLLOWER_NAMES
               if example[rule]['settled_by'] == 'THE PUBLISHED ORDER' and not example[rule]['points_earned']]
    return f'A draw on which a tie went to the published order, and {" and ".join(without)} won nothing'


def _many(count: int, word: str) -> str:
    """A count and its word: '1 hit', '2 hits'."""
    return f'{count:,} {word}{"" if count == 1 else "s"}'


def _wrap(line: str, first: str = '', after: str | None = None) -> list:
    """A line of the text report, broken at WIDTH."""
    return textwrap.wrap(line, WIDTH, initial_indent=first, subsequent_indent=first if after is None else after,
                         break_long_words=False, break_on_hyphens=False)


def _lined_up(head: list, rows: list, left: tuple = (0, -1)) -> list:
    """A table for the text report. left: which columns stand to the left; the others stand to the right."""
    lines, left = [head, *rows], {at % len(head) for at in left}
    widths = [max(len(line[at]) for line in lines) for at in range(len(head))]
    return ['  ' + '  '.join(cell.ljust(wide) if at in left else cell.rjust(wide)
                             for at, (cell, wide) in enumerate(zip(line, widths))).rstrip() for line in lines]


def text_of_report(games: list) -> str:
    """The report in short. games: facts_of each. It holds no drawn number, so that it can be kept as evidence; but a
    combination's seven for the next draw can be the last draw's own, repeated."""
    kind, out = games[0]['run']['run_kind'], []

    def say(line: str = '', first: str = '', after: str | None = None) -> None:
        """Add a line, broken where it is too long; an empty one is an empty line."""
        out.extend(_wrap(line, first, after) if line else [''])

    def head(words: str) -> None:
        """A heading."""
        out.extend(['', words, '-' * len(words)])
    out += ['AVERAGE VECTORS IN THE MOVIES: THE REPORT IN SHORT', '=' * 50]
    say(f'INVENTED DRAWS: PURE CHANCE. {OF_INVENTED}'
        if kind == av_database.INVENTED else 'REAL DRAWS. Everything here is a comparison of known draws with chance.')
    head('1. THE ONE MAIN QUESTION')
    say('Did the best of all combinations get more hits than luck gives the best of as many?')
    words, rows = decision(games)
    say(words)
    say(FIRST_AND_LATER)
    out += ['', *_lined_up(DECISION_HEAD, rows), '']
    say(HOW_DECIDED)
    for game in games:
        say(f'{game["shown"]}: ' + beside_words(game['beside']['best_hits'], f'the best of {game["settings"]} '
                                                f'combinations, over {game["targets"]} draws, got this many '
                                                f'hits'), '- ', '  ')
        say(f'Best: {", ".join(game["best"])}.', '  ')
    say(GIVE_OR_TAKE)
    say(WHAT_IT_MEANS)
    head('2. EVERYTHING ELSE IS SECOND, AND RAISES NO CLAIM')
    for game in games:
        say(game_note(game['run']), '- ', '  ')
    for game in games:
        beside, assumed = game['beside'], points_note(game['run'])
        out.append('')
        say(second_words(game))
        out += ['', *_lined_up(SECOND_HEAD, second_rows(game)), '']
        say(beside_words(beside['best_points'], f'The most points of any combination{assumed}'), '- ', '  ')
        say(f'By itself, one combination usually gets {game["one"]["hits"]["usual"]:.0f} hits, and gets '
            f'{game["one"]["hits"]["cutoff"]} or more {in_100(game["one"]["hits"]["chance"])} times. So luck alone '
            f'would put about {game["settings"] * game["one"]["hits"]["chance"]:.0f} of the {game["settings"]} there; '
            f'here {game["above"]["hits"]} are. By points: {game["one"]["points"]["cutoff"]} or more, about '
            f'{game["settings"] * game["one"]["points"]["chance"]:.0f} by luck, {game["above"]["points"]} '
            f'here{assumed}.', '- ', '  ')
        say(beside_words(beside['last_hits'], 'LAST, the draw before simply repeated, hits'), '- ', '  ')
        say(beside_words(beside['last_points'], f'LAST, points{assumed}'), '- ', '  ')
        say(beside_words(beside['lowest_hits'], 'LOWEST, the fewest hits of any combination')
            + f' {_some(game["lowest"])}.', '- ', '  ')
        say(beside_words(beside['lowest_points'], f'LOWEST, the fewest points{assumed}')
            + f' {_some(game["lowest_points"])}. '
            + f'In {100 * game["no_points_in_luck"]:.0f} of 100 invented histories some combination ends with no '
              f'points at all.', '- ', '  ')
    head('3. WHAT IF I HAD FOLLOWED THE LEADER? Two make-believe followers, apart from the experiment')
    for game in games:
        beside, assumed = game['beside'], points_note(game['run'])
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
                f'{in_100(found["law"]["hits"]["chance"])}, and {found["law"]["points"]["cutoff"]} points or '
                f'more {in_100(found["law"]["points"]["chance"])}.', '  ')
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
        for name, example in game['examples'].items():
            if example:
                say(example_title(name, example) + '.', '  ')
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
        if where_note(game['run']):
            say(where_note(game['run']), '  ')
    head('5. WORST: the seven numbers each combination would choose last')
    if games[0]['worst_alike'] is None:
        say('Not made in this run (--worst off).')
    else:
        say('TOP is the forecast. After those seven, every other number is ranked by one of two rules, and the last '
            'seven are WORST. By cost: how much longer the least total distance would be if one of the seven had to go '
            'to that box; density settles equal costs. By density: how little that box is crowded by the seven '
            'goals. Luck here is the first 999 invented histories. It describes, and raises no claim.')
        for game in games:
            say(f'{game["shown"]}: the two rules share {game["worst_alike"]:.1f} of their 7 numbers, partly because '
                f'cost settles its ties by density. ' + ' '.join(
                    f'By {row["wst_rule"].lower()}, the last place was equal with the next in '
                    f'{row["equal_in_100"]:.0f} '
                    f'of 100, and the higher number had to decide in {row["by_number_in_100"]:.0f}.'
                    for row in game['worst_ties']), '- ', '  ')
            for rule in map(str.lower, game['rules']):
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
            f'    SELECT * FROM v_follower WHERE fol_target = {games[0]["followers"]["FOLLOW_HITS"]["first"]};',
            '    SELECT * FROM v_ranking ORDER BY points DESC, hits DESC, cmb_id, instr(\'TOP COST DENSITY\', '
            'selection) LIMIT 100;',
            '    SELECT * FROM v_ranking ORDER BY hits DESC, points DESC, cmb_id, instr(\'TOP COST DENSITY\', '
            'selection) LIMIT 100;']
    head('8. WHAT WAS RUN')
    for game in games:
        run = game['run']
        say(f'{game["shown"]}: draws {run["run_first_draw"]} to {run["run_last_draw"]} from {run["run_source"]}; '
            f'forecasts for draws {run["run_first_target"]} to {run["run_last_draw"]}'
            + ('.' if kind == av_database.INVENTED else ', the last there was in it.'), '- ', '  ')
        say(f'Fingerprint of the draws: {run["run_draws_sha256"]}', '  ')
        say(f'Fingerprints of the chance files: {run["run_chance_sha256"]}', '  ')
        say(f'and, by length, {run["run_by_length_sha256"]}', '  ')
        say(f'Rules {run["run_rules"]}; WORST shown first: {run["run_worst"]}; {run["run_python"]}.', '  ')
        say(f'Database: {game["database"]}', '  ')
        say('Times on this PC: ' + '; '.join(f'{part["prt_name"]} {part["prt_seconds"]:.1f} '
            f's' for part in game['parts'])
            + '.', '  ')
    out += ['', mark_of(kind, games[0]['run']['run_worst'], [
        (game['run']['run_game'], game['run']['run_last_draw'], game['run']['run_draws_sha256']) for game in games])]

    def ranked(game: dict, title: str, last: str) -> None:
        """Both of a game's rankings as tables. title, last: what stands over the last column, and its name in a row."""
        for score in ('points', 'hits'):
            assumed = points_note(game['run']) if score == 'points' else ''
            out.extend(['', f'{game["shown"].upper()}, BY {score.upper()}{assumed}', ''])
            out.extend(_lined_up(['place', 'selection', 'combination', 'points', 'hits', title], [
                [f'{row["place"]:,}', SELECTIONS[row['selection']], row['cmb_key'], f'{row["points"]:,}',
                 f'{row["hits"]:,}', row[last]] for row in game['final'][score]['rows']], (1, 2, 5)))
            if last == 'by_division':
                out.append('')
                say(ranking_words(game, score), '  ')
                say(divisions_note(game['run']), '  ')
    head(f'9. THE FINAL RANKINGS, TOP AND WORST TOGETHER: the first {RANKED}')
    say('Every combination\'s forecasts (TOP) and the sevens it would have chosen last (WORST), each an entry of its '
        'own, ranked by its total. They describe what has happened, and raise no claim: the comparison with luck in '
        'part 1 is for the best TOP alone. Many combinations forecast alike, so the places are not independent '
        'of one another.')
    for game in games:
        ranked(game, 'divisions', 'by_division')
    head('10. WHAT THEY GIVE FOR THE NEXT DRAW, NOT YET DRAWN')
    for game in games:
        out.append('')
        say(f'{game["shown"]}: {next_note(game)}')
        ranked(game, f'prediction for draw {game["run"]["run_last_draw"] + 1}', 'next_seven')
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
    game = av_games.GAMES[facts['run']['run_game']].through(facts['run']['run_last_draw'])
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
        coming = {selection: _packed([[int(number) for number in seven.split()] for seven, in database.execute(
            'SELECT nxt_seven FROM next_forecast WHERE nxt_selection = ? ORDER BY nxt_cmb_id', (selection,))])
            for selection in (av_database.TOP, *worst)}
        luck = {'best_hits': list(zip(*database.execute(
            "SELECT luk_value, luk_times FROM luck WHERE luk_total = 'best_hits' ORDER BY 1")))}
    finally:
        database.close()
    kept = {name: value for name, value in facts.items() if name != 'final'}        # the page ranks for itself
    return {**kept, 'draws': draws, 'supplementaries': [more.get(draw[0], []) for draw in draws],
            'layouts': layouts, 'ways': list(av_rules.WAYS), 'edges': list(av_rules.EDGES),
            'wanted': _packed(landing[:, 0]), 'given': _packed(landing[:, 1]), 'companion': _packed(links[:, 0]),
            'had_equal': _packed(links[:, 1]), 'worst': worst, 'where': where, 'choices': choices,
            'division_table': game.division_table().tolist(), 'points_table': game.points_table().tolist(),
            'luck': luck, 'coming': coming,
            'words': {'beside': {name: beside_words(row, '').removeprefix(': ') for name, row in
                                 facts['beside'].items()},
                      'rules': {rule: follower_rule(rule) for rule in FOLLOWER_NAMES},
                      'examples': [[example_title(name, example), example_words(example, facts['shown'])]
                                   for name, example in facts['examples'].items() if example],
                      'note': game_note(facts['run']), 'points': points_note(facts['run']),
                      'where': where_note(facts['run']), 'next': next_note(facts),
                      'divisions': divisions_note(facts['run']),
                      'second': second_words(facts), 'second_rows': second_rows(facts)}}


def make(paths: list, folder: Path, kind: str) -> tuple:
    """Make the page and the text from a run's databases. Returns their two paths. Refuses (NotReported) a database that
    cannot be read, or a template without its place. INVENTED's take the place of the last ones, whole; REAL's are new.

    paths: the databases of the run, one or both games.  folder: the DB folder.  kind: REAL or INVENTED.
    """
    games = [facts_of(path) for path in paths]
    template = line_feeds_only(text_of(TEMPLATE.read_bytes(), str(TEMPLATE)))
    if template.count(PLACE) != 1:
        raise NotReported(f'{TEMPLATE} does not have the one place the facts go in. Install a release that carries DB '
                          f'again (in DEV: take it from Git)')
    words, rows = decision(games)
    held = {'kind': kind, 'invented': OF_INVENTED, 'verdict': words, 'decision': [DECISION_HEAD, rows],
            'first': FIRST_AND_LATER, 'decided': HOW_DECIDED, 'means': f'{GIVE_OR_TAKE} {WHAT_IT_MEANS}',
            'second': SECOND_HEAD,
            'games': [page_facts(path, facts) for path, facts in zip(paths, games)]}
    page = template.replace(PLACE, json.dumps(held, separators=(',', ':')).replace('</', '<\\/'))
    made, name_of_run = [], kind if kind == av_database.INVENTED else '_'.join(
        [kind, *(f'{game["run"]["run_game"]}_d{game["run"]["run_last_draw"]}' for game in games),
         games[-1]['run']['run_stamp']])
    for name, text in ((PAGE_NAME, page), (TEXT_NAME, text_of_report(games))):
        path = Path(folder) / name.format(name=name_of_run)
        working = path.with_name(path.name + '.writing')
        working.write_bytes(text_bytes(text))
        working.replace(path)
        made.append(path)
    return tuple(made)
