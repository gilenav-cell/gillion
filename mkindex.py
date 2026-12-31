import pickle, re, unicodedata, collections
def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.replace('&', ' and ').replace('_', ' '))).strip()
idx = collections.defaultdict(list)
for line in open('enwiki_202611.tsv', encoding='utf-8', errors='replace'):
    t, v = line.rstrip('\n').rsplit('\t', 1); v = int(v)
    if v < 40 or ':' in t[:25] and t.split(':')[0] in ('Special', 'Wikipedia', 'Category', 'File', 'Template', 'Talk', 'User', 'Portal', 'Help', 'Draft', 'User_talk', 'Template_talk', 'Category_talk', 'Wikipedia_talk', 'Module', 'MediaWiki', 'Book', 'TimedText'): continue
    m = re.match(r'^(.*?)_\((.*)\)$', t)
    base, paren = (m.group(1), m.group(2).lower()) if m else (t, '')
    k = norm(base)
    if k: idx[k].append((paren, v, t))
pickle.dump(dict(idx), open('pvindex.pkl', 'wb'), protocol=4)
print(len(idx))
