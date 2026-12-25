"""S6-1: a database built by the software of before the notice, with reports missing, opened by the software of now.

usage (from a_p_r_i_r_DEV, PYTHONPATH=src:src/methods:tests:deploy:DB/system:.): python3 -B <this file>
Before it: git archive 2442cb44 a_p_r_i_r_DEV/DB | tar -x -C /tmp/fp_old   (the database software of the first release)
An invented tree on Linux; not Windows evidence.
"""
import subprocess, sys, contextlib, io, shutil
from pathlib import Path
import test_research_db_build as t, db_session

class Old(t.fx.JobCase):
    def test_old(self):
        tree = t.worked_tree(self, games=(t.GAME,))
        keep = self.root / 'now'; shutil.copytree(tree / 'DB', keep)
        shutil.rmtree(tree / 'DB'); shutil.copytree('/tmp/fp_old/a_p_r_i_r_DEV/DB', tree / 'DB')
        code = ("import sys;from unittest import mock\nfrom pathlib import Path\ntree=Path(sys.argv[1])\n"
                "sys.path[:0]=['src','src/methods',str(tree/'DB/system')]\nimport db_build\ndb_build.TREE_ROOT=Path('.').resolve()\nprint(db_build.__file__)\n"
                "with mock.patch.object(sys,'prefix',str(tree/'.venv')): sys.exit(db_build.main(['POWERBALL'],tree))")
        import os
        env = dict(os.environ); env.pop('PYTHONPATH')
        done = subprocess.run([sys.executable, '-B', '-c', code, str(tree)], capture_output=True, text=True, env=env)
        print('built by', done.stdout.split('\n')[0].replace(str(tree), '<tree>'), 'code', done.returncode, 'boxes in its output:', done.stdout.count('*****'), done.stderr[-300:], done.stdout[-500:] if done.returncode else '')
        db = next((tree / 'DB').glob('*.sqlite')); shutil.copytree(keep, tree / 'DB', dirs_exist_ok=True)
        said = []
        db_session.connect(db.name, readonly=True, say=said.append, tree_folder=tree).close()
        print('\n'.join(said).replace(str(tree), '<tree>'))
import unittest; unittest.main(argv=['x'])
