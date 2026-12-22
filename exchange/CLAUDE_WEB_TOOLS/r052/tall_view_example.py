"""R-052: the stored form and the tall view, on invented values (no draw or result is read). Run: python -I -B <this>"""
import sqlite3

SCRIPT = """
CREATE TABLE method_result (
    game TEXT NOT NULL, draw INTEGER NOT NULL, method TEXT NOT NULL,
    type TEXT NOT NULL CHECK (type IN ('TOP', 'WORST')),
    MR7_MAIN_observed INTEGER, MR7_MAIN_Z_low REAL, MR7_MAIN_RANKING_Z INTEGER,
    MR7_PB_observed INTEGER, MR7_PB_Z_low REAL, MR7_PB_RANKING_Z INTEGER,
    PRIMARY KEY (game, draw, method, type)) STRICT;
INSERT INTO method_result VALUES
    ('POWERBALL', 1600, 'A', 'TOP',   310,  0.6,  14, 25,  2.4,   2),
    ('POWERBALL', 1600, 'A', 'WORST', 295, -0.3, 131, 12, -0.8, 160);
CREATE VIEW method_result_tall AS
    SELECT game, draw, method, type, 'MR7_MAIN' AS measure, MR7_MAIN_observed AS observed,
           MR7_MAIN_Z_low AS Z_low, MR7_MAIN_RANKING_Z AS RANKING_Z FROM method_result
    UNION ALL
    SELECT game, draw, method, type, 'MR7_PB', MR7_PB_observed, MR7_PB_Z_low, MR7_PB_RANKING_Z FROM method_result;
"""
QUERIES = (
    'SELECT * FROM method_result',
    'SELECT * FROM method_result_tall ORDER BY game, draw, method, type, measure',
    "SELECT method, type, MR7_MAIN_RANKING_Z, MR7_PB_RANKING_Z FROM method_result "
    "WHERE game = 'POWERBALL' AND draw = 1600 AND MR7_MAIN_RANKING_Z <= 20",
    "SELECT method, type, measure, Z_low, RANKING_Z FROM method_result_tall "
    "WHERE game = 'POWERBALL' AND draw = 1600 AND Z_low > 2")

print('SQLite', sqlite3.sqlite_version)
database = sqlite3.connect(':memory:')
database.executescript(SCRIPT)
for query in QUERIES:
    cursor = database.execute(query)
    print('\n' + query)
    print(' | '.join(column[0] for column in cursor.description))
    for row in cursor:
        print(' | '.join(str(value) for value in row))
