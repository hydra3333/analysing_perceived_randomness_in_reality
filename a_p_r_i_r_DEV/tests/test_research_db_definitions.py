"""Tests of the definition of each game's results database (R-052), its dictionary source, and the rule and the
tool that hold them equal to the reporting part's own columns.

Each test is named for the rule it proves, and plants the fault that rule must catch where one can be planted
(doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, RAT-193, sections 3, 4.6, 5 and 6; the delivery
paper's section 10.1). The databases here are empty or hold invented rows, in memory; the trees are temporary
copies of DB/system. No real tree, result or database is read, and nothing is loaded.

Which of the project's own modules it uses
    db_report_fields, db_dictionary (DB/system/)   the rule for a CSV's headings; the dictionary source's reader
    db_definitions, file_form (deploy/)            DEV's tool under test; the project's checker of a file's form
    reporting.fair_laws, reporting.ranking_reports the game's laws; the Column a report's column is described by
    research.windows_text                          project text read strictly

What uses it
    The project's test suite.
"""
import re
import shutil
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
# The modules are imported from where the tools that use them import them.
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_definitions                                       # noqa: E402  (after the path lines above)
import db_dictionary                                        # noqa: E402
import db_report_fields as fields                           # noqa: E402
import file_form                                            # noqa: E402
from reporting import fair_laws, measures, method_reports, method_table, ranking_reports     # noqa: E402
from research import windows_text                           # noqa: E402

SYSTEM = REPOSITORY_ROOT / 'DB' / 'system'
GAMES = fields.GAMES
# The version of the definition these tests expect, and the facility's mark on a database it built ('R052').
VERSION, APPLICATION_ID = 4, 1378891058
# What the ratified design counted (its section 3's table and 4.6): tables, views, and the two wide tables' fields.
TABLES, VIEWS = 38, 17
WIDE_FIELDS = {'POWERBALL': (600, 203), 'OZLOTTO': (451, 109)}
RULE_LINE = '-- ' + '=' * 102
HEADER_PARTS = ('WHAT THIS FILE IS FOR', 'WHICH GAME, AND WHICH VERSION OF THE DEFINITION',
                'WHICH PART OF THE DESIGN IT CARRIES OUT', 'WHAT RUNS IT, AND AFTER WHAT',
                'WRITTEN BY HAND, OR MADE BY A TOOL')
# SQLite's keywords (sqlite.org/lang_keywords.html, 147 of them, read 23 December 2026): no name may be one.
KEYWORDS = frozenset("""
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


def text_of(name: str, folder: Path = SYSTEM) -> str:
    """A project text file of DB/system (or of another folder), with line feeds."""
    return windows_text.text_of((folder / name).read_bytes(), name).replace('\r\n', '\n')


def definition_text(game: str) -> str:
    return text_of(f'definition_{game}.sql')


def dictionary_of(game: str):
    return db_dictionary.read_dictionary(text_of(f'dictionary_{game}.txt'))


def database_of(test, game: str):
    """An empty database made from the game's definition, in memory, with references not enforced so that a
    test can plant a row in one table alone. It is closed when the test ends."""
    database = sqlite3.connect(':memory:')
    test.addCleanup(database.close)
    database.executescript(definition_text(game))
    database.execute('PRAGMA foreign_keys = OFF')
    return database


def objects_of(database) -> list:
    """[(type, name), ...] of the database's tables and views, in the definition's order."""
    return database.execute("SELECT type, name FROM sqlite_master WHERE type IN ('table', 'view') "
                            "ORDER BY rowid").fetchall()


def fields_of(database, name: str) -> list:
    """[(field, type, 1 if NOT NULL, place in the key or 0), ...] of a table or a view, in its order."""
    return [(row[1], row[2], row[3], row[5]) for row in database.execute(f'PRAGMA table_info({name})')]


def code_of(sql_text: str) -> str:
    """SQL without its comments and with every single-quoted text emptied: what SQLite itself reads as code."""
    return re.sub(r"'[^']*'", "''", '\n'.join(line.split('--')[0] for line in sql_text.split('\n')))


def laws_of(game: str):
    return fair_laws.laws_of_game(game)


class TheRuleForACsvsHeadings(unittest.TestCase):

    def test_a_field_is_named_from_its_heading_by_the_owners_pattern(self):
        self.assertEqual(fields.field_of('trk', 'scored'), 'trk_scored')
        self.assertEqual(fields.field_of('trk', 'MR7.MAIN.Z_low'), 'trk_MR7_MAIN_Z_low')
        self.assertEqual(fields.field_of('trk', 'MR1-T'), 'trk_MR1_T')
        self.assertEqual(fields.field_of('trk', 'MR4.B.2-3.Z.rank'), 'trk_RANKING_MR4_B_2_3_Z')
        self.assertEqual(fields.field_of('mth', 'MR10.MAIN.Z.tags'), 'mth_RANKTAGS_MR10_MAIN_Z')
        self.assertEqual(fields.field_of('hit', 'power_1.5x'), 'hit_power_1_5x')

    def test_every_heading_of_every_csv_of_both_games_has_one_of_the_five_dispositions(self):
        for game in GAMES:
            for kind in fields.KINDS:
                columns = fields.report_columns(laws_of(game), kind)
                found = fields.headings_of(kind, columns)
                with self.subTest(game=game, kind=kind):
                    self.assertEqual([item.heading for item in found], [column.name for column in columns])
                    self.assertTrue(all(item.disposition in fields.DISPOSITIONS for item in found))
                    for item in found:
                        stored = item.disposition in (fields.KEY, fields.ONCE, fields.ROW)
                        self.assertEqual(item.field is not None, stored, item.heading)
                        self.assertEqual(bool(item.note), not stored, item.heading)
                        self.assertEqual(item.sql_type is not None, item.disposition == fields.ROW, item.heading)

    def test_a_key_or_a_once_heading_names_a_field_the_definition_has(self):
        for game in GAMES:
            database = database_of(self, game)
            every = {name for _, thing in objects_of(database) for name, *_ in fields_of(database, thing)}
            for kind in fields.KINDS:
                for item in fields.headings_of(kind, fields.report_columns(laws_of(game), kind)):
                    if item.disposition in (fields.KEY, fields.ONCE):
                        self.assertIn(item.field, every, f'{game} {kind}: the heading {item.heading}')

    def test_a_rank_is_a_whole_number_from_1_and_a_yes_or_no_is_1_or_0_and_a_tracks_observed_is_real(self):
        column = ranking_reports.Column
        self.assertEqual(fields.type_and_check(fields.TRACKS, column('MR7.MAIN.Z.rank', 'MR7.MAIN', 'count', '')),
                         ('INTEGER', '>= 1'))
        self.assertEqual(fields.type_and_check(fields.METHODS, column('low_n', 'core', 'words', '')),
                         ('INTEGER', 'IN (0, 1)'))
        self.assertEqual(fields.type_and_check(fields.TRACKS, column('MR7.MAIN.observed', 'MR7.MAIN', 'count', '')),
                         ('REAL', ''))
        self.assertEqual(fields.type_and_check(fields.TRACKS, column('main_hits', 'core', 'count', '')),
                         ('INTEGER', ''))
        self.assertEqual(fields.type_and_check(fields.TRACKS, column('tags', 'core', 'words', '')), ('TEXT', ''))
        self.assertEqual(fields.type_and_check(fields.HIT_RATES, column('Z', 'core', 'sigma', '')), ('REAL', ''))

    def test_only_the_headings_the_writers_never_leave_empty_are_not_null(self):
        self.assertTrue(fields.is_never_empty(fields.TRACKS, 'scored'))
        self.assertTrue(fields.is_never_empty(fields.TRACKS, 'MR0.W9'))
        self.assertFalse(fields.is_never_empty(fields.TRACKS, 'first_scored'))
        self.assertFalse(fields.is_never_empty(fields.TRACKS, 'MR7.MAIN.observed'))
        self.assertFalse(fields.is_never_empty(fields.METHODS, 'MR0.W1'), 'the methods CSV has no such heading')
        self.assertFalse(fields.is_never_empty(fields.HIT_RATES, 'successes'))

    def test_a_heading_twice_or_a_named_heading_gone_or_two_fields_alike_but_for_case_is_refused(self):
        columns = fields.report_columns(laws_of('POWERBALL'), fields.TRACKS)
        with self.assertRaisesRegex(ValueError, 'there twice: scored'):
            fields.headings_of(fields.TRACKS, columns + [column for column in columns if column.name == 'scored'])
        with self.assertRaisesRegex(ValueError, 'is not there: readout'):
            fields.headings_of(fields.TRACKS, [column for column in columns if column.name != 'readout'])
        alike = ranking_reports.Column('SCORED', 'core', 'count', '')
        with self.assertRaisesRegex(ValueError, 'same name when case is not regarded: trk_scored'):
            fields.headings_of(fields.TRACKS, columns + [alike])
        with self.assertRaisesRegex(ValueError, 'not a kind of ranking CSV'):
            fields.report_columns(laws_of('POWERBALL'), 'OTHER')


class TheDefinitions(unittest.TestCase):

    def test_each_games_definition_is_valid_strict_sql_of_the_designs_size_and_carries_its_version(self):
        for game in GAMES:
            database = database_of(self, game)
            things = objects_of(database)
            tables = [name for kind, name in things if kind == 'table']
            with self.subTest(game=game):
                self.assertEqual((len(tables), len(things) - len(tables)), (TABLES, VIEWS))
                for name in tables:
                    sql = database.execute('SELECT sql FROM sqlite_master WHERE name = ?', (name,)).fetchone()[0]
                    self.assertRegex(sql, r'\) STRICT(, WITHOUT ROWID)?$', f'{name} is not STRICT')
                self.assertEqual(database.execute('PRAGMA user_version').fetchone(), (VERSION,))
                self.assertEqual(database.execute('PRAGMA application_id').fetchone(), (APPLICATION_ID,))
                self.assertEqual((len(fields_of(database, 'track_result')), len(fields_of(database, 'method_result'))),
                                 WIDE_FIELDS[game])
                for kind, name in things:                    # every view can be read: none names a field that is not
                    if kind == 'view':
                        database.execute(f'SELECT count(*) FROM {name}').fetchone()

    def test_each_row_table_is_the_rule_field_for_field_with_its_type_and_whether_it_may_be_empty(self):
        for game in GAMES:
            database = database_of(self, game)
            for kind in fields.KINDS:
                table = fields.ROW_TABLE[kind][0]
                found = fields.headings_of(kind, fields.report_columns(laws_of(game), kind))
                keys = [item.field for item in found if item.disposition == fields.KEY]
                rows = [(item.field, item.sql_type, int(item.never_empty), 0) for item in found
                        if item.disposition == fields.ROW]
                held = [row for row in fields_of(database, table) if row[0] not in fields.LOADER_FIELDS]
                with self.subTest(game=game, table=table):
                    self.assertEqual(sorted(name for name, _, _, key in held if key), sorted(keys))
                    self.assertEqual([row for row in held if not row[3]], rows,
                                     'the table and the reporting part\'s columns differ: a new version is needed')
                    sql = database.execute('SELECT sql FROM sqlite_master WHERE name = ?', (table,)).fetchone()[0]
                    for item in found:
                        if item.disposition == fields.ROW and item.check:
                            self.assertIn(f'CHECK ({item.field} {item.check})', sql)

    def test_the_committed_files_are_exactly_what_the_tool_makes_from_the_reporting_part(self):
        for game in GAMES:
            self.assertEqual(db_definitions.differences(game), [], game)

    def test_a_tall_view_returns_every_field_of_its_wide_table_under_the_right_measure_or_sort(self):
        for game in GAMES:
            database, laws = database_of(self, game), laws_of(game)
            dictionary = dictionary_of(game)
            planted = {}
            for kind in (fields.TRACKS, fields.METHODS):
                table = fields.ROW_TABLE[kind][0]
                for place, (name, sql_type, _, _) in enumerate(fields_of(database, table)):
                    value = {'INTEGER': 1000 + place, 'REAL': place + 0.25, 'TEXT': f'words {place}'}[sql_type]
                    planted[name] = {'trk_type': 'TOP', 'trk_low_n': 1, 'mth_low_n': 0}.get(name, value)
                names = [name for name, *_ in fields_of(database, table)]
                database.execute(f'INSERT INTO {table} ({", ".join(names)}) VALUES ({", ".join("?" * len(names))})',
                                 [planted[name] for name in names])
            cases = ((db_definitions.TRACK_MEASURE_VIEW, 'trk', fields.track_measures(laws), fields.track_parts()),
                     (db_definitions.TRACK_RANK_VIEW, 'trk', fields.track_sorts(laws), ['rank', 'tags']),
                     (db_definitions.METHOD_MEASURE_VIEW, 'mth', fields.method_measures(laws),
                      fields.method_parts()),
                     (db_definitions.METHOD_RANK_VIEW, 'mth', fields.method_sorts(laws), ['rank', 'tags']))
            for view, acronym, names, parts in cases:
                view_acronym, _, _, name_field = db_definitions.VIEW_WORDS[view]
                wanted = [f'{view_acronym}_{part}' for part in parts]
                got = database.execute(f'SELECT {view_acronym}_{name_field}, {", ".join(wanted)} FROM {view}').fetchall()
                with self.subTest(game=game, view=view):
                    self.assertEqual([row[0] for row in got], names, 'one row for each measure or sort, in order')
                    for row in got:
                        expected = [planted[fields.field_of(acronym, f'{row[0]}.{part}')] for part in parts]
                        self.assertEqual(list(row[1:]), expected, row[0])
                    for field, value in zip(wanted, got[0][1:]):     # the type the dictionary states is the type seen
                        seen = {int: 'INTEGER', float: 'REAL', str: 'TEXT'}[type(value)]
                        self.assertEqual(dictionary.entries[field].view_type, seen, field)
                    keys = [name for name, *_ in fields_of(database, view)][:-len(parts) - 1]
                    self.assertEqual([planted[acronym + key[len(view_acronym):]] for key in keys],
                                     list(database.execute(f'SELECT {", ".join(keys)} FROM {view}').fetchone()))

    def test_the_two_games_definitions_differ_only_in_header_made_parts_and_the_one_view(self):
        common = []
        for game in GAMES:
            text = definition_text(game)
            self.assertEqual(text.count(RULE_LINE + '\n'), 2, 'the header lies between two ruled lines')
            body = db_definitions.with_parts(text.split(RULE_LINE + '\n')[2], db_definitions.SQL_MARK,
                                             {name: '' for name in db_definitions.DEFINITION_PARTS})
            start, end = body.index('-- v_draw_wide is the one supplied view'), body.index('GROUP BY drw_number;\n')
            self.assertEqual(body[start:end].count('CREATE VIEW'), 1)
            common.append(body[:start] + body[end:].replace(f'this is {game}', 'this is the game'))
        self.assertEqual(common[0], common[1])


class TheProjectsSqlPractices(unittest.TestCase):

    def test_every_sql_file_opens_with_the_plain_english_header_naming_its_game_and_version(self):
        for game in GAMES:
            text = definition_text(game)
            header = text.split(RULE_LINE + '\n')[1]
            with self.subTest(game=game):
                self.assertTrue(text.startswith(RULE_LINE + '\n'))
                for part in HEADER_PARTS:
                    self.assertIn(f'-- {part}\n', header)
                self.assertIn(f'--   {game}. Definition version {VERSION}:', header)
                self.assertIn(f'PRAGMA user_version = {VERSION};', text)
                self.assertIn(f'definition_{game}_v{VERSION:04d}.sql', header, 'where it goes when it is replaced')
                self.assertTrue(all(line.startswith('--') for line in header.rstrip('\n').split('\n')))

    def test_no_name_is_a_keyword_and_every_keyword_is_in_capitals(self):
        self.assertEqual(len(KEYWORDS), 147)
        for game in GAMES:
            database = database_of(self, game)
            names = [name for _, name in objects_of(database)]
            names += [name for _, thing in objects_of(database) for name, *_ in fields_of(database, thing)]
            self.assertEqual(sorted(name for name in names if name.upper() in KEYWORDS), [], game)
            words = re.findall(r'[A-Za-z_][A-Za-z_0-9]*', code_of(definition_text(game)))
            self.assertEqual(sorted({word for word in words if word.upper() in KEYWORDS and word != word.upper()}),
                             [], game)

    def test_no_double_quoted_text_and_no_view_selects_a_star(self):
        for game in GAMES:
            code = code_of(definition_text(game))
            self.assertNotIn('"', code, f'{game}: SQLite would take a misspelt quoted name as a string, silently')
            self.assertIsNone(re.search(r'SELECT\s+(\w+\.)?\*', code), f'{game}: a supplied view names its fields')

    def test_the_test_of_practices_itself_sees_a_planted_fault_of_each_kind(self):
        self.assertIn('"', code_of('SELECT "misspelt" FROM t; -- a "comment" is not code'))
        self.assertNotIn('"', code_of("SELECT 'a \"quoted\" word' FROM t; -- a \"comment\""))
        self.assertIsNotNone(re.search(r'SELECT\s+(\w+\.)?\*', code_of('CREATE VIEW v AS SELECT t.* FROM t;')))
        self.assertIsNone(re.search(r'SELECT\s+(\w+\.)?\*', code_of('CREATE VIEW v AS SELECT count(*) FROM t;')))


class TheDictionary(unittest.TestCase):

    def test_every_table_view_and_field_is_described_and_nothing_is_described_that_is_not_there(self):
        for game in GAMES:
            database, dictionary = database_of(self, game), dictionary_of(game)
            things = objects_of(database)
            every = []
            with self.subTest(game=game):
                self.assertEqual(sorted(dictionary.objects), sorted(name for _, name in things))
                acronyms = [acronym for acronym, _ in dictionary.objects.values()]
                self.assertEqual(len(set(acronyms)), len(acronyms), 'two tables or views share their three letters')
                for kind, name in things:
                    acronym, words = dictionary.objects[name]
                    marker = f'CREATE {kind.upper()} {name} ' + ('(' if kind == 'table' else 'AS')
                    self.assertIn(f'{marker:<46}-- {acronym}: {words}\n', definition_text(game),
                                  f'{name}: the dictionary and the definition say differently what one row is')
                    for field, _, not_null, key in fields_of(database, name):
                        every.append(field)
                        self.assertTrue(field.startswith(acronym + '_'), f'{field} of {name}')
                        self.assertIn(field, dictionary.entries, f'{name}: the field has no entry')
                        entry = dictionary.entries[field]
                        self.assertEqual(entry.origin == db_dictionary.VIEW_ORIGIN, kind == 'view', field)
                        if kind == 'table' and not not_null and not key:
                            self.assertTrue(entry.null_means, f'{field} may be empty and does not say what that means')
                        if kind == 'table' and (not_null or key):
                            self.assertEqual(entry.null_means, '', f'{field} is never empty, and says what empty means')
                self.assertEqual(sorted(set(dictionary.entries) - set(every)), [], 'an entry with no field')
                self.assertEqual(len(every), len(set(every)), 'a field name is used twice')

    def test_an_entry_made_from_a_pattern_names_its_own_heading_and_a_never_empty_field_has_no_empty_words(self):
        dictionary = dictionary_of('POWERBALL')
        entry = dictionary.entries['trk_MR7_MAIN_P_up_low']
        self.assertEqual((entry.origin, entry.source, entry.unit), ('IN', 'TRK: MR7.MAIN.P_up_low', 'a chance'))
        self.assertEqual(dictionary.entries['trk_RANKING_MR4_B_2_3_Z'].source, 'TRK: MR4.B.2-3.Z.rank')
        self.assertEqual(dictionary.entries['mth_MR11_PB_ties'].source, 'MTH: MR11.PB.ties')
        self.assertEqual(dictionary.entries['trk_MR0_W9'].null_means, '')
        for place in (db_definitions.MEASURE_PLACE, db_definitions.SORT_PLACE):
            left = [name for name, entry in dictionary.entries.items() if place in entry.source + entry.meaning]
            self.assertEqual(left, [], f'the place {place} of a pattern was left in an entry')

    def test_what_is_said_of_an_empty_figure_is_when_the_reporting_part_leaves_it_empty(self):
        """The reporting part's own writers are given a figure of each kind that can leave a cell empty; each reason must be
        said of exactly the fields it empties, in the wide tables' patterns and in the tall views alike."""
        none, approximate, lower, small = ('no scored draw', 'an approximate measure (empty by design)',
                                           'its lower end is not known', 'the chance is too small to write as a number')
        tiny, unknown, exact, bound = -800.0, -float('inf'), fair_laws.EXACT, fair_laws.BOUND
        tails = {None: fair_laws.Tails(-1.0, -1.0, -0.5, -0.5, exact), small: fair_laws.Tails(tiny, tiny, tiny, tiny, exact),
                 lower: fair_laws.Tails(unknown, -667.0, unknown, -667.0, bound)}
        track = {why: ranking_reports.tail_cells(measures.Figure('MR7.MAIN', 5, 4.0, made, ())) for why, made in tails.items()}
        track[none] = ranking_reports.tail_cells(None)

        def cells(made=None, z=1.0, kind=method_table.EXACT_WORDS, undefined=None):
            return method_reports.figure_cells(method_table.MethodFigure('MR5', kind, 1.0, 1.0, 1.0, z, made, undefined=undefined),
                                               False)
        method = {why: cells(made) for why, made in tails.items()}
        method[approximate] = cells(kind=method_table.APPROXIMATE_WORDS)
        method['Z_note says why'] = cells(kind=method_table.APPROXIMATE_WORDS, z=None, undefined='no variance')
        method[none] = method_reports.figure_cells(None, False)
        for game in fields.GAMES:
            dictionary = db_dictionary.read_dictionary(text_of(f'dictionary_{game}.txt'))
            for told, parts, view in ((track, fields.track_parts(), 'vtm'), (method, fields.method_parts(), 'vmm')):
                acronym = 'trk' if view == 'vtm' else 'mth'
                for place, part in enumerate(parts):
                    empties = {why for why, row in told.items() if row[place] in (None, '-')}
                    if approximate in empties:      # the figure without a Z is an approximate one too
                        empties.discard('Z_note says why')
                    if part == 'Z_note':        # empty where there is a Z, whatever its tails
                        self.assertLessEqual({None, approximate, none}, empties)
                        empties = {none, 'Z is defined'}
                    self.assertNotIn(None, empties, part)
                    for entry in (dictionary.patterns[f'{acronym}.{part}'], dictionary.entries[f'{view}_{part}']):
                        said = {why for why in (*told, 'Z is defined') if why and why in entry.null_means}
                        with self.subTest(game=game, part=part, view=view):
                            self.assertEqual(said, empties)
                            self.assertEqual(entry.null_means.count('; or ') + 1, len(empties), 'and no other reason is given')

    def test_a_source_not_in_its_form_is_refused_with_its_line(self):
        good = '@ t | ttt | a thing\nttt_a | IN | somewhere | what it is | a unit | never\n'
        read = db_dictionary.read_dictionary(good + '    seen\n# a comment\n\n% ttt.x | VIEW REAL | t | a pattern\n')
        self.assertEqual(read.objects, {'t': ('ttt', 'a thing')})
        self.assertEqual(read.entries['ttt_a'], db_dictionary.Entry('IN', 'somewhere', 'what it is', 'a unit',
                                                                    'never seen', ''))
        self.assertEqual(read.patterns['ttt.x'].view_type, 'REAL')
        for text, words in (('    continues nothing\n', 'line 1 begins with spaces'),
                            (good + 'ttt_a | IN | s | again\n', 'line 3: "ttt_a" has two entries'),
                            (good + '@ t | ttt | again\n', 'line 3: "t" is described twice'),
                            (good + '@ u | uuu\n', 'line 3: a table\'s or view\'s line has three parts'),
                            (good + 'ttt_b | IN | s\n', 'line 3: an entry has its name'),
                            (good + 'ttt_b | IN | s | m | u | n | more\n', 'this line has 7 parts'),
                            (good + 'ttt_b | MADE | s | m\n', 'line 3: the origin "MADE"'),
                            (good + 'ttt_b | VIEW | s | m\n', 'line 3: the origin "VIEW"'),
                            (good + 'ttt_b | IN REAL | s | m\n', 'line 3: the origin "IN REAL"'),
                            (good + 'ttt_b | IN |  | m\n', 'line 3: an entry has no source or no meaning')):
            with self.subTest(words=words), self.assertRaisesRegex(db_dictionary.DictionaryRefused, re.escape(words)):
                db_dictionary.read_dictionary(text)

    def test_an_entry_written_out_and_read_back_is_the_same_entry(self):
        dictionary = dictionary_of('OZLOTTO')
        for name, entry in list(dictionary.entries.items()) + list(dictionary.patterns.items()):
            lines = db_dictionary.entry_lines(name, entry, db_definitions.WIDTH)
            self.assertTrue(all(len(line) <= db_definitions.WIDTH for line in lines), name)
            self.assertEqual(db_dictionary.read_dictionary('\n'.join(lines) + '\n').entries, {name: entry})


class TheTool(unittest.TestCase):
    """DEV's tool, on a temporary copy of DB/system: the files in the repository are never changed here."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.tree = Path(self.temporary.name)
        shutil.copytree(SYSTEM, self.tree / 'DB' / 'system', ignore=shutil.ignore_patterns('__pycache__'))

    def change(self, name: str, old: str, new: str) -> None:
        """Replace words that stand exactly once in a file of the copy, keeping its form."""
        path = self.tree / 'DB' / 'system' / name
        text = text_of(name, path.parent)
        self.assertEqual(text.count(old), 1, f'{name}: the words to change are not there exactly once')
        path.write_bytes(windows_text.text_bytes(text.replace(old, new)))

    def test_a_copy_of_the_files_is_right_and_a_changed_made_part_is_named_and_written_right_again(self):
        self.assertEqual(db_definitions.differences('POWERBALL', self.tree), [])
        self.change('definition_POWERBALL.sql', '    trk_MR0_W3                    INTEGER NOT NULL,',
                    '    trk_MR0_W3                    INTEGER,')
        self.change('dictionary_POWERBALL.txt', 'trk_MR1_kind | IN | TRK: MR1.kind |', 'trk_MR1_kind | IN | TRK: kind |')
        found = db_definitions.differences('POWERBALL', self.tree)
        self.assertEqual(len(found), 2)
        self.assertRegex(found[0], r'definition_POWERBALL\.sql: the made part "track_result" .* differ at line \d+')
        self.assertIn('dictionary_POWERBALL.txt: the made part "track_result"', found[1])
        self.assertEqual(db_definitions.write('POWERBALL', self.tree),
                         ['definition_POWERBALL.sql', 'dictionary_POWERBALL.txt'])
        for name in ('definition_POWERBALL.sql', 'dictionary_POWERBALL.txt'):
            self.assertEqual((self.tree / 'DB' / 'system' / name).read_bytes(), (SYSTEM / name).read_bytes(), name)
        self.assertEqual(db_definitions.write('POWERBALL', self.tree), [], 'a second WRITE changes nothing')

    def test_a_change_by_hand_outside_the_made_parts_is_left_as_it_is(self):
        self.change('definition_OZLOTTO.sql', '-- drw: a draw record,', '-- drw: one draw record,')
        before = (self.tree / 'DB' / 'system' / 'definition_OZLOTTO.sql').read_bytes()
        self.assertEqual(db_definitions.write('OZLOTTO', self.tree), [])
        self.assertEqual((self.tree / 'DB' / 'system' / 'definition_OZLOTTO.sql').read_bytes(), before)

    def test_a_new_report_column_cannot_slip_past(self):
        real = fields.report_columns

        def with_one_more(name):
            def columns(laws, kind):
                extra = [ranking_reports.Column(name, 'MR7.MAIN', 'count', 'invented')] if kind == fields.TRACKS else []
                return real(laws, kind) + extra
            return columns

        with mock.patch.object(fields, 'report_columns', with_one_more('MR7.MAIN.NEW.rank')):
            found = db_definitions.differences('OZLOTTO', self.tree)
            self.assertEqual([line.split(':')[0] for line in found], ['definition_OZLOTTO.sql', 'dictionary_OZLOTTO.txt'])
            self.assertIn('trk_RANKING_MR7_MAIN_NEW', db_definitions.definition_parts('OZLOTTO')['track_result'])
        with mock.patch.object(fields, 'report_columns', with_one_more('a_new_figure')):
            with self.assertRaisesRegex(db_definitions.DefinitionRefused, 'says nothing of the field trk_a_new_figure'):
                db_definitions.differences('OZLOTTO', self.tree)
        with mock.patch.object(fields, 'report_columns', with_one_more('MR7.MAIN.new_part')):
            with self.assertRaisesRegex(db_definitions.DefinitionRefused, 'no pattern "% trk.new_part"'):
                db_definitions.differences('OZLOTTO', self.tree)

    def test_a_made_part_whose_marks_are_wrong_is_refused_and_a_missing_file_says_so(self):
        marks = db_definitions.SQL_MARK
        for text, words in (('-- GENERATED: BEGIN a\n-- GENERATED: BEGIN b\n', 'begins twice, or begins inside'),
                            ('-- GENERATED: BEGIN a\nx\n', '"a" begins and never ends'),
                            ('-- GENERATED: END a\n', 'ends a made part that had not begun')):
            with self.subTest(words=words), self.assertRaisesRegex(db_definitions.DefinitionRefused, words):
                db_definitions.parts_in(text, marks)
        self.assertEqual(db_definitions.parts_in('-- GENERATED: BEGIN a (words)\nx\ny\n-- GENERATED: END a\nz\n', marks),
                         {'a': 'x\ny'})
        with self.assertRaisesRegex(db_definitions.DefinitionRefused, 'has no .* END lines for b'):
            db_definitions.with_parts('-- GENERATED: BEGIN a\n-- GENERATED: END a\n', marks, {'b': 'x'})
        (self.tree / 'DB' / 'system' / 'dictionary_OZLOTTO.txt').unlink()
        with self.assertRaisesRegex(db_definitions.DefinitionRefused, 'is not there'):
            db_definitions.differences('OZLOTTO', self.tree)

    def test_the_command_says_which_of_three_ends_it_came_to(self):
        said = []
        with mock.patch.object(windows_text, 'say_line', said.append), \
                mock.patch.object(windows_text, 'set_up_standard_streams', lambda: None):
            self.assertEqual(db_definitions.main(['CHECK']), 0)
            self.assertIn('exactly what the reporting part gives', said[-1])
            self.assertEqual(db_definitions.main(['OTHER']), 2)
            self.assertIn('REFUSED: the command is "CHECK"', said[-1])
            self.assertEqual(db_definitions.main(['CHECK', 'WRITE']), 2)
            with mock.patch.object(db_definitions, 'TREE_ROOT', self.tree):
                self.change('definition_OZLOTTO.sql', '    mth_scored                    INTEGER NOT NULL,',
                            '    mth_scored                    INTEGER,')
                self.assertEqual(db_definitions.main([]), 1, 'no word given is CHECK')
                self.assertTrue(any('DIFFERENT: definition_OZLOTTO.sql: the made part "method_result"' in line
                                    for line in said))
                self.assertIn('NOT what the reporting part gives now', said[-1])
                self.assertEqual(db_definitions.main(['write']), 0)
                self.assertTrue(any('OZLOTTO: written: definition_OZLOTTO.sql' in line for line in said))
                (self.tree / 'DB' / 'system' / 'definition_POWERBALL.sql').unlink()
                self.assertEqual(db_definitions.main(['CHECK']), 2)
                self.assertIn('refused', said[-1])


class TheFilesOwnForm(unittest.TestCase):

    def test_sql_is_a_kind_of_project_text_and_every_file_of_this_slice_is_in_its_form(self):
        self.assertEqual(file_form.form_of('DB/system/definition_POWERBALL.sql'), file_form.CRLF)
        paths = [f'DB/system/{name}' for name in ('db_report_fields.py', 'db_dictionary.py')]
        paths += [f'DB/system/{name}_{game}.{end}' for game in GAMES
                  for name, end in (('definition', 'sql'), ('dictionary', 'txt'))]
        paths += ['infrastructure/deploy/db_definitions.py', 'infrastructure/deploy/file_form.py', 'tests/test_research_db_definitions.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, paths)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in paths:
            data = (REPOSITORY_ROOT / path).read_bytes()
            limit = 140 if path.startswith('tests/') else 120
            long = [number for number, line in enumerate(data.decode('utf-8').split('\r\n'), 1) if len(line) > limit]
            if path != 'infrastructure/deploy/file_form.py':                # the checker's own long lines are older than this slice
                self.assertEqual(long, [], f'{path}: lines longer than {limit} characters')
            if path.endswith(('.sql', '.txt')):
                self.assertTrue(data.isascii(), f'{path} is plain ASCII')

    def test_the_new_code_names_every_encoding_and_line_ending_and_the_rule_and_the_reader_write_nothing(self):
        for path in ('DB/system/db_report_fields.py', 'DB/system/db_dictionary.py', 'infrastructure/deploy/db_definitions.py'):
            source = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8')
            with self.subTest(path=path):
                self.assertEqual(file_form.text_without_a_named_encoding(source), [])
                self.assertEqual(file_form.writes_without_a_named_line_ending(source), [])
                if path.startswith('DB/'):
                    self.assertFalse('open(' in source or '.write' in source, 'it opens no file and changes none')


if __name__ == '__main__':
    unittest.main()
