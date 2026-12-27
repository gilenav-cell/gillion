#!/bin/bash
# Copies the built game and its sources into the site repository, pushes, and waits until the live site serves the build.
set -e
cd /home/claude/gillion
V=$(grep -o '"v": [0-9]*' version.json | grep -o '[0-9]*')
S=/home/claude/gillion-site
cp index.html engine.js data.js scene.js version.json $S/
cp CNAME.ready $S/CNAME   # custom domain playgillion.com (GitHub Pages reads this file)
cp build_data.py deepen.py deepen2.py alias_fix.py alias_if_unknown.js fix_0*.py fix_1*.py fix_2*.py regress.js probe.js newwords.js freeze_check.js dupcheck.js oldlines.js probe*.json done_today_26dec.txt test_home.py deepen_0*.py deepen_1*.py deepen_2*.py extra_topics*.py test_engine2.js test_all.py test_day.py test_room.py test_daily.py smoke.py daily_frozen.json WORKLOG.md $S/_src/
cd $S && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "$1" && git push -q origin main
for i in $(seq 1 20); do
  if curl -sL -m 15 "https://playgillion.com/version.json?t=$RANDOM$i" | grep -q "\"v\": $V"; then echo "live: build $V"; exit 0; fi
  sleep 10
done
echo "NOT LIVE YET: build $V"; exit 1
