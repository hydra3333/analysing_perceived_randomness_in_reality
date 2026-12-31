#!/bin/bash
# As t056.sh, by the Wine wrapper wine_receive.py
R='E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality'; F='D:\DELETE_ME\a_p_r_i_r\T056'
printf '@echo off\r\nset COMPUTERNAME=3900X\r\nset TMP=%s\\tmp\r\nset TEMP=%s\\tmp\r\ncd /d %s\r\n"%s\\a_p_r_i_r_DEV\\.venv\\Scripts\\python.exe" -I -B D:\\wine_receive.py %s "%s"%s\r\n' "$F" "$F" "$F" "$R" "$1" "$F" "${2:+ \"$2\"}" > /tmp/w53/t056_r.bat
/tmp/w53/w.sh /tmp/w53/t056_r.bat
