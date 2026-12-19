"""E_68 check for R188-C04 (Claude web chat, 20 December 2026): the study before the RAT-188 move (commit 656618eb,
studies/E_068/, the reviewed FINAL PASS code) and after it (the working tree's src/reporting/studies/E_068/), run on
the same invented histories, must write byte-identical CSVs for BOTH games.

Run from the repository root:  python -B exchange/CLAUDE_WEB_TOOLS/e68_build/compare_old_new_csv_rat188.py
It makes a temporary folder and removes it; invented draws only (the test fixtures), never real results. It prints
each game's two CSV SHA-256 values and IDENTICAL or DIFFERENT.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
DEV = REPO / 'a_p_r_i_r_DEV'
OLD_COMMIT = '656618eb'
OLD_FILES = ('collective_law_v1.py', 'study_e68.py', 'Run_Study_E68.bat', 'README_E68_STUDY.md')
sys.path[:0] = [str(DEV / 'tests'), str(DEV / 'src'), str(DEV / 'src' / 'methods'), str(DEV / 'deploy'), str(DEV)]
import research_fixtures as fixtures     # noqa: E402

RUN = '''import sys
sys.path.insert(0, sys.argv[1])
import study_e68
sys.exit(study_e68.main(['BOTH'], sys.argv[2]))
'''

with tempfile.TemporaryDirectory() as temporary:
    root = Path(temporary).resolve()
    old_tree_root = root / 'old_software'                  # <old>/studies/E_068 with <old>/src the DEV engine
    (old_tree_root / 'studies' / 'E_068').mkdir(parents=True)
    os.symlink(DEV / 'src', old_tree_root / 'src', target_is_directory=True)
    for name in OLD_FILES:
        data = subprocess.run(['git', '-C', str(REPO), 'show', f'{OLD_COMMIT}:a_p_r_i_r_DEV/studies/E_068/{name}'],
                              check=True, capture_output=True).stdout
        (old_tree_root / 'studies' / 'E_068' / name).write_bytes(data)
    base = fixtures.make_tree(root / 'base', 'DEV')
    fixtures.write_results(base, 'POWERBALL', 1596)
    fixtures.write_results(base, 'OZLOTTO', 1713)
    trees = {}
    for label, folder in (('before', old_tree_root / 'studies' / 'E_068'),
                          ('after', DEV / 'src' / 'reporting' / 'studies' / 'E_068')):
        tree = root / f'{label}_DEV'
        shutil.copytree(base, tree, symlinks=True)
        done = subprocess.run([sys.executable, '-B', '-c', RUN, str(folder), str(tree)], capture_output=True, text=True)
        print(f'{label}: exit {done.returncode}')
        trees[label] = tree
    same = True
    for game, last in (('POWERBALL', 1596), ('OZLOTTO', 1713)):
        digests = {}
        for label, tree in trees.items():
            csv = tree / 'results' / 'studies' / 'E_068' / f'E68_STUDY_{game}_to_{last}.csv'
            digests[label] = hashlib.sha256(csv.read_bytes()).hexdigest()
        verdict = 'IDENTICAL' if digests['before'] == digests['after'] else 'DIFFERENT'
        same = same and verdict == 'IDENTICAL'
        print(f'{game}: before {digests["before"]}  after {digests["after"]}  {verdict}')
    print('RESULT: both games byte-identical' if same else 'RESULT: DIFFERENT')
