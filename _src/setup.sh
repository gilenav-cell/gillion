#!/bin/bash
# Rebuilds the Gillion working environment in a fresh session.
# Usage:  bash <clone of gilenav-cell/gillion>/_src/setup.sh           (tools, tests, snapshots)
#         bash <clone>/_src/setup.sh pv                               (also the popularity data, about 3 minutes)
# The tools use fixed paths, so everything is laid out exactly as it was built:
#   /home/claude/gillion-site  the repository clone (the live site is its top level; pushes to main deploy)
#   /home/claude/gillion       the working folder (a copy of _src plus the site files)
#   /home/claude/pv            popularity data used by pvrank.py
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"; REPO="$(dirname "$SRC")"
mkdir -p /home/claude
if [ "$REPO" != /home/claude/gillion-site ]; then
  [ -e /home/claude/gillion-site ] || ln -s "$REPO" /home/claude/gillion-site
fi
S=/home/claude/gillion-site; W=/home/claude/gillion
mkdir -p $W
cp -r $S/_src/. $W/
# the site files live at the top of the repository; the working folder needs them too
cp $S/index.html $S/engine.js $S/scene.js $S/data.js $S/mqtt.min.js $S/version.json $S/favicon.svg $S/favicon.ico $S/favicon-32.png $S/favicon-96.png $S/apple-touch-icon.png $S/icon-192.png $S/icon-512.png $S/site.webmanifest $W/
cp $S/CNAME $W/CNAME.ready
chmod +x $W/*.sh
[ -f $W/ROLE ] || echo page > $W/ROLE      # this session owns the page and features; the older chat owns the question lists (see HANDOFF.md, "Two chats")
cd $W && npm install --silent >/dev/null 2>&1 || echo "npm install failed (needed for broker.js used by the tests)"
python3 -c "import playwright" 2>/dev/null || pip install playwright >/dev/null 2>&1 || pip install --break-system-packages playwright >/dev/null 2>&1 || echo "pip install playwright failed"
# build_data.py cannot run without these two
python3 -c "import geonamescache, periodictable" 2>/dev/null || pip install geonamescache periodictable >/dev/null 2>&1 || pip install --break-system-packages geonamescache periodictable >/dev/null 2>&1 || echo "pip install geonamescache periodictable failed (needed by build_data.py)"
[ -x /usr/bin/google-chrome ] || echo "NOTE: tests launch /usr/bin/google-chrome; if missing run 'playwright install chromium' and point executable_path in the test files at it"
# older builds the checks compare against
git -C $S show ef6c168:data.js > /tmp/data.b60.js
git -C $S show 59d3ad6:data.js > /tmp/data.b158.js
git -C $S show 5e1345f:data.js > /tmp/data.b248.js
cp $S/data.js /tmp/data.before.js
mkdir -p /home/claude/names && cp $W/names.json /home/claude/names/names.json
echo "tools ready in $W (live build: $(cat $S/version.json))"
if [ "$1" = pv ]; then
  mkdir -p /home/claude/pv && cd /home/claude/pv
  git -C $S fetch -q origin pvdata
  for f in $(git -C $S ls-tree --name-only origin/pvdata); do git -C $S show origin/pvdata:$f > $f; done
  cat enwiki_med.tsv.xz.part* | xz -dc > enwiki_med.tsv
  cat redirects.tsv.xz.part* | xz -dc > redirects.tsv
  sha256sum -c SHA256SUMS
  rm -f *.xz.part*
  python3 stage2.py        # builds pvindex.sqlite (about 1.3 GB, about a minute)
  echo "popularity data ready in /home/claude/pv"
fi
