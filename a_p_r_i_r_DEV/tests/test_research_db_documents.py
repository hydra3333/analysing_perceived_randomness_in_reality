"""Tests of the documents of the results database (R-052): the field reports, the diagrams and the guide.

The two documents of each game that DEV's tool makes must be what the definition and the dictionary source give now;
what the tool says in words of its own (the views' keys and sources, the joins, the build's own checks) must be so in a
database that the real build made; and what the guide tells the owner to type must work there.

Which of the project's own modules it uses
    db_documents, db_lists, file_form (deploy/)     the tool; the lists' reader; the checker of a file's form
    db_definitions, db_dictionary           the committed definitions and dictionary sources, through the tool
    db_query (DB/system/)                   the command the guide's SQL is run by
    db_fixtures, research_fixtures, test_research_db_build (tests/)     the invented trees, and the real build in them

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

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_documents                                         # noqa: E402  (after the path lines above)
import db_lists                                             # noqa: E402
import db_query                                             # noqa: E402
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from db_fixtures import printed                             # noqa: E402
from test_research_db_build import GAMES, build, made, worked_tree      # noqa: E402

DB = REPOSITORY_ROOT / 'DB'
GUIDE = 'DB_README.md'
MADE = [name.format(game=game) for game in GAMES for name in (db_documents.REPORT_NAME, db_documents.DIAGRAMS_NAME)]


def text_of(name: str) -> str:
    """A document of the DB folder, with line feeds."""
    return (DB / name).read_bytes().decode('utf-8').replace('\r\n', '\n')


def blocks(text: str, language: str) -> list:
    """The fenced blocks of one language in a document, in order."""
    return re.findall(rf'(?ms)^```{language}\n(.*?)^```$', text)


class TheMadeDocuments(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.models = {game: db_documents.read_model(game) for game in GAMES}

    def test_they_are_exactly_what_the_definitions_and_the_dictionaries_give_now(self):
        for game in GAMES:
            self.assertEqual(db_documents.differences(game), [], 'run infrastructure\\deploy\\db_documents.py WRITE and commit them')

    def test_every_table_view_and_field_is_in_the_field_report_with_its_own_words(self):
        for game, model in self.models.items():
            text = text_of(db_documents.REPORT_NAME.format(game=game))
            flowed = ' '.join(text.split())
            missing = [thing.name for thing in model.things if f'\n### `{thing.name}`\n' not in text]
            missing += [name for thing in model.things for name, *_ in thing.fields if f'`{name}`' not in text]
            for name, entry in model.by_hand.entries.items():       # the made entries' words are the patterns'
                words = ' '.join(entry.meaning.split())
                missing += [] if words[0].upper() + words[1:] in flowed else [name]
            for key, pattern in model.by_hand.patterns.items():
                words = ' '.join(pattern.meaning.split())
                missing += [] if words[0].upper() + words[1:] in flowed else [key]
            for name, entry in [*model.by_hand.entries.items(), *model.by_hand.patterns.items()]:
                empty = f'may be empty ({" ".join((entry.null_means or "").split())})'
                missing += [] if not entry.null_means or empty in flowed else [f'{name}: what empty means']
            with self.subTest(game=game):
                self.assertEqual(missing, [])
                self.assertIn(f'{sum(len(thing.fields) for thing in model.things):,} fields', text)

    def test_each_reference_is_shown_with_both_its_ends_and_every_word_said_of_one_is_of_a_real_one(self):
        for game, model in self.models.items():
            text = text_of(db_documents.DIAGRAMS_NAME.format(game=game))
            pairs = {(reference.parent, reference.child) for reference in model.references}
            self.assertEqual(set(db_documents.BUILD_CHECKS) - pairs, set(), 'words on a reference the definition has not')
            self.assertEqual([reference.number for reference in model.references], list(range(1, len(model.references) + 1)))
            for reference in model.references:
                part = re.split(r'\n\n(?:\*\*R|#)', text.split(f'**R{reference.number:02}. ')[1])[0]
                for above, below in zip(reference.parent_fields, reference.child_fields):
                    self.assertIn(f'- `{above}` = `{below}`', part)
                pairs_told = '<br/>'.join(f'{a} = {b}' for a, b in zip(reference.parent_fields, reference.child_fields))
                self.assertRegex(text, rf'(?m)^    {reference.parent} \S+ {reference.child} : "R{reference.number:02}<br/>{pairs_told}"$')

    def test_every_table_is_drawn_once_in_a_part_small_enough_to_read_and_the_overview_leaves_no_reference_out(self):
        for model in self.models.values():
            parts = [names for group in model.groups() for names in db_documents.joined_parts(model, group)]
            self.assertEqual(sorted(sum(parts, [])), sorted(thing.name for thing in model.of_kind('table')))
            self.assertIn(['ov1_series', 'ov1_lambda', 'ov1_line', 'ov1_log', 'ov1_weight', 'ov1_member', 'ov1_computed_in'], parts)
            self.assertIn(['report_endpoint', 'report_coverage'], parts, 'joined to the rest only through draw')
            self.assertIn(['barrel', 'main_hit_chance', 'division'], parts, 'the ones that refer to nothing')
            self.assertIn(['hit_rate'], parts)
            lines = db_documents.overview_lines(model)
            told = {tuple(line.split(' --> ')) for line in map(str.strip, lines) if ' --> ' in line}
            hubs = [' '.join(line.split()) for line in lines if ' is a parent of: ' in line]
            self.assertEqual([line.split('`')[1] for line in hubs], ['barrel', 'draw', 'variant'])
            told |= {(line.split('`')[1], child) for line in hubs for child in line.rstrip('.').split(': ')[1].split(', ')}
            self.assertEqual(told, {(reference.parent, reference.child) for reference in model.references})

    def test_the_plain_words_of_the_diagrams_are_of_key_fields_and_tables_that_are_there(self):
        for game in GAMES:
            model = db_documents.read_model(game)
            text = db_documents.diagrams_text(model)
            for name, words in db_documents.FIELD_WORDS.items():
                self.assertRegex(text, rf'\n        (?:INTEGER|TEXT|REAL) {name} [A-Z, ]+ "{words}"\n')
            for name, words in db_documents.TABLE_WORDS.items():
                self.assertIn(f'- `{name}`: {words}.', ' '.join(text.split()))

    def test_what_is_repeated_on_purpose_is_told_of_fields_that_are_there(self):
        for game, model in self.models.items():
            there = {name for thing in model.of_kind('table') for name, *_ in thing.fields}
            told = [name for names, *_ in db_documents.REPEATED_ON_PURPOSE for name in names]
            self.assertEqual(set(told) - there, set())
            text = text_of(db_documents.DIAGRAMS_NAME.format(game=game)).split('\n## 7. ')[1]
            self.assertEqual([name for name in told if f'`{name}`' not in text], [])

    def test_a_table_says_both_ends_of_its_references_and_who_refers_to_it_and_a_measure_says_what_it_measures(self):
        text = ' '.join(text_of('DB_FIELD_REPORT_OZLOTTO.md').split())
        self.assertIn('Refers to: R13, (scg_drw_number, scg_var_identity) = `forecast` (fct_drw_number, fct_var_identity).', text)
        self.assertIn('Referred to by: `forecast_number` (R11), `scoring` (R13).', text)
        self.assertIn('- **MR7.MAIN**, main hits. Every main-barrel number of the ticket that was drawn, prize or not', text)
        self.assertIn('**MR7.MAIN.Z**', text)
        for model in self.models.values():                  # "No field has a default" is so
            self.assertNotRegex(' '.join(thing.sql for thing in model.of_kind('table')), r'(?i)\bDEFAULT\b')

    def test_the_ends_of_a_reference_are_read_rightly(self):
        found = {(r.parent, r.child): r for r in self.models['POWERBALL'].references}
        ends = {pair: (found[pair].parent_required, found[pair].at_most_one_child, found[pair].identifying) for pair in (
            ('draw', 'build'), ('draw', 'forecast'), ('forecast', 'scoring'), ('barrel', 'drawn_number'),
            ('draw', 'report_endpoint'), ('variant', 'source_file'))}
        self.assertEqual(ends, {('draw', 'build'): (True, True, False), ('draw', 'forecast'): (True, False, True),
                                ('forecast', 'scoring'): (True, True, True), ('barrel', 'drawn_number'): (True, False, False),
                                ('draw', 'report_endpoint'): (True, True, True), ('variant', 'source_file'): (False, False, False)})
        self.assertEqual(found[('forecast', 'scoring')].parent_fields, ['fct_drw_number', 'fct_var_identity'])

    def test_what_is_said_of_a_view_is_what_its_sql_reads_and_every_join_named_is_of_fields_that_are_there(self):
        for model in self.models.values():
            names = {thing.name for thing in model.things}
            fields = {name for thing in model.things for name, *_ in thing.fields}
            views = model.of_kind('view')
            self.assertEqual([view.name for view in views], list(db_documents.VIEW_CONTRACTS))
            for view in views:
                read = set(re.findall(r'\b(?:FROM|JOIN)\s+(\w+)', view.sql)) & names
                self.assertEqual(set(db_documents.VIEW_CONTRACTS[view.name][1]), read, view.name)
            for source, target, on, why in db_documents.LOGICAL_JOINS:
                self.assertEqual(set(re.split(', ', f'{source}, {target}')) - names, set())
                self.assertEqual({word for word in re.findall(r'\b[a-z]{3}_\w+', f'{on} {why}') if word != 'mea_id'} - fields, set())

    def test_the_fields_only_the_wide_tables_have_are_listed_and_are_in_no_tall_view(self):
        model = self.models['OZLOTTO']
        alone = db_documents.only_in_the_wide_table(model, 'track_result')
        for name in ('trk_scored', 'trk_MR0_W1', 'trk_last_ten', 'trk_MR1_bits'):
            self.assertIn(name, alone)
        for name in ('trk_drw_number', 'trk_MR1_observed', 'trk_RANKING_MR0'):
            self.assertNotIn(name, alone)
        self.assertIn('mth_MR11_MAIN_ties', db_documents.only_in_the_wide_table(model, 'method_result'))


class TheCommand(unittest.TestCase):

    def test_a_change_is_seen_written_once_and_the_words_and_codes_say_so(self):
        with tempfile.TemporaryDirectory() as folder:
            tree = Path(folder)
            shutil.copytree(DB, tree / 'DB', ignore=shutil.ignore_patterns('__pycache__', '*.exe', '*.sqlite'))
            source = tree / 'DB' / 'system' / 'dictionary_OZLOTTO.txt'
            source.write_bytes(source.read_bytes().replace(b'game this database is of', b'one game this is of'))
            name = 'DB_FIELD_REPORT_OZLOTTO.md'
            before = {path: path.read_bytes() for path in (tree / 'DB').glob('*.md')}
            code, said = printed(db_documents.main, [], tree)
            self.assertEqual((code, said.count('DIFFERENT: ')), (1, 1), said)
            self.assertIn(f'DIFFERENT: {name}\n', said)
            self.assertEqual({path: path.read_bytes() for path in before}, before, 'CHECK changes nothing')
            code, said = printed(db_documents.main, ['write'], tree)
            self.assertEqual((code, said.count('written: ')), (0, 1), said)
            self.assertEqual({path.name for path in before if path.read_bytes() != before[path]}, {name})
            self.assertIn(b'one game this is of', (tree / 'DB' / name).read_bytes())
            self.assertEqual(printed(db_documents.main, ['CHECK'], tree)[0], 0)
            (tree / 'DB' / name).unlink()
            self.assertEqual(printed(db_documents.main, ['CHECK'], tree)[0], 1, 'a document that is not there')

    def test_another_word_and_a_source_that_cannot_be_read_are_refused(self):
        for words in (['BUILD'], ['WRITE', 'CHECK']):
            code, said = printed(db_documents.main, words, REPOSITORY_ROOT)
            self.assertEqual((code, said.startswith('REFUSED: ')), (2, True), said)
        with tempfile.TemporaryDirectory() as folder:
            shutil.copytree(DB, Path(folder) / 'DB', ignore=shutil.ignore_patterns('__pycache__', '*.exe', '*.sqlite'))
            (Path(folder) / 'DB' / 'system' / 'dictionary_POWERBALL.txt').write_bytes(b'no entry\r\n')
            code, said = printed(db_documents.main, ['WRITE'], Path(folder))
            self.assertEqual(code, 2, said)
            self.assertIn('REFUSED: DictionaryRefused', said)


class OnBuiltDatabases(fx.JobCase):

    def setUp(self):
        super().setUp()
        self.made = worked_tree(self)
        self.assertEqual(build(self.made, 'BOTH')[0], 0)
        self.paths = {name.split('_')[1]: self.made / 'DB' / name for name in made(self.made)['databases']}

    def test_each_views_own_key_is_never_empty_and_never_twice(self):
        for game, path in self.paths.items():
            database = sqlite3.connect(path)
            self.addCleanup(database.close)
            for view, (key, *_) in db_documents.VIEW_CONTRACTS.items():
                rows, keys = database.execute(f'SELECT (SELECT count(*) FROM {view}), (SELECT count(*) FROM (SELECT DISTINCT '
                                              f'{", ".join(key)} FROM {view} WHERE '
                                              + ' AND '.join(f'{name} IS NOT NULL' for name in key) + '))').fetchone()
                with self.subTest(game=game, view=view):
                    self.assertEqual(rows, keys)

    def test_every_sql_block_of_the_guide_runs_in_order_on_both_games_and_the_questions_have_answers(self):
        written = blocks(text_of(GUIDE), 'sql')
        self.assertGreater(len(written), 6)
        for game, path in self.paths.items():
            for number, sql in enumerate(written, 1):
                file = self.made / 'DB' / f'block_{number}.sql'
                file.write_text(sql, encoding='utf-8')
                code, said = printed(db_query.main, [str(path), str(file)], self.made)
                with self.subTest(game=game, block=number):
                    self.assertEqual(code, 0, said)
                    if sql.startswith('SELECT') and 'supplementary' not in sql:
                        self.assertRegex(said, r'(?m)^[1-9][\d,]* rows?$')
            database = sqlite3.connect(path)
            self.addCleanup(database.close)
            self.assertGreater(database.execute('SELECT main_hits FROM my_watch_so_far').fetchone()[0], -1)
            with self.assertRaisesRegex(sqlite3.IntegrityError, 'my_watch_type_is_top_or_worst'):
                database.execute("INSERT INTO my_watch SELECT var_identity, 'BEST', NULL FROM variant LIMIT 1")
            with self.assertRaisesRegex(sqlite3.IntegrityError, 'bld_id = 1'):
                database.execute('UPDATE build SET bld_id = 2')

    def test_what_the_guide_says_sqlite_does_is_what_it_does(self):
        database = sqlite3.connect(':memory:')
        self.addCleanup(database.close)
        for sql, answer in (("7 / 2", 3), ("7.0 / 2", 3.5), ("'a' || 'b'", 'ab'), ("ifnull(NULL, 0)", 0), ("iif(1, 'x', 'y')", 'x'),
                            ("'ABC' LIKE 'a%'", 1), ("'A' = 'a'", 0), ("'' IS NULL", 0), ("sum(NULL)", None), ("total(NULL)", 0.0),
                            ("9e999 > 1e308", 1)):
            self.assertEqual(database.execute(f'SELECT {sql}').fetchone()[0], answer, sql)
        database.executescript('CREATE TABLE t (g INTEGER, v INTEGER); INSERT INTO t VALUES (1, 5), (1, 5); CREATE VIEW w AS '
                               'SELECT v FROM t;')
        self.assertEqual(database.execute('SELECT v FROM t GROUP BY g').fetchall(), [(5,)], 'an ungrouped field is allowed')
        with self.assertRaisesRegex(sqlite3.OperationalError, 'view'):
            database.execute('UPDATE w SET v = 1')


class TheGuide(unittest.TestCase):

    def test_its_parts_are_the_ones_it_lists_and_its_python_is_python(self):
        text = text_of(GUIDE)
        listed = re.findall(r'(?m)^(\d+\. .+)$', text.split('**What is in this guide**')[1].split('\n## ')[0])
        self.assertEqual(re.findall(r'(?m)^## (\d+\. .+)$', text), listed)
        for block in blocks(text, 'python'):
            compile(block, GUIDE, 'exec')

    def test_it_keeps_the_warnings_the_design_asks_of_it_and_what_it_says_of_a_databases_name_is_so(self):
        text = ' '.join(text_of(GUIDE).split())
        for words in ('That is not proof of where the file came from',              # paper A, section 2, N3(a), with its cure
                      'complete `Run_Reports.bat ALL` with the CSV format on; **then build a new database.**',
                      'ask `report_coverage`, never the rows of the wide tables',
                      "**Keep every database's name ending in `.sqlite`,**"):
            self.assertIn(words, text)
        self.assertEqual([db_lists.never_carried(name) for name in ('copy.db', 'copy.sqlite', 'copy.sqlite-wal')],
                         [False, True, True])

    def test_every_name_it_gives_is_there(self):
        text = text_of(GUIDE)
        known = {'mwt_var_identity', 'mwt_type', 'mwt_why', 'my_watch', 'my_watch_so_far', 'my_watch_type_is_top_or_worst'}
        for game in GAMES:
            model = db_documents.read_model(game)
            known |= {thing.name for thing in model.things} | {name for thing in model.things for name, *_ in thing.fields}
        begun = {name.split('_')[0] for name in known if name.count('_')} - {'my', 'supplied', 'v'}
        told = {word for word in re.findall(r'\b[a-z]+_\w+', text) if word.split('_')[0] in begun or word.startswith('v_')}
        self.assertGreater(len(told), 40)
        self.assertEqual(told - known - {'v_'} - set(re.findall(r'\bAS (\w+)', text)), set())
        named = set(re.findall(r'(?:\bDB_|\bexamples\\|\bsystem\\|\binfrastructure\\)[\w\\]+\.(?:md|bat|ini|exe|py|sql)\b', text))
        self.assertGreater(len(named), 15)
        for name in named:
            path = name.replace('\\', '/')
            there = (REPOSITORY_ROOT if path.startswith('infrastructure/') else DB) / path
            self.assertTrue(there.is_file() or name == 'DB_INSTALL_OWNER.ini', name)
        for launcher in ('DB_BUILD', 'DB_QUERY', 'DB_SAVE', 'DB_OPEN', 'DB_PYTHON'):
            self.assertIn(f'| `{launcher}.bat ', text)
        for word in re.findall(r'--[a-z][a-z-]+', db_query.USAGE):
            self.assertIn(f'`{word}', text)


class TheForm(unittest.TestCase):

    def test_the_files_are_in_their_form_and_no_line_of_words_is_wider_than_a_screen(self):
        files = [f'DB/{name}' for name in MADE + [GUIDE]] + ['infrastructure/deploy/db_documents.py', 'tests/test_research_db_documents.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, files)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for name in files:
            limit, fenced, wide = 140 if name.startswith('tests/') else 120, False, []
            for number, line in enumerate((REPOSITORY_ROOT / name).read_bytes().decode('utf-8').split('\r\n'), 1):
                fenced = fenced != (line.startswith('```') and name.endswith('.md'))
                if len(line) > limit and not (fenced or (name.endswith('.md') and line.startswith('|'))):
                    wide.append(number)
            self.assertEqual(wide, [], name)


if __name__ == '__main__':
    unittest.main()
