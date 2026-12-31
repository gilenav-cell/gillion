"""python3 mergedups.py  - PAIRS below: (ds, new display, old display). Removes the new line and adds its names as aliases of the old line."""
import glob, re, sys, json
import deepen2
norm = deepen2.norm
PAIRS = json.load(open(sys.argv[1]))
files = {f: open(f).read().split('\n') for f in glob.glob('extra_topics*.py') + ['build_data.py']}
done = 0
import subprocess
B60 = json.loads(subprocess.run(['node','-e',"const fs=require('fs'),vm=require('vm');const w={},c={window:w};vm.createContext(c);vm.runInContext(fs.readFileSync('/tmp/data.b60.js','utf8'),c);const o={};for(const k in w.GILLION_DATA.ds)o[k]=w.GILLION_DATA.ds[k].map(e=>e.d);console.log(JSON.stringify(o))"],capture_output=True,text=True).stdout)
assert B60, 'build-60 data not loaded'
for ds, new, old in PAIRS:
    if new in B60.get(ds, []):
        if old in B60.get(ds, []): print('BOTH OLD - skipped', ds, new, old); continue
        new, old = old, new; print('swapped (first was the older answer):', ds, old)
    hit = None
    for f, L in files.items():
        st = [i for i, l in enumerate(L) if re.search(r"(simple\('%s', \"\"\"|_rare_turn\(.*, '%s', \"\"\")\s*$" % (re.escape(ds), re.escape(ds)), l)]
        if st: hit = (f, st[0]); break
    if not hit: print('NO LIST', ds); continue
    f, i0 = hit; L = files[f]; i1 = next(i for i in range(i0 + 1, len(L)) if L[i].startswith('"""'))
    ni = [i for i in range(i0 + 1, i1) if L[i].split('|')[0] == new]; oi = [i for i in range(i0 + 1, i1) if L[i].split('|')[0] == old]
    if len(ni) != 1 or len(oi) != 1: print('NOT FOUND', ds, new, len(ni), old, len(oi)); continue
    have = {norm(k) for k in L[oi[0]].split('|')}
    extra = []
    for k in L[ni[0]].split('|'):
        if norm(k) not in have: have.add(norm(k)); extra.append(k.lower())
    if extra: L[oi[0]] += '|' + '|'.join(extra)
    del L[ni[0]]; done += 1
for f, L in files.items():
    t = '\n'.join(L)
    if t != open(f).read(): open(f, 'w').write(t)
print('merged', done, 'of', len(PAIRS))
