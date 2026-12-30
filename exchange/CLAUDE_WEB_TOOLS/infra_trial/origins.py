"""The trial's step 5: started from another folder, does every program of a tree load the project's modules from that tree alone, each
under one name? And do a build of the results database and a query of it work in a QA of the new layout?
Usage: python3 -B origins.py <the folder transitions.py made>"""
import json
import os
import subprocess
import sys
import sysconfig
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
SHOW = '''import atexit, json, runpy, sys
def show():
    files = {name: getattr(module, "__file__", None) for name, module in list(sys.modules.items())}
    parent = sys.modules.get("infrastructure")
    print("\\nORIGINS " + json.dumps({name: file for name, file in files.items() if file}))
    print("PARENT " + json.dumps([list(parent.__path__), getattr(parent, "__file__", None)] if parent else None))
atexit.register(show)
sys.argv = ARGV
runpy.run_path(sys.argv[0], run_name="__main__")
'''
LIBRARY = tuple(str(Path(path).resolve()) for path in {sysconfig.get_paths()['stdlib'], sysconfig.get_paths()['purelib'],
                                                      '/usr/lib/python3', '/usr/local/lib', '/usr/lib'})
faults = 0


def look(title: str, tree: Path, home: Path, *words) -> str:
    """Run one program and list where its modules came from: all but Python's own must lie under home."""
    global faults
    code = SHOW.replace('ARGV', repr([str(word) for word in words]))
    done = subprocess.run([str(tree / '.venv/bin/python'), '-I', '-B', '-u', '-c', code], capture_output=True, text=True, cwd='/', input='',
                          env={k: v for k, v in os.environ.items() if not k.startswith('PYTHON')}, timeout=1200)
    said = done.stdout + done.stderr
    line = next((line for line in done.stdout.split('\n') if line.startswith('ORIGINS ')), None)
    if line is None or 'Traceback' in said:
        faults += 1
        print(f'  FAULT  {title}: {said[-600:]}')
        return said
    found = {name: Path(file).resolve() for name, file in json.loads(line[8:]).items()}
    ours = {name: path for name, path in found.items() if not str(path).startswith(LIBRARY)}
    outside = {name: str(path) for name, path in ours.items() if not path.is_relative_to(home)}
    # The project's modules may lie in these folders of the tree and nowhere else; the parent is the tree's own folder and no file.
    places = ('src', 'infrastructure', 'DB', 'installer', 'tree')
    outside.update({name: str(path) for name, path in ours.items() if path.is_relative_to(home) and path != Path(str(words[0])).resolve()
                    and path.relative_to(home).parts[0] not in places})
    parent = json.loads(next(line for line in done.stdout.split('\n') if line.startswith('PARENT '))[7:])
    if parent and ({Path(path).resolve() for path in parent[0]} != {(home / 'tree' if (home / 'tree').is_dir() else home) / 'infrastructure'} or parent[1]):
        outside['infrastructure'] = str(parent)
    named = [path for name, path in ours.items() if name not in ('__main__', '__mp_main__')]
    twice = sorted({str(path) for path in named if named.count(path) > 1})
    good = not outside and not twice
    faults += not good
    print(f'  {"PASS" if good else "FAULT"}  {title}: {len(ours)} of the project\'s modules, exit {done.returncode}'
          + (f'; OUTSIDE {outside}' if outside else '') + (f'; UNDER TWO NAMES {twice}' if twice else ''))
    return said


if __name__ == '__main__':
    qa, dev = ROOT / 'd_QA', ROOT / 'new_DEV'
    release = max(ROOT.glob('transfer_*/RELEASE_*/RELEASE.json'), key=lambda path: path.stat().st_mtime_ns).parent
    command = qa / 'src/research_command.py'
    look('Run_Research --no-update', qa, qa, command, 'research', '--no-update')
    look('Run_Reports', qa, qa, command, 'reports')
    look('Backup', qa, qa, command, 'backup')
    look('Retire_Method (shown its use)', qa, qa, command, 'retire')
    look('the times', qa, qa, qa / 'infrastructure/shared/command_times.py', 'START', 'Backup')
    said = look('DB_BUILD POWERBALL', qa, qa, qa / 'DB/system/db_build.py', 'POWERBALL')
    print('      ' + ' | '.join(line.strip() for line in said.split('ORIGINS')[0].strip().split('\n')[-3:])[:500])
    sql = ROOT / 'my.sql'
    sql.write_text('SELECT COUNT(*) AS methods FROM sqlite_schema;\n')
    said = look('DB_QUERY', qa, qa, qa / 'DB/system/db_query.py', 'POWERBALL', sql)
    print('      ' + ' | '.join(line.strip() for line in said.split('ORIGINS')[0].strip().split('\n')[-6:])[:500])
    for name in ('db_save', 'db_open', 'db_python', 'db_movie'):
        look(f'{name} (shown its use)', qa, qa, qa / f'DB/system/{name}.py')
    look('AV (shown its use)', qa, qa, qa / 'DB/AV/av_run.py', '--help')
    look('Make_Installable ALL INFRA DB', dev, dev, dev / 'infrastructure/deploy/dev_command.py', 'make_installable', 'ALL', 'INFRA', 'DB')
    look('Who_Uses', dev, dev, dev / 'infrastructure/deploy/dev_command.py', 'who_uses', '_shared\\recurrence_gaps_v1.py')
    look('the SAME proof (shown its use)', dev, dev, dev / 'infrastructure/deploy/compare_science_with_backup.py')
    look('the made definitions CHECK', dev, dev, dev / 'infrastructure/deploy/db_definitions.py', 'CHECK')
    look('the made documents CHECK', dev, dev, dev / 'infrastructure/deploy/db_documents.py', 'CHECK')
    look('Install_Release --check', qa, release, release / 'Install_Release.py', '--check')
    print('all from their own tree, each under one name' if not faults else f'{faults} FAULTS')
