"""R-052 stage 4, slice 5: how long the commands and the examples take on a database nearer real size.

What this file is for
    A tree of invented results through draw 1596 with 40 toy methods is worked by the real research job, a database
    is built from it (about 1.4 million rows, 124 MB), and DB_QUERY, DB_SAVE and each .sql example are run on it and
    timed. A rehearsal on a cloud machine with invented data: the trial on the owner's PCs gives the real figures.
Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md, section 12 (what the trial will measure).
Which of the project's own modules it uses
    db_build, db_query, db_save, db_session (DB/system/); research_fixtures (tests/)
What uses it
    Nothing: it is evidence.   Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:tests:deploy:DB/system:.
"""
import contextlib, io, resource, shutil, sys, tempfile, time, sqlite3
from pathlib import Path
from unittest import mock
import research_fixtures as fx
import db_build

LAST, VARIANTS = 1596, 40
with tempfile.TemporaryDirectory() as folder:
    tree = fx.make_tree(Path(folder) / 'tree')
    fx.write_results(tree, 'POWERBALL', LAST, version=2)
    for number in range(VARIANTS):
        fx.add_toy_variant(tree, 'E_901', f'TOY_{number:02d}_V1', games=('POWERBALL',), minimum=3 + number % 5,
                           behaviour={'rotate': number} if number else {})
    began = time.monotonic()
    code, said = fx.run_job(tree, games=('POWERBALL',))
    print('the job:', code, f'{time.monotonic() - began:.0f} s')
    shutil.copytree(Path('DB').resolve(), tree / 'DB', ignore=shutil.ignore_patterns('__pycache__'))
    printed = io.StringIO()
    began = time.monotonic()
    with mock.patch.object(sys, 'prefix', str(tree / '.venv')), contextlib.redirect_stdout(printed):
        code = db_build.main(['POWERBALL'], tree)
    print('the build:', code, f'{time.monotonic() - began:.1f} s; peak memory of this process (job and build)',
          f'{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024:.0f} MB')
    text = printed.getvalue()
    print(text[text.index('THE ROWS OF EACH TABLE'):text.index('Your research')])
    print([line for line in text.split('\n') if line.startswith(('The database', 'Definition', 'POWERBALL:'))])
    import db_query, db_session
    path = next((tree / 'DB').glob('DB_POWERBALL_d*.sqlite'))
    d = sqlite3.connect(path)
    for p in ('foreign_key_check', 'integrity_check'):
        began = time.monotonic(); d.execute(f'PRAGMA {p}').fetchall(); print(p, f'{time.monotonic() - began:.1f} s')
    d.close()
    sql = Path(folder) / 'q.sql'
    db_session.installed_ram = lambda: 32 * db_session.GIGABYTE
    runs = (('ask', 'SELECT count(*) FROM draw;', []),
            ('change', 'CREATE TABLE mine (a INTEGER REFERENCES draw (drw_number)); INSERT INTO mine VALUES (1200);', []),
            ('memory, saved', 'INSERT INTO mine VALUES (1201);', ['--memory', '--save']))
    for words, text, options in runs:
        sql.write_text(text)
        began = time.monotonic()
        code = db_query.main(['POWERBALL', str(sql), *options], tree)
        print('==', words, code, f'{time.monotonic() - began:.1f} s')
    for name in sorted(Path('DB/examples').glob('*.sql')):
        said = io.StringIO(); began = time.monotonic()
        with contextlib.redirect_stdout(said):
            code = db_query.main(['POWERBALL', str(name)], tree)
        print('EXAMPLE', name.name, code, f'{time.monotonic() - began:.1f} s')
    import db_save
    for words in (['POWERBALL', 'MINE'], ['POWERBALL', 'ALL'], ['POWERBALL', 'TABLE', 'forecast_number']):
        said = io.StringIO(); began = time.monotonic()
        with contextlib.redirect_stdout(said):
            code = db_save.main(words, tree)
        print('SAVE', words[1:], code, f'{time.monotonic() - began:.1f} s')
