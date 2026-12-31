#!/usr/bin/env python3
"""python3 addans.py <ds> <file-with-one-answer-line-per-row>
Appends answer lines (Name|alias|alias) to the end of a Rare list block, skipping any line whose name or
alias collides with a key that is already in the built list (so a new line can never take over an old answer).
Then re-run the list's pvrank command (--blend) so the new answers are placed by measured value."""
import sys, re, glob, json, subprocess
ds, fn = sys.argv[1], sys.argv[2]
keys = set(json.loads(subprocess.check_output(['node', '-e', """
global.window={};require('./data.js');const D=window.GILLION_DATA;const E=require('./engine.js');
const out=new Set();for(const e of D.ds[process.argv[1]]){out.add(E.norm(e.d));for(const k of e.k)out.add(k);}
console.log(JSON.stringify([...out]))""", ds], text=True)))
cand = [l.strip() for l in open(fn) if l.strip()]
norm = json.loads(subprocess.check_output(['node', '-e', """
const E=require('./engine.js');const L=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(L.map(l=>l.split('|').map(x=>E.norm(x)))))"""], input=json.dumps(cand), text=True))
add = []; skipped = []
for line, ks in zip(cand, norm):
    if any(k in keys for k in ks) or not ks[0]: skipped.append(line.split('|')[0]); continue
    keys.update(ks); add.append(line)
for f in sorted(glob.glob('extra_topics*.py')):
    L = open(f).read().split('\n')
    for i, l in enumerate(L):
        if re.search(r"(simple\(|_rare_turn\(.*,\s*)'%s',\s*\"\"\"" % re.escape(ds), l):
            j = next(k for k in range(i + 1, len(L)) if L[k].startswith('"""'))
            L[j:j] = add; open(f, 'w').write('\n'.join(L))
            print(ds, 'added', len(add), 'skipped (already there)', len(skipped), ':', '; '.join(skipped)[:300]); sys.exit(0)
sys.exit('block not found for ' + ds)
