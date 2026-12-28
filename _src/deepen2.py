# Like deepen.py, but also handles lists written as a one-line string ("A\nB\nC") and reports instead of stopping.
import glob, re, sys, json
from deepen import norm
def apply(spec):
    files = {f: open(f).read() for f in glob.glob('extra_topics*.py') + ['build_data.py']}
    added, missing = {}, []
    for ds, groups in spec.items():
        hit = [(f, m, 'block') for f, t in files.items() for m in re.finditer(r"simple\('" + re.escape(ds) + r"', \"\"\"\n(.*?)\n\"\"\"", t, re.S)]
        if not hit:
            hit = [(f, m, 'line') for f, t in files.items() for m in re.finditer(r"simple\('" + re.escape(ds) + r"', \"((?:[^\"\\]|\\.)*)\"", t)]
        badkeys = set()
        if not hit:
            hit = [(f, m, 'block') for f, t in files.items() for m in re.finditer(r"_rare_turn\((?:'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"), [^,\n]+, '" + re.escape(ds) + r"', \"\"\"\n(.*?)\n\"\"\"", t, re.S)]
            if len(hit) == 1:
                f, m, _ = hit[0]; mb = re.compile(r'(?:\.replace\([^\n]*?\))*\s*,\s*\"\"\"\n(.*?)\n?\"\"\"', re.S).match(files[f], m.end())
                assert mb, (ds, 'no turned-down block')
                badkeys = {norm(k) for l in mb.group(1).split('\n') for k in l.split('|')}
        if len(hit) != 1: missing.append((ds, len(hit))); continue
        f, m, kind = hit[0]; sep = '\n' if kind == 'block' else '\\n'
        lines = m.group(1).split(sep)
        keys = {norm(k) for l in lines for k in l.split('|')} | badkeys
        n = 0; merged = []
        for anchor, new in groups:
            at = [i for i, l in enumerate(lines) if l.split('|')[0] == anchor]
            assert len(at) == 1, (ds, 'anchor', anchor)
            keep = []
            for l in new:
                assert '"' not in l or kind == 'block', (ds, l)
                ks = [norm(k) for k in l.split('|')]
                if ks[0] in keys: print('  skip (already there):', ds, l); continue
                # same subject already listed under a shorter name -> add the new names as aliases of that line
                own = [i for i, L in enumerate(lines) if norm(L.split('|')[0]) in ks[1:] and set(norm(L.split('|')[0]).split()) < set(ks[0].split()) and ' and ' not in ' '+ks[0]+' ']
                if len(own) == 1:
                    extra = [k for k in l.split('|') if norm(k) not in keys]
                    if extra:
                        lines[own[0]] += '|' + '|'.join(x.lower() for x in extra); keys.update(norm(k) for k in extra)
                    merged.append(l.split('|')[0]); continue
                parts = [k for k in l.split('|') if norm(k) not in keys or norm(k) == ks[0]]
                keys.update(norm(k) for k in parts); keep.append('|'.join(parts))
            lines[at[0] + 1:at[0] + 1] = keep; n += len(keep)
        files[f] = files[f][:m.start(1)] + sep.join(lines) + files[f][m.end(1):]
        added[ds] = n
        if merged: print('  merged as aliases:', ds, len(merged), '; '.join(merged))
    for f, t in files.items():
        if t != open(f).read(): open(f, 'w').write(t)
    print('added', json.dumps(added), 'total', sum(added.values())); print('MISSING', missing)
if __name__ == '__main__':
    exec(open(sys.argv[1]).read()); apply(SPEC)
