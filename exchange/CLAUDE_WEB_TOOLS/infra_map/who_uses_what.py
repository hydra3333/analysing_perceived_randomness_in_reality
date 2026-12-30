"""Who imports what in a_p_r_i_r_DEV, read from the code itself and never run: for the joint assessment of 30 December 2026.

It reads every tracked .py file but the method families' own, finds every import (at the top or inside a function), and
prints: each module with what it imports and what imports it; the imports that cross from one area to another; and what
each starting point reaches in all. An import by a computed name (importlib) is listed apart, since no reader of the code
can follow it. Usage: python3 who_uses_what.py <the a_p_r_i_r_DEV folder>
"""
import ast
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1])
# Where a bare module name is looked for, in order: the folders the programs put on their search path.
PLACES = ('src', 'src/methods', '', 'deploy', 'DB/system', 'DB/AV', 'tests')


def area(path: str) -> str:
    """The area a file lies in, for example 'src/research', 'installer' or 'DB/system'."""
    parts = path.split('/')
    if parts[0] == 'src':
        return path if len(parts) == 2 else '/'.join(parts[:3] if parts[1] == 'methods' else parts[:2])
    return '/'.join(parts[:2]) if parts[0] == 'DB' and len(parts) > 2 else parts[0]


files = [name for name in subprocess.run(['git', 'ls-files', '*.py'], cwd=ROOT, capture_output=True, text=True).stdout.split()
         if not (name.startswith('src/methods/E_') or name.startswith('method_template/'))]
known = set(files)


def found(module: str, importer: str) -> str | None:
    """The file a module name means, or None if it is not one of the project's."""
    tail = module.replace('.', '/')
    for place in (str(Path(importer).parent), *PLACES):
        for name in (f'{tail}.py', f'{tail}/__init__.py'):
            path = name if place in ('', '.') else f'{place}/{name}'
            if path in known:
                return path
    return None


uses, inside, computed = defaultdict(set), defaultdict(set), []
for name in files:
    tree = ast.parse((ROOT / name).read_text(encoding='utf-8-sig'))
    top = {id(node) for node in tree.body}
    for node in ast.walk(tree):
        targets = []
        if isinstance(node, ast.Import):
            targets = [found(alias.name, name) for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            whole = found(node.module, name)
            for alias in node.names:
                targets.append(found(f'{node.module}.{alias.name}', name) or whole)
        elif isinstance(node, ast.Call) and ast.unparse(node.func).endswith(('import_module', 'spec_from_file_location', '__import__',
                                                                              'run_path', 'run_module')):
            computed.append(f'{name}:{node.lineno}: {ast.unparse(node)[:110]}')
        for target in targets:
            if target and target != name:
                uses[name].add(target)
                if id(node) not in top:
                    inside[name].add(target)
used_by = defaultdict(set)
for name, targets in uses.items():
    for target in targets:
        used_by[target].add(name)


def reach(start: str) -> set:
    """Everything a file imports, directly or through others."""
    seen, ahead = set(), [start]
    while ahead:
        for target in uses[ahead.pop()]:
            if target not in seen:
                seen.add(target)
                ahead.append(target)
    return seen


if __name__ == '__main__':
    print('EACH MODULE: what it imports (* only inside a function), and what imports it (tests counted)\n')
    for name in files:
        if name.startswith('tests/'):
            continue
        users = [user for user in sorted(used_by[name]) if not user.startswith('tests/')]
        tests = sum(user.startswith('tests/') for user in used_by[name])
        print(name)
        print('   imports: ' + (', '.join(('*' if target in inside[name] else '') + target for target in sorted(uses[name])) or '-'))
        print('   used by: ' + (', '.join(users) or '-') + f'   [{tests} test files]')
    print('\nIMPORTS BETWEEN AREAS (from -> to: how many files, which targets)\n')
    crossing = defaultdict(lambda: (set(), set()))
    for name in files:
        for target in uses[name]:
            if area(name) != area(target) and not name.startswith('tests/'):
                crossing[(area(name), area(target))][0].add(name)
                crossing[(area(name), area(target))][1].add(target.split('/')[-1][:-3])
    for (one, other), (names, targets) in sorted(crossing.items()):
        print(f'{one} -> {other}: {len(names)} file(s); {", ".join(sorted(targets))}')
    print('\nWHAT EACH STARTING POINT REACHES IN ALL\n')
    for start in ('src/research/forecast_engine.py', 'src/research/scoring.py', 'src/research/work_pool.py', 'src/research/backup.py',
                  'src/research/method_status.py', 'src/research/settings.py', 'src/research/tree_lock.py', 'src/research/research_job.py',
                  'src/research_command.py', 'src/updater/results_updater.py', 'src/reporting/report_job.py',
                  'installer/start_programs.py', 'installer/receiver.py', 'installer/copying.py', 'deploy/dev_command.py',
                  'DB/system/db_build.py'):
        print(f'{start}:\n   {", ".join(sorted(reach(start))) or "-"}')
    print('\nIMPORTS BY A COMPUTED NAME, which cannot be followed by reading\n')
    print('\n'.join(line for line in computed))
