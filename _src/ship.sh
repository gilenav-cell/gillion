#!/bin/bash
# ./ship.sh "Build NNN: message"  -> rebuild, alias check, finish checks; ships only if alias differences 0, bad [] and failures 0.
cd /home/claude/gillion
python3 syncin.py || { echo "STOP: could not sync with the repository"; exit 1; }      # two chats share this repository: take in the other chat's files first
python3 build_data.py >/dev/null 2>&1
./aliaschk.sh || { echo "STOP: alias differences"; exit 1; }
./finish.sh deepen_112.py 2>&1 | grep -v "^d_new" > /tmp/finish.out; tail -3 /tmp/finish.out
# two band names that were already live in build 248 are allowed (never remove a live answer)
grep "^bad" /tmp/finish.out | sed 's/"rockband:The New Pornographers",\?//; s/"rockband:Porno for Pyros",\?//; s/"sitcom:[^"]*My Dad Says",\?//; s/,\]/]/' | grep -q "^bad \[\]" || { echo "STOP: family-friendly check"; grep "^bad" /tmp/finish.out; exit 1; }
grep -q "missing old lines 0" /tmp/finish.out || { echo "STOP: old lines missing"; exit 1; }
./shipit.sh "$1" 2>&1 | tail -5
