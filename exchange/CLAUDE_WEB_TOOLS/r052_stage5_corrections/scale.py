"""Does the check forecast_numbers_complete slow down out of proportion as a database grows? An invented database
(DEV's roster on 130 invented draws) is copied and its forecasts repeated for later invented draws until it holds
as many forecast numbers as the owner's Powerball database of 25 December 2026; each check is then timed, with
and without SQLite's statistics. usage: scale.py <the invented database> <the check file> <a folder for the copy>"""
import shutil, sqlite3, sys, time
sys.path.insert(0, sys.argv[2].rsplit('/', 1)[0])
import db_checks
src, checks, folder = sys.argv[1], db_checks.read_checks(open(sys.argv[2], encoding='utf-8').read()), sys.argv[3]
big = folder + '/scaled.sqlite'
shutil.copy(src, big)
db = sqlite3.connect(big)
first, last = db.execute('SELECT min(drw_number), max(drw_number) FROM draw').fetchone()
span = last - first + 1
for k in range(1, 6):
    step = k * span
    db.execute('INSERT INTO draw SELECT drw_number + ?, 1 FROM draw', (step,)) if k == 1 else db.execute(
        'INSERT INTO draw SELECT drw_number + ?, 1 FROM draw WHERE drw_number <= ?', (step, last))
    db.execute('CREATE TEMP TABLE f AS SELECT * FROM forecast WHERE fct_drw_number <= ?', (last,))
    db.execute('UPDATE f SET fct_drw_number = fct_drw_number + ?', (step,))
    db.execute('INSERT INTO forecast SELECT * FROM f')
    db.execute('DROP TABLE f')
    db.execute('INSERT INTO forecast_number SELECT fnm_drw_number + ?, fnm_var_identity, fnm_bar_id, fnm_number, '
               'fnm_forecast_score, fnm_frozen_place FROM forecast_number WHERE fnm_drw_number <= ?', (step, last))
db.commit()
print('SQLite', sqlite3.sqlite_version, '; forecasts', db.execute('SELECT count(*) FROM forecast').fetchone()[0],
      '; forecast numbers', db.execute('SELECT count(*) FROM forecast_number').fetchone()[0])
wanted = ('last_target_and_last_scored', 'forecast_numbers_complete', 'forecast_scores_never_rise', 'target_coverage')
for stats in ('with the statistics of the finished file', 'with no statistics, as while a build loads'):
    if stats.startswith('with no'):
        db.execute('DROP TABLE IF EXISTS sqlite_stat1'); db.execute('DROP TABLE IF EXISTS sqlite_stat4'); db.commit()
        db.close(); db = sqlite3.connect(big)
    print(stats)
    for check in checks:
        if check.name in wanted:
            began = time.monotonic(); db_checks.run_check(db, check, 5)
            print(f'  {time.monotonic() - began:8.2f} s  {check.name}')
            if check.name == 'forecast_numbers_complete':
                for row in db.execute('EXPLAIN QUERY PLAN ' + check.sql): print('             ', row[3])
