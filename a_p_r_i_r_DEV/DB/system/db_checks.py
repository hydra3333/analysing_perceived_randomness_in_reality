"""The reader and the runner of a game's check queries: what a finished results database must satisfy.

What this file is for
    Each game's results database (R-052) is checked, when it is built, by plain SQL kept beside its definition:
    DB/system/check_<GAME>.sql. Every check there is one query that returns the rows at fault and no row when the
    database is sound, with words above it saying what it must return. This file reads that text into checks,
    refusing a text that is not in its form, and runs one check on an open database. It reads the text and the
    database it is given, and changes neither.

How the check file is written
    A check begins with a line  -- CHECK <name>  (the name: small letters, digits and underscores). The comment
    lines that follow it are its words, which begin "Must return no rows." Then comes its SQL, one statement that
    begins SELECT or WITH and ends with the first line whose SQL ends ';'. Before the first check stands the
    file's header; between checks, only comments and empty lines.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.2 (the checks on the
    finished database), and doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md, section 10.1
    (the check queries the loader runs, each saying what it must return).

Which of the project's own modules it uses
    None: standard library only.

What uses it
    tests/test_research_db_checks.py. To come in stage 4: the loader, which runs every check on the database it
    has built and fails the build if one returns a row.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

# The line that begins a check, and the words every check's words begin with.
CHECK_LINE = re.compile(r'-- CHECK ([a-z0-9_]+)\Z')
FIRST_WORDS = 'Must return no rows.'
COMMENT = '--'
# The words a check's one statement may begin with.
STATEMENT_BEGINNINGS = ('SELECT', 'WITH')
# How many rows at fault are fetched for showing, unless the caller asks for another number.
ROWS_SHOWN = 20


class ChecksRefused(ValueError):
    """A check file that is not in its form. Its words name the line and say what is wrong with it."""


@dataclass(frozen=True)
class Check:
    """One check query.

    name: for example 'draw_numbers_run_unbroken'.  words: what it must return, in plain words.
    sql: its one statement, with line feeds, ending ';'.
    """
    name: str
    words: str
    sql: str


@dataclass(frozen=True)
class Finding:
    """What one check returned.

    columns: the names of the query's columns, for example ('chk_what', 'chk_drw_number').
    rows: the first rows at fault, at most the number asked for; () when the database is sound in this.
    more: True if there are rows at fault beyond those.
    """
    columns: tuple
    rows: tuple
    more: bool


def _sql_of(line: str) -> str:
    """A line's SQL: what stands before any comment on it, without its trailing spaces."""
    return line.split(COMMENT)[0].rstrip()


def read_checks(text: str) -> list:
    """Read a check file.

    text: the whole file, with either line ending.
    Returns the checks in the file's order, for example [Check('one_build_row_and_one_game_row', 'Must return no
    rows. A row names ...', 'SELECT ...;'), ...]. Refuses (ChecksRefused), naming the line: SQL that belongs to
    no check; a check named twice; a check whose words do not begin "Must return no rows."; a check with no
    statement, with a statement that does not begin SELECT or WITH, or with a statement that never ends; and a
    file with no check at all.
    """
    checks, names = [], set()
    name, words, sql, begun_at = None, [], [], 0
    for number, line in enumerate(text.replace('\r\n', '\n').split('\n'), 1):
        begins = CHECK_LINE.match(line.rstrip())
        if begins:
            if name is not None:
                raise ChecksRefused(f'line {number}: the check "{name}" (line {begun_at}) has no statement that ends '
                                    f'with ";" before the next check begins. Complete it.')
            name, words, sql, begun_at = begins.group(1), [], [], number
            if name in names:
                raise ChecksRefused(f'line {number}: the check "{name}" is there twice. Give each check its own name.')
            names.add(name)
        elif name is None:
            if _sql_of(line):
                raise ChecksRefused(f'line {number}: SQL that belongs to no check. Every statement stands beneath a '
                                    f'line "-- CHECK <name>" and its words.')
        elif not sql and line.startswith(COMMENT):
            words.append(line[len(COMMENT):].strip())
        elif sql or _sql_of(line):
            if not sql:
                said = ' '.join(words)
                if not said.startswith(FIRST_WORDS):
                    raise ChecksRefused(f'line {begun_at}: the words of the check "{name}" do not begin '
                                        f'"{FIRST_WORDS}" Say there what the check must return.')
                if not line.startswith(STATEMENT_BEGINNINGS):
                    raise ChecksRefused(f'line {number}: the statement of the check "{name}" does not begin SELECT or '
                                        f'WITH. A check only reads.')
            sql.append(line.rstrip())
            if _sql_of(line).endswith(';'):
                checks.append(Check(name, ' '.join(words), '\n'.join(sql)))
                name = None
    if name is not None:
        raise ChecksRefused(f'line {begun_at}: the check "{name}" has no statement that ends with ";". Complete it.')
    if not checks:
        raise ChecksRefused('The file holds no check: no line "-- CHECK <name>" was found. Restore it from Git.')
    return checks


def run_check(database, check: Check, rows_shown: int = ROWS_SHOWN) -> Finding:
    """Run one check on an open database.

    database: an sqlite3 connection to a database made from the game's definition.  check: one of read_checks().
    rows_shown: the most rows at fault to fetch.
    Returns a Finding; its rows are () when the database is sound in what the check looks at. sqlite3.Error
    passes through if the statement cannot run: that is a fault of the check file or of the definition, not a
    finding about the data.
    """
    cursor = database.execute(check.sql)
    columns = tuple(column[0] for column in cursor.description)
    rows = cursor.fetchmany(rows_shown + 1)
    return Finding(columns, tuple(rows[:rows_shown]), len(rows) > rows_shown)
