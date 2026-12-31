# python3 qcheck.py "question one" "question two" ... : says which exact question texts (or close keyword matches) already exist
import glob,sys,re
src="".join(open(f,encoding='utf-8').read() for f in glob.glob('extra_topics*.py')+['build_data.py'])
for q in sys.argv[1:]:
    ex = q in src
    kw=[w for w in re.findall(r"[A-Za-z']+",q) if len(w)>4 and w.lower() not in ('something','would','start','starts','letter','famous','first')]
    near=set()
    for w in kw[:3]:
        for m in re.finditer(r"Name an? [^'\"\n]*"+re.escape(w)+r"[^'\"\n]*",src): near.add(m.group(0)[:70])
    print(('EXISTS ' if ex else 'new    ')+q[:60], '|', ' ~ '.join(sorted(near)[:3]))
