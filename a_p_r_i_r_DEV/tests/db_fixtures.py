"""Invented results databases for the tests of the tools that work in one (R-052): small, and made without a job.

A small database is made from a game's own definition by the project's writer, with the game's own rows, a few draws,
one build row of invented digests, and the build's own list of what it made. It is enough for a tool that finds,
opens, asks, saves or carries; it is not a sound build (its science tables are empty), and nothing here says it is.

Which of the project's own modules it uses
    db_build, db_dictionary, db_query, db_reference, db_writer (DB/system/)    the names, the dictionary, a quoted name, the
                                                               game's rows, the writer
    research_fixtures (tests/)                                 invented trees
    test_research_db_build (tests/)                            copy_db: the project's DB folder given to a tree
    test_research_db_definitions (tests/)                      the definition's text

What uses it
    tests/test_research_db_session.py, tests/test_research_db_query.py and the tests of the other commands.
"""
import contextlib
import io
import sqlite3
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_build                                             # noqa: E402  (after the path lines above)
import db_dictionary                                        # noqa: E402
import db_query                                             # noqa: E402
import db_reference                                         # noqa: E402
import db_writer                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from test_research_db_build import copy_db                  # noqa: E402
from test_research_db_definitions import definition_text    # noqa: E402

GAME = 'POWERBALL'
FIRST_DRAW, LAST_DRAW = 1144, 1160
STAMP, LATER_STAMP = '20261223_025612347', '20261224_091500001'


def small_database(folder: Path, game_id: str = GAME, last_draw: int = LAST_DRAW, stamp: str = STAMP,
                   name: str | None = None, **build) -> Path:
    """Make a small invented database of a game through a draw, the next draw pending, and return its path.

    folder: where.  stamp: its build's.  name: the file's name; None for the built form.  build: fields of its build
    row to give another value.
    """
    path = Path(folder) / (name or db_build.DATABASE_NAME.format(game=game_id, draw=last_draw, stamp=stamp))
    database = db_writer.open_new(path, definition_text(game_id))
    for table, rows in db_reference.reference_rows(game_id).items():
        db_writer.insert_rows(database, table, rows)
    first = database.execute('SELECT gam_first_drw_number FROM game').fetchone()[0]
    db_writer.insert_rows(database, 'draw', [{'drw_number': draw, 'drw_has_drawn_results': int(draw <= last_draw)}
                                             for draw in range(first, last_draw + 2)])
    dictionary = db_dictionary.read_dictionary((db_build.SYSTEM_FOLDER / f'dictionary_{game_id}.txt')
                                               .read_bytes().decode('utf-8'))
    db_writer.describe(database, dictionary)
    version = database.execute('PRAGMA user_version').fetchone()[0]
    row = {'bld_id': 1, 'bld_gam_id': game_id, 'bld_tree_role': 'DEV', 'bld_tree_root': 'E:\\invented\\a_DEV',
           'bld_pc': 'INVENTED', 'bld_last_drw_number': last_draw, 'bld_rsv_version': 2, 'bld_results_sha256': 'a' * 64,
           'bld_science_identity_sha256': 'b' * 64, 'bld_report_inventory_state': 'ABSENT',
           'bld_report_inventory_sha256': None, 'bld_engine_fingerprint': 'c' * 64,
           'bld_reporting_fingerprint': 'd' * 64, 'bld_definition_version': version, 'bld_loader_version': '1',
           'bld_stamp': stamp, 'bld_sqlite_version': sqlite3.sqlite_version, 'bld_database_fingerprint': 'e' * 64,
           'bld_database_release': None, 'bld_tree_release': None, 'bld_job_ending': 'invented',
           'bld_report_only_failure': None}
    db_writer.insert_rows(database, 'build', [row | build])
    database.close()
    return path


def printed(function, *arguments, **options) -> tuple:
    """Call a command's own function and return (what it returned, what it printed)."""
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        answer = function(*arguments, **options)
    return answer, said.getvalue()


def everything_in(path: Path) -> list:
    """Everything a database holds, for comparing two files: each object with its SQL, and each table's rows.
    (Python's own iterdump cannot be used: it fails on a table as wide as the reports'.)"""
    with contextlib.closing(sqlite3.connect(f'{path.resolve().as_uri()}?mode=ro', uri=True)) as database:
        database.text_factory = bytes           # a text of any bytes can be compared
        objects = database.execute('SELECT type, name, tbl_name, sql FROM sqlite_master ORDER BY type, name').fetchall()
        return [objects, {name: database.execute(f'SELECT * FROM {db_query.quoted_name(name.decode("utf-8"))}').fetchall()
                          for kind, name, _, _ in objects if kind == b'table'}]


class DatabaseCase(fx.JobCase):
    """A test with an invented DEV tree that has the project's DB folder and one small database in it.

    tree: the tree.  db: its DB folder.  path: the database.
    """

    def setUp(self):
        super().setUp()
        self.made = fx.make_tree(self.root / 'tree')
        copy_db(self.made)
        self.db = self.made / 'DB'
        self.path = small_database(self.db)

    def files(self) -> dict:
        """Every file directly in the DB folder with its bytes, but for the project's own."""
        return {path.name: path.read_bytes() for path in self.db.iterdir()
                if path.is_file() and not (REPOSITORY_ROOT / 'DB' / path.name).exists()}

    def query(self, path: Path, sql: str) -> list:
        """The rows of one query of a database file, opened read-only and closed again."""
        with contextlib.closing(sqlite3.connect(f'{path.resolve().as_uri()}?mode=ro', uri=True)) as database:
            return database.execute(sql).fetchall()
