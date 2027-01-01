# usage: python3 deep/peopleverify.py deep/<ds>.txt "baseball|pitcher" <min views>  -> keeps names with a real page; X_(...sport...) wins over the bare name.
# Prints bare-name pages that are suspiciously well read or shared with other people (check by hand), and writes page fixes for the X_(sport) ones.
import re,sys,json,os,unicodedata
f,pat,mn=sys.argv[1],re.compile(sys.argv[2],re.I),float(sys.argv[3]); ds=os.path.basename(f)[:-4]
def k(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').lower().replace('_',' ').replace('.','').replace('  ',' ').strip()
L=[l.rstrip('\n') for l in open(f) if l.strip()]; want={k(l.split('|')[0]):l for l in L}
ex={};sp={};other={}
for line in open('/home/claude/pv/enwiki_med.tsv',encoding='utf8',errors='ignore'):
    t,_,v=line.rstrip('\n').partition('\t')
    try: v=float(v)
    except: continue
    m=re.match(r'^(.*?)_\((.*)\)$',t); b=k(m.group(1) if m else t)
    if b not in want: continue
    if not m:
        if v>ex.get(b,(0,))[0]: ex[b]=(v,t)
    elif pat.search(m.group(2)):
        sp.setdefault(b,[]).append((v,t))
    else: other.setdefault(b,[]).append((v,t))
keep=[];drop=[];susp=[];fix={}
for b,l in want.items():
    n=l.split('|')[0]
    if b in sp:
        p=max(sp[b], key=lambda x:(('pitcher' in x[1]),x[0]))
        if p[0]>=mn: keep.append(l); fix[n]=p[1]
        else: drop.append(n)
        if len(sp[b])>1: susp.append(f"{n}: {sorted(sp[b],reverse=True)[:3]}")
    elif b in ex and ex[b][0]>=mn:
        keep.append(l); fix[n]=ex[b][1]
        if other.get(b) or ex[b][0]>4500: susp.append(f"{n}={int(ex[b][0])}"+(' ('+', '.join(re.sub(r'^.*_\(','',x[1])[:-1] for x in other.get(b,[])[:3])+')' if other.get(b) else ''))
    else: drop.append(n)
open(f,'w').write('\n'.join(keep)+'\n'); json.dump(fix,open(f'/tmp/fix_{ds}.json','w'),ensure_ascii=False)
print('kept',len(keep),'dropped',len(drop)); print('CHECK','; '.join(susp))
