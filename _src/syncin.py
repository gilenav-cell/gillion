# Two chats work on Gillion at once. Run before starting work and at the start of every ship (ship.sh does it):
#   python3 syncin.py            role comes from the file ROLE ("lists" or "page"); no ROLE file means "page"
# It pulls the repository and copies in everything the OTHER chat owns, so a ship never overwrites the other chat's work.
#   lists chat owns: the question lists and their ranking data (see LISTS below) and WORKLOG.md
#   page chat owns:  index.html, engine.js, scene.js, the tests, the build/ship tools, everything else, and WORKLOG_page.md
import os, re, shutil, fnmatch, subprocess, sys
W, S = '/home/claude/gillion', '/home/claude/gillion-site'
LISTS = ['extra_topics*.py', 'build_data.py', 'deepen*.py', 'pv_hints.json', 'pv_overrides.json', 'daily_curated.json', 'daily_frozen.json', 'rounds_built.json', 'rounds_frozen.json', 'names.json', 'seen.json', 'anchors.json', 'WORKLOG.md', 'pvrank.py', 'addans.py', 'crossfill.py', 'mergedup.py', 'statefix.sh', 'peoplebatch.sh', 'filmbatch.sh', 'placefix.py']
LIST_DIRS = ['metrics', 'deep']
PAGE_TOP = ['index.html', 'engine.js', 'scene.js', 'mqtt.min.js', 'favicon.svg', 'favicon.ico', 'favicon-32.png', 'favicon-96.png', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'site.webmanifest']
role = open(W + '/ROLE').read().strip() if os.path.exists(W + '/ROLE') else 'page'
assert role in ('lists', 'page', 'all'), role      # all = one chat owns everything: just pull, copy nothing in
if subprocess.run(['git', '-C', S, 'status', '--porcelain'], capture_output=True, text=True).stdout.strip():
    subprocess.run(['git', '-C', S, 'checkout', '-q', '--', '.']); subprocess.run(['git', '-C', S, 'clean', '-fdq'])      # a half-finished deploy: start from what is on GitHub
r = subprocess.run(['git', '-C', S, 'pull', '-q', '--ff-only', 'origin', 'main'], capture_output=True, text=True)
if r.returncode: print('SYNC FAILED: git pull:', (r.stderr or r.stdout).strip()[:300]); sys.exit(1)
def is_list(rel):
    top = rel.split(os.sep)[0]
    return top in LIST_DIRS or (os.sep not in rel and any(fnmatch.fnmatch(rel, p) for p in LISTS))
n = 0
def take(src, dst):
    global n
    if not os.path.exists(dst) or open(src, 'rb').read() != open(dst, 'rb').read():
        os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst); n += 1
if role == 'all':
    shutil.copy2(S + '/data.js', '/tmp/data.before.js'); print('synced as all (single owner): pulled, nothing copied in'); sys.exit(0)
for root, dirs, files in os.walk(S + '/_src'):
    for f in files:
        rel = os.path.relpath(os.path.join(root, f), S + '/_src')
        if rel in ('ROLE',): continue
        if is_list(rel) == (role == 'page'): take(os.path.join(root, f), os.path.join(W, rel))       # the other chat's files
if role == 'lists':
    for f in PAGE_TOP: take(S + '/' + f, W + '/' + f)
    take(S + '/version.json', W + '/version.json')
else:
    take(S + '/data.js', W + '/data.js')
    # the lists chat may have shipped since: never go back to a lower build number
    live = int(re.search(r'var BUILD = (\d+)', open(S + '/index.html').read()).group(1)); s = open(W + '/index.html').read(); mine = int(re.search(r'var BUILD = (\d+)', s).group(1))
    if live > mine:
        s = s.replace('var BUILD = %d,' % mine, 'var BUILD = %d,' % live).replace('?v=%d"' % mine, '?v=%d"' % live); open(W + '/index.html', 'w').write(s)
        shutil.copy2(S + '/version.json', W + '/version.json'); print('build number moved up to', live)
shutil.copy2(S + '/data.js', '/tmp/data.before.js')
print('synced as', role, '| files taken from the other chat:', n)
