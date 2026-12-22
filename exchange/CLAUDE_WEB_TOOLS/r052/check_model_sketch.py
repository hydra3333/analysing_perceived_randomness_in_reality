"""Run the R-052 model sketch in SQLite, in memory, on invented rows, and show that it behaves as the design says.

What it shows: the sketch is valid SQL for STRICT tables; its keys and foreign keys refuse what they should; the
owner's stored has_drawn_results cannot be empty or anything but 0 or 1; the coverage view tells a pending forecast
from a hole; the wide table and the tall view work at the real widths (615 fields; 38 parts in one view).
What it does not show: anything of speed or size, or that every field of a real file fits. No real file is read.
Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/check_model_sketch.py
"""
import sqlite3
import sys
from pathlib import Path

SKETCH = Path(__file__).resolve().parent / 'model_sketch_v0_1.sql'
# The real widths, from report_columns_output_20261222_v2.txt: the Powerball track CSV's fields and its sorts.
WIDEST_TABLE, MOST_SORTS = 615, 38
DIGEST = 'a' * 64

INVENTED = """
INSERT INTO game VALUES ('POWERBALL', 'P1', 'ERA', 1144, 0, '1/44', 0.0227, 0.15);
INSERT INTO barrel VALUES ('MAIN', 1, 35, 7, '7/5', 1.4, 18.0, '1/3', 0.33, '1/3', 0.33, '1/3', 0.34);
INSERT INTO barrel VALUES ('POWERBALL', 1, 20, 1, '1/20', 0.05, 10.5, '1/20', 0.05, '1/20', 0.05, '9/10', 0.9);
INSERT INTO measure VALUES ('MR7.MAIN', 'TRACK', 'main hits against luck', 1, 0, 'MR7_MAIN');
INSERT INTO draw VALUES (1144, 1), (1145, 1), (1146, 0);
INSERT INTO drawn_number VALUES
    (1144, 'MAIN', 1, 'MAIN', 9), (1144, 'MAIN', 2, 'MAIN', 3), (1144, 'MAIN', 7, 'MAIN', 30),
    (1144, 'POWERBALL', 1, 'POWERBALL', 3),
    (1145, 'MAIN', 1, 'MAIN', 21), (1145, 'MAIN', 2, 'MAIN', 9), (1145, 'MAIN', 7, 'MAIN', 4),
    (1145, 'POWERBALL', 1, 'POWERBALL', 11);
INSERT INTO variant VALUES
    ('E_901/A_V1', 'E_901', 'A_V1', 'short', 'longer', 'UNORDERED_SET', 1, '%(d)s', 1145, NULL, 1146, 1145),
    ('E_901/B_V1', 'E_901', 'B_V1', 'short', 'longer', 'UNORDERED_SET', 1, '%(d)s', 1145, NULL, 1146, 1145);
INSERT INTO forecast VALUES
    (1145, 'E_901/A_V1', 'FORECAST', NULL, NULL, '%(d)s', '%(d)s', 'f', 1, 's', 'DEV', 't', NULL, 0, NULL),
    (1146, 'E_901/A_V1', 'FORECAST', NULL, NULL, '%(d)s', '%(d)s', 'f', 1, 's', 'DEV', 't', NULL, 0, NULL),
    (1145, 'E_901/B_V1', 'NO_FORECAST', 'METHOD_FAILED', 'why', '%(d)s', '%(d)s', 'f', 1, 's', 'DEV', 't', NULL, 0,
     NULL);
INSERT INTO forecast_number VALUES (1145, 'E_901/A_V1', 'MAIN', 9, 2.5, 1), (1145, 'E_901/A_V1', 'MAIN', 3, 2.5, 2);
INSERT INTO ticket_number VALUES (1145, 'E_901/A_V1', 'MAIN', 'TOP', 1, 9);
INSERT INTO scoring VALUES (1145, 'E_901/A_V1', '%(d)s', 1, 's', 'DEV', 't', NULL);
INSERT INTO ticket_result VALUES
    (1145, 'E_901/A_V1', 'TOP', 2, 0, NULL, 0), (1145, 'E_901/A_V1', 'WORST', 1, 1, NULL, 0);
INSERT INTO track_ranking VALUES (1145, 'DEV', NULL, 4, 2, 28, 56, 2.0, 2.5, 2.7, 3.9);
""" % {'d': DIGEST}

# Each must be refused: (what the design says, the statement).
REFUSED = (
    ('has_drawn_results cannot be empty', "INSERT INTO draw VALUES (1147, NULL)"),
    ('has_drawn_results is 0 or 1 only', "INSERT INTO draw VALUES (1147, 2)"),
    ('STRICT: a draw number is a whole number', "INSERT INTO draw VALUES ('next', 0)"),
    ('a forecast needs its variant', "INSERT INTO forecast SELECT 1145, 'E_999/GONE', fct_status, fct_reason, "
     "fct_failure_detail, fct_view_digest, fct_content_digest, fct_var_fingerprint, fct_rsv_version, "
     "fct_results_sha256, fct_computed_role, fct_computed_tree_root, fct_computed_pc, fct_result_was_on_file, "
     "fct_rerun_name FROM forecast WHERE fct_drw_number = 1146"),
    ('a forecast needs its draw', "UPDATE forecast SET fct_drw_number = 2000 WHERE fct_drw_number = 1146"),
    ('one answer only for a draw and variant',
     "INSERT INTO forecast SELECT * FROM forecast WHERE fct_drw_number = 1146"),
    ('a FORECAST has no reason, a NO_FORECAST has one', "UPDATE forecast SET fct_reason = NULL "
     "WHERE fct_status = 'NO_FORECAST'"),
    ('a ticket number is a number of that forecast (composite key)',
     "INSERT INTO ticket_number VALUES (1145, 'E_901/A_V1', 'MAIN', 'TOP', 2, 17)"),
    ('a ticket result needs its scoring',
     "INSERT INTO ticket_result VALUES (1146, 'E_901/A_V1', 'TOP', 0, 0, NULL, 0)"),
    ('a type is TOP or WORST', "INSERT INTO ticket_result VALUES (1145, 'E_901/A_V1', 'BEST', 0, 0, NULL, 0)"),
    ('two numbers cannot share a frozen place',
     "INSERT INTO forecast_number VALUES (1145, 'E_901/A_V1', 'MAIN', 5, 1.0, 2)"),
    ('a number is drawn once in a barrel at a draw',
     "INSERT INTO drawn_number VALUES (1144, 'MAIN', 3, 'MAIN', 9)"),
    ('a track row needs its ranking',
     "INSERT INTO track_result (trk_drw_number, trk_var_identity, trk_type, trk_scored, trk_expected_targets, "
     "trk_missing, trk_grid_tag, trk_low_n, trk_main_hits) VALUES (1144, 'E_901/A_V1', 'TOP', 0, 0, 0, 'g', 0, 0)"),
    ('a reported rank is 1 or more',
     "INSERT INTO track_result (trk_drw_number, trk_var_identity, trk_type, trk_scored, trk_expected_targets, "
     "trk_missing, trk_grid_tag, trk_low_n, trk_main_hits, trk_RANKING_MR7_MAIN_Z) "
     "VALUES (1145, 'E_901/A_V1', 'TOP', 1, 1, 0, 'g', 0, 2, 0)"),
)


def show(database, title: str, query: str) -> None:
    """Print one query's result under a title."""
    cursor = database.execute(query)
    print(f'\n{title}\n  ' + ' | '.join(column[0] for column in cursor.description))
    for row in cursor:
        print('  ' + ' | '.join('NULL' if value is None else str(value) for value in row))


def main() -> int:
    """Returns 0 if everything behaved as the design says, 1 otherwise."""
    print(f'SQLite {sqlite3.sqlite_version}; the sketch: {SKETCH.name}')
    database = sqlite3.connect(':memory:')
    database.executescript(SKETCH.read_text(encoding='utf-8'))
    database.execute('PRAGMA foreign_keys = ON')
    tables = [row[0] for row in database.execute("SELECT name FROM sqlite_schema WHERE type = 'table' ORDER BY name")]
    strict = [row[0] for row in database.execute("SELECT name FROM pragma_table_list WHERE strict = 1")]
    views = [row[0] for row in database.execute("SELECT name FROM sqlite_schema WHERE type = 'view' ORDER BY name")]
    print(f'{len(tables)} tables, all STRICT: {sorted(strict) == tables}; {len(views)} views')
    stems = [name.split('(')[1].split(')')[0].strip() for name in SKETCH.read_text(encoding='utf-8').splitlines()
             if name.startswith('CREATE TABLE')]
    acronyms = [line.split('-- ')[1].split(':')[0] for line in SKETCH.read_text(encoding='utf-8').splitlines()
                if line.startswith('CREATE TABLE')]
    print(f'table acronyms, each once: {len(acronyms) == len(set(acronyms)) == len(stems)}:')
    for start in range(0, len(acronyms), 20):
        print('  ' + ' '.join(acronyms[start:start + 20]))
    wrong = 0
    for line in SKETCH.read_text(encoding='utf-8').splitlines():
        if line.startswith('CREATE TABLE'):
            table, acronym = line.split()[2], line.split('-- ')[1].split(':')[0]
            fields = [row[1] for row in database.execute(f'PRAGMA table_info({table})')]
            wrong += sum(1 for field in fields if not field.startswith(acronym + '_'))
    print(f'fields that do not begin with their table\'s acronym: {wrong}')
    database.executescript(INVENTED)
    database.commit()
    broken = database.execute('PRAGMA foreign_key_check').fetchall()
    print(f'invented rows loaded; foreign keys broken: {len(broken)}; integrity: '
          f'{database.execute("PRAGMA integrity_check").fetchone()[0]}')
    escaped = wrong + len(broken)
    print('\nEach of these must be refused:')
    for words, statement in REFUSED:
        try:
            with database:
                database.execute(statement)
            print(f'  NOT REFUSED: {words}')
            escaped += 1
        except sqlite3.Error as refusal:
            print(f'  refused: {words}\n      {type(refusal).__name__}: {str(refusal)[:90]}')
    show(database, 'v_draw_wide: draw 1146 is pending, with no numbers (three of the seven mains are shown)',
         'SELECT * FROM v_draw_wide ORDER BY drw_number')
    show(database, 'v_target_coverage: scored, a recorded NO_FORECAST, pending at N + 1, and a hole (B_V1 at 1146)',
         'SELECT * FROM v_target_coverage ORDER BY vtc_var_identity, vtc_drw_number')
    inner = database.execute('SELECT count(*) FROM variant JOIN draw ON drw_number >= var_first_target_drw_number '
                             'JOIN forecast ON fct_drw_number = drw_number AND fct_var_identity = var_identity'
                             ).fetchone()[0]
    outer = database.execute('SELECT count(*) FROM v_target_coverage').fetchone()[0]
    print(f'\nThe owner\'s check of inner against outer joins: {inner} with a forecast, {outer} expected; they '
          f'differ by the {outer - inner} hole.')
    fields = ', '.join(f'f{index:03d} REAL' for index in range(WIDEST_TABLE))
    database.execute(f'CREATE TABLE wide (k INTEGER NOT NULL PRIMARY KEY, {fields}) STRICT')
    database.execute(f'INSERT INTO wide (k, f000, f{WIDEST_TABLE - 1:03d}) VALUES (1, 0.5, 2.5)')
    parts = ' UNION ALL '.join(f"SELECT k, 'S{index:02d}' AS part, f{index:03d} AS value FROM wide"
                               for index in range(MOST_SORTS))
    database.execute(f'CREATE VIEW tall AS {parts}')
    last = database.execute(f'SELECT f{WIDEST_TABLE - 1:03d} FROM wide').fetchone()[0]
    rows = database.execute('SELECT count(*), count(value) FROM tall').fetchone()
    print(f'\nA STRICT table of {WIDEST_TABLE + 1} fields: made; its last field reads {last}. A view of {MOST_SORTS} '
          f'parts: {rows[0]} rows, {rows[1]} with a value.')
    escaped += last != 2.5 or rows != (MOST_SORTS, 1) or outer - inner != 1
    print('\nMODEL SKETCH - END - ' + ('as the design says' if not escaped else f'{escaped} NOT AS THE DESIGN SAYS'))
    return 1 if escaped else 0


if __name__ == '__main__':
    sys.exit(main())
