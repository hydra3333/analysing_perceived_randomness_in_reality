#!/bin/bash
# The whole of TASK_T056's program under Wine, from an empty folder, but its settings' pip and its junctions
O=/tmp/w53/whole3; mkdir -p $O; B=/tmp/w53/D/DELETE_ME/a_p_r_i_r/T056; W=/tmp/w53/E/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality
mkdir -p $B/tmp; git -C $W ls-files a_p_r_i_r_DEV > $B/files.txt; T="$B/with spaces"
python3 -B - > $O/software.txt 2>&1 <<'P'
import sys
from pathlib import Path
W=Path('/tmp/w53/E/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality'); sys.path.insert(0,str(W/'CLAUDE_CODE_WORKING_FOLDER_TREE/inbox'))
import REHEARSAL_HELPER as h; h.SCRATCH_ROOT=Path('/tmp/w53/D/DELETE_ME')
import TASK_T056_layout_check as t
sys.exit(t.main(['software','/tmp/w53/D/DELETE_ME/a_p_r_i_r/T056',str(W)]))
P
echo "software $?"
tree() { /tmp/w53/t056.sh settings $1 > $O/settings_$1.txt; tail -1 $O/settings_$1.txt; /tmp/w53/mkvenv.sh "D:\\DELETE_ME\\a_p_r_i_r\\T056\\with spaces\\w_$1" "$T/w_$1" | tail -1; }
part() { s=$(date +%s); /tmp/w53/t056.sh "$@" > $O/$1.txt 2>&1; echo "$1: $(tail -1 $O/$1.txt), $(($(date +%s)-s)) seconds"; }
tree DEV; part before; tree QA; tree PROD; part today; part pull
wpart() { s=$(date +%s); /tmp/w53/t056_r.sh "$@" > $O/$1.txt 2>&1; echo "$1: $(tail -1 $O/$1.txt), $(($(date +%s)-s)) seconds"; }
wpart receive 'E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality'
mkdir -p $B/s_DEV; (cd $W/a_p_r_i_r_DEV; tar cf - --exclude=./.venv .) | tar xf - -C $B/s_DEV
wpart tests
