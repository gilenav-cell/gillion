#!/usr/bin/env python3
# python3 placefix.py <ds> <word> [keep "A;B"]: for answers named in deep/<ds>.txt whose matched page lacks <word>
# (e.g. Island, Lake, River), look for X_<Word>, <Word>_X, X_(<word>) in the page-view file and print a --fix string
# (most-read candidate). Answers with no candidate are printed as NOCAND (bare page stays).
import sys,json,re,unicodedata
ds,word=sys.argv[1],sys.argv[2]; keep=set(sys.argv[3].split(';')) if len(sys.argv)>3 else set()
W=word.lower()
new=set(l.split('|')[0].strip() for l in open(f'deep/{ds}.txt'))
j=json.load(open(f'metrics/{ds}.json'))['answers']
bad=[r['answer'] for r in j if r['answer'] in new and (not r['source'] or W not in r['source'].lower()) and r['answer'] not in keep]
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
c={}
for a in bad:
    for b in {a,strip(a)}:
        u=b.replace(' ','_').lower()
        for t in (u+'_'+W,W+'_'+u,u+'_('+W+')',u+'_'+W+'s'): c[t]=a
best={}
for line in open('/home/claude/pv/enwiki_med.tsv',encoding='utf8',errors='ignore'):
    t,_,v=line.rstrip('\n').partition('\t'); tl=t.lower()
    k=tl if tl in c else (re.sub(r'_\([^)]*\)$','',tl) if re.sub(r'_\([^)]*\)$','',tl) in c and tl.endswith(')') else None)
    if not k: continue
    try: v=float(v)
    except: continue
    if re.search(r'\((film|novel|tv_series|album|song|band|miniseries|video_game|soundtrack|disambiguation|book|play)',tl): continue
    a=c[k]
    if v>best.get(a,(0,''))[0]: best[a]=(v,t)
cur={r['answer']:(r['source'],r['value']) for r in j}
print(';'.join(f"{a}={best[a][1]}" for a in bad if a in best and best[a][0]>=100))
sys.stderr.write('NOCAND '+'; '.join(f"{a}<{cur[a][0]}>{int(cur[a][1] or 0)}" for a in bad if not(a in best and best[a][0]>=100))[:3000]+'\n')
