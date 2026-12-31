#!/bin/bash
# Copies the built game and its sources into the site repository, pushes, and waits until the live site serves the build.
set -e
cd /home/claude/gillion
V=$(grep -o '"v": [0-9]*' version.json | grep -o '[0-9]*')
S=/home/claude/gillion-site
cp index.html engine.js data.js scene.js version.json favicon.svg favicon.ico favicon-32.png favicon-96.png apple-touch-icon.png icon-192.png icon-512.png site.webmanifest $S/
cp CNAME.ready $S/CNAME   # custom domain playgillion.com (GitHub Pages reads this file)
cp build_data.py deepen.py deepen2.py alias_fix.py alias_if_unknown.js fix_0*.py fix_1*.py fix_2*.py regress.js probe.js newwords.js freeze_check.js dupcheck.js oldlines.js lockcheck.js locktest.py exscan.js test_kb.py kbfit.py kbshot.py kbsame.py kbsheet.py test_alltime.py test_jump.py test_day.py test_room.py test_daily.py dupes.js probe*.json done_today_26dec.txt test_home.py deepen_0*.py deepen_1*.py deepen_2*.py deepen_3*.py cleanday.py mkday.py daily_curated.json extra_topics*.py test_engine2.js test_all.py test_day.py test_room.py test_daily.py smoke.py daily_frozen.json WORKLOG.md $S/_src/
python3 /home/claude/gillion/srcsync.py >/dev/null   # every tool, test and note travels with the repository
cd $S && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "$1" && { git push -q origin main || { git fetch -q origin; git reset -q --hard origin/main; echo "PUSH REJECTED: the other chat shipped first. Nothing was deployed. Run ./ship.sh again with the next build number."; exit 1; }; }
for i in $(seq 1 20); do
  if curl -sL -m 15 "https://playgillion.com/version.json?t=$RANDOM$i" | grep -q "\"v\": $V"; then echo "live: build $V"; exit 0; fi
  sleep 10
done
echo "NOT LIVE YET: build $V"; exit 1
