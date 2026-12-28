"""AV, R-059, a first look: how alike are the combinations' sevens, and does that alone explain why they rise and fall as one?

Counted BEFORE any success is looked at: for each draw and number, how many of the 500 (600) combinations choose it; for TOP and
both WORSTs. From the counts alone comes how far a whole group's average total must swing in fair draws (the drawn seven are
seven of the numbers without putting back; forecasts are made before the draw, so the draws' variances add up). That is laid
beside the swing seen over 100 fair histories (worst_share_output.txt, entry 1532).
Histories: the first few fair invented ones, and, by its own words only, the drawn one out of the first real report's page, whose
answer (entry 1534) is known already. Anything said of real draws here is SUGGESTIVE.
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:DB/system:DB/AV python3 -B <this file> <how many fair histories> [real page]"""
import json
import re
import sys
from multiprocessing import Pool

import numpy as np

import av_games
import av_invented
import av_rules
import av_walk

COST, DENSITY = av_walk.WORST_RULES
KINDS = ('TOP', COST, DENSITY)
SEEN = {'POWERBALL': (9.2, 8.3, -.64), 'OZLOTTO': (5.1, 3.9, -.52)}       # over 100 fair histories: TOP, WORST by cost, correlation


def chosen(name: str, mains: list, more: list) -> tuple:
    """({kind: (draws, combinations, numbers) whether chosen}, (draws, numbers) whether drawn, {kind: every total of hits})."""
    game, held = av_games.GAMES[name], {kind: [] for kind in KINDS}

    def keep(place, found):
        """Keep one combination's sevens."""
        if place is not None:
            for kind, sevens in ((KINDS[0], found.given), (COST, found.worst[COST]), (DENSITY, found.worst[DENSITY])):
                mark = np.zeros((len(sevens), game.numbers), dtype=np.uint8)
                np.put_along_axis(mark, sevens, 1, axis=1)
                held[kind].append(mark)
    whole = av_walk.walk(game, mains, more, keep=keep)
    drawn = np.zeros((game.draws - av_games.FIRST_TARGET_PLACE, game.numbers), dtype=np.uint8)
    np.put_along_axis(drawn, np.array(mains[av_games.FIRST_TARGET_PLACE:]) - 1, 1, axis=1)
    totals = {KINDS[0]: whole.top.hits.sum(axis=1), **{rule: whole.worst[rule].hits.sum(axis=1) for rule in (COST, DENSITY)}}
    return {kind: np.stack(marks, axis=1) for kind, marks in held.items()}, drawn, totals


def same_factor(alike: np.ndarray, settings: list) -> dict:
    """The average numbers in common of two combinations that have one factor the same and of two that have not."""
    off, found = ~np.eye(len(settings), dtype=bool), {}
    for factor, of in (('matrix', lambda s: s.layout.name), ('pairing', lambda s: s.way), ('arrows', lambda s: s.arrows),
                       ('edge rule', lambda s: s.edge)):
        names = np.array([str(of(one)) for one in settings])
        same = names[:, None] == names
        found[factor] = float(alike[same & off].mean()), float(alike[~same].mean())
    return found


def one_factor_apart(alike: np.ndarray, settings: list) -> dict:
    """{what differs: the average numbers in common of two combinations that differ in that alone}, by the pairs of values."""
    four = [(one.layout.name, one.way, str(one.arrows), one.edge) for one in settings]
    sums = {}
    for m, one in enumerate(four):
        for k in range(m):
            differ = [at for at in range(4) if one[at] != four[k][at]]
            if len(differ) == 1:
                at = differ[0]
                name = ('matrix', 'pairing', 'arrows', 'edge rule')[at]
                sums.setdefault(name, []).append(alike[m, k])
                if at == 1 or (at == 2 and abs(int(one[2]) - int(four[k][2])) == 1):
                    sums.setdefault(f'{name} {" and ".join(sorted((one[at], four[k][at])))}', []).append(alike[m, k])
    return {name: float(np.mean(values)) for name, values in sums.items()}


def look(asked) -> dict:
    """Every measure of one history."""
    name, mains, more = asked
    game = av_games.GAMES[name]
    marks, drawn, totals = chosen(name, mains, more)
    fair, out = 7 / game.numbers, {'means': {kind: float(all_of.mean()) for kind, all_of in totals.items()}}
    share = {kind: all_of.mean(axis=1, dtype=float) for kind, all_of in marks.items()}
    out['share'] = {kind: one.mean(axis=0) for kind, one in share.items()}
    out['gap by number'] = {rule: ((share[KINDS[0]] - share[rule]) * drawn).sum(axis=0) for rule in (COST, DENSITY)}
    # seven drawn out of N without putting back: the variance of the sum of any figures of the numbers
    drawing = 7 * (1 - fair) / (game.numbers - 1)
    apart = {kind: one - fair for kind, one in share.items()}
    variance = {kind: drawing * float((one ** 2).sum()) for kind, one in apart.items()}
    out['swing'] = {kind: one ** .5 for kind, one in variance.items()}
    out['together'] = {rule: drawing * float((apart[KINDS[0]] * apart[rule]).sum()) / (variance[KINDS[0]] * variance[rule]) ** .5
                       for rule in (COST, DENSITY)}
    both = share[KINDS[0]] - share[COST], share[KINDS[0]] - share[DENSITY]
    out['gap'] = {rule: (drawing * float((one ** 2).sum())) ** .5 for rule, one in zip((COST, DENSITY), both, strict=True)}
    out['most'] = {kind: float(one.max(axis=1).mean()) for kind, one in share.items()}
    out['never'] = {kind: float((one == 0).sum(axis=1).mean()) for kind, one in share.items()}
    # how much of the leaning is the same from draw to draw: the leaning of the average share, against the average leaning
    out['lasting'] = {kind: float((one.mean(axis=0) ** 2).sum() / (one ** 2).sum(axis=1).mean()) for kind, one in apart.items()}
    for kind, all_of in marks.items():
        as_one = (all_of.astype(np.int64) << np.arange(game.numbers)).sum(axis=2)
        out.setdefault('distinct', {})[kind] = float(np.mean([len(np.unique(row)) for row in as_one]))
        alike = np.einsum('dmn,dkn->mk', all_of.astype(np.float32), all_of.astype(np.float32), optimize=True) / len(all_of)
        off = ~np.eye(len(alike), dtype=bool)
        out.setdefault('alike', {})[kind] = float(alike[off].mean())
        out.setdefault('factors', {})[kind] = same_factor(alike, av_rules.settings(game.numbers))
        out.setdefault('apart', {})[kind] = one_factor_apart(alike, av_rules.settings(game.numbers))
    return out


def real(page: str) -> dict:
    """{game: (mains, supplementaries)} out of a report's page."""
    held = json.loads(re.search(r'\{"kind":"REAL".*?\}(?=;?\s*\n)', open(page, encoding='ascii').read()).group(0))
    return {one['run']['run_game']: ([draw[1:] for draw in one['draws']], one['supplementaries']) for one in held['games']}


def words(name: str, found: list, title: str) -> None:
    """Print the averages of some histories."""
    game = av_games.GAMES[name]
    size, draws = len(av_rules.settings(game.numbers)), game.draws - av_games.FIRST_TARGET_PLACE
    mean = lambda *path: float(np.mean([part[path[0]][path[1]] for part in found]))          # noqa: E731
    print(f'\n=== {title}: {name}, {size} combinations, {draws} draws; averages over {len(found)}')
    print(f'  {"":52}{"TOP":>9}{"COST":>9}{"DENSITY":>9}{"unrelated":>11}')
    alone = (draws * 7 * (1 - 7 / game.numbers) * (1 - 6 / (game.numbers - 1)) * 7 / game.numbers) ** .5
    for label, key, form, chance in (
            ('different sevens on a draw', 'distinct', '9.0f', f'{size}'), ('numbers two of them share on a draw', 'alike', '9.2f', f'{49 / game.numbers:.2f}'),
            ('the most chosen number: share that choose it', 'most', '9.0%', f'{7 / game.numbers:.0%}'),
            ('numbers that none of them chooses', 'never', '9.1f', '0'), ('share of the leaning that lasts all along', 'lasting', '9.0%', ''),
            ('SWING of the group\'s average total, from the counts', 'swing', '9.1f', f'{alone / size ** .5:.1f}')):
        print(f'  {label:52}' + ''.join(format(mean(key, kind), form) for kind in KINDS) + f'{chance:>11}')
    print(f'  {"TOP with WORST: correlation, from the counts":52}{"":9}' + ''.join(f'{mean("together", rule):9.2f}' for rule in (COST, DENSITY)))
    print(f'  {"an ordinary gap, TOP's average less WORST's":52}{"":9}' + ''.join(f'{mean("gap", rule):9.1f}' for rule in (COST, DENSITY)))
    print(f'  (one combination by itself swings by {alone:.1f}. Seen over 100 fair histories: TOP {SEEN[name][0]}, WORST by cost {SEEN[name][1]}, '
          f'correlation {SEEN[name][2]})')
    print('  numbers shared by two combinations with a factor the same / not the same:')
    for factor in ('matrix', 'pairing', 'arrows', 'edge rule'):
        print(f'    {factor:12}' + '   '.join(f'{kind} {np.mean([part["factors"][kind][factor][0] for part in found]):.2f} / '
                                             f'{np.mean([part["factors"][kind][factor][1] for part in found]):.2f}' for kind in KINDS))
    print('  numbers shared by two combinations that differ in ONE factor alone (7 would be the same forecast):')
    for apart in found[0]['apart'][KINDS[0]]:
        print(f'    {apart:28}' + ''.join(f'{kind:>9} {np.mean([part["apart"][kind][apart] for part in found]):.2f}' for kind in KINDS))
    print(f'  how often each number is chosen, in % of the combinations, averaged over the draws ({7 / game.numbers:.0%} is even):')
    for kind in KINDS:
        line = np.mean([part['share'][kind] for part in found], axis=0) * 100
        for at in range(0, game.numbers, 24):
            print(f'    {kind if not at else "":8}' + ' '.join(f'{number:>3}' for number in range(at + 1, min(at + 24, game.numbers) + 1)))
            print(f'    {"":8}' + ' '.join(f'{value:3.0f}' for value in line[at:at + 24]))


if __name__ == '__main__':
    many, pages = int(sys.argv[1]), sys.argv[2:]
    with Pool(2) as pool:
        for name, game in av_games.GAMES.items():
            words(name, pool.map(look, [(name, *av_invented.history(game, number)) for number in range(1, many + 1)], chunksize=1),
                  f'INVENTED fair histories 1 to {many}')
            sys.stdout.flush()
        for page in pages:
            for name, (mains, more) in real(page).items():
                found = look((name, mains, more))
                words(name, [found], 'THE DRAWN HISTORY (SUGGESTIVE)')
                print('  average total of hits: ' + ', '.join(f'{kind} {one:.1f}' for kind, one in found['means'].items()))
                for rule, gap in found['gap by number'].items():
                    order = np.argsort(-np.abs(gap))[:8]
                    print(f'  TOP less {rule}: {gap.sum():+.1f} hits; by number, the eight largest: ' + ', '.join(
                        f'{number + 1}: {gap[number]:+.1f}' for number in order))
