#!/bin/bash
# t056.sh <command> [words]: one command of TASK_T056's program under Wine, on the PC name 3900X
R='E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality'; F='D:\DELETE_ME\a_p_r_i_r\T056'
c=$1; shift
printf '@echo off\r\nset COMPUTERNAME=3900X\r\nset TMP=D:\\DELETE_ME\\a_p_r_i_r\\T056\\tmp\r\nset TEMP=D:\\DELETE_ME\\a_p_r_i_r\\T056\\tmp\r\ncd /d %s\r\n"%s\\a_p_r_i_r_DEV\\.venv\\Scripts\\python.exe" -I -B "%s\\CLAUDE_CODE_WORKING_FOLDER_TREE\\inbox\\TASK_T056_layout_check.py" %s "%s" %s\r\n' "$F" "$R" "$R" "$c" "$F" "$*" > /tmp/w53/t056.bat
/tmp/w53/w.sh /tmp/w53/t056.bat
