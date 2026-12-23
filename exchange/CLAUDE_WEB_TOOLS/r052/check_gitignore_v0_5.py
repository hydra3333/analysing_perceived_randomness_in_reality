"""R-052 stage 3: the lines paper B v0.5 proposes for DEV's ignore file, tried in a temporary Git repository.

What this file is for
    The owner's lean: Git takes everything in DEV's DB folder but the databases and what a build generates. The
    reviewer showed (its focused check, P5) that v0.4's two patterns for the build's reports,
    /DB/DB_*_d*_*.txt and /DB/DB_*_FAILED_*.txt, would also ignore a file of the owner's such as
    DB_my_draft_notes.txt. v0.5 gives the build's reports an ending of their own, .build_report.txt, and
    ignores by that. This makes a repository with invented names, asks Git itself which files it ignores under
    each set of lines, and shows the reviewer's finding and the cure. It reads no tree and no result.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_5_20261223.md, section 10.2.
Which of the project's own modules it uses
    none.
What uses it
    Nothing: it is evidence for the design paper.   Run:  python -I -B <this file>
"""
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

# The lines v0.4 proposed, and the lines v0.5 proposes, for a_p_r_i_r_DEV/.gitignore.
DATABASES = ['*.sqlite', '*.sqlite-journal', '*.sqlite-wal', '*.sqlite-shm']
LINES_V0_4 = DATABASES + ['/DB/DB_*_d*_*.txt', '/DB/DB_*_FAILED_*.txt']
LINES_V0_5 = DATABASES + ['/DB/*.build_report.txt']
# What a build generates, under v0.4's names and under v0.5's.
GENERATED_V0_4 = ['DB/DB_POWERBALL_d1596_20261223_025612347.sqlite', 'DB/DB_POWERBALL_d1596_20261223_025612347.txt',
                  'DB/DB_OZLOTTO_FAILED_20261223_031502118.txt']
GENERATED_V0_5 = ['DB/DB_POWERBALL_d1596_20261223_025612347.sqlite',
                  'DB/DB_POWERBALL_d1596_20261223_025612347.sqlite-journal',
                  'DB/DB_POWERBALL_d1596_20261223_025612347.sqlite-wal',
                  'DB/DB_POWERBALL_d1596_20261223_025612347.sqlite-shm',
                  'DB/DB_POWERBALL_d1596_20261223_025612347.build_report.txt',
                  'DB/DB_OZLOTTO_FAILED_20261223_031502118.build_report.txt',
                  'DB/archived/old_copy.sqlite']
# The project's files and the owner's: every one must stay eligible for Git.
KEPT = ['DB/DB_BUILD.bat', 'DB/DB_README.md', 'DB/DB_INSTALL_PROJECT.ini', 'DB/DB_INSTALL_OWNER.ini',
        'DB/system/definition_POWERBALL.sql', 'DB/system/archive/definition_POWERBALL_v0003.sql',
        'DB/system/tools/sqlite3.exe', 'DB/system/tools/sqldiff.exe', 'DB/examples/unique_picks.sql',
        'DB/DB_my_draft_notes.txt', 'DB/DB_POWERBALL_d1596_20261223_025612347_my_notes.txt', 'DB/my_query.sql',
        'DB/my_results_d1596.csv', 'DB/my_research_tools/prize_analysis.py', 'DB/a/b/c.d.sql',
        'DB/archived/an_old_idea.sql', 'DB/build_report.txt']


def ignored_under(lines: list, names: list) -> set:
    """Which of some files Git ignores in a new repository whose ignore file holds the given lines."""
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        subprocess.run(['git', 'init', '-q', str(root)], check=True)
        (root / '.gitignore').write_text('\n'.join(lines) + '\n', encoding='ascii')
        for name in names:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text('x', encoding='ascii')
        answer = subprocess.run(['git', '-C', str(root), 'check-ignore', '--no-index', *names],
                                capture_output=True, text=True, check=False)
        return set(answer.stdout.split())


def main() -> int:
    """Run every check and print each as yes or NO. Returns 0 if all are yes, else 1."""
    results = []

    def show(words: str, right: bool) -> None:
        results.append(right)
        print(textwrap.fill(f'  {"yes" if right else "NO "}  {words}', 118, subsequent_indent='       ',
                            break_long_words=False, break_on_hyphens=False))

    version = subprocess.run(['git', '--version'], capture_output=True, text=True, check=True).stdout.strip()
    print(version)
    print('\n1. The reviewer\'s finding: v0.4\'s lines')
    old = ignored_under(LINES_V0_4, GENERATED_V0_4 + KEPT)
    lost = sorted(old & set(KEPT))
    show(f'they ignore what a build generates, and ALSO these of the owner\'s own: {", ".join(lost)}',
         set(GENERATED_V0_4) <= old and 'DB/DB_my_draft_notes.txt' in lost)
    print('\n2. v0.5\'s lines: ' + '   '.join(LINES_V0_5))
    new = ignored_under(LINES_V0_5, GENERATED_V0_5 + KEPT)
    show(f'every database, wherever it lies, its three companions, and both kinds of build report are ignored '
         f'({len(set(GENERATED_V0_5) & new)} of {len(GENERATED_V0_5)})', set(GENERATED_V0_5) <= new)
    show(f'every one of the project\'s files and the owner\'s stays eligible ({len(KEPT) - len(new & set(KEPT))} of '
         f'{len(KEPT)}), his notes named after a database and his own CSV among them', not new & set(KEPT))
    print('\nGIT IGNORE v0.5 - END - ' + ('every line yes' if all(results) else 'NOT every line yes'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
