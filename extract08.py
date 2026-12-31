import indexed_bzip2 as ibz2, sys, io, collections, time
t0 = time.time(); agg = collections.defaultdict(int); n = 0
f = ibz2.open('pv202608.bz2', parallelization=2)
r = io.BufferedReader(f, buffer_size=1 << 24)
for line in r:
    if not line.startswith(b'en.wikipedia '): 
        if agg and line[:2] > b'en' and not line.startswith(b'en.'): 
            # file is sorted by project; once past en.wikipedia* we can stop
            if line[:3] >= b'en.x' or line[:2] > b'en': break
        continue
    p = line.split(b' ')
    if len(p) < 5: continue
    try: v = int(p[-2])
    except ValueError: continue
    if v < 3: continue
    agg[p[1]] += v; n += 1
    if n % 5000000 == 0: print(n, len(agg), int(time.time() - t0), flush=True)
with open('enwiki_202608.tsv', 'wb') as o:
    for k, v in agg.items():
        if v >= 15: o.write(k + b'\t' + str(v).encode() + b'\n')
print('DONE', n, len(agg), int(time.time() - t0), flush=True)
