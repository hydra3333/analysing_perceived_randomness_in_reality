"""TASK_T056's program tried out in the cloud, on Linux: the same cases, each BAT line put as the Python line that BAT starts.

A TRIAL OF THE PROGRAM ITSELF, NEVER WINDOWS EVIDENCE: no BAT runs, a symbolic link stands in for a junction, and icacls is a
listing that is refused. It shows that the cases are thought out right and that the software does what they expect.
Usage: python3 -B cloud_t056.py <the inbox> <the repository> <a new throwaway folder>"""
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

INBOX, REPOSITORY, ROOT = (Path(word).resolve() for word in sys.argv[1:4])
sys.path.insert(0, str(INBOX))
import REHEARSAL_HELPER as helper                                                   # noqa: E402
helper.SCRATCH_ROOT = ROOT
import TASK_T053_db_check as before                                                 # noqa: E402
import TASK_T056_layout_check as task                                               # noqa: E402

os.path.isjunction = os.path.islink                         # a symbolic link stands in for a junction
real_rmdir = Path.rmdir
Path.rmdir = lambda self: self.unlink() if self.is_symlink() else real_rmdir(self)
SITE = f'lib/python{sys.version_info.major}.{sys.version_info.minor}/site-packages'
# In each tree's Python: a folder named in closed.txt may not be listed; a file named in held.txt may not be removed or replaced.
PLANTED = '''import os
_scandir, _unlink, _replace = os.scandir, os.unlink, os.replace
def _named(word):
    try:
        return open({root!r} + "/" + word).read()
    except OSError:
        return ""
def scandir(path="."):
    if os.fspath(path) == _named("closed.txt"):
        raise PermissionError(13, "Access is denied", os.fspath(path))
    return _scandir(path)
def unlink(path, **words):
    if os.fspath(path) == _named("held.txt"):
        raise PermissionError(13, "The process cannot access the file because it is being used by another process", os.fspath(path))
    return _unlink(path, **words)
os.scandir, os.unlink = scandir, unlink
'''


class Held:
    """`open` as the program uses it to hold a file: while it is open, the trees' Pythons cannot remove it."""
    def __init__(self, path, mode='r'):
        self.file = open(path, mode)
        (ROOT / 'held.txt').write_text(str(path))

    def __enter__(self):
        return self.file

    def __exit__(self, *fault):
        self.file.close()
        (ROOT / 'held.txt').unlink()


task.open = Held


def environment(tree: Path) -> None:
    (tree / '.venv/bin').mkdir(parents=True, exist_ok=True)
    (tree / '.venv/bin/python').symlink_to(Path(sys.executable).resolve())
    (tree / '.venv/pyvenv.cfg').write_text(f'home = {Path(sys.executable).resolve().parent}\ninclude-system-site-packages = true\n')
    (tree / '.venv' / SITE).mkdir(parents=True)
    (tree / '.venv' / SITE / 'planted_by_the_trial.py').write_text(PLANTED.replace('{root!r}', repr(str(ROOT))))
    (tree / '.venv' / SITE / 'planted.pth').write_text('import planted_by_the_trial\n')
    record = tree / 'transitory_data/dependency_snapshots/environment_20261230_200000_1.txt'
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_bytes(b'numpy==2\r\n')


def run(*command, cwd=None) -> tuple:
    clean = {key: value for key, value in os.environ.items() if not key.startswith('PYTHON')}
    done = subprocess.run([str(word) for word in command], capture_output=True, text=True, cwd=cwd, env=clean, input='')
    return done.returncode, done.stdout + done.stderr


def helper_bat(path: Path) -> tuple:
    """What one of the owner's helpers does, read from its stand-in's own lines."""
    text = path.read_bytes().decode('ascii')
    assert 'choice' not in re.sub(r'(?m)^rem.*$', '', text)
    place = {word: Path(re.search(rf'(?m)^set "{word}=([^"]*)"', text)[1]) for word in ('TRANSFER', 'PARENT', 'TARGET')}
    zip_path = sorted(place['TRANSFER'].glob('RELEASE_*.zip'))[-1]
    release = place['PARENT'] / zip_path.stem
    if not release.is_dir():
        shutil.unpack_archive(zip_path, place['PARENT'])
    said = [f'Release ZIP : {zip_path}\n']
    acts = [['Install_Release.py', '--check']]
    if path.name[0] == '2':
        acts += [['Install_Release.py', place['TARGET'], '--show'], ['Install_Release.py', place['TARGET']]]
    else:
        backup = sorted(Path(re.search(r'(?m)^set "BACKUPS=([^"]*)"', text)[1]).glob('PROD_*_after_job.zip'))[-1]
        scope = 'both' if path.name[0] == '3' else 'data'
        said.append(f'Backup: {backup}\n')
        acts += [['Copy_From_Backup.py', '--check', backup, place['TARGET']], ['Copy_From_Backup.py', backup, place['TARGET'], scope, '--show'],
                 ['Copy_From_Backup.py', backup, place['TARGET'], scope]]
    for name, *words in acts:
        code, text = run(sys.executable, '-I', '-B', '-u', release / name, *words, cwd=release)
        said.append(text)
        if code:
            return code, ''.join(said)
    return 0, ''.join(said) + 'DONE:'


def studies(tree: Path) -> tuple:
    """Run_Studies.bat: the one study, and its warning."""
    code, said = run(tree / '.venv/bin/python', '-I', '-B', '-u', tree / 'src/reporting/studies/E_068/study_e68.py', cwd=tree)
    return (1, f'{said}\nWARNING: study E_68 did not end cleanly (exit code {code}); its lines above say why.\n') if code else (0, said)


def stands_for(words: list) -> tuple:
    """The Linux line for one BAT line. Returns (exit code, text)."""
    path = Path(words[0])
    if words[0] == 'md':
        Path(words[1]).mkdir(parents=True)
        return 0, ''
    if words[0] == 'move':
        for found in sorted(Path(words[1]).parent.glob(Path(words[1]).name)):
            found.rename(Path(words[2]) / found.name)
        return 0, ''
    if words[0] == 'mklink':
        os.symlink(words[3], words[2], target_is_directory=True)
        return 0, 'link made'
    if words[0] == 'icacls':
        closed = ROOT / 'closed.txt'
        closed.write_text(words[1]) if '/deny' in words else closed.unlink()
        return 0, 'done'
    tree, name = path.parent, path.name
    python = tree / '.venv/bin/python'
    if name == 'python.exe':
        tree = path.parents[2]
        if words[3].endswith('REHEARSAL_HELPER.py'):         # its one folder is this trial's, not D:
            return run(tree / '.venv/bin/python', '-I', '-B', '-c', f'import sys; sys.path.insert(0, {str(INBOX)!r}); import REHEARSAL_HELPER as h; '
                       f'from pathlib import Path; h.SCRATCH_ROOT = Path({str(ROOT)!r}); sys.exit(h.main({words[4:]!r}))')
        return run(tree / '.venv/bin/python', *words[1:])
    if name == 'create_venv.bat':
        environment(tree)
        return 0, '[VENV] SUCCESS'
    if name == 'install_upgrade_dependencies_into_venv.bat':
        return 0, '[DEPS] SUCCESS'
    if path.parent.name == 'helpers':
        return helper_bat(path)
    if name in ('Install_Release.bat', 'Copy_From_Backup.bat'):
        return run(sys.executable, '-I', '-B', '-u', path.with_suffix('.py'), *words[1:], cwd=tree)
    if name in ('Make_Installable.bat', 'Make_Release.bat'):
        tool = next(p for p in (tree / 'infrastructure/deploy/dev_command.py', tree / 'deploy/dev_command.py') if p.is_file())
        return run(python, '-I', '-B', '-u', tool, name[:-4].lower(), *words[1:], cwd=tree)
    if name == 'Backup.bat':
        return run(python, '-I', '-B', '-u', tree / 'src/research_command.py', 'backup', *words[1:], cwd=tree)
    if name == 'Run_Research.bat':                          # a clean job goes on to the studies; its exit code is the job's own
        code, said = run(python, '-I', '-B', '-u', tree / 'src/research_command.py', 'research', *words[1:], cwd=tree)
        return (code, said) if code else (0, said + studies(tree)[1])
    if name == 'Run_Studies.bat':
        return studies(tree)
    if name == 'AV_RUN.bat':
        return run(tree.parent.parent / '.venv/bin/python', '-I', '-B', '-u', tree / 'av_run.py', *words[1:], cwd=tree)
    if name == 'DB_BUILD.bat':
        return run(tree.parent / '.venv/bin/python', '-I', '-B', '-u', tree / 'system/db_build.py', *words[1:], cwd=tree)
    raise ValueError(f'no stand-in for {words}')


def typed(self, line, cwd, given=None):
    code, said = stands_for(shlex.split(line.replace('\\', '/') if line.startswith(('md ', 'move ')) else line))
    print(f'  typed: {line.replace(str(ROOT), "...")}')
    if '--all' in os.environ.get('T056', '') or code not in (0, 2, 6, 7):
        print('\n'.join(f'  | {text}' for text in said.splitlines()))
    else:
        print('\n'.join(f'  | {text[:260]}' for text in said.splitlines() if re.search(r'REFUSED|FAILED|DONE|RESULT|NOTE|WARNING|UNCERTAIN|E_68 study|made:', text)))
    print(f'  exit code: {code}')
    return code, said


before.Check.typed = typed
folder = ROOT / 'T056'
folder.mkdir(parents=True)
names = subprocess.run(['git', '-C', str(REPOSITORY), 'ls-files', 'a_p_r_i_r_DEV'], capture_output=True, text=True, check=True).stdout
(folder / 'files.txt').write_text(names)
steps = [('software', str(REPOSITORY)), ('settings', 'DEV'), ('environment', 'DEV'), ('before',), ('settings', 'QA'), ('settings', 'PROD'),
         ('environment', 'QA'), ('environment', 'PROD'), ('today',), ('pull',), ('receive', str(REPOSITORY)), ('links',)]
for command, *more in steps:
    print(f'\n##### {command} {" ".join(more)}', flush=True)
    code = task.main([command, str(folder), *more])
    print(f'EXIT {code}', flush=True)
    if code:
        sys.exit(f'the trial ends here: {command}')
