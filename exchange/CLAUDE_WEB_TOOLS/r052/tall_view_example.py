"""R-052: a stored row and the tall view, on invented values (no draw or result is read). Names are illustrations.

mrs_ stands for an invented table acronym and mrt_ for the view's. Run: python -I -B <this file>
"""
import sqlite3

SCRIPT = """
CREATE TABLE method_result (
    mrs_game TEXT NOT NULL, mrs_draw INTEGER NOT NULL, mrs_method TEXT NOT NULL,
    mrs_type TEXT NOT NULL CHECK (mrs_type IN ('TOP', 'WORST')),
    mrs_MR7_MAIN_observed INTEGER, mrs_MR7_MAIN_Z_low REAL, mrs_RANKING_MR7_MAIN_Z INTEGER,
    mrs_MR7_PB_observed INTEGER, mrs_MR7_PB_Z_low REAL, mrs_RANKING_MR7_PB_Z INTEGER,
    PRIMARY KEY (mrs_game, mrs_draw, mrs_method, mrs_type)) STRICT;
INSERT INTO method_result VALUES
    ('POWERBALL', 1600, 'A', 'TOP',   310,  0.6,  14, 25,  2.4,   2),
    ('POWERBALL', 1600, 'A', 'WORST', 295, -0.3, 131, 12, -0.8, 160);
CREATE VIEW method_result_tall AS
    SELECT mrs_game AS mrt_game, mrs_draw AS mrt_draw, mrs_method AS mrt_method, mrs_type AS mrt_type,
           'MR7_MAIN' AS mrt_measure, mrs_MR7_MAIN_observed AS mrt_observed, mrs_MR7_MAIN_Z_low AS mrt_Z_low,
           mrs_RANKING_MR7_MAIN_Z AS mrt_RANKING_Z
    FROM method_result
    UNION ALL
    SELECT mrs_game, mrs_draw, mrs_method, mrs_type,
           'MR7_PB', mrs_MR7_PB_observed, mrs_MR7_PB_Z_low, mrs_RANKING_MR7_PB_Z
    FROM method_result;
"""
QUERIES = (
    'SELECT * FROM method_result',
    'SELECT * FROM method_result_tall ORDER BY mrt_game, mrt_draw, mrt_method, mrt_type, mrt_measure',
    "SELECT mrt_method, mrt_type, mrt_measure, mrt_Z_low, mrt_RANKING_Z FROM method_result_tall "
    "WHERE mrt_game = 'POWERBALL' AND mrt_draw = 1600 AND mrt_Z_low > 2")

print('SQLite', sqlite3.sqlite_version)
database = sqlite3.connect(':memory:')
database.executescript(SCRIPT)
for query in QUERIES:
    cursor = database.execute(query)
    print('\n' + query)
    print(' | '.join(column[0] for column in cursor.description))
    for row in cursor:
        print(' | '.join(str(value) for value in row))
