#!/bin/bash
# ./statefix.sh <ds> <State> : after addans, rank a state city list and remap new answers that matched an out-of-state page
# to "X,_State" (or county page) when that page exists. Prints what is still not a State page.
cd /home/claude/gillion; ds=$1; st="$2"
python3 pvrank.py $ds --blend --write --hints "$st" --usplace > /tmp/sf_$ds.txt 2>&1
python3 - "$ds" "$st" > /tmp/sf_fix.txt <<'PY'
import json,sys
ds,st=sys.argv[1],sys.argv[2]; S=st.replace(' ','_')
new=set(l.split('|')[0].strip() for l in open(f'deep/{ds}.txt'))
j=json.load(open(f'metrics/{ds}.json'))['answers']
bad=[r['answer'] for r in j if r['answer'] in new and (not r['source'] or S not in r['source'])]
want={}
for a in bad:
    u=a.replace(' ','_')
    for t in (u+',_'+S,u+'_County,_'+S,u+'_('+S+')'): want[t.lower()]=a
best={}
for line in open('/home/claude/pv/enwiki_med.tsv',encoding='utf8',errors='ignore'):
    t,_,v=line.rstrip('\n').partition('\t')
    if t.lower() in want:
        try: v=float(v)
        except: continue
        a=want[t.lower()]; pri=0 if 'County' in t else 1
        if (pri,v)>best.get(a,((-1,0),''))[0]: best[a]=((pri,v),t)
print(';'.join(f"{a}={t}" for a,(s,t) in best.items()))
PY
[ -s /tmp/sf_fix.txt ] && python3 pvrank.py $ds --blend --write --hints "$st" --usplace --fix "$(cat /tmp/sf_fix.txt)" > /tmp/sf_$ds.txt 2>&1
sed -n 1,2p /tmp/sf_$ds.txt | cut -c1-400
python3 - "$ds" "$st" <<'PY'
import json,sys
ds,st=sys.argv[1],sys.argv[2]; S=st.replace(' ','_')
new=set(l.split('|')[0].strip() for l in open(f'deep/{ds}.txt'))
j=json.load(open(f'metrics/{ds}.json'))['answers']
b=[r for r in j if r['answer'] in new and (not r['source'] or S not in r['source'])]
print('NOT STATE PAGE:','; '.join(f"{r['answer']}<{r['source']}>{int(r['value'] or 0)}" for r in b)[:3000])
print('TOP NEW',[(i,r['answer'],int(r['value'] or 0)) for i,r in enumerate(j) if r['answer'] in new][:10])
PY
