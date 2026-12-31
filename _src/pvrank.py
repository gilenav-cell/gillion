"""Objective Rare scoring: order a list's accepted answers by a measured popularity value.
usage: python3 pvrank.py ds [--kind wiki|word] [--hints a,b,c] [--write] [--show N]
wiki: Nov-2026 English Wikipedia page views (/home/claude/pv/pvindex.pkl). word: wordfreq zipf frequency.
Resolved answers are sorted by value (most viewed = most common = fewest points); answers with no value keep their current slot.
Writes metrics/<ds>.json (answer -> value, source) for traceability."""
import sys, glob, re, json, pickle, unicodedata, os, subprocess
args = sys.argv[1:]; ds = args[0]
def opt(n, d=None): return args[args.index(n) + 1] if n in args else d
WRITE = '--write' in args; SHOW = int(opt('--show', '0'))
def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.replace('&', ' and ').replace('_', ' '))).strip()
Q = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('./data.js');const D=window.GILLION_DATA;const p=D.prompts.find(p=>p.ds===process.argv[1]&&p.m==='r');console.log(JSON.stringify(p?p.q:''))", ds], text=True))
HINTMAP = [(r'video game|nintendo|playstation|xbox', ['video game', 'series', 'franchise']), (r'\bsong|\bhit\b', ['song', 'single']), (r'movie|film|sequel', ['film', 'movie', 'franchise', 'film series']), (r'sitcom|tv |tv$|show|drama|cartoon|animated|series', ['tv series', 'tv programme', 'tv program', 'game show', 'tv show', 'sitcom', 'talk show']),
           (r'\bband|\bgroup', ['band', 'group', 'duo']), (r'actor|actress|funny|comedian|cast member', ['actor', 'actress', 'comedian', 'entertainer']), (r'singer|pop star|rapper|guitarist|musician', ['singer', 'musician', 'rapper', 'entertainer', 'guitarist']),
           (r'pitcher|hitter|baseball', ['baseball', 'pitcher', 'outfielder', 'infielder']), (r'nba|basketball', ['basketball']), (r'running back|wide receiver', ['american football', 'running back', 'wide receiver']), (r'defensive player', ['american football', 'defensive', 'linebacker', 'cornerback', 'safety', 'defensive back', 'defensive end', 'defensive tackle']), (r'nfl|football', ['american football', 'quarterback']),
           (r'hockey', ['ice hockey', 'hockey']), (r'coach|athlete', ['coach', 'football', 'basketball', 'baseball', 'hockey', 'soccer', 'footballer', 'tennis', 'golfer', 'swimmer', 'gymnast', 'athlete', 'boxer']),
           (r'restaurant|chain|brand|store', ['restaurant', 'company', 'brand', 'chain']), (r'car, truck|car model', ['car', 'automobile', 'truck'])]
HJ = json.load(open('pv_hints.json')) if os.path.exists('pv_hints.json') else {}
if opt('--hints'): HJ[ds] = opt('--hints'); json.dump(HJ, open('pv_hints.json', 'w'), indent=0)
hints = HJ[ds].split(',') if ds in HJ else next((h for pat, h in HINTMAP if re.search(pat, Q.lower())), [])
kind = opt('--kind', 'wiki')
def same(tb, kk): return tb == kk or (len(kk) >= 4 and kk in tb) or (len(tb) >= 4 and tb in kk)
DEC = None
_q = Q.lower()
if re.search(r'movie|film', _q):
    m_ = re.search(r'\b(19[2-9]0|20[0-2]0)s\b', _q)
    if m_: DEC = (int(m_.group(1)), int(m_.group(1)) + 9)
    elif re.search(r'before 1980', _q): DEC = (1900, 1979)
PEOPLE = bool(re.search(r'actor|actress|funny|comedian|cast member|singer|pop star|rapper|guitarist|musician|pitcher|hitter|baseball|nba|basketball|nfl|running back|football|hockey|coach|athlete|person|player', Q.lower()))
f, i0, i1, L = None, 0, 0, None
for fn in glob.glob('extra_topics*.py') + ['build_data.py']:
    LL = open(fn).read().split('\n')
    st = [i for i, l in enumerate(LL) if re.search(r"(simple\('%s', \"\"\"|_rare_turn\(.*, '%s', \"\"\")\s*$" % (re.escape(ds), re.escape(ds)), l)]
    if st: f, i0, L = fn, st[0], LL; i1 = next(i for i in range(i0 + 1, len(L)) if L[i].startswith('"""')); break
assert f, 'list not found (one-line list?)'
block = [l for l in L[i0 + 1:i1] if l.strip()]
vals = []
if kind == 'name':
    NM = json.load(open('/home/claude/names/names.json'))
    for l in block:
        n = l.split('|')[0].strip().lower()
        v = NM.get(n) or NM.get(re.sub(r'[^a-z]', '', n))
        vals.append((v, 'SSA top-1000 ranks 1950-2025') if v else ((None, None) if ' is wrong' in l or ' is ' in l.split('|')[0] else (0, 'never in the SSA top 1000, 1950-2025')))
if kind == 'wiki':
    import sqlite3
    DB = sqlite3.connect('/home/claude/pv/pvindex.sqlite')
    AMBIG = []; MULTI = []; SWITCHED = []
    def look(name):
        k = norm(name); out = None
        for kk in ([k] + ([k[4:]] if k.startswith('the ') else ['the ' + k])):
            vs = DB.execute('SELECT paren, v, real FROM idx WHERE k=?', (kk,)).fetchall()
            if not vs: continue
            hinted = [x for x in vs if x[0] and any(h in x[0] for h in hints) and same(norm(re.sub(r'_\(.*\)$', '', x[2])), kk)]
            if not PEOPLE and hints:
                def rp(x):
                    m_ = re.search(r'_\(([^()]*)\)$', x[2]); return m_.group(1).replace('_', ' ').lower() if m_ else ''
                strict = [x for x in vs if rp(x) and norm(re.sub(r'_\([^()]*\)$', '', x[2])) == kk and any(h in rp(x) for h in hints) and not re.search(r'franchise|film series|score|soundtrack|character', rp(x))]
                if DEC and strict:
                    def yr(x):
                        m_ = re.search(r'(1[89]\d\d|20\d\d)', rp(x)); return int(m_.group(1)) if m_ else None
                    ind = [x for x in strict if yr(x) and DEC[0] <= yr(x) <= DEC[1]]
                    strict = ind or [x for x in strict if yr(x) is None]
                    if not strict: hinted = [x for x in vs if '(' not in x[2] and norm(x[2]) == kk]
                prim = [x for x in vs if norm(x[2]) == kk and '(' not in x[2]]
                if strict: hinted = strict
                elif prim: hinted = [x for x in hinted if not re.search(r'franchise|film_series|score|soundtrack|character', x[2])]
            if '--maxname' in args:
                cand = [x for x in vs if (x[0] == '' or norm(re.sub(r'_\([^()]*\)$', '', x[2])) == kk) and 'disambiguation' not in x[2]]
                if cand: return max(cand, key=lambda x: x[1])
            exacts = [x for x in vs if x[0] == ''] or ([x for x in vs if '(' not in x[2] and norm(x[2]) == kk])
            exact = max(exacts, key=lambda x: x[1]) if exacts else None
            pick = max(hinted, key=lambda x: x[1]) if hinted else exact
            if hinted and exact and pick[1] < 500 and exact[1] > 10 * pick[1]: pick = exact
            if hinted:
                riv = sorted({(x[2], x[1]) for x in hinted if x[2] != pick[2] and x[1] >= 0.25 * pick[1]}, key=lambda z: -z[1])
                if riv: MULTI.append('%s: USED %s %d | %s' % (name, pick[2], pick[1], ' ; '.join('%s %d' % z for z in riv[:5])))
            if hinted and exact and exact[2] != pick[2] and exact[1] >= 3 * pick[1]:
                if '--prefer-exact' in args and norm(exact[2]) == kk: SWITCHED.append('%s=%s' % (name, pick[2])); pick = exact
                else: AMBIG.append('%s: HINT %s %d | EXACT %s %d' % (name, pick[2], pick[1], exact[2], exact[1]))
            if pick is None and not hints: pick = max(vs, key=lambda x: x[1])
            if pick: return pick
        return out
    OV = json.load(open('pv_overrides.json')) if os.path.exists('pv_overrides.json') else {}
    if opt('--fix'):
        for part in opt('--fix').split(';'):
            if '=' in part: d_, t_ = part.rsplit('=', 1); OV.setdefault(ds, {})[d_.strip()] = t_.strip().replace(' ', '_')
        json.dump(OV, open('pv_overrides.json', 'w'), ensure_ascii=False, indent=0)
    def byreal(t):
        if t.startswith('#'): n_, _, tt_ = t[1:].partition('|'); return ('', int(n_), tt_)
        r_ = DB.execute('SELECT paren, v, real FROM idx WHERE real=? ORDER BY v DESC LIMIT 1', (t,)).fetchone()
        if r_: return r_
        import subprocess
        o = subprocess.run(['grep', '-m1', '-P', '^' + re.escape(t) + '\t', '/home/claude/pv/enwiki_med.tsv'], capture_output=True, text=True, env={'LC_ALL': 'C.UTF-8', 'PATH': os.environ['PATH']}).stdout
        for ln in o.splitlines():
            tt, vv = ln.rstrip('\n').split('\t')
            if tt == t: return ('', int(vv), t)
        return None
    REGIONS = ['Ontario','Quebec','British Columbia','Alberta','Manitoba','Saskatchewan','Nova Scotia','New Brunswick','Newfoundland and Labrador','Prince Edward Island','Yukon','Northwest Territories','Nunavut',
      'Jalisco','Yucatán','Quintana Roo','Baja California','Baja California Sur','Sonora','Chihuahua','Coahuila','Nuevo León','Tamaulipas','Sinaloa','Durango','Zacatecas','San Luis Potosí','Nayarit','Aguascalientes','Guanajuato','Querétaro','Hidalgo','Michoacán','Colima','Guerrero','Oaxaca','Chiapas','Tabasco','Veracruz','Puebla','Tlaxcala','Morelos','State of Mexico','Campeche']
    USST = ['Alabama','Alaska','Arizona','Arkansas','California','Colorado','Connecticut','Delaware','Florida','Georgia','Hawaii','Idaho','Illinois','Indiana','Iowa','Kansas','Kentucky','Louisiana','Maine','Maryland','Massachusetts','Michigan','Minnesota','Mississippi','Missouri','Montana','Nebraska','Nevada','New Hampshire','New Jersey','New Mexico','New York','North Carolina','North Dakota','Ohio','Oklahoma','Oregon','Pennsylvania','Rhode Island','South Carolina','South Dakota','Tennessee','Texas','Utah','Vermont','Virginia','Washington','West Virginia','Wisconsin','Wyoming']
    if '--usplace' in args: REGIONS = USST
    def place(n):
        best = None
        for r_ in REGIONS:
            for x in DB.execute("SELECT paren, v, real FROM idx WHERE k=? AND paren=''", (norm(n + ' ' + r_),)).fetchall():
                rb = norm(x[2]).replace('saint ', 'st ').replace('mount ', 'mt '); nb = norm(n).replace('saint ', 'st ').replace('mount ', 'mt ')
                if not ('--usplace' in args) or rb.startswith(nb):
                    if best is None or x[1] > best[1]: best = x
        return best
    def affix(n):
        best = None
        for S in opt('--affix').split(','):
            if S.lower() in n.lower(): continue
            for c in (n + ' ' + S, S + ' ' + n):
                for x in DB.execute("SELECT paren, v, real FROM idx WHERE k=?", (norm(c),)).fetchall():
                    if 'disambiguation' in x[2]: continue
                    if norm(re.sub(r'_\([^()]*\)$', '', x[2])) == norm(c) and (best is None or x[1] > best[1]): best = x
        return best
    def college(n):
        best = None
        if re.search(r'university|college|institute|academy|school', n.lower()): cands = [n]
        else: cands = [n + ' University', 'University of ' + n, n + ' College', 'College of ' + n, n + ' Institute of Technology', 'The ' + n + ' University']
        for c in cands:
            for x in DB.execute("SELECT paren, v, real FROM idx WHERE k=? AND paren=''", (norm(c),)).fetchall():
                if re.search(r'niversity|ollege|nstitute|cademy|chool', x[2]) and (best is None or x[1] > best[1]): best = x
        return best
    for l in block:
        parts = [p.strip() for p in l.split('|')]
        if parts[0] in OV.get(ds, {}):
            r = byreal(OV[ds][parts[0]]); vals.append((r[1], r[2]) if r else (None, None)); continue
        r = (college(parts[0]) if 'university' in hints else None) or (place(parts[0]) if ('--place' in args or '--usplace' in args) else None) or look(parts[0])
        if opt('--affix'):
            ra = affix(parts[0])
            if ra and (r is None or ra[1] > r[1]): r = ra
        if r and '--share' in args:
            ta = set(w for w in norm(parts[0]).split() if len(w) >= 3); tr = set(norm(r[2]).split())
            if ta and not (ta & tr): r = None
        if r is None:
            for a in parts[1:]:
                if len(a) >= 6: r = look(a)
                if r: break
        vals.append((r[1], r[2]) if r else (None, None))
if kind == 'word':
    from wordfreq import zipf_frequency
    for l in block:
        d = l.split('|')[0].strip(); d = re.sub(r'\(.*?\)', '', d).strip()
        cands = [d] + [p.strip() for p in l.split('|')[1:] if p.strip()]
        v = max(zipf_frequency(c, 'en') for c in cands[:4])
        vals.append((round(v, 2) if v > 0 else None, 'wordfreq'))
res = [i for i, v in enumerate(vals) if v[0] is not None]
order = sorted(res, key=lambda i: -vals[i][0])
if '--blend' in args:
    # answers added after build 248 have no hand position: they are the less obvious ones by construction, so they get 0.8 (or their measured rank if rarer)
    # half measured rank, half the hand-ranked position from build 248 (keeps category relevance: a superstar who barely fits the category is not scored as the most common answer)
    base = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/tmp/data.b248.js');console.log(JSON.stringify(window.GILLION_DATA.ds[process.argv[1]].map(e=>e.d)))", ds], text=True))
    bpos = {d_: i_ / max(1, len(base) - 1) for i_, d_ in enumerate(base)}
    vrank = {i: r_ / max(1, len(order) - 1) for r_, i in enumerate(order)}
    order = sorted(res, key=lambda i: (0.5 * vrank[i] + 0.5 * bpos.get(block[i].split('|')[0].strip(), max(vrank[i], 0.8)), vrank[i]))
new = list(block); it = iter(order)
for slot in res: new[slot] = block[next(it)]
newvals = {block[i]: vals[i] for i in range(len(block))}
print(ds, '|', Q, '| kind', kind, '| hints', hints, '| resolved', len(res), 'of', len(block))
unres = [block[i].split('|')[0] for i in range(len(block)) if vals[i][0] is None]
print('UNRESOLVED:', '; '.join(unres[:60]))
if SHOW:
    n = len(new)
    for a, b in [(0, SHOW), (n // 2 - SHOW // 2, n // 2 + SHOW // 2), (n - SHOW, n)]:
        print('--', a, ':', '; '.join('%s=%s%s' % (new[i].split('|')[0], newvals[new[i]][0], ('<'+str(newvals[new[i]][1])+'>') if '--src' in args else '') for i in range(max(0, a), min(n, b))))
if WRITE:
    assert sorted(new) == sorted(block)
    L[i0 + 1:i1] = new; open(f, 'w').write('\n'.join(L))
    os.makedirs('metrics', exist_ok=True)
    json.dump({'question': Q, 'metric': ('Half: rank by English Wikipedia page views per month (median of May, Aug and Nov 2026). Half: hand-ranked position for how well the answer fits the category.' if '--blend' in args else 'English Wikipedia page views per month (median of May, Aug and Nov 2026)') if kind == 'wiki' else ('US Social Security baby-name rank points: for each year 1950-2025 a name in the top 1000 earns 1001 minus its rank; boys and girls counted separately, higher of the two used' if kind == 'name' else 'wordfreq zipf frequency (English)'), 'answers': [{'answer': l.split('|')[0], 'value': newvals[l][0], 'source': newvals[l][1]} for l in new]}, open('metrics/%s.json' % ds, 'w'), ensure_ascii=False, indent=0)
    print('written')
if kind == 'wiki' and AMBIG: print('AMBIG (hinted page used; use --fix to switch):\n  ' + '\n  '.join(AMBIG))

if kind == 'wiki' and MULTI: print('MULTI (several pages fit the hint):\n  ' + '\n  '.join(MULTI))

if kind == 'wiki' and SWITCHED: print('SWITCHED to bare page (paste into --fix to put back): ' + ';'.join(SWITCHED))
