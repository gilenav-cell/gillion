# usage: python3 deep/songpages.py raw.txt  -> /tmp/songpages.json {title:[line,[(views,page)...],bare views]}; one pass over the page-view file
import re,sys,json,unicodedata,collections
def k(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').lower().replace('_',' ').replace('’',"'")
    return re.sub(r'\s+',' ',s).strip()
W={}
for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if l.strip(): W.setdefault(k(l.split('|')[0]),l)
sg=collections.defaultdict(list); ex={}; oth=collections.defaultdict(list)
for line in open('/home/claude/pv/enwiki_med.tsv',encoding='utf8',errors='ignore'):
    t,_,v=line.rstrip('\n').partition('\t')
    try: v=float(v)
    except: continue
    b=k(t)
    if b in W and v>ex.get(b,(0,))[0]: ex[b]=(v,t)
    m=re.match(r'^(.*)_\(([^()]*(?:\([^()]*\))?[^()]*)\)$',t)
    if m:
        c=k(m.group(1))
        if c in W: (sg if re.search(r'song|single|instrumental',m.group(2)) else oth)[c].append((v,t))
json.dump({l.split('|')[0]:[l,sorted([x for x in sg[b] if x[0]>=60],reverse=True)[:7],ex.get(b),sorted(oth[b],reverse=True)[:2]] for b,l in W.items()},open('/tmp/songpages.json','w'),ensure_ascii=False)
