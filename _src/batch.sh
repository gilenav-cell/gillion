#!/bin/bash
# ./batch.sh deepen_NN.py : anchors -> clean -> insert. Then drop off-category lines by hand and run ./finish.sh
cd /home/claude/gillion; node regen.js; python3 cleanday.py $1 | wc -l; grep -c " twice\| is skipped\|thrice\| four times" $1
cp data.js /tmp/data.before.js; python3 deepen2.py $1 2>&1 | grep -v "skip (already" | tail -12
