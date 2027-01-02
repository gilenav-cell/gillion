#!/bin/bash
# ./shipit.sh "message" : the standard checks, then deploy. Prints one line per check.
cd /home/claude/gillion
w=$(grep -c "is wrong" data.js); echo "scratch rows: $w"
node test_engine2.js 2>&1 | grep -o "failures [0-9]*"
node freeze_check.js /tmp/data.before.js 2>&1 | tail -1 | cut -c1-40
node lockcheck.js | cut -c1-60
node oldlines.js 2>&1 | tail -1 | cut -c1-40
# page tests: any failure stops the ship (until 2 Jan 2027 a failing test_daily was only printed)
for t in test_daily test_flaky test_next; do
  if timeout 300 python3 $t.py > /tmp/ship_$t.out 2>&1; then echo "$t OK"; else echo "ABORT: $t failed - not deployed"; grep -m3 "Error" /tmp/ship_$t.out | cut -c1-200; exit 1; fi
done
if ! node oldlines.js 2>&1 | tail -1 | grep -q "missing old lines 0 "; then echo "ABORT: an older answer is missing - not deployed"; exit 1; fi
if [ "$w" != "0" ]; then echo "ABORT: scratch rows - not deployed"; exit 1; fi
if ! node test_engine2.js 2>&1 | grep -q "failures 0"; then echo "ABORT: engine test failures - not deployed"; exit 1; fi
./deploy.sh "$1" 2>&1 | tail -1
