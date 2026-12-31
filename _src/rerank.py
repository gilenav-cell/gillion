"""Re-rank answers that deepening appended at the end of a list (position = rarity).
A: hand batches - merge new answers into the list following the batch's own most-famous-first order (running-max anchor).
V: a new answer that is just a longer form of a well-known answer ('Super Smash Bros. Melee' vs 'Super Smash Bros.') moves up to a third of the way from that answer to the end.
B: carried answers (xfer*.py) take the same fraction of the Daily list as they hold in their parent list.
Only ever moves a NEW answer (not in the build-158 list) EARLIER. Never adds/removes lines. usage: python3 rerank.py [--write]"""
import glob, re, io, contextlib, json, subprocess, sys, unicodedata
WRITE = '--write' in sys.argv
FROZEN = set('oscaractor salad sleuth wrestlemove warmovie milbase casino instr fabric telecom celebheight cooktime rings lifespan timeofday vehlen oscarwins volts deep screensize'.split())
XFER = {'deepen_94.py', 'deepen_95.py', 'deepen_97.py'}
NOCARRY_RANK = {'d_eurocities', 'd_before1900'}
def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.replace('&', ' and '))).strip()
def dump(path):
    return json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');const D=window.GILLION_DATA;const acc={};for(const p of D.prompts){if(p.m==='r'&&!acc[p.ds])acc[p.ds]=p.a.length}console.log(JSON.stringify({ds:D.ds,acc}))" % path], text=True))
BASE = dump('/tmp/data.b158.js'); CUR = dump('./data.js')
base = {d: {norm(e['d']) for e in l} for d, l in BASE['ds'].items()}
# source blocks
files = {f: open(f).read().split('\n') for f in glob.glob('extra_topics*.py') + ['build_data.py']}
where = {}
for f, L in files.items():
    for i, l in enumerate(L):
        m = re.search(r"(?:simple\('([A-Za-z0-9_]+)', \"\"\"|_rare_turn\(.*, '([A-Za-z0-9_]+)', \"\"\")\s*$", l)
        if m:
            d = m.group(1) or m.group(2); i1 = next(j for j in range(i + 1, len(L)) if L[j].startswith('"""'))
            where.setdefault(d, (f, i, i1))
def block(d):
    f, i0, i1 = where[d]; return [l for l in files[f][i0 + 1:i1] if l.strip()]
specs = []
for f in sorted(glob.glob('deepen_*.py'), key=lambda x: (int(re.findall(r'\d+', x)[0]), x)):
    g = {}
    with contextlib.redirect_stdout(io.StringIO()): exec(open(f).read(), g)
    specs.append((f, g['SPEC']))
touched = {}
for f, S in specs:
    for d in S:
        if d in where and d not in FROZEN: touched.setdefault(d, []).append((f, [x for a, l in S[d] for x in l]))
stats = {'A': 0, 'V': 0, 'B': 0}; out = {}
for d, batches in touched.items():
    lines = block(d); n0 = len(lines)
    isnew = lambda l: norm(l.split('|')[0]) not in base.get(d, set())
    def idx_of(key):
        for i, l in enumerate(lines):
            if norm(l.split('|')[0]) == key: return i, True
        for i, l in enumerate(lines):
            if key in [norm(x) for x in l.split('|')]: return i, False
        return None, False
    fixed = set()
    # A
    for f, items in batches:
        if f in XFER: continue
        runmax = -1
        ks = [norm(it.split('|')[0]) for it in items]
        old = [1 if (k in base.get(d, set())) else 0 for k in ks]
        for j, it in enumerate(items):
            k = ks[j]
            if not k: continue
            i, exact = idx_of(k)
            if i is None: continue
            l = lines[i]
            win = old[max(0, j - 8):j] + old[j + 1:j + 9]
            dense = len(win) >= 6 and sum(win) / len(win) >= 0.5
            if exact and isnew(l) and l not in fixed:
                if dense and runmax >= 0 and i > runmax + 1:
                    lines.pop(i); lines.insert(runmax + 1, l); stats['A'] += 1; i = runmax + 1
                fixed.add(l)
                if runmax >= 0: runmax = max(runmax, i)
            else:
                runmax = max(runmax, i)
    # B
    carried = [(f, items) for f, items in batches if f in XFER]
    if carried and d not in NOCARRY_RANK:
        pfrac = {}
        for pd, pl in BASE['ds'].items():
            if pd.startswith('d_') or pd not in BASE['acc']: continue
            n = BASE['acc'][pd]
            for i, e in enumerate(pl[:n]):
                k = norm(e['d']); fr = (i + 0.5) / n
                if k not in pfrac or fr < pfrac[k]: pfrac[k] = fr
        cset = {norm(it.split('|')[0]) for f, items in carried for it in items}
        car = [l for l in lines if norm(l.split('|')[0]) in cset and isnew(l) and norm(l.split('|')[0]) in pfrac]
        if car:
            rest = [l for l in lines if l not in set(car)]; n = len(rest)
            slots = {}
            for l in car: slots.setdefault(min(n, int(pfrac[norm(l.split('|')[0])] * n) + 1), []).append(l)
            new = []
            for i in range(n + 1):
                for l in sorted(slots.get(i, []), key=lambda l: pfrac[norm(l.split('|')[0])]): new.append(l)
                if i < n: new.append(rest[i])
            stats['B'] += sum(1 for l in car if new.index(l) < lines.index(l)); lines = new
    # V
    n = len(lines); disp = [norm(l.split('|')[0]) for l in lines]
    common = [(i, k) for i, k in enumerate(disp) if i < n * 0.22 and len(k) >= 5]
    moves = []
    for i, l in enumerate(lines):
        if not isnew(l) or i < n * 0.45: continue
        k = disp[i]; par = [ci for ci, ck in common if k != ck and k.startswith(ck + ' ')]
        if par:
            tgt = int(min(par) + (n - min(par)) * 0.33)
            if tgt < i: moves.append((l, tgt))
    for l, tgt in sorted(moves, key=lambda x: x[1]):
        lines.remove(l); lines.insert(min(tgt, len(lines)), l); stats['V'] += 1
    assert len(lines) == n0 and sorted(lines) == sorted(block(d)), d
    if lines != block(d): out[d] = lines
print(stats, 'lists changed', len(out), 'of', len(touched))
if WRITE:
    for d, lines in out.items():
        f, i0, i1 = where[d]
    # write per file, last block first so indices stay valid
    for f in files:
        ch = sorted([(where[d][1], where[d][2], d) for d in out if where[d][0] == f], reverse=True)
        for i0, i1, d in ch: files[f][i0 + 1:i1] = out[d]
        if ch: open(f, 'w').write('\n'.join(files[f]))
    print('written')
