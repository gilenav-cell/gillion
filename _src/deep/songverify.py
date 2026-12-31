# usage: python3 deep/songverify.py deep/<ds>.txt  -> keeps only titles with a real page (multiword exact >=150 views, or X_(...song...) >=150)
import re,sys,collections
f=sys.argv[1]
cands=[l.rstrip('\n') for l in open(f) if l.strip()]
want={}
for l in cands: want.setdefault(l.split('|')[0].strip().replace(' ','_').lower(),l)
songs=collections.defaultdict(float); exact={}
for line in open('/home/claude/pv/enwiki_med.tsv',encoding='utf8',errors='ignore'):
    t,_,v=line.rstrip('\n').partition('\t'); tl=t.lower()
    try: v=float(v)
    except: continue
    if tl in want: exact[tl]=max(exact.get(tl,0),v)
    m=re.match(r'^(.*)_\((.*)\)$',tl)
    if m and m.group(1) in want and 'song' in m.group(2): songs[m.group(1)]=max(songs[m.group(1)],v)
keep=[];drop=[]
for k,l in want.items():
    n=l.split('|')[0]
    if songs.get(k,0)>=150 or (len(n.split())>1 and exact.get(k,0)>=150): keep.append(l)
    else: drop.append(n)
open(f,'w').write('\n'.join(keep)+'\n')
print(len(keep),len(drop)); print('DROP','; '.join(drop)[:1800])
