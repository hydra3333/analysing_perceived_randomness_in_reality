"""RAT-190's tests in the Claude web chat's cloud workspace: the study's own module whole, and the shared modules a
change of a study file could touch (the files' form, the release's parts, the identity, the installed record), run
the way REHEARSAL_HELPER.run_tests runs the suite (the same path; temporary files in a throwaway folder).
Usage: python run_tests_rat190.py <a_p_r_i_r_DEV folder> <throwaway temporary folder>
"""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

MODULES = ['test_research_study_E_068', 'test_research_file_form', 'test_research_file_form_utf8',
           'test_research_release', 'test_research_identity', 'test_research_installed_record']


def main():
    """Run the named modules once and print the counts."""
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


if __name__ == '__main__':
    main()
