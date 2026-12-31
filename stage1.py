import gzip, re, time
t0 = time.time(); views = {}
for line in open('enwiki_202611.tsv', encoding='utf-8', errors='replace'):
    t, v = line.rstrip('\n').rsplit('\t', 1); v = int(v)
    if v >= 100: views[t] = v
unq = lambda s: s.replace("\\'", "'").replace('\\"', '"').replace('\\\\', '\\')
want = {}   # redirect page id -> target (filled from redirect table first, small ints)
pat2 = re.compile(r"^\((\d+),0,'((?:[^'\\]|\\.)*)',")
with gzip.open('redirect.sql.gz', 'rt', encoding='utf-8', errors='replace') as f:
    for line in f:
        m = pat2.match(line)
        if m:
            tgt = unq(m.group(2))
            if tgt in views: want[int(m.group(1))] = tgt
print('redirect rows to popular targets', len(want), int(time.time() - t0), flush=True)
pat = re.compile(r"^\((\d+),0,'((?:[^'\\]|\\.)*)',1,")
n = 0
with gzip.open('page.sql.gz', 'rt', encoding='utf-8', errors='replace') as f, open('redirects.tsv', 'w', encoding='utf-8') as o:
    for line in f:
        m = pat.match(line)
        if m:
            tgt = want.get(int(m.group(1)))
            if tgt: o.write('%s\t%s\t%d\n' % (unq(m.group(2)), tgt, views[tgt])); n += 1
print('DONE', n, int(time.time() - t0), flush=True)
