"""R-052: the model sketch read against common SQL practice and SQLite's own list of quirks (the owner's question).

It reads the sketch (model_sketch_v0_1.sql) and runs SQLite in memory on invented rows; it reads no tree and no result.
What it shows, each as yes or NO:
  1. no table, view or field name is one of SQLite's 147 keywords (sqlite.org/lang_keywords.html, read 23 Dec 2026);
  2. every SQL keyword in the sketch is in capitals;
  3. no double-quoted text anywhere in it (SQLite would take a misspelt one as a string, silently);
  4. every table is STRICT, so every field has a type that is enforced;
  5. a STRICT table refuses an empty primary key even where NOT NULL is not written;
  6. no view says SELECT *;
  7. SQLite finds a field whatever the case of its name (trk_RANKING_... and trk_ranking_... are one name);
  8. a refused CHECK names the rule that refused it, without the rule being given a name of its own;
  9. Python can switch off SQLite's acceptance of double-quoted strings on a connection, and then a misspelt
     quoted name is an error;
 10. the longest names, against the 30 characters some guides ask for (a limit of other databases, not SQLite's).
Run:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/check_sql_practices.py [model_sketch_v0_2.sql]
"""
import re
import sqlite3
import sys
from pathlib import Path

# The sketch read: v0.1 unless another of the sketches beside this file is named on the command line.
SKETCH = Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else 'model_sketch_v0_1.sql')
KEYWORDS = set("""
ABORT ACTION ADD AFTER ALL ALTER ALWAYS ANALYZE AND AS ASC ATTACH AUTOINCREMENT BEFORE BEGIN BETWEEN BY
CASCADE CASE CAST CHECK COLLATE COLUMN COMMIT CONFLICT CONSTRAINT CREATE CROSS CURRENT CURRENT_DATE
CURRENT_TIME CURRENT_TIMESTAMP DATABASE DEFAULT DEFERRABLE DEFERRED DELETE DESC DETACH DISTINCT DO DROP EACH
ELSE END ESCAPE EXCEPT EXCLUDE EXCLUSIVE EXISTS EXPLAIN FAIL FILTER FIRST FOLLOWING FOR FOREIGN FROM FULL
GENERATED GLOB GROUP GROUPS HAVING IF IGNORE IMMEDIATE IN INDEX INDEXED INITIALLY INNER INSERT INSTEAD
INTERSECT INTO IS ISNULL JOIN KEY LAST LEFT LIKE LIMIT MATCH MATERIALIZED NATURAL NO NOT NOTHING NOTNULL NULL
NULLS OF OFFSET ON OR ORDER OTHERS OUTER OVER PARTITION PLAN PRAGMA PRECEDING PRIMARY QUERY RAISE RANGE
RECURSIVE REFERENCES REGEXP REINDEX RELEASE RENAME REPLACE RESTRICT RETURNING RIGHT ROLLBACK ROW ROWS
SAVEPOINT SELECT SET TABLE TEMP TEMPORARY THEN TIES TO TRANSACTION TRIGGER UNBOUNDED UNION UNIQUE UPDATE USING
VACUUM VALUES VIEW VIRTUAL WHEN WHERE WINDOW WITH WITHOUT""".split())


def refusal(database, statement: str) -> str:
    """Run a statement that should be refused. Returns SQLite's words, or '' if it was not refused."""
    try:
        database.execute(statement)
        return ''
    except sqlite3.Error as fault:
        return str(fault)


def main() -> int:
    """Print each finding. Returns 0 if every yes-or-no line is yes, else 1."""
    results = []

    def show(words: str, right: bool) -> None:
        results.append(right)
        print(f'  {"yes" if right else "NO "}  {words}')

    assert len(KEYWORDS) == 147
    text = SKETCH.read_text(encoding='utf-8')
    code = re.sub(r"'[^']*'", "''", '\n'.join(line.split('--')[0] for line in text.splitlines()))
    database = sqlite3.connect(':memory:')
    database.executescript(text)
    objects = database.execute("SELECT type, name, sql FROM sqlite_master WHERE type IN ('table', 'view')").fetchall()
    names = [name for _, name, _ in objects]
    for _, name, _ in objects:
        names += [row[1] for row in database.execute(f'PRAGMA table_info({name})')]
    label = SKETCH.name if len(sys.argv) > 1 else 'the sketch'
    print(f'SQLite {sqlite3.sqlite_version}; {label}: {len(objects)} tables and views, {len(names)} names in all')

    clash = sorted(name for name in names if name.upper() in KEYWORDS)
    show(f'1. no name is an SQLite keyword{": " + ", ".join(clash) if clash else ""}', not clash)
    words = re.findall(r'[A-Za-z_][A-Za-z_0-9]*', code)
    lower = sorted({word for word in words if word.upper() in KEYWORDS and word != word.upper()})
    show(f'2. every keyword is in capitals{": " + ", ".join(lower) if lower else ""}', not lower)
    show('3. no double-quoted text in the sketch', '"' not in code)
    tables = [(name, sql) for kind, name, sql in objects if kind == 'table']
    loose = [name for name, sql in tables if not re.search(r'\bSTRICT\b[^)]*$', sql)]
    show(f'4. every table is STRICT ({len(tables)} tables)', not loose)
    database.execute('CREATE TABLE t_key (a TEXT, b INTEGER, PRIMARY KEY (a, b)) STRICT')
    words = refusal(database, 'INSERT INTO t_key VALUES (NULL, 1)')
    show(f'5. a STRICT table refuses an empty key part with no NOT NULL written ({words})', bool(words))
    stars = [name for kind, name, sql in objects if kind == 'view' and re.search(r'SELECT\s+(\w+\.)?\*', sql)]
    show('6. no view says SELECT *', not stars)
    same = database.execute('SELECT trk_ranking_mr7_main_z, TRK_RANKING_MR7_MAIN_Z FROM track_result').fetchall() == []
    show('7. a field is found whatever the case of its name is written in', same)
    words = refusal(database, 'INSERT INTO draw VALUES (1, 2)')
    show(f'8. a refused CHECK says which rule refused ({words})', 'drw_has_drawn_results' in words)
    plain = sqlite3.connect(':memory:')
    plain.execute('CREATE TABLE t (a TEXT)')
    taken = plain.execute('SELECT count(*) FROM t WHERE a = "misspelt_name"').fetchone() == (0,)
    plain.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DML, False)
    words = refusal(plain, 'SELECT count(*) FROM t WHERE a = "misspelt_name"')
    show(f'9. by default a misspelt quoted name is taken as a string: {taken}; switched off, it is an error:',
         taken and bool(words))
    print(f'         {words}')
    longest = sorted(names, key=len, reverse=True)[:3]
    over = sum(len(name) > 30 for name in names)
    print(f'  --   10. names longer than 30 characters: {over} of {len(names)}; the longest:')
    for name in longest:
        print(f'         {name} ({len(name)})')
    print('SQL PRACTICES - END - ' + ('every line yes' if all(results) else 'NOT every line yes'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
