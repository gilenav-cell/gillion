#!/bin/bash
# ./shipit.sh "message" : the standard checks, then deploy. Prints one line per check.
cd /home/claude/gillion
w=$(grep -c "is wrong" data.js); echo "scratch rows: $w"
node test_engine2.js 2>&1 | grep -o "failures [0-9]*"
node freeze_check.js /tmp/data.before.js 2>&1 | tail -1 | cut -c1-40
node lockcheck.js | cut -c1-60
node oldlines.js 2>&1 | tail -1 | cut -c1-40
timeout 400 python3 test_daily.py 2>&1 | tail -1 | cut -c1-40
if ! node oldlines.js 2>&1 | tail -1 | grep -q "missing old lines 0 "; then echo "ABORT: an older answer is missing - not deployed"; exit 1; fi
if [ "$w" != "0" ]; then echo "ABORT: scratch rows - not deployed"; exit 1; fi
if ! node test_engine2.js 2>&1 | grep -q "failures 0"; then echo "ABORT: engine test failures - not deployed"; exit 1; fi
./deploy.sh "$1" 2>&1 | tail -1
