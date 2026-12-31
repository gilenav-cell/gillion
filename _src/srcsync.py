# Copies the working folder into the repository's _src so every tool, test and note travels with it. Called by deploy.sh.
import os, shutil, fnmatch
W, D = '/home/claude/gillion', '/home/claude/gillion-site/_src'
SKIP_DIRS = {'node_modules', '__pycache__'}
SKIP = ['*.png', 'data.js', 'data.live.js', 'index.v*.html', 'index.prev.html', 'index.scoreboard-draft.html', 'engine.v*.js', 'index.html', 'engine.js', 'scene.js', 'mqtt.min.js', 'version.json', 'favicon.*', 'site.webmanifest', '*.pyc', 'ROLE']
n = 0
for root, dirs, files in os.walk(W):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    rel = os.path.relpath(root, W)
    for f in files:
        if any(fnmatch.fnmatch(f, p) for p in SKIP): continue
        dst = os.path.join(D, rel, f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        src = os.path.join(root, f)
        if not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst) or os.path.getsize(src) != os.path.getsize(dst): shutil.copy2(src, dst); n += 1
print('src files copied', n)
