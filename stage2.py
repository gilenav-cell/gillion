import sqlite3, re, unicodedata, time, os
t0 = time.time()
def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.replace('&', ' and ').replace('_', ' '))).strip()
if os.path.exists('pvindex.sqlite'): os.remove('pvindex.sqlite')
db = sqlite3.connect('pvindex.sqlite'); db.execute('PRAGMA journal_mode=OFF'); db.execute('PRAGMA synchronous=OFF')
db.execute('CREATE TABLE idx (k TEXT, paren TEXT, v INTEGER, real TEXT)')
NS = ('Special', 'Wikipedia', 'Category', 'File', 'Template', 'Talk', 'User', 'Portal', 'Help', 'Draft', 'Module', 'MediaWiki', 'Book', 'TimedText')
def row(title, v, real):
    m = re.match(r'^(.*?)_\((.*)\)$', title)
    base, paren = (m.group(1), m.group(2).lower().replace('_', ' ')) if m else (title, '')
    k = norm(base)
    return (k, paren, v, real) if k else None
views = {}
for line in open('enwiki_med.tsv', encoding='utf-8', errors='replace'):
    t, v = line.rstrip('\n').rsplit('\t', 1); views[t] = int(v)
redsrc = {}; buf = []
for line in open('redirects.tsv', encoding='utf-8'):
    src, tgt, v = line.rstrip('\n').split('\t'); redsrc[src] = tgt
tot = {}
for t, v in views.items():
    tgt = redsrc.get(t, t); tot[tgt] = tot.get(tgt, 0) + v
print('totals', len(tot), int(time.time() - t0), flush=True)
def flush():
    global buf
    db.executemany('INSERT INTO idx VALUES (?,?,?,?)', buf); buf = []
for src, tgt in redsrc.items():
    v = tot.get(tgt, 0)
    r = row(src, v, tgt) if v >= 30 else None
    if r: buf.append(r)
    if len(buf) >= 200000: flush()
for t, v in tot.items():
    if v < 30: continue
    if ':' in t[:20] and t.split(':')[0].replace('_talk', '') in NS: continue
    r = row(t, v, t)
    if r: buf.append(r)
    if len(buf) >= 200000: flush()
flush()
db.execute('CREATE INDEX ik ON idx(k)'); db.execute('CREATE INDEX ir ON idx(real)'); db.commit()
print('DONE', db.execute('SELECT COUNT(*) FROM idx').fetchone(), int(time.time() - t0), flush=True)
