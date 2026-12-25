#!/bin/bash
# The owner's question of 25 December 2026, 16:07: could "ticket" be replaced by "prediction" in every .sql and .py
# file of DB\system, and would everything still work? Tried here on a throwaway copy of a small invented tree.
# usage: rename_trial.sh <a worked scratch tree whose name ends _DEV, with its own .venv> <the repository's a_p_r_i_r_DEV>
set -u
rm -rf /tmp/t5/tk_DEV; cp -r "$1" /tmp/t5/tk_DEV; cd /tmp/t5/tk_DEV || exit 2
rm -f DB/*.sqlite DB/*.build_report.txt; cp -r "$2"/DB/. DB/; find DB -name __pycache__ -prune -exec rm -rf {} +
build(){ .venv/bin/python -B DB/system/db_build.py POWERBALL 2>&1 | grep -A4 -E "WHAT WAS FOUND|^REFUSED|DB_BUILD - END" | cut -c1-200; }
rep(){ sed -i 's/ticket/prediction/g; s/TICKET/PREDICTION/g; s/Ticket/Prediction/g' "$@"; }
ask(){ for f in DB/examples/0*.sql; do printf "%s: " "$(basename $f)"; .venv/bin/python -B DB/system/db_query.py POWERBALL $f 2>&1 | grep -E "DB_QUERY - END|REFUSED" | cut -c1-60; done; }
echo "== 0 before any change"; build | tail -1; rm -f DB/DB_POWERBALL*
rep DB/system/*.sql DB/system/*.py; echo "== 1 the .sql and .py files of DB/system replaced"; build; rm -f DB/DB_POWERBALL*
rep DB/system/*.txt; echo "== 2 the two dictionaries (.txt) as well"; build | tail -1
echo "== 3 the examples as they are"; ask
rep DB/examples/*; echo "== 4 the examples replaced too"; ask
