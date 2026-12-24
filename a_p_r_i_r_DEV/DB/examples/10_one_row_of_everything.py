"""EXPLORATION, a worked example of R-052: one row of every supplied table and view, from your own database.

Run it from the DB folder:   DB_PYTHON.bat examples\\10_one_row_of_everything.py POWERBALL [ALL]
It prints each table's or view's name, what one row of it is, and its first row, field by field. A wide table is cut
to its first fields unless ALL is given. It changes nothing: the database is opened read-only.
"""
import sys

import db_session           # the supplied helper: DB_PYTHON.bat makes it importable

FIELDS_SHOWN = 12           # how many fields of a wide table are shown without ALL

word = sys.argv[1] if len(sys.argv) > 1 else 'POWERBALL'
every_field = 'ALL' in sys.argv[2:]
database = db_session.connect(word, readonly=True)
things = database.execute('SELECT sob_name, sob_type, sob_description FROM supplied_object').fetchall()
for name, kind, words in things:
    answer = database.execute(f'SELECT * FROM {name} LIMIT 1')
    fields = [column[0] for column in answer.description]
    row = answer.fetchone()
    print(f'\n{name} ({kind}, {len(fields)} fields): {words}')
    if row is None:
        print('    (no row in this database)')
        continue
    shown = len(fields) if every_field else FIELDS_SHOWN
    for field, value in list(zip(fields, row))[:shown]:
        print(f'    {field} = {"NULL" if value is None else value}')
    if len(fields) > shown:
        print(f'    ... and {len(fields) - shown} more fields (give ALL to see them)')
print(f'\n{len(things)} tables and views.')
database.close()
