"""Tests of the method template: its proof, run in the suite, and the pattern for a real method's own tests.

Each test is named for the rule it proves; the planted faults show that the cases catch what they claim to.
All on invented draws in temporary trees; no test lets the real updater run.
(a_p_r_i_r_DEV/method_template/Method_Template_Detailed_Design_v0_3_CANDIDATE_20261130.md, RAT-101, sections
4 and 5; the cases themselves are method_template/diagnostic_cases.py.)

HOW TO COPY THIS FILE FOR A REAL METHOD (design section 5, item 4)
    Copy it to tests/test_research_method_E_0nn.py (your family). Then:
      - replace the block between the TEMPLATE_DEMO_ONLY lines: SUBJECT becomes
        dc.living_subject('E_0nn', ('YOUR_VARIANT_V1', ...)), and KNOWN your own invented draws and the answers
        you have worked out by hand from your specification (never by running your code);
      - keep the class TheGenericCases, and adapt its invented draws and cases to your specification. The cases
        assume today's common interface: both games, the unordered view without dates, a score for every number
        checked against a table of hand-worked scores by number, deterministic output, and a forecast at each
        target in KNOWN.scores. Where your specification differs, adapt the fixture or the case; do not simply
        delete a test that fails;
      - tell apart a case that does not apply from one not yet proved: delete a test only when your specification
        says its rule does not hold for your method (for example the short-history test, if your method always
        answers), with a comment above the class naming the test and quoting the specification; a rule that does
        hold but is not yet proved keeps its test, failing, until it is;
      - delete the classes marked TEMPLATE ONLY;
      - add your method's own tests: its known answers at more targets, its refusals, a planted fault for each
        rule, and anything else its science needs. Passing the generic cases proves the interface, not the science.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, the interface check
    diagnose (method_template/)           main(): the command's exits (TEMPLATE ONLY)

What uses it
    The project's test suite; method_template/diagnose.py reads SUBJECT and KNOWN from it.
"""
import shutil
import sys
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path

DEV_ROOT = Path(__file__).resolve().parents[1]
# The template's folder and deploy/ are put on the path, as diagnose.py puts them, to import the cases from.
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnostic_cases as dc                               # noqa: E402  (after the path lines above)

# BEGIN TEMPLATE_DEMO_ONLY - REMOVE AND REPLACE FOR A REAL METHOD: the subject, its invented draws and the answers
# worked out by hand from them (design section 2). The draws are invented; they are not results of either game.
SUBJECT = dc.template_subject()
MAIN = ((1, 2, 3, 4, 5, 6, 7), (7, 8, 9, 10, 11, 12, 13), (1, 2, 7, 8, 9, 14, 15), (3, 4, 5, 10, 11, 12, 16),
        (1, 6, 8, 13, 14, 17, 18))
POWERBALLS = ((3,), (5,), (3,), (7,), (5,))
SUPPLEMENTARIES = ((15, 16, 17), (15, 16, 17), (16, 17, 18), (17, 18, 19), (19, 20, 21))
ONE_TO_SIX, TEN_TO_FIFTEEN = range(1, 7), range(10, 16)
KNOWN = dc.KnownAnswers(
    rows={'POWERBALL': tuple(zip(MAIN, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN, SUPPLEMENTARIES))},
    # The counts in the last 2 or 3 draws before the target (offset 2 is the draw two after the first).
    scores={('DEMO_LAST2_V1', 2): {'MAIN': {7: 2, **{n: 1 for n in (*ONE_TO_SIX, 8, 9, 10, 11, 12, 13)}},
                                   'POWERBALL': {3: 1, 5: 1}},
            ('DEMO_LAST2_V1', 3): {'MAIN': {7: 2, 8: 2, 9: 2, **{n: 1 for n in (1, 2, *TEN_TO_FIFTEEN)}},
                                   'POWERBALL': {3: 1, 5: 1}},
            ('DEMO_LAST3_V1', 3): {'MAIN': {7: 3, 1: 2, 2: 2, 8: 2, 9: 2,
                                            **{n: 1 for n in (3, 4, 5, 6, *TEN_TO_FIFTEEN)}},
                                   'POWERBALL': {3: 2, 5: 1}}},
    score_types={'DEMO_LAST2_V1': int, 'DEMO_LAST3_V1': float},
    # The same counts divided by 3: in [0, 1], summing to 7 (MAIN) and 1 (POWERBALL) exactly.
    probabilities={('DEMO_LAST3_V1', 3): {'MAIN': {7: F(1), 1: F(2, 3), 2: F(2, 3), 8: F(2, 3), 9: F(2, 3),
                                                   **{n: F(1, 3) for n in (3, 4, 5, 6, *TEN_TO_FIFTEEN)}},
                                          'POWERBALL': {3: F(2, 3), 5: F(1, 3)}}},
    provenance={'DEMO_LAST3_V1': 'TEMPLATE_DEMO_ONLY empirical inclusion frequency: each number\'s count in the '
                                 'window divided by the window, exact, rounded once to float64'},
    short_history={'DEMO_LAST2_V1': (1,), 'DEMO_LAST3_V1': (1, 2)},
    later_target=3,
    later_rows={'POWERBALL': {3: ((20, 21, 22, 23, 24, 25, 26), (11,)), 4: ((27, 28, 29, 30, 31, 32, 33), (12,))},
                'OZLOTTO': {3: ((20, 21, 22, 23, 24, 25, 26), (40, 41, 42)),
                            4: ((27, 28, 29, 30, 31, 32, 33), (43, 44, 45))}},
    # Draw f+2: main 15 becomes 19, the Powerball 3 becomes 9 (19 is in no Oz Lotto supplementary of that draw).
    earlier_change=(2, {'POWERBALL': ((1, 2, 7, 8, 9, 14, 19), (9,)), 'OZLOTTO': ((1, 2, 7, 8, 9, 14, 19),
                                                                               (16, 17, 18))}),
    earlier_answers={('DEMO_LAST2_V1', 3): {'MAIN': {15: 0, 19: 1}, 'POWERBALL': {3: 0, 9: 1}},
                     ('DEMO_LAST3_V1', 3): {'MAIN': {15: 0, 19: 1}, 'POWERBALL': {3: 1, 9: 1}}},
    supplementary_change=(2, (20, 21, 22)))
# END TEMPLATE_DEMO_ONLY


class Case(unittest.TestCase):
    """Runs one shared case in a temporary folder and fails the test with the case's own message."""

    def run_case(self, case, subject=SUBJECT, known=KNOWN):
        """Run a case of diagnostic_cases on a subject; returns the Report of what it observed, for example one
        whose lines include 'POWERBALL E_990/DEMO_LAST2_V1 target 1146: every score as worked by hand'."""
        report = dc.Report()
        with tempfile.TemporaryDirectory() as folder:
            case(report, subject, known, Path(folder))
        return report


class TheGenericCases(Case):
    """The cases every method's own test keeps (KEEP for a real method; delete a test whose rule your
    specification does not have)."""

    def test_each_variant_loads_from_its_copy_with_its_family_and_helpers(self):
        self.run_case(dc.case_methods_load_from_the_copy)

    def test_a_task_for_another_variant_method_or_view_is_refused(self):
        self.run_case(dc.case_tasks_for_another_variant_method_or_view_are_refused)

    def test_the_engine_calls_compute_readout_verify_with_the_earlier_draws_only(self):
        self.run_case(dc.case_the_engine_calls_compute_readout_verify_with_earlier_draws_only)

    def test_every_score_and_probability_is_the_hand_worked_one(self):
        self.run_case(dc.case_the_known_answers_come_out)

    def test_one_ranking_gives_top_and_worst_and_the_same_target_repeats_exactly(self):
        self.run_case(dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly)

    def test_too_little_history_is_no_forecast_insufficient_history(self):
        self.run_case(dc.case_too_little_history_is_typed)

    def test_later_draws_change_nothing_and_an_earlier_draw_changes_the_scores_as_worked(self):
        self.run_case(dc.case_later_draws_change_nothing_and_an_earlier_one_does)

    def test_verify_refuses_an_altered_score_probability_or_provenance(self):
        self.run_case(dc.case_verify_refuses_an_altered_result)

    def test_a_whole_job_forecasts_and_scores_both_games_as_expected(self):
        self.run_case(dc.case_a_whole_job_forecasts_and_scores_as_expected)


class TheTemplateOnly(Case):
    """TEMPLATE ONLY (delete for a real method): what concerns the payload and DEV as a whole."""

    def test_the_payload_copies_byte_for_byte_and_the_engine_finds_both_variants(self):
        self.run_case(dc.case_payload_copies_exactly_and_is_found)

    def test_the_engines_own_failure_answers_are_shown_once(self):
        report = self.run_case(dc.case_the_engines_own_answers_shown_once)
        self.assertEqual(len([line for line in report.lines if line.startswith('shown once')]), 3)

    def test_the_template_is_outside_the_engines_fingerprint_its_methods_and_installs(self):
        self.run_case(dc.case_the_template_is_outside_the_living_system)

    def test_no_file_under_dev_src_holds_a_mark_of_the_demonstration(self):
        """The suite's permanent guard (design section 3): a real method left holding the demonstration's names
        fails here, naming the file and line."""
        self.assertEqual(dc.demonstration_marks(DEV_ROOT / 'src'), [])
        self.run_case(dc.case_no_demonstration_mark_in_living_source)

    def test_the_template_proof_lists_every_case_once(self):
        self.assertEqual(len(dc.TEMPLATE_CASES), len(set(dc.TEMPLATE_CASES)))
        self.assertEqual(len(dc.TEMPLATE_CASES), 13)


def planted(old: str, new: str, name: str = 'E_990/core_v1.py.txt', more=()) -> tuple:
    """A copy of the payload with one fault planted: `old` replaced by `new` (once) in one file, and each further
    (old, new) of `more` in the same file.
    Returns (the temporary folder to remove, the Subject of the planted copy)."""
    folder = Path(tempfile.mkdtemp())
    shutil.copytree(dc.PAYLOAD_FOLDER, folder / 'payload')
    path = folder / 'payload' / name
    text = path.read_bytes().decode('ascii')
    for before, after in ((old, new),) + tuple(more):
        assert text.count(before) == 1, (name, before)
        text = text.replace(before, after)
    path.write_bytes(text.encode('ascii'))
    return folder, dc.template_subject(folder / 'payload')


class PlantedFaultsAreCaught(Case):
    """TEMPLATE ONLY. Each fault planted in a copy of the payload is caught by the case that claims to catch it."""

    def caught(self, case, old, new, name='E_990/core_v1.py.txt', more=()):
        """Plant a fault and require the case to fail."""
        folder, subject = planted(old, new, name, more)
        try:
            with self.assertRaises(dc.CaseFailed):
                self.run_case(case, subject)
        finally:
            shutil.rmtree(folder)

    def test_a_miscount_is_caught_by_the_known_answers(self):
        self.caught(dc.case_the_known_answers_come_out, 'for drawn in selections[-window:]:',
                    'for drawn in selections[-window - 1:]:')

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_verify_that_ignores_the_provenance_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, "                                     'provenance': "
                    "PROVENANCE}:", "                                     'provenance': "
                    "record['probability'].get('provenance')}:")

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed, 'VariantSettings(window=3, minimum_earlier_draws=3,',
                    'VariantSettings(window=3, minimum_earlier_draws=2,', 'E_990/variants.py.txt')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_method_file_that_takes_another_variants_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.variant_id != VARIANT_ID:', '    if False:', 'E_990/DEMO_LAST2_V1/method.py.txt')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')

    def test_a_core_that_takes_a_view_built_for_another_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if (view_says != task_says or view.draw_date is not None', '    if (False')

    def test_a_lost_demonstration_boundary_in_the_payload_is_caught(self):
        self.caught(dc.case_payload_copies_exactly_and_is_found,
                    '# END TEMPLATE_DEMO_ONLY\r\n\r\n\r\ndef _has_enough_history',
                    '\r\n\r\n\r\ndef _has_enough_history')

    def test_a_declaration_that_loses_its_demonstration_mark_is_caught(self):
        self.caught(dc.case_payload_copies_exactly_and_is_found, '"title": "E_990 - TEMPLATE_DEMO_ONLY count',
                    '"title": "E_990 - count', 'E_990/DEMO_LAST2_V1/VARIANT.json.txt')

    def test_a_core_that_takes_another_view_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.observation_view != OBSERVATION_VIEW or task.include_dates:', '    if False:')

    def test_a_probability_where_the_variant_publishes_none_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "'DEMO_LAST2_V1': VariantSettings(window=2, "
                    "minimum_earlier_draws=2, float_scores=False,\n                                     "
                    "publishes_probabilities=False),".replace('\n', '\r\n'),
                    "'DEMO_LAST2_V1': VariantSettings(window=2, minimum_earlier_draws=2, float_scores=False,\r\n"
                    "                                     publishes_probabilities=True),", 'E_990/variants.py.txt')

    def test_scores_of_the_wrong_type_are_caught(self):
        self.caught(dc.case_the_known_answers_come_out, 'float_scores=True,', 'float_scores=False,',
                    'E_990/variants.py.txt')

    def test_counting_the_oldest_draws_is_caught_by_the_earlier_change(self):
        self.caught(dc.case_later_draws_change_nothing_and_an_earlier_one_does,
                    'for drawn in selections[-window:]:', 'for drawn in selections[:window]:')

    def test_both_routes_counting_the_whole_history_is_caught_by_the_earlier_change(self):
        self.caught(dc.case_later_draws_change_nothing_and_an_earlier_one_does,
                    'for drawn in selections[-window:]:', 'for drawn in selections:',
                    more=(('latest = selections[len(selections) - window:]', 'latest = selections'),))

    def test_wrong_scores_that_both_routes_agree_on_are_caught_by_the_known_answers(self):
        self.caught(dc.case_the_known_answers_come_out,
                    'for drawn in selections[-window:]:', 'for drawn in selections:',
                    more=(('latest = selections[len(selections) - window:]', 'latest = selections'),))

    def test_a_provenance_unlike_the_specifications_is_caught_by_the_known_answers(self):
        self.caught(dc.case_the_known_answers_come_out, "empirical inclusion frequency: each number",
                    "empirical inclusion frequencies: each number")

    def test_an_extra_file_in_the_payload_is_caught(self):
        folder, subject = planted('"""E_990', '"""E_990', 'E_990/__init__.py.txt')
        try:
            (folder / 'payload' / 'E_990' / 'notes.py.txt').write_bytes(b'"""An extra file."""\r\n')
            with self.assertRaises(dc.CaseFailed):
                self.run_case(dc.case_payload_copies_exactly_and_is_found, dc.template_subject(folder / 'payload'))
        finally:
            shutil.rmtree(folder)

    def test_a_declaration_naming_a_missing_helper_is_caught_when_copied(self):
        self.caught(dc.case_payload_copies_exactly_and_is_found, '"E_990/variants.py"',
                    '"E_990/variants.py",\r\n    "E_990/missing.py"', 'E_990/DEMO_LAST2_V1/VARIANT.json.txt')


class TheNamedInterfaceCheck(unittest.TestCase):
    """TEMPLATE ONLY. The interface check of a living variant (design 4.4): one of each output form passes, a
    variant whose minimum leaves a legal earlier target has that target reported, and a variant whose files hold a
    mark of the demonstration is refused before anything is imported."""

    def check(self, identity, methods_root=dc.LIVING_METHODS):
        """Run the check; returns (its result, the lines it noted)."""
        report = dc.Report()
        with tempfile.TemporaryDirectory() as folder:
            return dc.check_named_variant(report, identity, Path(folder), methods_root), report.lines

    def test_a_living_score_only_variant_and_one_with_probabilities_pass_the_interface_check(self):
        for identity in ('E_009/EXP_DECAY_5_6_V1', 'E_006/BETA_BERNOULLI_FULL_MEMORY_V1'):
            result, lines = self.check(identity)
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)')
            self.assertTrue(any('not applicable' in line for line in lines), identity)
            self.assertTrue(any('scope: the current common interface' in line for line in lines), identity)

    def test_a_legal_target_short_of_the_minimum_is_reported_not_judged(self):
        result, lines = self.check('E_008/HIER_PERIODS_P13_V1')
        self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)')
        self.assertTrue(any('one draw short of its minimum' in line and 'reported, not judged' in line
                            for line in lines))

    def test_a_variant_holding_a_mark_of_the_demonstration_is_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            methods = Path(folder) / 'methods'
            for name in ('E_009', '_shared'):
                shutil.copytree(dc.LIVING_METHODS / name, methods / name,
                                ignore=shutil.ignore_patterns('__pycache__'))
            core = methods / 'E_009' / 'core_v1.py'
            core.write_bytes(core.read_bytes() + b'# copied from E_990\r\n')
            with self.assertRaises(dc.CaseFailed) as refusal:
                self.check('E_009/EXP_DECAY_5_6_V1', methods)
            self.assertIn('E_009/core_v1.py', str(refusal.exception))


class TheProofsOwnMachinery(unittest.TestCase):
    """TEMPLATE ONLY. What the cases rely on: a module from the wrong tree is refused; what was imported before is
    put back afterwards; the engine's readout is put back after it is watched."""

    def test_a_module_loaded_from_another_tree_is_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            one = dc.make_fixture_tree(Path(folder), 'one', SUBJECT)
            other = dc.make_fixture_tree(Path(folder), 'other', SUBJECT)
            with dc.imports_from(one, SUBJECT):
                dc.load_method(dc.the_variant(one, SUBJECT, SUBJECT.variants[0]))
                self.assertTrue(dc.check_origins(one, SUBJECT))
                with self.assertRaises(dc.CaseFailed):
                    dc.check_origins(other, SUBJECT)

    def test_modules_imported_before_are_put_back_and_the_trees_own_are_forgotten(self):
        before = type(sys)('E_990')
        sys.modules['E_990'] = before
        try:
            with tempfile.TemporaryDirectory() as folder:
                tree = dc.make_fixture_tree(Path(folder), 'tree', SUBJECT)
                with dc.imports_from(tree, SUBJECT):
                    self.assertNotIn('E_990', sys.modules)
                    dc.load_method(dc.the_variant(tree, SUBJECT, SUBJECT.variants[0]))
                self.assertIs(sys.modules['E_990'], before)
                self.assertNotIn('E_990.core_v1', sys.modules)
                self.assertNotIn(str(tree / 'src' / 'methods'), sys.path)
        finally:
            del sys.modules['E_990']

    def test_a_demonstration_name_left_only_in_a_path_is_found(self):
        with tempfile.TemporaryDirectory() as folder:
            renamed = Path(folder) / 'methods' / 'E_020' / 'DEMO_LAST2_V1'
            renamed.mkdir(parents=True)
            (renamed / 'method.py').write_bytes(b'"""A real method left in a demonstration folder."""\r\n')
            self.assertEqual(dc.demonstration_marks(Path(folder)),
                             ['methods/E_020/DEMO_LAST2_V1/method.py: its path holds DEMO_LAST2_V1'])

    def test_a_planted_score_always_differs_and_keeps_its_type(self):
        for score, changed in ((3, 4), (2.0, 3.0), (0.0, 1.0), (1e17, -1e17), (1.7976931348623157e308,
                                                                               -1.7976931348623157e308)):
            self.assertEqual(dc.changed_score(score), changed)
            self.assertIs(type(dc.changed_score(score)), type(score))

    def test_an_earlier_import_of_a_shared_helper_never_stands_in_for_the_trees_copy(self):
        """A _shared helper imported before from DEV is set aside, with its package: the tree's own copy is the
        one used, and afterwards everything is as it was."""
        import importlib
        before = importlib.import_module('_shared.occurrence_counts_v1')
        package_before = sys.modules['_shared']
        with tempfile.TemporaryDirectory() as folder:
            methods = Path(folder) / 'methods'
            for name in ('E_009', '_shared'):
                shutil.copytree(dc.LIVING_METHODS / name, methods / name,
                                ignore=shutil.ignore_patterns('__pycache__'))
            helper = methods / '_shared' / 'occurrence_counts_v1.py'
            helper.write_bytes(helper.read_bytes() + b'PLANTED_COPY = True\r\n')
            subject = dc.living_subject('E_009', ('EXP_DECAY_5_6_V1',), methods)
            self.assertEqual(subject.helper_modules, ('_shared.occurrence_counts_v1',))
            tree = dc.make_fixture_tree(Path(folder), 'tree', subject)
            with dc.imports_from(tree, subject):
                dc.load_method(dc.the_variant(tree, subject, 'EXP_DECAY_5_6_V1'))
                used = sys.modules['_shared.occurrence_counts_v1']
                self.assertTrue(getattr(used, 'PLANTED_COPY', False))
                self.assertIs(sys.modules['E_009.core_v1'].OC, used)
                dc.check_origins(tree, subject)
            self.assertIs(sys.modules['_shared.occurrence_counts_v1'], before)
            self.assertIs(sys.modules['_shared'], package_before)
            self.assertFalse(hasattr(before, 'PLANTED_COPY'))

    def test_a_helper_imported_from_outside_the_tree_while_computing_is_refused(self):
        """compute() importing, as it runs, a _shared helper the tree has no copy of (so Python finds DEV's):
        the origins checked after the target is computed refuse it."""
        with tempfile.TemporaryDirectory() as folder:
            methods = Path(folder) / 'methods'
            for name in ('E_009', '_shared'):
                shutil.copytree(dc.LIVING_METHODS / name, methods / name,
                                ignore=shutil.ignore_patterns('__pycache__'))
            core = methods / 'E_009' / 'core_v1.py'
            first_route = b'    exact = _exact(task, view, second=False)\r\n'
            core.write_bytes(core.read_bytes().replace(first_route, b'    import _shared.recurrence_gaps_v1  '
                                                       b'# noqa: F401\r\n' + first_route))
            subject = dc.living_subject('E_009', ('EXP_DECAY_5_6_V1',), methods)
            tree = dc.make_fixture_tree(Path(folder), 'tree', subject)
            dc.fx.write_results(tree, 'POWERBALL', 1150)
            with self.assertRaises(dc.CaseFailed) as refusal:
                dc.observe(tree, subject, 'EXP_DECAY_5_6_V1', 'POWERBALL', 1146)
            self.assertIn('_shared.recurrence_gaps_v1', str(refusal.exception))

    def test_the_marker_scan_passes_over_pythons_caches_and_finds_the_source(self):
        with tempfile.TemporaryDirectory() as folder:
            cache = Path(folder) / 'methods' / 'E_020' / '__pycache__'
            cache.mkdir(parents=True)
            (cache / 'core_v1.cpython-315.pyc').write_bytes(b'E_990 TEMPLATE_DEMO_ONLY')
            (cache.parent / 'stale.pyc').write_bytes(b'E_990')
            self.assertEqual(dc.demonstration_marks(Path(folder)), [])
            (cache.parent / 'core_v1.py').write_bytes(b'# E_990\r\n')
            self.assertEqual(dc.demonstration_marks(Path(folder)), ['methods/E_020/core_v1.py:1: E_990'])

    def test_the_engines_readout_is_put_back_after_it_is_watched_even_on_a_failure(self):
        original = dc.forecast_engine.read_out
        with self.assertRaises(RuntimeError):
            with dc.watching_readout([]):
                self.assertIsNot(dc.forecast_engine.read_out, original)
                raise RuntimeError('a planted failure inside')
        self.assertIs(dc.forecast_engine.read_out, original)

    def test_the_interface_check_fails_a_variant_whose_verify_accepts_anything(self):
        with tempfile.TemporaryDirectory() as folder:
            methods = Path(folder) / 'methods'
            for name in ('E_009', '_shared'):
                shutil.copytree(dc.LIVING_METHODS / name, methods / name,
                                ignore=shutil.ignore_patterns('__pycache__'))
            core = methods / 'E_009' / 'core_v1.py'
            text = core.read_bytes()
            marker = b'    """Raise ValueError unless the record equals the second route\'s recomputation."""\r\n'
            self.assertEqual(text.count(marker), 1)
            core.write_bytes(text.replace(marker, marker + b'    return\r\n'))
            with tempfile.TemporaryDirectory() as work:
                with self.assertRaises(dc.CaseFailed) as failure:
                    dc.check_named_variant(dc.Report(), 'E_009/EXP_DECAY_5_6_V1', Path(work), methods)
            self.assertIn('verify() refuses', str(failure.exception))


class TheInterfaceCheckNeedsAForecast(unittest.TestCase):
    """TEMPLATE ONLY. A variant that makes no forecast at its first target is NOT PROVED, never passed; one with a
    view outside the check's scope is NOT CHECKED, never passed."""

    def test_a_variant_with_another_view_is_not_checked(self):
        with tempfile.TemporaryDirectory() as folder:
            methods = Path(folder) / 'methods'
            for name in ('E_009', '_shared'):
                shutil.copytree(dc.LIVING_METHODS / name, methods / name,
                                ignore=shutil.ignore_patterns('__pycache__'))
            declaration = methods / 'E_009' / 'EXP_DECAY_5_6_V1' / 'VARIANT.json'
            declaration.write_bytes(declaration.read_bytes().replace(b'"UNORDERED_SET"', b'"OPERATOR_DRAWN_ORDER"'))
            with tempfile.TemporaryDirectory() as work:
                with self.assertRaises(dc.CaseFailed) as failure:
                    dc.check_named_variant(dc.Report(), 'E_009/EXP_DECAY_5_6_V1', Path(work), methods)
            self.assertIn('NOT CHECKED', str(failure.exception))

    def test_a_variant_that_never_forecasts_is_not_proved(self):
        with tempfile.TemporaryDirectory() as folder:
            methods = Path(folder) / 'methods'
            for name in ('E_009', '_shared'):
                shutil.copytree(dc.LIVING_METHODS / name, methods / name,
                                ignore=shutil.ignore_patterns('__pycache__'))
            core = methods / 'E_009' / 'core_v1.py'
            text = core.read_bytes()
            first_route = b'    exact = _exact(task, view, second=False)\r\n'
            self.assertEqual(text.count(first_route), 1)
            core.write_bytes(text.replace(first_route, b'    exact = None\r\n'))
            with tempfile.TemporaryDirectory() as work:
                with self.assertRaises(dc.CaseFailed) as failure:
                    dc.check_named_variant(dc.Report(), 'E_009/EXP_DECAY_5_6_V1', Path(work), methods)
            self.assertIn('NOT PROVED', str(failure.exception))


class TheCommand(unittest.TestCase):
    """TEMPLATE ONLY. diagnose.py: 0 when every case passes, 1 when one fails, 2 when given nothing it can work on."""

    def test_a_failing_case_gives_exit_one_and_names_it(self):
        import diagnose

        def a_failing_case(report, subject, known, workdir):
            """A planted failure."""
            raise dc.CaseFailed('a planted failure')

        said = []
        self.assertEqual(diagnose.main(['template'], said.append,
                                       cases=(dc.case_methods_load_from_the_copy, a_failing_case)), 1)
        self.assertTrue(any(line.startswith('FAIL  2 a failing case') for line in said), said)
        self.assertIn('FAILED: 1 of 2 cases failed', said[-1])

    def test_passing_cases_give_exit_zero(self):
        import diagnose
        said = []
        self.assertEqual(diagnose.main(['template'], said.append, cases=(dc.case_methods_load_from_the_copy,)), 0)
        self.assertIn('TEMPLATE PROOF PASS', said[-1])

    def test_no_argument_or_an_unknown_variant_is_refused_with_exit_two(self):
        import diagnose
        self.assertEqual(diagnose.main([], [].append), 2)
        self.assertEqual(diagnose.main(['E_009/NO_SUCH_V1'], [].append), 2)
        self.assertEqual(diagnose.main(['not a variant'], [].append), 2)


if __name__ == '__main__':
    unittest.main()
