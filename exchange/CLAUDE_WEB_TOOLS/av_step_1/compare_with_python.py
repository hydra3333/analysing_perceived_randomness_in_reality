"""AV, step 1: is the fast program (av_fair.c) the same experiment as the study's own Python (a_p_r_i_r_DEV/DB/AV)?

Twenty whole invented histories of each game, their numbers fixed here before any was looked at. EACH PROGRAM MAKES ITS
OWN DRAWS from the game and the number. Then they are held together one by one: each number's companion and whether
another pairing was as good; for each of the seven positions of every forecast the number it starts from, where its path
began, its arrows added up, its goal before and after the edge rule, the box wanted and the box given; each seven, its
scores, both WORST sevens, why their edge was settled, their scores; both followers' choices and how many were level; all
the totals; and every count of where forecasts fell. Whole numbers throughout: equal or not.

INVENTED draws only. Run: python3 -B compare_with_python.py <av_fair, built> <a folder for the working files>
About five minutes."""
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV/DB/AV'))
import av_games         # noqa: E402
import av_invented      # noqa: E402
import av_rules         # noqa: E402
import av_walk          # noqa: E402

HISTORIES = [1] + [111 * k for k in range(1, 10)] + [1000 * k for k in range(1, 10)] + [9999]
program, folder = sys.argv[1], Path(sys.argv[2])
folder.mkdir(parents=True, exist_ok=True)
faults = 0


def read(ending, width):
    return np.fromfile(f'{folder / "one"}.{ending}', dtype=np.int64).reshape(-1, width)


def same(what, ours, theirs, where):
    global faults
    ours, theirs = np.asarray(ours), np.asarray(theirs)
    if ours.shape != theirs.shape or not np.array_equal(ours, theirs):
        faults += 1
        many = (ours != theirs).sum() if ours.shape == theirs.shape else 'every'
        print(f'  DIFFERENT: {where}: {what}: {many} of {ours.size}')
    return ours.size


for game in av_games.GAMES.values():
    begun, forecasts, positions, compared, worst_sets = time.time(), 0, 0, 0, 0
    for number in HISTORIES:
        where = f'{game.id} history {number}'
        subprocess.run([program, game.id, str(number), str(number), '9999', 'ROWS', str(folder / 'one')], check=True)
        text = subprocess.run([program, game.id, str(number), str(number), '9999', 'SUMMARY'], check=True, capture_output=True,
                              text=True).stdout.splitlines()
        links, lands, sets, follow = read('links', 6), read('lands', 12), read('sets', 17), read('follow', 7)
        lands = lands[np.lexsort((lands[:, 2], lands[:, 1], lands[:, 0]))]
        sets = sets[np.lexsort((sets[:, 1], sets[:, 0]))]
        links = links[np.lexsort((links[:, 3], links[:, 2], links[:, 1], links[:, 0]))]
        our_links, our_lands, our_sets, places = [], [], [], {}
        layouts = av_rules.layouts(game.numbers)
        mains, others = av_invented.history(game, number)
        scorer, history = av_walk.Scorer(game, mains, others), av_rules.History(mains, game.numbers)

        def keep(place, found):
            if place is None:
                layout, way, (back, equal) = found
                rows = np.arange(1, game.draws)
                old = np.take_along_axis(history.mains[:-1], back[1:], axis=1)
                our_links.append(np.stack([np.full(old.shape, layouts.index(layout)), np.full(old.shape, av_rules.WAYS.index(way)),
                                           np.repeat(rows[:, None], 7, 1), history.mains[1:], old,
                                           np.repeat(equal[1:, None], 7, 1)], axis=2).reshape(-1, 6))
                return
            target = np.arange(len(found.now)) + av_games.FIRST_TARGET_PLACE
            shape = found.now.shape
            our_lands.append(np.stack([np.full(shape, place), np.repeat(target[:, None], 7, 1), found.now, found.start, found.across, found.down,
                                       found.raw_across, found.raw_down, found.goal_across, found.goal_down, found.wanted, found.given],
                                      axis=2).reshape(-1, 12))
            hits, more, _, points = scorer.score(found.given)
            cost, empty = av_rules.BY_COST, av_rules.BY_DENSITY
            c, d = scorer.score(found.worst[cost]), scorer.score(found.worst[empty])
            our_sets.append(np.stack([np.full(len(target), place), target, found.settled, hits, more, points, av_walk.as_one_number(found.given),
                                      av_walk.as_one_number(found.worst[cost]), av_walk.as_one_number(found.worst[empty]), found.worst_equal[cost],
                                      found.worst_by_number[cost], found.worst_equal[empty], found.worst_by_number[empty], c[0], c[3], d[0], d[3]], axis=1))
            for stage, counts in av_walk.setting_places(found, scorer.main).items():
                places.update({(str(place), stage, at): times for at, times in counts.items()})

        whole = av_walk.walk(game, mains, others, True, keep)
        for i, layout in enumerate(layouts):
            for stage, counts in av_walk.matrix_places(history, layout).items():
                places.update({(f'M{i}', stage, at): times for at, times in counts.items() if at != '0'})
        our_links = np.concatenate(our_links)
        our_links = our_links[np.lexsort((our_links[:, 3], our_links[:, 2], our_links[:, 1], our_links[:, 0]))]
        compared += same('links', our_links, links, where)
        compared += same('positions', np.concatenate(our_lands), lands, where)
        compared += same('sevens, WORST and scores', np.concatenate(our_sets), sets, where)
        one, two = av_walk.FOLLOWERS
        compared += same('followers', np.column_stack([np.arange(56, game.draws), whole.chosen[one], whole.chosen[two], whole.level[one],
                                                       whole.level[two]]), follow, where)
        found = av_walk.summary(whole)
        compared += same('totals', [number] + [found[name] for name in av_walk.TOTALS + av_walk.WORST_TOTALS],
                         [int(v) for v in text[0].split(',')], where)
        theirs = {tuple(line.split(',')[1:4]): tuple(map(int, line.split(',')[4:])) for line in text if line.startswith('PLACE')}
        ours = {key: (times, times * times) for key, times in places.items() if (key[1], key[2]) not in (('GIVEN', '0'), ('HIT', '0'))}
        compared += len(ours)
        if ours != theirs:
            faults += 1
            print(f'  DIFFERENT: {where}: places: {sum(ours.get(k) != theirs.get(k) for k in ours.keys() | theirs.keys())}')
        forecasts, positions, worst_sets = forecasts + len(sets), positions + len(lands), worst_sets + 2 * len(sets)
    print(f'{"PASS" if not faults else "FAIL"}: {game.id}: {len(HISTORIES)} histories: {forecasts:,} forecasts, {positions:,} positions, {worst_sets:,} WORST '
          f'sevens; {compared:,} figures compared; {faults} differences; {time.time() - begun:.0f} s', flush=True)
print('ALL THE SAME' if not faults else 'NOT THE SAME')
sys.exit(1 if faults else 0)
