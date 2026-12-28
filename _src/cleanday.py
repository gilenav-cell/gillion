# cleanday.py FILE [drop1;drop2...]  - strips note fragments from a day body; prints what it changed
import re,sys
SMALL={'of','the','and','a','an','in','to','for','on','at','from','with','by','or','vs'}
def smart(t):
    ws=t.split(' '); out=[]
    for i,w in enumerate(ws):
        if re.fullmatch(r'[ivx]+:?',w) and len(w.strip(':'))>1 or w in('ii','iii','iv'): out.append(w.upper())
        elif i and w in SMALL: out.append(w)
        elif re.match(r"(o|d|mc)'?[a-z]",w) and (w[:2] in("o'","d'") or w.startswith('mc')): out.append(w[:2].title()+w[2:3].upper()+w[3:] if w[1]=="'" else 'Mc'+w[2:3].upper()+w[3:])
        else: out.append(w[:1].upper()+w[1:])
    return ' '.join(out)
FR=re.compile(r"\bis not\b|\bis above\b| twice\b|\bis the \b|\bis listed\b|\bis an? \b|\bis [A-Z]\w+$|\bis skipped\b|\bthrice\b|\bnot used\b|\bnot listed\b")
p=sys.argv[1]; drops=set(x.strip().lower() for x in (sys.argv[2].split(';') if len(sys.argv)>2 else []))
s=open(p).read()
def fix(block):
    out=[]
    for item in block.split(';'):
        lead=re.match(r"\s*",item).group(0); parts=[x for x in item.strip().split('|')]
        keep=[x for x in parts if x.strip() and not FR.search(x) and x.strip().lower() not in drops]
        if keep!=parts: print('  ',item.strip()[:70],'->','|'.join(keep) or '(dropped)')
        if not keep: continue
        if keep[0]!=parts[0] and keep[0]==keep[0].lower(): keep[0]=smart(keep[0])
        out.append(lead+'|'.join(keep))
    return ';'.join(out)
s=re.sub(r'"""(.*?)"""',lambda m:'"""'+fix(m.group(1))+('\n' if m.group(1).endswith('\n') else '')+'"""',s,flags=re.S)
open(p,'w').write(s)
