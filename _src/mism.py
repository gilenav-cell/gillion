import json,re,sys
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
for d in sys.argv[1:]:
    j=json.load(open(f'metrics/{d}.json')); bad=[]
    for r in j['answers']:
        a,v,src=r['answer'],r['value'],r['source']
        if ' is wrong' in a: continue
        if not src: bad.append(a+' -> NONE'); continue
        b=norm(re.sub(r'_\(.*\)$','',src).replace('_',' '))
        if b!=norm(re.sub(r'\s*\(.*\)$','',a)) and b!=norm(a): bad.append(f'{a} -> {src} {v}')
    print(d,len(j['answers']),'mismatch',len(bad)); print('   '+'; '.join(bad)[:3000])
