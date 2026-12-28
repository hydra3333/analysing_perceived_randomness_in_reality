#!/bin/bash
# w.sh <file.bat>: run a Windows batch file under Wine with piped streams; prints its output, ends with its code
f=$(readlink -f "$1"); cat /dev/null | { env -i HOME=/root PATH=/usr/bin:/bin WINEPREFIX=/tmp/w53/prefix WINEDEBUG=-all WINEDLLOVERRIDES="mscoree,mshtml=" WINEPATH='C:\Python315;C:\Python315\Scripts' PIP_NO_INDEX=1 PIP_FIND_LINKS='C:\wheels' LANG=C.UTF-8 wine cmd /d /c "Z:${f//\//\\}" 2>&1; echo "EXIT $?"; } | cat | tr -d '\r'
