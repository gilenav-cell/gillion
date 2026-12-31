import glob, json, subprocess, sys, re
import deepen2
norm = deepen2.norm
D = json.loads(subprocess.run(['node','-e',"global.window={};require('./data.js');console.log(JSON.stringify(window.GILLION_DATA.ds))"],capture_output=True,text=True).stdout)
out = {}
for f in sorted(glob.glob('deepen_*.py'), key=lambda x:int(re.findall(r'\d+',x)[0])):
    if int(re.findall(r'\d+',f)[0]) < 25: continue
    g = {}
    try: exec(open(f).read(), g)
    except Exception as e: print('ERR', f, e); continue
    for ds, groups in g['SPEC'].items():
        if ds not in D: continue
        owner = {}
        for e in D[ds]:
            for k in e['k']: owner.setdefault(norm(k), e['d'])
        for a, items in groups:
            for it in items:
                ks = [norm(k) for k in it.split('|')]
                own = owner.get(ks[0])
                if own is None: continue
                for k in ks[1:]:
                    o = owner.get(k)
                    if o and o != own: out.setdefault(ds, []).append('%s ~ %s (%s)' % (own, o, k))
tot = 0
for ds, l in out.items():
    l = sorted(set(l)); tot += len(l); print(ds, len(l), ' | '.join(l[:400]))
print('TOTAL', tot)
