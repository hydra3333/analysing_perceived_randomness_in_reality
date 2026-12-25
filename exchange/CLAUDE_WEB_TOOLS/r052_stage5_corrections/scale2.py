"""After scale.py: on its scaled copy with no statistics, how long each remedy takes and what the check then costs.
usage: scale2.py <the scaled database> <the check file>"""
import shutil, sqlite3, sys, time
sys.path.insert(0, sys.argv[2].rsplit('/', 1)[0])
import db_checks
checks = db_checks.read_checks(open(sys.argv[2], encoding='utf-8').read())
check = next(c for c in checks if c.name == 'forecast_numbers_complete')
def timed(db, words, sql=None):
    began = time.monotonic()
    db.execute(sql).fetchall() if sql else db_checks.run_check(db, check, 5)
    print(f'  {time.monotonic() - began:8.2f} s  {words}')
print('SQLite', sqlite3.sqlite_version)
for remedy, sql in (('automatic indexes switched off on the connection', 'PRAGMA automatic_index = OFF'),
                    ('PRAGMA optimize before the checks', 'PRAGMA optimize'), ('ANALYZE before the checks', 'ANALYZE')):
    copy = sys.argv[1] + '.try'
    shutil.copy(sys.argv[1], copy)
    db = sqlite3.connect(copy)
    print(remedy)
    timed(db, 'the remedy itself', sql)
    timed(db, 'forecast_numbers_complete after it')
    began = time.monotonic()
    for one in checks:
        db_checks.run_check(db, one, 5)
    print(f'  {time.monotonic() - began:8.2f} s  all 31 checks after it')
    print('             ', [row[3] for row in db.execute('EXPLAIN QUERY PLAN ' + check.sql)][-1])
    db.close()
