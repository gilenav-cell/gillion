# usage: python3 alias_fix.py fixes.py   with FIX = {ds: {display: ['+alias to add', '-alias to remove', '!' (drop the whole line)]}}
import glob, re, sys
from deepen import norm
def apply(fix):
    files = {f: open(f).read() for f in glob.glob('extra_topics*.py') + ['build_data.py']}
    for ds, edits in fix.items():
        hit = [(f, m, '\n') for f, t in files.items() for m in re.finditer(r"simple\('" + re.escape(ds) + r"', \"\"\"\n(.*?)\n\"\"\"", t, re.S)]
        if not hit: hit = [(f, m, '\\n') for f, t in files.items() for m in re.finditer(r"simple\('" + re.escape(ds) + r"', \"((?:[^\"\\]|\\.)*)\"", t)]
        assert len(hit) == 1, (ds, len(hit))
        f, m, sep = hit[0]; lines = m.group(1).split(sep); out = []; seen = set()
        for l in lines:
            parts = l.split('|'); d = parts[0]
            if d in edits:
                seen.add(d); ops = edits[d]
                if '!' in ops: continue
                for op in ops:
                    if op[0] == '+' and norm(op[1:]) not in [norm(p) for p in parts]: parts.append(op[1:])
                    if op[0] == '-': parts = [parts[0]] + [p for p in parts[1:] if norm(p) != norm(op[1:])]
                l = '|'.join(parts)
            out.append(l)
        assert seen == set(edits), (ds, set(edits) - seen)
        files[f] = files[f][:m.start(1)] + sep.join(out) + files[f][m.end(1):]
    for f, t in files.items():
        if t != open(f).read(): open(f, 'w').write(t)
    print('alias fixes applied to', len(fix), 'lists')
if __name__ == '__main__':
    exec(open(sys.argv[1]).read()); apply(FIX)
