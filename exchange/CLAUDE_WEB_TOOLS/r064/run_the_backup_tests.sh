#!/bin/bash
# run_the_backup_tests.sh: the tests of backups and of what makes them, and of the installed record
cd /home/claude/analysing_perceived_randomness_in_reality/a_p_r_i_r_DEV
export PYTHONPATH=src:src/methods:tests:deploy:. OMP_NUM_THREADS=1
for m in backup_exclude tree_commands release db_delivery command_start method_status installed_record identity db_build file_form; do
  python3 -B -m unittest discover -s tests -p "test_research_$m.py" > /tmp/w/b_$m.txt 2>&1
  echo "$m: $(grep -E '^Ran' /tmp/w/b_$m.txt) $(tail -1 /tmp/w/b_$m.txt)"
done
