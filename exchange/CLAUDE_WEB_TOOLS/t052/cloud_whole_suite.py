"""DEV's whole test suite in the Claude web chat's cloud workspace (Linux), run the way REHEARSAL_HELPER.run_tests
runs it on the owner's PC (the same discovery, the same path, temporary files in a throwaway folder), before
TASK_T052 runs it natively. Usage: python cloud_whole_suite.py <a_p_r_i_r_DEV folder> <throwaway temporary folder>
"""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path



def main():
    """Run the suite once (guarded: the suite's worker processes import this file again)."""
    tree, temporary = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    temporary.mkdir(parents=True, exist_ok=True)
    os.environ['TMP'] = os.environ['TEMP'] = os.environ['TMPDIR'] = str(temporary)
    tempfile.tempdir = str(temporary)
    sys.path[:0] = [str(tree / 'src'), str(tree / 'src' / 'methods'), str(tree / 'tests')]
    os.chdir(temporary)
    print(f'Python: {sys.version.split()[0]}; temporary folder: {tempfile.gettempdir()}')
    tests = str(tree / 'tests')
    suite = unittest.defaultTestLoader.discover(tests, pattern='test_research_*.py', top_level_dir=tests)
    started = time.monotonic()
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)
    print(f'TESTS RUN {result.testsRun}; FAILURES {len(result.failures)}; ERRORS {len(result.errors)}; '
          f'SKIPPED {len(result.skipped)}; {time.monotonic() - started:.0f} s')
    for test, why in result.skipped:
        print(f'SKIPPED: {test.id()}: {why}')


if __name__ == '__main__':
    main()
