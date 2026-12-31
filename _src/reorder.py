"""usage: python3 reorder.py ds "i,j,k,..."  - rewrites the accepted block of a list in the given order of CURRENT positions
(most common first). Every current position must be listed exactly once. Nothing is added or removed."""
import sys, glob, re
ds = sys.argv[1]; order = [int(x) for x in sys.argv[2].replace(' ', '').split(',') if x != '']
for f in glob.glob('extra_topics*.py') + ['build_data.py']:
    L = open(f).read().split('\n')
    starts = [i for i, l in enumerate(L) if re.search(r"(simple\('%s', \"\"\"|_rare_turn\(.*, '%s', \"\"\")\s*$" % (re.escape(ds), re.escape(ds)), l)]
    if not starts: continue
    i0 = starts[0]; i1 = next(i for i in range(i0 + 1, len(L)) if L[i].startswith('"""'))
    block = [l for l in L[i0 + 1:i1] if l.strip()]
    assert sorted(order) == list(range(len(block))), (len(block), len(order), sorted(set(range(len(block))) - set(order)), [x for x in order if order.count(x) > 1])
    L[i0 + 1:i1] = [block[i] for i in order]
    open(f, 'w').write('\n'.join(L)); print('reordered', ds, len(block))
