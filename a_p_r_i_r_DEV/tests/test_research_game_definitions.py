"""Tests of the master file of game definitions, of its reader, and of the two programs that take their
definitions from it: the engine and the results updater.

Each test is named for the rule it proves and plants the fault that rule must catch. The approved values are
typed here, independently of the file and of the code that reads it, so that a wrong value in the file is found
and is never just read back.
(RAT-157, doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md, sections 3.1 to 3.3
and section 6 tests 8 to 10. No test reaches a website: the updater is loaded with a fetcher that refuses.)
"""
import ast
import contextlib
import copy
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]
if str(TREE_OF_THIS_FILE / 'infrastructure' / 'deploy') not in sys.path:
    sys.path.insert(0, str(TREE_OF_THIS_FILE / 'infrastructure' / 'deploy'))

import file_form                                            # noqa: E402  (after the path line above)
import research_command                                     # noqa: E402
import tree_parts                                           # noqa: E402
import research_fixtures as fx                              # noqa: E402
import updater_fixtures as ufx                              # noqa: E402
from _common import game_profiles                           # noqa: E402
from _common.game_profiles import Barrel, DefinitionsRefused, GameProfile, SourceNames      # noqa: E402
from research import code_identity                          # noqa: E402

# The updater, loaded from its file with its real fetcher replaced by one that refuses.
updater = ufx.load(ufx.NEW_FILE, 'updater_for_the_definitions')
# The master file, as a path from the tree and on disk.
MASTER_NAME = 'src/methods/_common/GAME_DEFINITIONS.json'
MASTER_FILE = TREE_OF_THIS_FILE / MASTER_NAME

# The approved definitions of the two games (the system specification v0.6; unchanged since the first system).
APPROVED = {
    'POWERBALL': GameProfile('POWERBALL', 'POWERBALL_PROFILE_V1', 'POWERBALL_CURRENT_2018', 1144, date(2018, 4, 19),
                             (Barrel('MAIN', 1, 35, 7), Barrel('POWERBALL', 1, 20, 1)), 0, 1577, 1586, None, None, None),
    'OZLOTTO': GameProfile('OZLOTTO', 'OZLOTTO_PROFILE_V2_FIXED_HOLDOUT', 'OZLOTTO_CURRENT_2022', 1474,
                           date(2022, 5, 17), (Barrel('MAIN', 1, 47, 7),), 3, 1694, 1703, None, None, None),
}
# The names the one official source uses for each game (the owner's decision O1, decision log entry 834).
APPROVED_NAMES = {'POWERBALL': SourceNames('powerball', 5132), 'OZLOTTO': SourceNames('oz-lotto', 5130)}
# What the updater must derive: first draw, its date, weekday (Monday is 0: Thursday 3, Tuesday 1), highest main
# number, how many secondary numbers and their highest, the page name and the code.
APPROVED_ERAS = {'POWERBALL': (1144, date(2018, 4, 19), 3, 35, 1, 20, 'powerball', 5132),
                 'OZLOTTO': (1474, date(2022, 5, 17), 1, 47, 3, 47, 'oz-lotto', 5130)}


def in_a_new_process(statements: str, methods_folder: Path = TREE_OF_THIS_FILE / 'src' / 'methods') -> tuple:
    """Run some Python statements in a new process that imports the project's code from this tree's src and
    from the given methods folder. Returns (the exit code, what it printed, what it wrote as errors)."""
    program = (f'import sys; sys.path[:0] = [{str(TREE_OF_THIS_FILE / "src")!r}, {str(TREE_OF_THIS_FILE)!r}, {str(methods_folder)!r}]; '
               + statements)
    done = subprocess.run([sys.executable, '-I', '-B', '-c', program], capture_output=True, text=True,
                          encoding='utf-8', timeout=120)
    return done.returncode, done.stdout, done.stderr


class TheApprovedValues(unittest.TestCase):
    """What the file gives is exactly what was approved, for the engine and for the updater alike."""

    def test_the_profiles_and_the_source_names_are_exactly_the_approved_ones(self):
        self.assertEqual(dict(game_profiles.PROFILES), APPROVED)
        self.assertEqual(list(game_profiles.PROFILES), ['POWERBALL', 'OZLOTTO'])
        self.assertEqual(dict(game_profiles.SOURCE_NAMES), APPROVED_NAMES)
        self.assertIs(game_profiles.POWERBALL, game_profiles.PROFILES['POWERBALL'])
        self.assertIs(game_profiles.OZLOTTO, game_profiles.get_profile('OZLOTTO'))
        self.assertEqual(game_profiles.get_source_names('OZLOTTO'), SourceNames('oz-lotto', 5130))
        for wrong in ('powerball', 'LOTTO', None, 5132):
            for function in (game_profiles.get_profile, game_profiles.get_source_names):
                with self.assertRaisesRegex(ValueError, 'unsupported game_id', msg=wrong):
                    function(wrong)
        for unchangeable in (game_profiles.PROFILES, game_profiles.SOURCE_NAMES):
            with self.assertRaises(TypeError):
                unchangeable['LOTTO'] = None
        with self.assertRaises(Exception):
            game_profiles.POWERBALL.first_draw = 1
        # What every user of a profile relies on, by its own method.
        self.assertEqual((game_profiles.POWERBALL.derived_date(1145), game_profiles.OZLOTTO.draw_key(1474),
                          game_profiles.POWERBALL.historical_development_target_allowed(1576),
                          game_profiles.POWERBALL.historical_development_target_allowed(1577),
                          game_profiles.legacy_powerball_game_id('E1_STANDALONE_MANIFEST_V0_1_REVIEW', None)),
                         (date(2018, 4, 26), 'OZLOTTO_1474', True, False, 'POWERBALL'))

    def test_the_updater_derives_its_games_from_the_same_definitions_and_holds_no_copy_of_them(self):
        derived = {game: (era.first_draw, era.first_date, era.weekday, era.main_max, era.secondary_count,
                          era.secondary_max, era.slug, era.lotterywest_code) for game, era in updater.ERAS.items()}
        self.assertEqual(derived, APPROVED_ERAS)
        with self.assertRaises(TypeError):
            updater.ERAS['LOTTO'] = None
        # The address of a search is, character for character, the one the updater built before RAT-157.
        self.assertEqual(updater.gov_url('POWERBALL', date(2026, 12, 31), date(2027, 1, 20)),
                         'https://www.lotterywest.wa.gov.au/results/powerball?fromDate=Thu+Dec+31+2026'
                         '&toDate=Wed+Jan+20+2027&filterByGame=5132')
        self.assertEqual(updater.gov_url('OZLOTTO', date(2022, 5, 16), date(2023, 5, 1)),
                         'https://www.lotterywest.wa.gov.au/results/oz-lotto?fromDate=Mon+May+16+2022'
                         '&toDate=Mon+May+01+2023&filterByGame=5130')
        # No value of a game is written in the updater's code (its comments and examples apart).
        tree = ast.parse(ufx.NEW_FILE.read_text(encoding='ascii'))
        comments = {id(node.value) for node in ast.walk(tree)
                    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)}
        constants = [node.value for node in ast.walk(tree) if isinstance(node, ast.Constant) and id(node) not in comments]
        self.assertFalse({1144, 1474, 5130, 5132, 35, 47, 20} & {value for value in constants if type(value) is int})
        self.assertFalse([value for value in constants if type(value) is str
                          and ('oz-lotto' in value or value == 'powerball' or '2018' in value or '2022' in value)])
        # A master file that disagrees with the results file's seven main columns is refused when the updater loads.
        six = GameProfile('POWERBALL', 'V', 'E', 1144, date(2018, 4, 19),
                          (Barrel('MAIN', 1, 35, 6), Barrel('POWERBALL', 1, 20, 1)), 0, None, None, None, None, None)
        with mock.patch.object(updater, 'get_profile', lambda game: six):
            with self.assertRaisesRegex(updater.Refused, 'MAIN with 6 numbers drawn, but the results file has 7'):
                updater.era_of('POWERBALL')

    def test_a_new_process_such_as_a_worker_reads_the_same_definitions(self):
        code, printed, errors = in_a_new_process(
            'from _common.game_profiles import PROFILES, SOURCE_NAMES; print(repr((dict(PROFILES), dict(SOURCE_NAMES))))')
        self.assertEqual((code, errors), (0, ''))
        self.assertEqual(printed.strip(), repr((dict(game_profiles.PROFILES), dict(game_profiles.SOURCE_NAMES))))


class TheFile(unittest.TestCase):
    """The master file's own form, and that it is part of the engine."""

    def test_it_is_ascii_json_with_crlf_lines_and_passes_the_file_form_check(self):
        data = MASTER_FILE.read_bytes()
        self.assertTrue(data.isascii() and data.endswith(b'}\r\n'))
        self.assertEqual(data.count(b'\r\n'), data.count(b'\n'), 'CRLF throughout')
        self.assertEqual(file_form.faults_of_files(TREE_OF_THIS_FILE, [MASTER_NAME]), [])
        self.assertEqual(list(json.loads(data)), ['format', 'games'])
        self.assertEqual(game_profiles.DEFINITIONS_PATH, MASTER_FILE, 'read from beside the reader, wherever Python runs')

    def test_it_is_in_the_engines_inventory_so_its_bytes_are_in_the_fingerprint_and_an_install_copies_it(self):
        self.assertIn(MASTER_NAME, code_identity.infrastructure_files(TREE_OF_THIS_FILE))
        self.assertIn(MASTER_NAME, tree_parts.infrastructure_paths(TREE_OF_THIS_FILE), 'what an install copies')
        with tempfile.TemporaryDirectory() as temporary:
            tree = Path(temporary).resolve()
            shutil.copytree(MASTER_FILE.parent, tree / 'src' / 'methods' / '_common',
                            ignore=shutil.ignore_patterns('__pycache__'))
            before = code_identity.infrastructure_fingerprint(tree)
            copied = tree / MASTER_NAME
            copied.write_bytes(copied.read_bytes().replace(b'5132', b'5133'))
            self.assertNotEqual(code_identity.infrastructure_fingerprint(tree), before,
                                'a change to the file is a change of the engine')


class TheReaderRefuses(unittest.TestCase):
    """Every kind of faulty file is refused with the file's path, the place in it and the reason. There is no
    default and nothing to fall back on."""

    def setUp(self):
        """A temporary folder for the faulty files, and the good file's content to change."""
        self._temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self._temporary.cleanup)
        self.path = Path(self._temporary.name).resolve() / 'GAME_DEFINITIONS.json'
        self.good_text = MASTER_FILE.read_bytes().decode('ascii')
        self.good = json.loads(self.good_text)

    def refusal_of_text(self, text) -> str:
        """Write some bytes or text as the file and read it: the refusal's words. Fails if it is not refused."""
        self.path.write_bytes(text if isinstance(text, bytes) else text.encode('utf-8'))
        with self.assertRaises(DefinitionsRefused) as refused:
            game_profiles.read_definitions(self.path)
        self.assertTrue(str(refused.exception).startswith(f'{self.path}: '), 'the message begins with the path')
        self.assertIn('never edited in a tree', str(refused.exception), 'and ends with what to do')
        self.assertEqual(refused.exception.path, self.path)
        return str(refused.exception)

    def refusal_of(self, change) -> str:
        """Change a copy of the good content (change(content) alters it in place) and read it: the refusal."""
        content = copy.deepcopy(self.good)
        change(content)
        return self.refusal_of_text(json.dumps(content, indent=2))

    def test_the_good_file_reads_as_the_approved_values_whatever_the_order_of_its_games(self):
        self.path.write_bytes(MASTER_FILE.read_bytes())
        profiles, names = game_profiles.read_definitions(self.path)
        self.assertEqual((dict(profiles), dict(names)), (APPROVED, APPROVED_NAMES))
        self.good['games'] = dict(reversed(list(self.good['games'].items())))
        self.path.write_text(json.dumps(self.good), encoding='ascii', newline='\n')
        profiles, names = game_profiles.read_definitions(self.path)
        self.assertEqual((list(profiles), list(names)), (['POWERBALL', 'OZLOTTO'], ['POWERBALL', 'OZLOTTO']))
        self.assertEqual(dict(profiles), APPROVED)

    def test_a_file_that_is_missing_not_text_or_not_strict_json(self):
        with self.assertRaisesRegex(DefinitionsRefused, 'the file cannot be read .FileNotFoundError'):
            game_profiles.read_definitions(self.path)
        for text, said in ((b'\xef\xbb\xbf' + self.good_text.encode('ascii'), 'must hold ASCII text only'),
                           (self.good_text.replace('powerball', 'p\u00f6werball'), 'must hold ASCII text only'),
                           (self.good_text.encode('ascii') + b'\x00', 'must hold ASCII text only'),
                           (self.good_text[:-10], 'is not strict JSON'),
                           ('', 'is not strict JSON'),
                           (self.good_text.replace('"first_draw": 1144,', '"first_draw": 1144, "first_draw": 1144,'),
                            'is not strict JSON .the key "first_draw" is given twice'),
                           (self.good_text.replace('"high": 35', '"high": NaN'), 'is not strict JSON .NaN is not'),
                           (self.good_text.replace('"high": 35', '"high": Infinity'), 'is not strict JSON'),
                           ('[]', 'the file: must be an object with the keys format, games')):
            self.assertRegex(self.refusal_of_text(text), said)

    def test_keys_that_are_missing_or_not_known_at_every_level(self):
        def remove(*path):
            """A change that removes the key at the end of a path of keys."""
            def change(content):
                for key in path[:-1]:
                    content = content[key]
                del content[path[-1]]
            return change

        def add(*path):
            """A change that adds a key not known at the end of a path of keys."""
            def change(content):
                for key in path:
                    content = content[key]
                content['colour'] = 'blue'
            return change

        for change, said in (
                (remove('format'), 'the file: must have exactly the keys format, games; missing: format'),
                (add(), 'the file: must have exactly the keys format, games; not known: colour'),
                (remove('games', 'OZLOTTO'), 'games: must have exactly the keys POWERBALL, OZLOTTO; missing: OZLOTTO'),
                (add('games'), 'games: must have exactly the keys POWERBALL, OZLOTTO; not known: colour'),
                (remove('games', 'POWERBALL', 'era_id'), 'games.POWERBALL: must have exactly the keys .*missing: era_id'),
                (remove('games', 'OZLOTTO', 'lotterywest_gov'), 'games.OZLOTTO: .*missing: lotterywest_gov'),
                (add('games', 'OZLOTTO'), 'games.OZLOTTO: must have exactly the keys .*not known: colour'),
                (remove('games', 'POWERBALL', 'barrels', 1, 'low'), r'games.POWERBALL.barrels\[1\]: .*missing: low'),
                (add('games', 'OZLOTTO', 'barrels', 0), r'games.OZLOTTO.barrels\[0\]: .*not known: colour'),
                (remove('games', 'OZLOTTO', 'lotterywest_gov', 'page_name'),
                 'games.OZLOTTO.lotterywest_gov: .*missing: page_name'),
                (add('games', 'POWERBALL', 'lotterywest_gov'), 'games.POWERBALL.lotterywest_gov: .*not known: colour')):
            self.assertRegex(self.refusal_of(change), said)
        self.assertRegex(self.refusal_of(lambda content: content.update(format='GAME_DEFINITIONS_V2')),
                         'format: must be GAME_DEFINITIONS_V1')

    def test_a_field_of_the_wrong_type_in_each_field_in_turn(self):
        def put(key, value, game='POWERBALL'):
            """A change that gives one field of a game a value."""
            return lambda content: content['games'][game].__setitem__(key, value)

        for change, said in (
                (put('version', ''), 'games.POWERBALL.version: must be a text that is not empty'),
                (put('version', 7), 'games.POWERBALL.version: must be a text'),
                (put('era_id', None), 'games.POWERBALL.era_id: must be a text'),
                (put('first_draw', '1144'), 'games.POWERBALL.first_draw: must be a whole number of at least 1'),
                (put('first_draw', 1144.0), 'games.POWERBALL.first_draw: must be a whole number'),
                (put('first_draw', True), 'games.POWERBALL.first_draw: must be a whole number'),
                (put('first_draw', 0), 'games.POWERBALL.first_draw: must be a whole number of at least 1'),
                (put('first_date', '19 April 2018'), 'games.POWERBALL.first_date: must be a date in the form YYYY-MM-DD'),
                (put('first_date', '20180419'), 'games.POWERBALL.first_date: must be a date in the form'),
                (put('first_date', '2018-02-30'), 'games.POWERBALL.first_date: 2018-02-30 is not a real date'),
                (put('first_date', 20180419), 'games.POWERBALL.first_date: must be a date in the form'),
                (put('barrels', {'MAIN': 1}), 'games.POWERBALL.barrels: must be a list of exactly 2 barrel'),
                (put('raw_supplementary_count', '0'), 'games.POWERBALL.raw_supplementary_count: must be a whole number'),
                (put('raw_supplementary_count', False), 'games.POWERBALL.raw_supplementary_count: must be a whole number'),
                (put('holdout_first', None), 'games.POWERBALL.holdout_first .with its pair, a whole number or both null.'),
                (put('holdout_last', '1586'), 'games.POWERBALL.holdout_last .with its pair'),
                (put('holdout_last', 1500), 'games.POWERBALL: invalid holdout bounds'),
                (put('nominal_draw_time', 2030), 'games.POWERBALL.nominal_draw_time .a text or null.'),
                (put('timezone', ''), 'games.POWERBALL.timezone .a text or null.'),
                (put('closing_time_utc', ['x']), 'games.POWERBALL.closing_time_utc .a text or null.'),
                (put('lotterywest_gov', 'powerball'), 'games.POWERBALL.lotterywest_gov: must be an object'),
                (lambda content: content['games']['OZLOTTO']['barrels'][0].__setitem__('high', '47'),
                 r'games.OZLOTTO.barrels\[0\].high: must be a whole number')):
            self.assertRegex(self.refusal_of(change), said)

    def test_a_game_of_any_shape_but_the_one_the_programs_are_written_for(self):
        # Each of these files is well formed in general: the faults are of shape alone.
        def barrel(game, position, key, value):
            """A change that gives one field of one barrel a value."""
            return lambda content: content['games'][game]['barrels'][position].__setitem__(key, value)

        def barrels(game, change):
            """A change made to a game's list of barrels."""
            return lambda content: change(content['games'][game]['barrels'])

        for change, said in (
                (barrels('POWERBALL', lambda listed: listed.append({'barrel_id': 'BONUS', 'low': 1, 'high': 9, 'selected': 1})),
                 'games.POWERBALL.barrels: must be a list of exactly 2 barrel.s., MAIN then POWERBALL'),
                (barrels('POWERBALL', lambda listed: listed.pop()), 'games.POWERBALL.barrels: must be a list of exactly 2'),
                (barrels('POWERBALL', lambda listed: listed.reverse()),
                 r'games.POWERBALL.barrels\[0\].barrel_id: must be MAIN .*MAIN then POWERBALL, in that order'),
                (barrels('OZLOTTO', lambda listed: listed.append({'barrel_id': 'SUPP', 'low': 1, 'high': 47, 'selected': 3})),
                 'games.OZLOTTO.barrels: must be a list of exactly 1 barrel.s., MAIN'),
                (barrel('OZLOTTO', 0, 'barrel_id', 'BALLS'), r'games.OZLOTTO.barrels\[0\].barrel_id: must be MAIN'),
                (barrel('POWERBALL', 0, 'selected', 6), r'games.POWERBALL.barrels\[0\].selected: must be a whole number from 7 to 7'),
                (barrel('OZLOTTO', 0, 'selected', 8), r'games.OZLOTTO.barrels\[0\].selected: must be a whole number from 7 to 7'),
                (barrel('POWERBALL', 1, 'selected', 2), r'games.POWERBALL.barrels\[1\].selected: must be a whole number from 1 to 1'),
                (barrel('POWERBALL', 0, 'low', 2), r'games.POWERBALL.barrels\[0\].low: must be a whole number from 1 to 1'),
                (barrel('POWERBALL', 1, 'low', 0), r'games.POWERBALL.barrels\[1\].low: must be a whole number from 1 to 1'),
                (barrel('POWERBALL', 0, 'high', 6), r'games.POWERBALL.barrels\[0\].high: 7 numbers cannot be drawn from 1 to 6'),
                (barrel('OZLOTTO', 0, 'high', 9),
                 r'games.OZLOTTO.barrels\[0\].high: 7 main and 3 supplementary numbers, all different, cannot be drawn '
                 r'from 1 to 9'),
                (lambda content: content['games']['POWERBALL'].__setitem__('raw_supplementary_count', 3),
                 'games.POWERBALL.raw_supplementary_count: must be a whole number from 0 to 0'),
                (lambda content: content['games']['OZLOTTO'].__setitem__('raw_supplementary_count', 2),
                 'games.OZLOTTO.raw_supplementary_count: must be a whole number from 3 to 3')):
            self.assertRegex(self.refusal_of(change), said)
        # A highest number is a value, not a shape: another one that fits is read (and would be another game era,
        # which the approved-values test above then finds).
        content = copy.deepcopy(self.good)
        content['games']['OZLOTTO']['barrels'][0]['high'] = 45
        self.path.write_text(json.dumps(content), encoding='ascii', newline='\n')
        self.assertEqual(game_profiles.read_definitions(self.path)[0]['OZLOTTO'].barrels[0].high, 45)

    def test_the_websites_names_can_only_be_one_step_of_an_address_and_each_game_has_its_own(self):
        def name(value, game='POWERBALL'):
            """A change that gives a game's page name a value."""
            return lambda content: content['games'][game]['lotterywest_gov'].__setitem__('page_name', value)

        def code(value, game='POWERBALL'):
            """A change that gives a game's code a value."""
            return lambda content: content['games'][game]['lotterywest_gov'].__setitem__('game_filter_code', value)

        for value in ('', 'Powerball', 'power ball', 'power/ball', '../powerball', 'powerball?x=1', 'power.ball',
                      'https://example.net', 'powerball#', '9lives', '-powerball', 'powerball\n', 'a' * 41, 5132, None):
            self.assertRegex(self.refusal_of(name(value)),
                             'games.POWERBALL.lotterywest_gov.page_name: must be 1 to 40 lower-case letters, digits '
                             'and hyphens, beginning with a letter', value)
        for value in (0, -5132, 100000, '5132', 5132.0, True, None):
            self.assertRegex(self.refusal_of(code(value)),
                             'games.POWERBALL.lotterywest_gov.game_filter_code: must be a whole number from 1 to 99999')
        self.assertRegex(self.refusal_of(name('oz-lotto')),
                         'games: two games have the same lotterywest_gov.page_name; each game must have its own')
        self.assertRegex(self.refusal_of(code(5130)),
                         'games: two games have the same lotterywest_gov.game_filter_code')
        self.assertEqual(self.refusal_of(name('oz-lotto')).count('\n'), 0, 'one line')


class BothProgramsAndTheCommands(unittest.TestCase):
    """A faulty master file stops the engine and the updater alike, before anything else runs; the commands that
    need it say so in one plain line; a backup does not need it."""

    def setUp(self):
        """A temporary folder holding a copy of the reader's folder whose master file is of the wrong shape: a
        file that is well formed in general, with six main numbers."""
        self._temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self._temporary.cleanup)
        self.root = Path(self._temporary.name).resolve()
        self.methods = self.root / 'methods'
        shutil.copytree(MASTER_FILE.parent, self.methods / '_common', ignore=shutil.ignore_patterns('__pycache__'))
        self.faulty = self.methods / '_common' / 'GAME_DEFINITIONS.json'
        content = json.loads(MASTER_FILE.read_bytes())
        content['games']['POWERBALL']['barrels'][0]['selected'] = 6
        self.faulty.write_bytes(json.dumps(content, indent=2).replace('\n', '\r\n').encode('ascii'))

    def test_the_engine_and_the_updater_both_stop_when_they_load_and_nothing_else_has_run(self):
        for module in ('research.reader', 'research.research_job', 'reporting.report_job', 'updater.results_updater'):
            code, printed, errors = in_a_new_process(f'import {module}; print("loaded")', self.methods)
            self.assertNotEqual(code, 0, module)
            self.assertEqual(printed, '', module)
            self.assertIn('DefinitionsRefused', errors, module)
            self.assertIn(f'{self.faulty}: games.POWERBALL.barrels[0].selected: must be a whole number from 7 to 7',
                          errors, module)
        code, printed, errors = in_a_new_process('import updater.results_updater; print("loaded")')
        self.assertEqual((code, printed.strip()), (0, 'loaded'), errors)

    def test_a_backup_needs_none_of_the_definitions(self):
        code, printed, errors = in_a_new_process(
            'import infrastructure.shared.settings, infrastructure.shared.tree_lock, infrastructure.backup.backup; '
            'print([name for name in sys.modules if "game_profiles" in name])', self.methods)
        self.assertEqual((code, printed.strip()), (0, '[]'), errors)

    def run_a_command(self, tree: Path, command: str, module: str) -> tuple:
        """Run research_command's run_command for one command word in an invented tree, with the definitions
        loaded from the given module. Returns (the exit code, the lines printed)."""
        printed, path_before = io.StringIO(), list(sys.path)
        try:
            with mock.patch.object(research_command, 'TREE_ROOT', tree), \
                    mock.patch.object(research_command, 'IMPORT_FOLDERS', (TREE_OF_THIS_FILE / 'src', TREE_OF_THIS_FILE)), \
                    mock.patch.object(research_command, 'DEFINITIONS_MODULE', module), \
                    mock.patch.object(sys, 'prefix', str(tree / '.venv')), contextlib.redirect_stdout(printed):
                code = research_command.run_command([command])
        finally:
            sys.path[:] = path_before
        # The start's environment warnings (W6) are not this file's subject: an invented tree has no list.
        return code, [line for line in printed.getvalue().splitlines()
                      if not line.startswith(research_command.W6)]

    def test_the_three_commands_that_need_the_file_refuse_in_one_plain_line_and_a_backup_is_still_made(self):
        # The copy of the reader with the faulty file, importable under a name of its own.
        package = self.root / 'faulty_tree_code'
        shutil.copytree(self.methods / '_common', package)
        (self.root / 'other_fault.py').write_text('raise RuntimeError("something else is wrong")\n', encoding='ascii')
        tree = fx.make_tree(self.root / 'whole_tree')
        fx.write_results(tree, 'POWERBALL', 1200)
        sys.path.insert(0, str(self.root))
        self.addCleanup(sys.path.remove, str(self.root))
        self.addCleanup(lambda: [sys.modules.pop(name, None) for name in list(sys.modules)
                                 if name.startswith(('faulty_tree_code', 'other_fault'))])
        lock = tree / 'records' / 'TREE.lock'
        for command in ('research', 'reports', 'update'):
            code, printed = self.run_a_command(tree, command, 'faulty_tree_code.game_profiles')
            self.assertEqual(code, research_command.EXIT_BAD_COMMAND, command)
            self.assertEqual(len(printed), 1, printed)
            self.assertTrue(printed[0].startswith(
                f'REFUSED: {package / "GAME_DEFINITIONS.json"}: games.POWERBALL.barrels[0].selected: must be a '
                f'whole number from 7 to 7. The file is part of the installed software'), printed)
            self.assertFalse(lock.exists(), 'no lock was taken and no job was started')
            self.assertFalse((tree / 'results').exists(), command)
        code, printed = self.run_a_command(tree, 'backup', 'faulty_tree_code.game_profiles')
        self.assertEqual(code, 0, printed)
        self.assertTrue(printed[-2].startswith(f'Backup made of the DEV tree at {tree}: '), printed)
        self.assertTrue(Path(printed[-2].split(': ', 1)[1]).is_file(), 'the backup is there')
        # Any other fault of loading is a fault, and is never dressed up as the refusal.
        with self.assertRaisesRegex(RuntimeError, 'something else is wrong'):
            self.run_a_command(tree, 'research', 'other_fault')


if __name__ == '__main__':
    unittest.main()
