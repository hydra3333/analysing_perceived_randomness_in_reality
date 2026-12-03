"""Exploratory measurements for the parallel-runner investigation (Claude's independent initial view, 3 December 2026).

NOT part of the living system and not a result of the project. Invented draws only (the test fixtures' generator);
it reads no results file of either game and changes nothing in a_p_r_i_r_DEV: it copies DEV's src/methods into a
temporary invented tree and calls the engine's own compute_target there.

    python measure_parallel_seams.py cost <workdir>            one (variant, target) task's serial cost, per variant,
                                                               at realistic history lengths, in each game
    python measure_parallel_seams.py curve <workdir>           each variant's cost along its history; the whole
                                                               walk-forward estimated; who dominates
    python measure_parallel_seams.py pool <workdir> <workers>  the same tasks through a spawned process pool:
                                                               identical content? startup, transfer and elapsed time

Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:tests (as the test suite is run).
"""
import json
import multiprocessing
import shutil
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

DEV = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
# Realistic lengths: Powerball 1144..1593 (450 draws), Oz Lotto 1474..1711 (238 draws).
LAST = {'POWERBALL': 1593, 'OZLOTTO': 1711}


def make_tree(workdir: Path) -> Path:
    import research_fixtures as fx
    tree = workdir / 'invented_DEV'
    if tree.exists():
        shutil.rmtree(tree)
    fx.make_tree(tree, 'DEV')
    shutil.copytree(DEV / 'src' / 'methods', tree / 'src' / 'methods', dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns('__pycache__'))
    for game_id, last in LAST.items():
        fx.write_results(tree, game_id, last)
    return tree


def one_task(tree_text: str, family: str, variant_name: str, game_id: str, target: int):
    """A worker's whole job for one task: find the variant in the tree, load it, read the results, compute.
    Everything is looked up afresh from the tree by name; only plain text and numbers cross the process boundary."""
    from research import forecast_engine
    from research.reader import results_on_file
    from research.variant_folders import load_method, read_variant
    tree = Path(tree_text)
    started = time.perf_counter()
    variant = read_variant(tree / 'src' / 'methods', family, variant_name)
    method = load_method(variant)
    results = results_on_file(tree, game_id)
    ready = time.perf_counter()
    content, detail = forecast_engine.compute_target(variant, method, results, target)
    return content, detail, ready - started, time.perf_counter() - ready


def tasks_of(tree: Path, targets_back=(0,)):
    from research.variant_folders import find_variants
    found = []
    for variant in find_variants(tree / "src" / "methods")[0]:
        for game_id, last in LAST.items():
            if variant.supports(game_id):
                for back in targets_back:
                    found.append((variant.family, variant.variant, game_id, last + 1 - back))
    return found


def cost(workdir: Path):
    tree = make_tree(workdir)
    sys.path[:0] = [str(tree / 'src'), str(tree / 'src' / 'methods')]
    rows = []
    for family, variant, game_id, target in tasks_of(tree):
        content, detail, ready, computed = one_task(str(tree), family, variant, game_id, target)
        rows.append((computed, ready, family, variant, game_id, content['status']))
    by_game = {}
    for computed, ready, family, variant, game_id, status in rows:
        by_game.setdefault(game_id, []).append((computed, family, variant, status))
    for game_id, items in by_game.items():
        total = sum(c for c, *_ in items)
        print(f'{game_id}: {len(items)} variants; one target at full history, serial compute+readout+verify: {total:.1f} s')
        families = {}
        for c, family, variant, status in items:
            families[family] = families.get(family, 0) + c
        for family, c in sorted(families.items(), key=lambda kv: -kv[1])[:10]:
            print(f'    {family}: {c:8.3f} s  ({100 * c / total:4.1f} per cent)')
        worst = max(items)
        print(f'    the single longest task: {worst[1]}/{worst[2]} {worst[0]:.2f} s = {100 * worst[0] / total:.0f} per cent of '
              f'the draw; best possible speed-up of this draw by variant-level parallelism: {total / worst[0]:.1f} times')
    json.dump(rows, open(workdir / 'cost_rows.json', 'w'))


def pool(workdir: Path, workers: int):
    tree = make_tree(workdir)
    sys.path[:0] = [str(tree / 'src'), str(tree / 'src' / 'methods')]
    tasks = tasks_of(tree)
    started = time.perf_counter()
    serial = [one_task(str(tree), *task) for task in tasks]
    serial_time = time.perf_counter() - started
    context = multiprocessing.get_context('spawn')          # Windows has spawn only: measure what Windows will do
    started = time.perf_counter()
    with ProcessPoolExecutor(max_workers=workers, mp_context=context) as executor:
        first = executor.submit(time.perf_counter)
        first.result()
        up = time.perf_counter() - started
        futures = [executor.submit(one_task, str(tree), *task) for task in tasks]
        parallel = [future.result() for future in futures]
    parallel_time = time.perf_counter() - started
    same = all(json.dumps(a[0], sort_keys=True) == json.dumps(b[0], sort_keys=True) and a[1] == b[1]
               for a, b in zip(serial, parallel))
    sizes = [len(json.dumps(result[0])) for result in parallel]
    print(f'{len(tasks)} tasks (every variant, each game, the next target at full history)')
    print(f'serial in one process: {serial_time:.1f} s')
    print(f'spawned pool of {workers}: first worker ready after {up:.2f} s; all done after {parallel_time:.1f} s; '
          f'speed-up {serial_time / parallel_time:.2f} times on {multiprocessing.cpu_count()} processors')
    print(f'content identical to the serial content, task by task: {same}')
    print(f'each worker task looked its variant and the results up afresh: mean {sum(r[2] for r in parallel) / len(parallel) * 1000:.1f} ms '
          f'a task (serial {sum(r[2] for r in serial) / len(serial) * 1000:.1f} ms); a returned content is about '
          f'{sum(sizes) // len(sizes)} characters')


def curve(workdir: Path, points: int = 7):
    """Each variant's cost at `points` targets spread evenly over its history, and from them (trapezoid rule) an
    estimate of its whole walk-forward in each game: the cost of installing it, or of a full rebuild."""
    tree = make_tree(workdir)
    sys.path[:0] = [str(tree / 'src'), str(tree / 'src' / 'methods')]
    from _common.game_profiles import get_profile
    from research.variant_folders import find_variants
    totals = {}
    for variant in find_variants(tree / 'src' / 'methods')[0]:
        for game_id, last in LAST.items():
            if not variant.supports(game_id):
                continue
            first = get_profile(game_id).first_draw + variant.minimum_earlier_draws(game_id)
            if first > last + 1:
                continue
            targets = sorted({first + round(i * (last + 1 - first) / (points - 1)) for i in range(points)})
            costs = [one_task(str(tree), variant.family, variant.variant, game_id, target)[3] for target in targets]
            area = sum((costs[i] + costs[i + 1]) / 2 * (targets[i + 1] - targets[i]) for i in range(len(targets) - 1))
            totals[(game_id, variant.family, variant.variant)] = (area, costs[-1], len(range(first, last + 2)))
    for game_id in LAST:
        items = sorted(((v, k) for k, v in totals.items() if k[0] == game_id), reverse=True)
        whole = sum(v[0] for v, _ in items)
        print(f'{game_id}: whole walk-forward of all {len(items)} variants, estimated: {whole / 60:.1f} minutes (serial)')
        running = 0
        for (area, last_cost, count), (_, family, variant) in items[:12]:
            running += area
            print(f'    {family}/{variant}: {area / 60:6.2f} min ({100 * area / whole:4.1f} per cent; running '
                  f'{100 * running / whole:5.1f}); {count} targets; its last target {last_cost:.2f} s')
        longest = items[0][0][0]
        print(f'    the longest single variant is {100 * longest / whole:.0f} per cent of the whole: variant-level '
              f'parallelism can do no better than {whole / longest:.1f} times here, however many workers')
    json.dump({'/'.join(k): v for k, v in totals.items()}, open(workdir / 'curve.json', 'w'))


if __name__ == '__main__':
    if sys.argv[1] == 'cost':
        cost(Path(sys.argv[2]))
    elif sys.argv[1] == 'curve':
        curve(Path(sys.argv[2]))
    else:
        pool(Path(sys.argv[2]), int(sys.argv[3]))
