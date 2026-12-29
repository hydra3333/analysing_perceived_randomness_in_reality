#!/bin/bash
# some.sh: the tests of the parts R-064 changes and of what uses them, two files at a time (no method's own tests)
cd /home/claude/analysing_perceived_randomness_in_reality/a_p_r_i_r_DEV
export PYTHONPATH=src:src/methods:tests:deploy:. OMP_NUM_THREADS=1
one() { python3 -B -m unittest discover -s tests -p "test_research_$1.py" > /tmp/w/s_$1.txt 2>&1; echo "$1: $(grep -E '^Ran' /tmp/w/s_$1.txt) $(tail -1 /tmp/w/s_$1.txt)"; }
export -f one
printf '%s\n' release db_delivery backup_exclude db_lists tree_commands command_start compare_science game_definitions identity installed_record method_status job job_under_lock job_workers look_first reporting_job reporting_recovery db_build db_open db_session db_movie db_documents environment_scripts file_form file_form_utf8 study_E_068 | xargs -P2 -I{} bash -c 'one {}'
