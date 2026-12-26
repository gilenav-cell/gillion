# Adds answers to an existing Rare list in place. Usage: edit SPEC, run once, then rebuild.
# SPEC[ds] = [(anchor display name, [new lines 'Name|alias'])]: the new lines go right after the anchor line (so they score like it).
import glob, re, sys, json
def norm(s):
    import unicodedata
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower().replace('&', ' and ')
    s = re.sub(r"['’‘`.]", '', s); s = re.sub(r'[^a-z0-9]+', ' ', s).strip(); s = re.sub(r'^the ', '', s)
    return re.sub(r'\s+', ' ', s).strip()
def apply(spec):
    files = {f: open(f).read() for f in glob.glob('extra_topics*.py') + ['build_data.py']}
    added = {}
    for ds, groups in spec.items():
        hit = [(f, m) for f, t in files.items() for m in re.finditer(r"simple\('" + re.escape(ds) + r"', \"\"\"\n(.*?)\n\"\"\"", t, re.S)]
        assert len(hit) == 1, (ds, len(hit))
        f, m = hit[0]; lines = m.group(1).split('\n')
        keys = {norm(k) for l in lines for k in l.split('|')}
        n = 0
        for anchor, new in groups:
            at = [i for i, l in enumerate(lines) if l.split('|')[0] == anchor]
            assert len(at) == 1, (ds, 'anchor', anchor)
            keep = []
            for l in new:
                ks = [norm(k) for k in l.split('|')]
                if ks[0] in keys: print('  skip (already there):', ds, l); continue
                parts = [k for k in l.split('|') if norm(k) not in keys or norm(k) == ks[0]]
                keys.update(norm(k) for k in parts); keep.append('|'.join(parts))
            lines[at[0] + 1:at[0] + 1] = keep; n += len(keep)
        files[f] = files[f][:m.start(1)] + '\n'.join(lines) + files[f][m.end(1):]
        added[ds] = n
    for f, t in files.items():
        if t != open(f).read(): open(f, 'w').write(t)
    print('added', json.dumps(added))
if __name__ == '__main__':
    exec(open(sys.argv[1]).read()); apply(SPEC)
