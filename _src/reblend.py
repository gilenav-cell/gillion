# python3 reblend.py [ds ...|--all] : reorder metric-ranked wiki lists by HALF measured-views rank + HALF hand position from build 248 (category fit), using the values already saved in metrics/<ds>.json
import json,subprocess,sys,os,glob
BASE=json.loads(subprocess.check_output(['node','-e',"global.window={};require('/tmp/data.b248.js');const D=window.GILLION_DATA;const o={};for(const k in D.ds)o[k]=D.ds[k].map(e=>e.d);console.log(JSON.stringify(o))"],text=True,))
TXT='Half: rank by English Wikipedia page views per month (median of May, Aug and Nov 2026). Half: hand-ranked position for how well the answer fits the category.'
todo=[f[8:-5] for f in sorted(glob.glob('metrics/*.json'))] if '--all' in sys.argv else sys.argv[1:]
files={fn:open(fn).read().split('\n') for fn in glob.glob('extra_topics*.py')}
n=0
for ds in todo:
    m=json.load(open('metrics/%s.json'%ds))
    if not m['metric'].startswith('English Wikipedia'): continue
    val={a['answer']:a for a in m['answers']}
    hit=None
    for fn,L in files.items():
        idx=[i for i,l in enumerate(L) if ("'%s'"%ds) in l and ('simple(' in l or '_rare_turn(' in l)]
        if idx: hit=(fn,idx[0]); break
    assert hit,ds
    fn,i0=hit; L=files[fn]; i1=next(i for i in range(i0+1,len(L)) if L[i].startswith('"""'))
    block=L[i0+1:i1]; assert all(l.strip() for l in block),ds
    name=lambda l:l.split('|')[0]
    res=[i for i,l in enumerate(block) if val.get(name(l),{}).get('value') is not None]
    byv=sorted(res,key=lambda i:-val[name(block[i])]['value'])
    vr={i:r/max(1,len(byv)-1) for r,i in enumerate(byv)}
    base=BASE.get(ds,[]); bp={d:i/max(1,len(base)-1) for i,d in enumerate(base)}
    order=sorted(res,key=lambda i:(0.5*vr[i]+0.5*bp.get(name(block[i]).strip(),vr[i]),vr[i]))
    new=list(block); it=iter(order)
    for slot in res: new[slot]=block[next(it)]
    assert sorted(new)==sorted(block)
    L[i0+1:i1]=new
    m['metric']=TXT; m['answers']=[val.get(name(l),{'answer':name(l),'value':None,'source':None}) for l in new]
    json.dump(m,open('metrics/%s.json'%ds,'w'),ensure_ascii=False,indent=0); n+=1
for fn,L in files.items(): open(fn,'w').write('\n'.join(L))
print('reblended',n)
