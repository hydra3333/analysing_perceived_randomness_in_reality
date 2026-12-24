"""EXPLORATION, a worked example of R-052: work on a whole database in memory, and keep the work in a new file.

Run it from the DB folder:   DB_PYTHON.bat examples\\11_work_in_memory.py POWERBALL my_copy.sqlite
It copies the latest Powerball database into memory, makes a small table of its own there, and saves the whole to a new
file. With no file named, nothing is kept. The database it started from is never changed by it. (In a script of yours,
db_session.save(database) would put the work back over the original, if that has not changed since.)
"""
import sys

import db_session           # the supplied helper: DB_PYTHON.bat makes it importable

word = sys.argv[1] if len(sys.argv) > 1 else 'POWERBALL'
new_file = sys.argv[2] if len(sys.argv) > 2 else None

database = db_session.connect(word, memory=True)
database.execute('CREATE TABLE example_wins (method TEXT PRIMARY KEY REFERENCES variant (var_identity), prizes INTEGER '
                 'NOT NULL) STRICT')
database.execute("INSERT INTO example_wins SELECT tkr_var_identity, sum(tkr_division > 0) FROM ticket_result WHERE "
                 "tkr_type = 'TOP' GROUP BY tkr_var_identity")
database.commit()           # what is not committed is not saved
for method, prizes in database.execute('SELECT method, prizes FROM example_wins ORDER BY prizes DESC, method LIMIT 5'):
    print(f'{prizes:>6}  {method}')

if new_file is None:
    print('No file was named, so nothing is kept.')
else:
    try:
        db_session.save_as(database, new_file)
    except db_session.DatabaseRefused as refusal:
        # The work is still in memory here, so a long session could now save under another name instead.
        print(f'NOT SAVED: {refusal}')
        sys.exit(1)
database.close()
