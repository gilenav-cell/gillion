# python3 unrank.py ds : put a list back in the order of the live site data.js (undo a pvrank write) and drop its metrics file
import json,subprocess,sys,os,glob
ds=sys.argv[1]
order=json.loads(subprocess.check_output(['node','-e',"global.window={};require('/home/claude/gillion-site/data.js');console.log(JSON.stringify(window.GILLION_DATA.ds[process.argv[1]].map(e=>e.d)))",ds],text=True))
for fn in glob.glob('extra_topics*.py'):
    L=open(fn).read().split('\n')
    idx=[i for i,l in enumerate(L) if ("'%s'"%ds) in l and ('simple(' in l or '_rare_turn(' in l)]
    if not idx: continue
    i0=idx[0]; i1=next(i for i in range(i0+1,len(L)) if L[i].startswith('"""'))
    ne=L[i0+1:i1]; pos={d:i for i,d in enumerate(order)}
    known=sorted([l for l in ne if l.split('|')[0].strip() in pos],key=lambda l:pos[l.split('|')[0].strip()]); ki=iter(known)
    out=[next(ki) if l.split('|')[0].strip() in pos else l for l in ne]
    assert sorted(out)==sorted(ne); L[i0+1:i1]=out; open(fn,'w').write('\n'.join(L)); print('restored',ds,len(known),'of',len(ne))
if os.path.exists('metrics/%s.json'%ds): os.remove('metrics/%s.json'%ds)
