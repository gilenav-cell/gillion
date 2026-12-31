"""usage: python3 moveto.py ds "Name=0.3;Name2=0.5"  - re-sorts the accepted block so each named answer sits at that fraction of the list
(0 = most common, 1 = rarest); everyone else keeps their relative order. Nothing is added or removed."""
import sys, glob, re
ds = sys.argv[1]; want = {}
for part in sys.argv[2].split(';'):
    if part.strip(): n, f = part.rsplit('=', 1); want[n.strip().lower()] = float(f)
for f in glob.glob('extra_topics*.py') + ['build_data.py']:
    L = open(f).read().split('\n')
    starts = [i for i, l in enumerate(L) if re.search(r"(simple\('%s', \"\"\"|_rare_turn\(.*, '%s', \"\"\")\s*$" % (re.escape(ds), re.escape(ds)), l)]
    if not starts: continue
    i0 = starts[0]; i1 = next(i for i in range(i0 + 1, len(L)) if L[i].startswith('"""'))
    block = [l for l in L[i0 + 1:i1] if l.strip()]; n = len(block); found = set()
    def key(il):
        i, l = il; d = l.split('|')[0].strip().lower()
        if d in want: found.add(d); return (want[d], i)
        return ((i + 0.5) / n, i)
    new = [l for i, l in sorted(enumerate(block), key=key)]
    assert sorted(new) == sorted(block)
    L[i0 + 1:i1] = new; open(f, 'w').write('\n'.join(L)); print(ds, 'moved', len(found), 'of', len(want), sorted(set(want) - found))
