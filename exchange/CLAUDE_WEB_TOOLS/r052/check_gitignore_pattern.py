"""R-052 stage 3, paper B: the ignore rules proposed for the DB folder in DEV, tried in a temporary Git repository.

It makes an empty repository in a temporary folder, writes the proposed rules and some empty files with invented
names (supplied ones, personal ones, generated ones), and asks Git which it would keep and which it ignores.
It touches no real repository.  Run:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/check_gitignore_pattern.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path

RULES = ('/DB/*', '!/DB/system/', '!/DB/examples/', '!/DB/DB_BUILD.bat', '!/DB/DB_QUERY.bat', '!/DB/DB_README.md',
         '__pycache__/')
SUPPLIED = ('DB/DB_BUILD.bat', 'DB/DB_QUERY.bat', 'DB/DB_README.md', 'DB/system/db_build.py',
            'DB/system/model_POWERBALL_v1.sql', 'DB/examples/example_first_look.sql')
NOT_KEPT = ('DB/DB_mine.bat', 'DB/my_query.sql', 'DB/my_research_POWERBALL.sqlite', 'DB/DB_POWERBALL.sqlite',
            'DB/DB_POWERBALL_BUILD_REPORT.txt', 'DB/archived/old_idea.sql', 'DB/system/__pycache__/db_build.pyc')


def main() -> int:
    """Returns 0 if Git keeps exactly the supplied files, else 1."""
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        subprocess.run(['git', 'init', '-q', str(root)], check=True)
        (root / '.gitignore').write_text('\n'.join(RULES) + '\n', encoding='ascii')
        for name in SUPPLIED + NOT_KEPT:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_bytes(b'')
        subprocess.run(['git', '-C', str(root), 'add', '-A', '.'], check=True)
        kept = subprocess.run(['git', '-C', str(root), 'ls-files'], check=True, capture_output=True,
                              text=True).stdout.split()
    kept = sorted(name for name in kept if name != '.gitignore')
    print('The rules:')
    for rule in RULES:
        print(f'  {rule}')
    print('Git would keep:')
    for name in kept:
        print(f'  {name}')
    print('Git ignores:')
    for name in NOT_KEPT:
        print(f'  {name}' + ('   BUT IT WAS KEPT' if name in kept else ''))
    right = kept == sorted(SUPPLIED)
    print('IGNORE RULES - END - ' + ('only the supplied files are kept' if right else 'NOT as the paper says'))
    return 0 if right else 1


if __name__ == '__main__':
    sys.exit(main())
