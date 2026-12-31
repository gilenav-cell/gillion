import gzip, re, pickle, collections, unicodedata, time
t0 = time.time()
def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.replace('&', ' and ').replace('_', ' '))).strip()
views = {}
for line in open('enwiki_202611.tsv', encoding='utf-8', errors='replace'):
    t, v = line.rstrip('\n').rsplit('\t', 1); views[t] = int(v)
print('views', len(views), int(time.time() - t0), flush=True)
unq = lambda s: s.replace("\\'", "'").replace('\\"', '"').replace('\\\\', '\\')
rid = {}
pat = re.compile(r"^\((\d+),0,'((?:[^'\\]|\\.)*)',1,")
with gzip.open('page.sql.gz', 'rt', encoding='utf-8', errors='replace') as f:
    for line in f:
        m = pat.match(line)
        if m: rid[int(m.group(1))] = unq(m.group(2))
print('redirect pages', len(rid), int(time.time() - t0), flush=True)
pat2 = re.compile(r"^\((\d+),0,'((?:[^'\\]|\\.)*)',")
redir = {}
with gzip.open('redirect.sql.gz', 'rt', encoding='utf-8', errors='replace') as f:
    for line in f:
        m = pat2.match(line)
        if m:
            src = rid.get(int(m.group(1))); tgt = unq(m.group(2))
            if src and views.get(tgt, 0) >= 60: redir[src] = tgt
print('redirects kept', len(redir), int(time.time() - t0), flush=True)
del rid
idx = collections.defaultdict(dict)
def add(title, v, real):
    m = re.match(r'^(.*?)_\((.*)\)$', title)
    base, paren = (m.group(1), m.group(2).lower()) if m else (title, '')
    k = norm(base)
    if not k: return
    d = idx[k]; key = (paren, real)
    if key not in d or d[key] < v: d[key] = v
NS = ('Special', 'Wikipedia', 'Category', 'File', 'Template', 'Talk', 'User', 'Portal', 'Help', 'Draft', 'Module', 'MediaWiki', 'Book', 'TimedText')
for t, v in views.items():
    if v < 40 or t in redir: continue
    if ':' in t[:20] and t.split(':')[0].replace('_talk', '') in NS: continue
    add(t, v, t)
for src, tgt in redir.items():
    add(src, views[tgt], tgt)
out = {k: [(p, v, real) for (p, real), v in d.items()] for k, d in idx.items()}
pickle.dump(out, open('pvindex2.pkl', 'wb'), protocol=4)
print('DONE keys', len(out), int(time.time() - t0), flush=True)
