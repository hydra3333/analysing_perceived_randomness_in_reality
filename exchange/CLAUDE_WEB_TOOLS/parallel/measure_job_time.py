"""Where does a research job's time go? (Claude, multiprocessing design investigation, step 1; 3 December 2026)

NOT part of the living system and not a result of the project. Invented draws only (the test fixtures' generator):
it reads no results file of either game and changes nothing in a_p_r_i_r_DEV. It copies DEV's src/methods into a
temporary invented tree, then runs the engine's own research job there three times, with the updater left out and
the real backup at the end:

    A  a first job: every forecast and score of every method made from nothing (as a full recalculation);
    B  the same job again at once: nothing new to calculate (the case that took about 12 minutes on the 3900X);
    C  one new draw added to each game, then the job (a draw night).

Each phase of the job is timed by wrapping the job's own functions (nothing in them is changed): reading the game,
the forecasts (the methods' calculation, its checks and the writing of the lists: the calculation is nearly all of
it), the scoring, the two OV-1 series, the reporting part (with its own timing counters), the job log and the
backup.

    python -I -B measure_job_time.py <empty work folder> [A|B|C|R|D|M ...]

R, D and M follow A, B and C in the same work folder: Run_Reports ALL (every draw's reports, coverage complete);
then one more new draw with that coverage; then a family added (an install), with that coverage.

Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:tests (as the test suite is run).
"""
import json
import os
import platform
import shutil
import sys
import time
from collections import defaultdict
from pathlib import Path

DEV = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
LAST = {'POWERBALL': 1593, 'OZLOTTO': 1711}             # as on file in the owner's trees on 3 December
GAMES = ('POWERBALL', 'OZLOTTO')

seconds = defaultdict(float)
calls = defaultdict(int)
report_counters = {}


def timed(module, name: str, label: str):
    """Wrap module.name so that its time is added to seconds[label]; the function itself is not changed."""
    original = getattr(module, name)

    def wrapper(*args, **kwargs):
        started = time.perf_counter()
        try:
            return original(*args, **kwargs)
        finally:
            seconds[label] += time.perf_counter() - started
            calls[label] += 1
    setattr(module, name, wrapper)


def install_timers() -> None:
    from research import research_job, backup, science_identity
    from reporting import report_job
    timed(research_job, 'settle_infrastructure', 'settle the engine fingerprint')
    timed(research_job, 'open_game', 'read the game (results, lists, states)')
    timed(research_job, 'append_forecasts', 'forecasts: whole step (calculation + checks + writing)')
    timed(research_job, 'append_scores', 'scores: whole step')
    timed(research_job, 'make_series', 'OV-1 series (both)')
    timed(science_identity, 'write_identity', 'science identity')
    timed(research_job, 'write_job_log', 'job log')
    timed(backup, 'make_backup', 'backup ZIP')
    original = report_job.make_reports

    def reports(records, *args, **kwargs):
        started = time.perf_counter()
        try:
            counts = original(records, *args, **kwargs)
        finally:
            seconds['reporting part (whole)'] += time.perf_counter() - started
        report_counters[records.game_id] = {key: (round(value, 1) if isinstance(value, float) else value)
                                            for key, value in counts.items()}
        return counts
    report_job.make_reports = reports


def make_tree(work: Path) -> Path:
    import research_fixtures as fx
    tree = fx.make_tree(work / 'measure_DEV', 'DEV')
    only = os.environ.get('MEASURE_FAMILIES')          # for a quick trial of the tool: e.g. E_002,E_003
    skip = (lambda folder, names: [n for n in names if n.startswith('E_') and n not in only.split(',')]
            if Path(folder) == DEV / 'src' / 'methods' else []) if only else (lambda folder, names: [])
    shutil.copytree(DEV / 'src' / 'methods', tree / 'src' / 'methods', dirs_exist_ok=True,
                    ignore=lambda folder, names: list(shutil.ignore_patterns(
                        '__pycache__', 'I_AM_INSTALLABLE', 'IN_PLACE_SINCE')(folder, names)) + skip(folder, names))
    for game_id, last in LAST.items():
        fx.write_results(tree, game_id, last)
    return tree


def size_of(folder: Path) -> tuple:
    files = [path for path in folder.rglob('*') if path.is_file()]
    return len(files), sum(path.stat().st_size for path in files)


def run(tree: Path, label: str) -> dict:
    import research_fixtures as fx
    from research import backup
    seconds.clear(), calls.clear(), report_counters.clear()
    said = []
    started = time.perf_counter()
    code, said = fx.run_job(tree, GAMES, backup=backup.make_backup)
    total = time.perf_counter() - started
    endings = [line for line in said if ': finished' in line or 'STOP' in line or 'WARNING' in line][:6]
    from reporting import printouts
    reports_n = reports_b = 0
    for game_id in GAMES:
        folder = printouts.reports_root(tree, game_id)
        if folder.is_dir():
            n, b = size_of(folder)
            reports_n, reports_b = reports_n + n, reports_b + b
    research_n, research_b = size_of(tree / 'results' / 'research')
    backups = sorted(Path(tree.parent).rglob('*_after_job.zip'), key=lambda p: p.stat().st_mtime)
    return {'run': label, 'exit': code, 'total seconds': round(total, 1),
            'phases (seconds; calls)': {k: [round(v, 1), calls[k]]
                                        for k, v in sorted(seconds.items(), key=lambda kv: -kv[1])},
            'reporting part counters': report_counters,
            'files after the job (count, bytes)': {'reports': [reports_n, reports_b],
                                                   'results/research': [research_n, research_b]},
            'newest backup bytes': backups[-1].stat().st_size if backups else None,
            'endings': endings}


def say(text: str, log: Path) -> None:
    print(text, flush=True)
    with open(log, 'a', encoding='ascii') as stream:
        stream.write(text + '\n')


def main() -> None:
    work = Path(sys.argv[1]).resolve()
    log = Path(os.environ.get('MEASURE_LOG', work.parent / f'{work.name}_timings.txt'))
    wanted = sys.argv[2:] or ['A', 'B', 'C']
    sys.setrecursionlimit(10000)
    say(json.dumps({'python': sys.version.split()[0], 'platform': platform.platform(), 'cpus': os.cpu_count(),
                      'last draws': LAST}), log)
    install_timers()
    tree = work / 'measure_DEV'
    if 'A' in wanted or not tree.exists():
        if work.exists():
            shutil.rmtree(work)
        work.mkdir(parents=True)
        tree = make_tree(work)
    if 'A' in wanted:
        say(json.dumps(run(tree, 'A: first job, everything made'), indent=1), log)
    if 'B' in wanted:
        say(json.dumps(run(tree, 'B: again at once, nothing new'), indent=1), log)
    if 'C' in wanted:
        import research_fixtures as fx
        for game_id, last in LAST.items():
            fx.write_results(tree, game_id, last + 1, version=2)
        say(json.dumps(run(tree, 'C: one new draw in each game'), indent=1), log)
    more(work, log, wanted)


def run_reports_all(tree: Path, label: str) -> dict:
    """Run_Reports.bat ALL in the invented tree: every scored draw's ranking reports, which also makes the coverage
    complete, so that later jobs keep every draw's reports (as the owner's trees appear to hold)."""
    import research_fixtures as fx
    from reporting import report_job, printouts
    seconds.clear(), calls.clear(), report_counters.clear()
    said = []
    started = time.perf_counter()
    with fx.ImportPath(tree):
        code = report_job.run_reports(tree, GAMES, report_job.Request(mode=report_job.ALL),
                                      now=lambda: fx.FIXED_TIME, say=said.append)
    total = time.perf_counter() - started
    reports_n = reports_b = 0
    for game_id in GAMES:
        n, b = size_of(printouts.reports_root(tree, game_id))
        reports_n, reports_b = reports_n + n, reports_b + b
    return {'run': label, 'exit': code, 'total seconds': round(total, 1),
            'phases (seconds; calls)': {k: [round(v, 1), calls[k]]
                                        for k, v in sorted(seconds.items(), key=lambda kv: -kv[1])},
            'reporting part counters': report_counters,
            'files after (count, bytes)': {'reports': [reports_n, reports_b]},
            'said': [line for line in said if 'seconds' in line or 'END' in line or 'REFUSED' in line][:6]}


def more(work: Path, log: Path, wanted: list) -> None:
    """R: Run_Reports ALL (every draw's reports; coverage complete). D: one more new draw, with that coverage.
    M: a new method added (one family's folder copied in under a new name), with that coverage: as at an install."""
    import research_fixtures as fx
    tree = work / 'measure_DEV'
    if 'R' in wanted:
        say(json.dumps(run_reports_all(tree, 'R: Run_Reports ALL (every draw; coverage complete)'), indent=1), log)
    if 'D' in wanted:
        for game_id, last in LAST.items():
            fx.write_results(tree, game_id, last + 2, version=3)
        say(json.dumps(run(tree, 'D: one more new draw, every draw\'s reports held'), indent=1), log)
    if 'M' in wanted:
        source = tree / 'src' / 'methods' / 'E_045'
        target = tree / 'src' / 'methods' / 'E_945'
        shutil.copytree(source, target, ignore=shutil.ignore_patterns('__pycache__'))
        for path in target.rglob('*'):
            if path.is_file() and path.suffix in ('.py', '.json'):
                path.write_text(path.read_text(encoding='utf-8').replace('E_045', 'E_945'), encoding='utf-8')
        say(json.dumps(run(tree, 'M: one family (E_045 copied as E_945) added, every draw\'s reports held'),
                       indent=1), log)


if __name__ == '__main__':
    main()
