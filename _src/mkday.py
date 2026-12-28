import re,json,glob,sys
def L(t):
    ls=[x.strip() for x in t.replace("\n",";").split(";") if x.strip()]
    ls=[l for l in ls if not l.endswith(" is wrong")]
    seen=set(); out=[]
    for l in ls:
        k=l.split("|")[0].lower()
        if k in seen: continue
        seen.add(k); out.append(l)
    return "\n".join(out)
blocks=[]; qs=[]
allsrc="".join(open(f,encoding='utf-8').read() for f in glob.glob('*.py'))
def add(q,cat,ds,ok,bad):
    assert q not in allsrc, ('QUESTION EXISTS', q)
    assert ("'"+ds+"'") not in allsrc, ds
    okl=L(ok); badl=L(bad)
    okn={l.split("|")[0].lower() for l in okl.split("\n")}
    badl="\n".join(l for l in badl.split("\n") if l.split("|")[0].lower() not in okn)
    assert '"""' not in okl+badl
    blocks.append("\n_rare_turn(%r, %s, %r, \"\"\"\n%s\n\"\"\", \"\"\"\n%s\n\"\"\")\n"%(q,cat,ds,okl,badl)); qs.append(q)

DAY=sys.argv[1]
exec(open(sys.argv[2],encoding='utf-8').read())

out="\n# ---- Day %s ----"%DAY+"".join(blocks)
assert " is wrong" not in out
open('extra_topics84.py','a',encoding='utf-8').write(out)
c=json.load(open('daily_curated.json',encoding='utf-8')); assert not c[DAY]['r'][0] in qs; c[DAY]['r']=qs; assert len(qs)==5
json.dump(c,open('daily_curated.json','w',encoding='utf-8'),ensure_ascii=False)
b=int(re.search(r'var BUILD = (\d+),',open('index.html').read()).group(1)); s=open('index.html').read()
open('index.html','w').write(s.replace('var BUILD = %d,'%b,'var BUILD = %d,'%(b+1)).replace('?v=%d"'%b,'?v=%d"'%(b+1))); open('version.json','w').write('{"v": %d}\n'%(b+1)); print("build",b+1)
