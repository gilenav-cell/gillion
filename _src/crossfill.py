#!/usr/bin/env python3
# python3 crossfill.py <target> <src ds>... : add every answer of the source lists (with spellings) to the target list,
# copy their page fixes (pv_overrides) to the target. Then run the target's pvrank command. Needs a current data.js.
import sys,json,subprocess
t=sys.argv[1]; srcs=sys.argv[2:]
js="global.window={};require('./data.js');const D=window.GILLION_DATA;const m=new Map();for(const ds of %s){const p=D.prompts.find(p=>p.ds===ds);for(const a of p.a){const e=D.ds[ds][a[0]];if(/is wrong/.test(e.d))continue;const k=e.d.toLowerCase();if(!m.has(k))m.set(k,[e.d].concat((e.k||[]).filter(x=>x!==k)).join('|'));}}console.log([...m.values()].join('\\n'))"%json.dumps(srcs)
out=subprocess.run(['node','-e',js],capture_output=True,text=True).stdout
open(f'deep/{t}.txt','w').write(out)
o=json.load(open('pv_overrides.json')); v=o.get(t,{}); n=0
for ds in srcs:
    for a,x in o.get(ds,{}).items():
        if a not in v: v[a]=x; n+=1
o[t]=v; json.dump(o,open('pv_overrides.json','w'),ensure_ascii=False,indent=0)
print('candidates',out.count('\n'),'overrides copied',n)
print(subprocess.run(['python3','addans.py',t,f'deep/{t}.txt'],capture_output=True,text=True).stdout[:90])
