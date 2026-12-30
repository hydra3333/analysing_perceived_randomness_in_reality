"""For each module that moved (RAT-202): every file that used it before and every file that uses it now, read from the code and compared.

Usage: python3 -B callers.py <the a_p_r_i_r_DEV before> <the a_p_r_i_r_DEV after>"""
import ast
import subprocess
import sys
from pathlib import Path

BEFORE, AFTER = (Path(word).resolve() for word in sys.argv[1:3])
SHARED, BACKUP = ('settings', 'tree_lock', 'package_list', 'installed_record', 'db_record'), ('backup', 'backup_exclude')
MOVED = {f'research.{name}': f'infrastructure.shared.{name}' for name in SHARED}
MOVED |= {f'research.{name}': f'infrastructure.backup.{name}' for name in BACKUP} | {'db_times': 'infrastructure.shared.command_times'}
PLACES = {f'src/research/{name}.py': f'infrastructure/shared/{name}.py' for name in SHARED}
PLACES |= {f'src/research/{name}.py': f'infrastructure/backup/{name}.py' for name in BACKUP}
PLACES |= {'DB/system/db_times.py': 'infrastructure/shared/command_times.py'}


def place_now(name: str) -> str:
    """Where a file of the tree before lies now."""
    return PLACES.get(name, f'infrastructure/{name}' if name.startswith(('deploy/', 'installer/')) else name)


def users(root: Path, modules) -> dict:
    """{module: {every Python file that imports it, anywhere in the file, a quoted program's lines apart}}."""
    found = {module: set() for module in modules}
    for name in subprocess.run(['git', 'ls-files', '*.py'], cwd=root, capture_output=True, text=True, check=True).stdout.split():
        for node in ast.walk(ast.parse((root / name).read_bytes())):
            named = {alias.name for alias in node.names} if isinstance(node, ast.Import) else set()
            if isinstance(node, ast.ImportFrom) and node.module:
                named = {node.module} | {f'{node.module}.{alias.name}' for alias in node.names}
            for module in named & set(modules):
                found[module].add(name)
    return found


before, after = users(BEFORE, MOVED), users(AFTER, MOVED.values())
agree = True
for old, new in MOVED.items():
    was, now = {place_now(name) for name in before[old]}, after[new]
    agree = agree and not was - now
    print(f'{old} -> {new}: {len(was)} files used it, {len(now)} use it now'
          + (f'; no longer: {", ".join(sorted(was - now))}' if was - now else '')
          + (f'; new: {", ".join(sorted(now - was))}' if now - was else ''))
left = users(AFTER, MOVED)
print('still by the old name:', {old: sorted(names) for old, names in left.items() if names} or 'none')
print('every file that used a moved module uses it by its new name' if agree else 'SEE "no longer" ABOVE')
