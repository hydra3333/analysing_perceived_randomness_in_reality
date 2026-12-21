"""RAT-191's tests in the Claude web chat's cloud workspace (the build of E_029 and E_030): the two new families'
own modules and E_031's (the other drawn-order family), and the shared modules that look at every method folder or at
every file of the tree (the files' form, the forecasts, the installed record, the identity, the job's workers, the
release, the tree commands, the method template), run the way REHEARSAL_HELPER.run_tests runs the suite (the same
path; temporary files in a throwaway folder). Nothing shared is changed by the build, so the whole suite is not run
(the owner's rule of entry 1264: assessed, not assumed).
Usage: python run_tests_e29_e30.py <a_p_r_i_r_DEV folder> <throwaway temporary folder>
"""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

MODULES = ['test_research_method_E_029', 'test_research_method_E_030', 'test_research_method_E_031',
           'test_research_file_form', 'test_research_file_form_utf8', 'test_research_forecasts',
           'test_research_installed_record', 'test_research_identity', 'test_research_job_workers',
           'test_research_release', 'test_research_tree_commands', 'test_research_method_template']


def main():
    """Run the named modules once and print the counts; returns 0 if every test passed, else 1 (the exit code, since
    21 December 2026, after the reviewer's note that it did not carry a failure)."""
    tree, temporary = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    temporary.mkdir(parents=True, exist_ok=True)
    os.environ['TMP'] = os.environ['TEMP'] = os.environ['TMPDIR'] = str(temporary)
    tempfile.tempdir = str(temporary)
    sys.path[:0] = [str(tree / 'src'), str(tree / 'src' / 'methods'), str(tree / 'tests')]
    os.chdir(temporary)
    print(f'Python: {sys.version.split()[0]}; modules: {", ".join(MODULES)}')
    started = time.monotonic()
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(
        unittest.defaultTestLoader.loadTestsFromNames(MODULES))
    print(f'TESTS RUN {result.testsRun}; FAILURES {len(result.failures)}; ERRORS {len(result.errors)}; '
          f'SKIPPED {len(result.skipped)}; {time.monotonic() - started:.0f} s')
    for test, why in result.skipped:
        print(f'SKIPPED: {test.id()}: {why}')
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(main())
