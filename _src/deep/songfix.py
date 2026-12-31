# usage: python3 deep/songfix.py "Title;Title;..."  -> prints --fix string choosing best X_(...song...) page, ZZZNONE if none
import re,sys,collections
names=[n for n in sys.argv[1].split(';') if n]
base={}
for n in names:
    b=re.sub(r'\s*\(.*\)$','',n)
    base[b.replace(' ','_').lower()]=n
best=collections.defaultdict(lambda:(0,None))
for line in open('/home/claude/pv/enwiki_med.tsv',encoding='utf8',errors='ignore'):
    t,_,v=line.rstrip('\n').partition('\t'); tl=t.lower()
    m=re.match(r'^(.*?)_\((.*)\)$',tl)
    if m and m.group(1) in base and 'song' in m.group(2):
        try: v=float(v)
        except: continue
        if v>best[m.group(1)][0]: best[m.group(1)]=(v,t)
print(';'.join(f"{n}={best[k][1] or 'ZZZNONE'}" for k,n in base.items()))
