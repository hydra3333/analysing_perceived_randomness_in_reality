"""The trial's step 1: move the files of the owner's grouping on a THROWAWAY copy of the tree, and change what names them.
(Joint turn 4, 30 December 2026. It refuses to run in the repository itself.)

infrastructure/shared      settings, tree_lock, package_list, installed_record, db_record, command_times (was DB/system/db_times),
                           parts (new: the launchers' list and fingerprint, taken out of research/code_identity.py)
infrastructure/backup      backup, backup_exclude
infrastructure/installer   installer/            infrastructure/deploy   deploy/
Only places and names change here; what the new folders mean to a release, an install and a copy is step 2.
Usage: python3 -B move.py <the throwaway copy's a_p_r_i_r_DEV>
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
assert '/tmp/' in str(ROOT), 'only on a throwaway copy'
SHARED = ('settings', 'tree_lock', 'package_list', 'installed_record', 'db_record')
BACKUP = ('backup', 'backup_exclude')
HOME = {**dict.fromkeys(SHARED, 'shared'), **dict.fromkeys(BACKUP, 'backup')}
# The name each folder is imported by: in full, so that a file of the owner's called shared.py or backup.py is never hidden by ours.
PACKAGE = {'shared': 'infrastructure.shared', 'backup': 'infrastructure.backup'}
NAMES = '|'.join(sorted(HOME, key=len, reverse=True))


def git(*words):
    subprocess.run(['git', *words], cwd=ROOT, check=True)


def split_imports(text: str) -> str:
    """Every "from research import a, b" that brings something that moved, parted by where each now lives."""
    lines = text.split('\n')
    nodes = [node for node in ast.walk(ast.parse(text)) if isinstance(node, ast.ImportFrom) and node.module == 'research'
             and any(alias.name in HOME for alias in node.names)]
    for node in sorted(nodes, key=lambda node: -node.lineno):
        indent = lines[node.lineno - 1][:node.col_offset]
        tail = lines[node.end_lineno - 1][node.end_col_offset:].strip()
        by_home = {}
        for alias in node.names:
            by_home.setdefault(HOME.get(alias.name, 'research'), []).append(
                alias.name + (f' as {alias.asname}' if alias.asname else ''))
        lines[node.lineno - 1:node.end_lineno] = [
            f'{indent}from {PACKAGE.get(home, home)} import {", ".join(names)}' + (f'  {tail}' if tail else '')
            for home, names in sorted(by_home.items())]
    return '\n'.join(lines)


def rewritten(name: str, text: str) -> str:
    """A file's text with every name of something that moved put right."""
    if name.endswith('.py') and re.search(r'from research import', text):
        text = split_imports(text)
    text = re.sub(rf'\bresearch\.({NAMES})\b', lambda m: f'{PACKAGE[HOME[m.group(1)]]}.{m.group(1)}', text)
    text = re.sub(rf'(src([\\/]+))?research([\\/]+)({NAMES})\.py',
                  lambda m: f'infrastructure{m.group(3)}{HOME[m.group(4)]}{m.group(3)}{m.group(4)}.py', text)
    # the clock
    text = re.sub(r'DB([\\/]+)system\1db_times\.py', lambda m: f'infrastructure{m.group(1)}shared{m.group(1)}command_times.py', text)
    if name.endswith('.py'):
        text = re.sub(r'(?m)^(\s*)import db_times\b', r'\1from infrastructure.shared import command_times', text)
        text = text.replace("'DB' / 'system' / 'db_times.py'", "'infrastructure' / 'shared' / 'command_times.py'")
        text = text.replace("'tree' / 'DB' / 'system' / 'db_times.py'", "'tree' / 'infrastructure' / 'shared' / 'command_times.py'")
    text = re.sub(r'\bdb_times\b', 'command_times', text)
    # deploy's place
    text = re.sub(r'(?<![\w/\\])deploy([\\/]+)(?=[a-z_]+\.py)', lambda m: f'infrastructure{m.group(1)}deploy{m.group(1)}', text)
    if name.endswith('.py'):
        text = text.replace("DEPLOY_FOLDER = 'deploy'", "DEPLOY_FOLDER = 'infrastructure/deploy'")
        text = re.sub(r"/ 'deploy'", "/ 'infrastructure' / 'deploy'", text)
        text = re.sub(r"(?<=[(,] )'deploy'(?=[,)])|(?<=\()'deploy'(?=,)", "'infrastructure/deploy'", text)
        # the import path: the tree itself beside src, wherever src is put on it (for the package infrastructure)
        text = text.replace("'src', 'src/methods',", "'src', 'src/methods', '.',")
        text = re.sub(r"(\b[A-Za-z_.]+) / 'src', \1 / 'src' / 'methods'(?=[,)])",
                      lambda m: f"{m.group(0)}, {m.group(1)}", text)
        text = re.sub(r"(\b[A-Z_]+) / 'src' / 'methods', \1 / 'src'(?=[,)])", lambda m: f"{m.group(0)}, {m.group(1)}", text)
        text = re.sub(r"\[str\(([A-Z_]+) / 'src'\)\]", r"[str(\1 / 'src'), str(\1)]", text)
        text = re.sub(r"'IMPORT_FOLDERS', \(([A-Z_]+) / 'src',\)", r"'IMPORT_FOLDERS', (\1 / 'src', \1)", text)
        text = text.replace("str(RELEASE / 'tree' / 'src' / 'methods')]", "str(RELEASE / 'tree' / 'src' / 'methods'),\n"
                            "                    str(RELEASE / 'tree')]")
    if name.startswith('infrastructure/deploy/'):
        text = text.replace('Path(__file__).resolve().parents[1]', 'Path(__file__).resolve().parents[2]')
    return text


if __name__ == '__main__':
    for folder in ('shared', 'backup'):
        (ROOT / 'infrastructure' / folder).mkdir(parents=True)
    for module, home in HOME.items():
        git('mv', f'src/research/{module}.py', f'infrastructure/{home}/{module}.py')
    git('mv', 'DB/system/db_times.py', 'infrastructure/shared/command_times.py')
    git('mv', 'installer', 'infrastructure/installer')
    git('mv', 'deploy', 'infrastructure/deploy')
    for folder, words in (('shared', 'What the commands, the backup, the installer, DB and the reports have in common in running a tree.'),
                          ('backup', 'Making a backup of a tree, and what the owner\'s list leaves out of it.')):
        (ROOT / 'infrastructure' / folder / '__init__.py').write_bytes(f'"""{words}"""\r\n'.encode())
    # the launchers' list and its fingerprint leave the engine's file
    identity = ROOT / 'src/research/code_identity.py'
    text = identity.read_bytes().decode().replace('\r\n', '\n')
    listed = text[text.index('# The root files of every tree that run:'):text.index('def sha256_of_file')].rstrip('\n')
    start = text.index('def launchers_fingerprint')
    function = text[start:text.index('\n\n\ndef ', start)]
    text = text.replace(listed + '\n\n\n', '\n', 1).replace(function + '\n\n\n', '', 1)
    identity.write_bytes(text.replace('\n', '\r\n').encode())
    (ROOT / 'infrastructure/shared/parts.py').write_bytes((
        '"""The root files of a tree that run, and their fingerprint; and the two folders of infrastructure a tree is given."""\n'
        'from __future__ import annotations\n\nimport hashlib\nfrom pathlib import Path\n\n'
        'from research.code_identity import sha256_of_file\n\n' + listed + '\n\n\n' + function + '\n').replace('\n', '\r\n').encode())
    changed = 0
    git('add', '-A', '.')
    names = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True).stdout.split('\n')
    for name in names:
        if not name.endswith(('.py', '.bat', '.md', '.txt', '.ini')) or name.startswith(('results/', 'cpu_topology_tester/')):
            continue
        before = (ROOT / name).read_bytes().decode('utf-8')
        after = rewritten(name, before.replace('\r\n', '\n'))
        if '\r\n' in before:
            after = after.replace('\n', '\r\n')
        if after != before:
            (ROOT / name).write_bytes(after.encode('utf-8'))
            changed += 1
    print(f'{changed} files changed')
