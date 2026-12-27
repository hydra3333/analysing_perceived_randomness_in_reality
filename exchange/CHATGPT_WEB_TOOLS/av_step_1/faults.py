"""Independent AV checks at f80cd574. Linux, Python with NumPy/SciPy, gcc. Only invented data in scratch."""
from pathlib import Path
import csv
import hashlib
import math
import sqlite3
import subprocess
import sys
import tempfile
from unittest import mock

root = Path(__file__).resolve().parents[3]
av = root / 'a_p_r_i_r_DEV/DB/AV'
sys.path.insert(0, str(av))
import av_run
import av_games
import av_chance
import av_invented
import av_report
import av_walk
import av_database
import db_checks
import db_writer
import numpy as np

sys.path.insert(0, str(av.parents[1] / 'tests'))
import av_fixtures as af
import db_session
from types import SimpleNamespace
import unittest

for k, j in [(249, 499), (249, 500), (250, 250), (500, 0)]:
    p = {'A': (1+k)/10000, 'B': (1+j)/10000}
    words, verdicts = av_report.verdict(p)
    print('counts', k, j, verdicts, words)
for hits in [0, 5, 249, 250, 500, 9999]:
    row = av_database.beside_luck(SimpleNamespace(totals={'best_hits': np.arange(9999)}),
                                  'best_hits', 9999-hits)
    print('k', hits, av_report.chance_words(row[-2]), 'give or take', f'{100*row[-1]:.1f}')

checks = db_checks.read_checks(av_database.CHECKS.read_text())
print('checks', len(checks))
with tempfile.TemporaryDirectory() as t:
    folder = Path(t)
    for game in af.SHORT.values():
        with mock.patch.object(av_chance, 'read', return_value=af.stand_in_chance(game)):
            path = av_database.make(af.source(game), folder, 'COST', say=lambda _: None)
        print(game.id, 'short invented database')
        with mock.patch.object(db_session, 'read_settings', return_value=SimpleNamespace(tree_root=folder)):
            db = db_session.connect(str(path), say=lambda _: None)
            assert db.study
            for operation in [lambda: db_session.connect(str(path), memory=True), lambda: db_session.save(db),
                              lambda: db_session.save_as(db, folder/'other.sqlite')]:
                try:
                    operation()
                    raise AssertionError('not refused')
                except db_session.DatabaseRefused:
                    pass
            print('study opens, memory/save/save_as refused')
        db.close()
        db = sqlite3.connect(path)
        assert not db_writer.check_findings(db, checks)
        for sql in [
            "UPDATE worst SET wst_points = 99 WHERE wst_cmb_id=0 AND wst_rule='COST'",
            "UPDATE beside_luck SET bes_value = 99999 WHERE bes_total='worst_density_hits_high'",
            "UPDATE beside_luck SET bes_cutoff=1 WHERE bes_total='best_hits'",
            "UPDATE landing SET lnd_wanted=NULL WHERE lnd_cmb_id=0 AND lnd_wanted IS NOT NULL",
            "UPDATE forecast SET fct_hits=99 WHERE fct_cmb_id=0",
        ]:
            n = db.execute(sql).rowcount
            assert n
            print(sql, 'rows', n, 'findings', len(db_writer.check_findings(db, checks)))
            db.rollback()
        db.close()

suite = unittest.TestLoader().loadTestsFromNames(['test_av_rules', 'test_av_walk'])
outcome = unittest.TestResult()
suite.run(outcome)
print('rules and walk tests', outcome.testsRun, 'skips', len(outcome.skipped), 'errors', len(outcome.errors),
      'failures', len(outcome.failures))
assert outcome.wasSuccessful(), outcome.errors + outcome.failures
