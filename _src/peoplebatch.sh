#!/bin/bash
# ./peoplebatch.sh ds... : people lists by the most-read same-name page (--maxname --share), prints unresolved count, mismatches and the bottom 6
cd /home/claude/gillion
for d in "$@"; do python3 pvrank.py $d --hints zzznone --maxname --share --blend --write > /tmp/pb_$d.txt 2>&1; python3 - $d <<'PY'
import json,re,sys
d=sys.argv[1]
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
j=json.load(open(f'metrics/{d}.json'))['answers']
un=[r['answer'] for r in j if r['value'] is None and ' is wrong' not in r['answer']]
bad=[f"{r['answer']}->{r['source']} {r['value']}" for r in j if r['source'] and norm(re.sub(r'_\(.*\)$','',r['source']).replace('_',' '))!=norm(r['answer']) and len(set(norm(r['answer']).split())&set(norm(r['source']).split()))<2]
print('##',d,len(j),'| unresolved',len(un),':','; '.join(un)[:400]); print('   ODD','; '.join(bad)[:900]); print('   TOP','; '.join(f"{r['answer']}={r['value']}" for r in j[:6])); print('   BOT','; '.join(f"{r['answer']}={r['value']}<{r['source']}>" for r in j[-6:]))
PY
done
