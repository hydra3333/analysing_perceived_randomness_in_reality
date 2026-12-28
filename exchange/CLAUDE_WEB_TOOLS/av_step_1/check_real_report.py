"""AV: the first real run's report held to a second calculation in the cloud, and its side results laid beside luck together.

Reads the page the owner's PC made. It prints no drawn number. For each game: the draws in the page give the fingerprint the
run recorded; the whole experiment is walked again on them, and every total and every forecast's score must be the page's;
and each chance is worked out again from the chance file by itself. Then, AFTER THE FACT AND ONLY SUGGESTIVE: how often fair
histories have a side result as rare as the rarest one here, or as many "UNUSUAL, by itself".
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:DB/system:DB/AV python3 -B <this file> <page>"""
import json
import re
import sys

import numpy as np

import av_chance
import av_games
import av_invented
import av_run
import av_walk

text = open(sys.argv[1], encoding='utf-8').read()
HELD = json.JSONDecoder().raw_decode(text, re.search(r'const HELD = ', text).end())[0]
MAIN_ONE, FIRST = 'best_hits', 999
LOW = lambda total: total.startswith('lowest') or total.endswith('_low')                       # noqa: E731
sides = {}
print(HELD['kind'], '|', HELD['verdict'][:80])
for held in HELD['games']:
    run, game = held['run'], av_games.GAMES[held['run']['run_game']].through(held['run']['run_last_draw'])
    mains = [draw[-7:] for draw in held['draws']]            # each has its draw's number before its seven
    others = [more[-game.supplementaries:] if game.supplementaries else [] for more in held['supplementaries'] or mains]
    print(f'\n{game.id}: {len(mains)} draws, {run["run_first_draw"]} to {run["run_last_draw"]}, from {run["run_source"]}')
    # the fingerprint is of the numbers in the order published, and the page keeps Oz Lotto's three supplementaries in order of size
    same = av_run.fingerprint(game, mains, others) == run['run_draws_sha256']
    print('  the draws give the fingerprint the run recorded:', same if not game.supplementaries else
          f'{same}; it cannot be told from the page, where the supplementaries stand in order of size: {all(more == sorted(more) for more in others)}')
    if run['run_kind'] == 'INVENTED':
        made = av_invented.history(game, int(run['run_source'].split()[-1]))
        print('  this invented history made again: fingerprint as recorded', av_run.fingerprint(game, *made) == run['run_draws_sha256'],
              '; its draws are the page\'s', made[0] == mains and [sorted(more) for more in made[1]] == others)
    whole = av_walk.walk(game, mains, others)
    mine = av_walk.summary(whole)
    said = {name: int(re.match(r'[\d,]+', words).group().replace(',', '')) for name, words in held['words']['beside'].items()}
    wrong = {name: (value, int(mine[name])) for name, value in said.items() if int(mine[name]) != value}
    print(f'  {len(said)} totals in the page, worked out again here: {len(said) - len(wrong)} the same', wrong or '')
    chance, rare = av_chance.read(game), {}
    for name, value in said.items():
        known = np.asarray(chance.histories[name])
        as_good = int((known <= value).sum() if LOW(name) else (known >= value).sum())
        rare[name] = (1 + as_good) / (1 + len(known))
        found = int(re.search(r'\(1 \+ ([\d,]+)\)', held['words']['beside'][name]).group(1).replace(',', ''))
        if as_good != found:
            print('  DIFFERENT CHANCE', name, as_good, found)
    print('  chances worked out again from the chance file: all compared')
    marked = [name for name, words in held['words']['beside'].items() if 'UNUSUAL' in words]
    print('  marked UNUSUAL, by itself:', {name: round(rare[name], 4) for name in marked})
    side = [name for name in said if name != MAIN_ONE]
    # each of the first 999 fair histories' own chance for each side result, against all the histories
    table = []
    for name in side:
        known = np.sort(np.asarray(chance.histories[name]))
        own = np.asarray(chance.histories[name])[:FIRST]
        count = np.searchsorted(known, own, 'right') if LOW(name) else len(known) - np.searchsorted(known, own, 'left')
        table.append((1 + count) / (1 + len(known)))
    sides[game.id] = np.array(table), np.array([rare[name] for name in side]), len(marked)
print('\nAFTER THE FACT, SUGGESTIVE ONLY: the side results together, beside the first 999 fair histories')
for name, (table, real, marked) in sides.items():
    print(f'  {name}: {len(real)} side results; the rarest here {real.min():.4f}; fair histories with one as rare: {np.mean(table.min(axis=0) <= real.min()):.3f}; '
          f'marked here {marked}; fair histories with as many at 0.05 or below: {np.mean((table <= .05).sum(axis=0) >= marked):.3f}')
least = np.minimum(*(table.min(axis=0) for table, _, _ in sides.values()))
rarest = min(real.min() for _, real, _ in sides.values())
print(f'  both games: the rarest here {rarest:.4f}; pairs of fair histories with one as rare in either game: {np.mean(least <= rarest):.3f}')
