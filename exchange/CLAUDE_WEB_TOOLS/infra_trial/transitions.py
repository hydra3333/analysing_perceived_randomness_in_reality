"""The trial's step 4: today's released software and the moved software, each through its OWN commands, on invented trees.

Everything here is under one throwaway folder. The software is copied from two worktrees: OLD (db9820c4, the software of release
RELEASE_3900X_20261228_182022, in QA, PROD and the i5 today) and NEW (the trial). The results updater is replaced by a stub that
only raises, before anything is started; every job here is run without it. The draws are invented (tests/research_fixtures.py).
Usage: python3 -B transitions.py <OLD's a_p_r_i_r_DEV> <NEW's a_p_r_i_r_DEV> <the throwaway folder>
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

OLD, NEW, ROOT = (Path(word).resolve() for word in sys.argv[1:4])
assert '/tmp/' in str(ROOT) and not ROOT.exists(), 'a new folder under /tmp'
ROOT.mkdir(parents=True)
sys.path[:0] = [str(NEW / 'src'), str(NEW / 'src/methods'), str(NEW), str(NEW / 'tests')]
import research_fixtures as fx                                                      # noqa: E402

STUB = '"""A stub: the trial never fetches anything."""\nraise RuntimeError("the results updater is not in this trial")\n'
MOVED = [f'src/research/{name}.py' for name in ('settings', 'tree_lock', 'package_list', 'installed_record', 'db_record',
                                                'backup', 'backup_exclude')] + ['DB/system/db_times.py']
results = []


def check(name: str, good, detail='') -> None:
    results.append(bool(good))
    print(f'  {"PASS" if good else "FAULT"}  {name}' + (f'   [{detail}]' if detail and not good else ''), flush=True)


def run(command, cwd=None, quiet=True) -> tuple:
    done = subprocess.run([str(word) for word in command], capture_output=True, text=True, cwd=str(cwd or ROOT), timeout=1800,
                          env={key: value for key, value in os.environ.items() if not key.startswith('PYTHON')},
                          input='')
    text = done.stdout + done.stderr
    if not quiet:
        print(text)
    return done.returncode, text


def give_environment(tree: Path, role: str) -> None:
    """The settings, a .venv that is this machine's Python with its packages, and the dependency script's record."""
    (tree / 'ENVIRONMENT.ini').write_text(fx.settings_text(role, ROOT / 'backups' / tree.name), encoding='utf-8', newline='\r\n')
    scripts = tree / '.venv' / 'bin'
    scripts.mkdir(parents=True, exist_ok=True)
    if not (scripts / 'python').exists():
        (scripts / 'python').symlink_to(Path(sys.executable).resolve())
    (tree / '.venv/pyvenv.cfg').write_text(f'home = {Path(sys.executable).resolve().parent}\ninclude-system-site-packages = true\n')
    record = tree / 'transitory_data/dependency_snapshots/environment_20261230_200000_1.txt'
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_bytes(b'numpy==2\r\n')


def python(tree: Path) -> Path:
    return tree / '.venv/bin/python'


def make_dev(source: Path, name: str) -> Path:
    """An invented DEV with one side's real software but the updater, two toy methods, and DB without the owner's list."""
    dev = ROOT / name
    leave = shutil.ignore_patterns('__pycache__', 'E_*', 'results', 'source_data', 'I_AM_INSTALLABLE', '*.html',
                                   'DB_INSTALL_OWNER.ini', 'e.py', 'cpu_topology_tester', 'tests', 'method_template')
    shutil.copytree(source, dev, ignore=leave)
    # A report's study folders are E_nnn too (src/reporting/studies): they are software of the reporting part.
    shutil.rmtree(dev / 'src/reporting')
    shutil.copytree(source / 'src/reporting', dev / 'src/reporting', ignore=shutil.ignore_patterns('__pycache__'))
    shutil.rmtree(dev / 'src/updater')
    (dev / 'src/updater').mkdir()
    for file in ('__init__.py', 'results_updater.py'):
        (dev / 'src/updater' / file).write_text(STUB if file[0] == 'r' else '', newline='\r\n')
    for toy in ('TOY_A_V1', 'TOY_B_V1'):
        fx.add_toy_variant(dev, 'E_901', toy, games=('POWERBALL', 'OZLOTTO'), behaviour={'reverse': True} if toy == 'TOY_B_V1' else {})
    give_environment(dev, 'DEV')
    return dev


def deploy(dev: Path, *words) -> tuple:
    tool = next(path for path in (dev / 'infrastructure/deploy/dev_command.py', dev / 'deploy/dev_command.py') if path.is_file())
    return run([python(dev), '-I', '-B', '-u', tool, *words], cwd=dev)


def release_of(dev: Path, names=('ALL', 'INFRA', 'DB')) -> Path:
    """Make_Installable, Make_Release, and the ZIP unpacked whole. Returns the unpacked release."""
    time.sleep(1.1)                                         # a release's name carries its second
    code, said = deploy(dev, 'make_installable', *names)
    assert code == 0, said
    out = ROOT / f'transfer_{len(list(ROOT.glob("transfer_*")))}'
    out.mkdir()
    code, said = deploy(dev, 'make_release', str(out))
    assert code == 0, said
    path = next(out.glob('RELEASE_*.zip'))
    with zipfile.ZipFile(path) as archive:
        archive.extractall(out)
    return out / path.stem


def start(release: Path, program: str, *words) -> tuple:
    """A start program as its BAT starts it: this machine's own Python, which hands over to the tree's."""
    return run([sys.executable, '-I', '-B', '-u', release / program, *words], cwd=release)


def new_tree(release: Path, name: str) -> Path:
    """A fresh tree as the checklist makes it: install, the pause, the environment, install again."""
    tree = ROOT / name
    tree.mkdir()
    code, said = start(release, 'Install_Release.py', tree)
    assert code == 6, said
    give_environment(tree, name.split('_')[-1])
    code, said = start(release, 'Install_Release.py', tree)
    assert code == 0, said
    return tree


def draws(tree: Path) -> None:
    fx.write_results(tree, 'POWERBALL', fx.LAST_AT_START)
    fx.write_results(tree, 'OZLOTTO', fx.get_profile('OZLOTTO').first_draw + 12)


def command(tree: Path, *words) -> tuple:
    return run([python(tree), '-I', '-B', '-u', tree / 'src/research_command.py', *words], cwd=tree)


def job(tree: Path) -> tuple:
    return command(tree, 'research', '--no-update')


def science(tree: Path) -> dict:
    """Every file of the results the science makes, by its content; what says when and with which engine it was made set apart (the
    time and the tree in each line's envelope, and the two files that name the engine)."""
    found = {}
    for path in sorted((tree / 'results/research').rglob('*')):
        if path.is_file() and path.name not in ('made_times.csv', 'INFRASTRUCTURE', 'SCIENCE_IDENTITY.json') and 'reports' not in path.parts:
            found[path.relative_to(tree).as_posix()] = hashlib.sha256(re.sub(
                rb'"computed_in": ?\{[^}]*\}|"time": ?"[^"]*"', b'', path.read_bytes())).hexdigest()
    return found


def work_of(said: str) -> dict:
    """What a job says it wrote for each game: {'POWERBALL': (forecasts, scores), 'OZLOTTO': (...)}."""
    return {game: (int(forecasts), int(scores)) for game, forecasts, scores in
            re.findall(r'(\w+): finished\..*?written: (\d+) forecasts, (\d+) scores', said)}


def written_at(tree: Path) -> dict:
    """When each forecast and score file of both games was last written. Both games must have some of both, or it says nothing."""
    found = {path.relative_to(tree).as_posix(): path.stat().st_mtime_ns for name in ('forecasts.jsonl', 'scores.jsonl')
             for path in (tree / 'results/research').glob(f'*/variants/*/*/{name}')}
    for game in ('POWERBALL', 'OZLOTTO'):
        for name in ('forecasts', 'scores'):
            assert [path for path in found if f'/{game}/' in path and path.endswith(f'{name}.jsonl')], (tree, game, name)
    return found


def contents(tree: Path) -> dict:
    """Every file of a tree but its .venv, by its bytes."""
    return {path.relative_to(tree).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest() for path in tree.rglob('*')
            if path.is_file() and '.venv' not in path.relative_to(tree).parts}


NOTHING, BOTH = {'POWERBALL': (0, 0), 'OZLOTTO': (0, 0)}, ('POWERBALL', 'OZLOTTO')


def record(tree: Path) -> dict:
    return json.loads((tree / 'records/INSTALLED.json').read_bytes())


def old_layout(tree: Path) -> bool:
    return (tree / 'src/research/settings.py').is_file() and not (tree / 'infrastructure').exists()


def new_layout(tree: Path) -> bool:
    return (tree / 'infrastructure/shared/settings.py').is_file() and not any((tree / name).exists() for name in MOVED) \
        and not (tree / 'infrastructure/installer').exists() and not (tree / 'infrastructure/deploy').exists()


def db_starts(tree: Path) -> tuple:
    """DB_STATUS's own program words: does a DB program of the tree start and speak (its usage), not end in a trace?"""
    code, said = run([python(tree), '-I', '-B', '-u', tree / 'DB/system/db_build.py'], cwd=tree)
    return 'Traceback' not in said, said


def newest_backup(tree: Path) -> Path:
    return max((ROOT / 'backups' / tree.name).glob('*.zip'), key=lambda path: path.stat().st_mtime_ns)


def tail(said: str, count: int = 6) -> str:
    return ' | '.join(line.strip() for line in said.strip().split('\n')[-count:])[:900]


if __name__ == '__main__':
    exec(compile(Path(__file__).with_name('transitions_steps.py').read_text(), 'transitions_steps.py', 'exec'))
