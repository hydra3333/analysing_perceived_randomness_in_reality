"""The two Ctrl+C tests that failed in cloud_whole_suite_output.txt, run again in the foreground. That run was
started in the background (nohup ... &), and a shell starts a background command with Ctrl+C (SIGINT) ignored,
which its children inherit: both tests check exactly that Ctrl+C is not ignored. Usage:
python cloud_two_ctrl_c_tests.py <a_p_r_i_r_DEV folder>
"""
import sys
import unittest

NAMES = ['test_research_job_under_lock.WaitingForTheDestinationsJob.'
         'test_ctrl_c_while_the_job_runs_ends_no_process_and_the_wait_goes_on_until_the_job_has_ended',
         'test_research_worker_placement.ThePoolStep.test_a_ctrl_c_during_an_ordinary_placement']


def main():
    """Run the two tests once, in the foreground."""
    tree = sys.argv[1]
    sys.path[:0] = [tree + '/src', tree + '/src/methods', tree + '/tests']
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromNames(NAMES))
    print(f'TESTS RUN {result.testsRun}; FAILURES {len(result.failures)}; ERRORS {len(result.errors)}')


if __name__ == '__main__':
    main()
