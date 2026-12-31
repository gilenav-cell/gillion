"""usage: python3 droplines.py ds "Name1;Name2"  - removes accepted-list lines whose display name matches, inside that ds block only."""
import sys, glob, re, subprocess, json
LIVE = set(json.loads(subprocess.run(['node','-e',"global.window={};require('/home/claude/gillion-site/data.js');const D=window.GILLION_DATA;console.log(JSON.stringify((D.ds[process.argv[1]]||[]).map(e=>e.d.toLowerCase())))", sys.argv[1]],capture_output=True,text=True).stdout or '[]'))
ds, names = sys.argv[1], {n.strip().lower() for n in sys.argv[2].split(';') if n.strip()}
kept = names & LIVE
if kept: print('NOT dropping (already live):', sorted(kept))
names -= kept
assert LIVE, 'live list empty - guard not working'
for f in glob.glob('extra_topics*.py') + ['build_data.py']:
    L = open(f).read().split('\n')
    starts = [i for i, l in enumerate(L) if re.search(r"(simple\('%s', \"\"\"|_rare_turn\(.*, '%s', \"\"\")\s*$" % (re.escape(ds), re.escape(ds)), l)]
    if not starts: continue
    i0 = starts[0]; i1 = next(i for i in range(i0 + 1, len(L)) if L[i].startswith('"""'))
    out, n = [], []
    for i, l in enumerate(L):
        if i0 < i < i1 and l.split('|')[0].strip().lower() in names: n.append(l.split('|')[0]); continue
        out.append(l)
    open(f, 'w').write('\n'.join(out)); print(ds, f, 'dropped', len(n), 'of', len(names), sorted(names - {x.strip().lower() for x in n}))
