import json, subprocess, sys, re, unicodedata
D = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('./data.js');const D=window.GILLION_DATA;const acc={};for(const p of D.prompts){if(p.m==='r'&&!acc[p.ds])acc[p.ds]=p.a.length}console.log(JSON.stringify({ds:D.ds,acc}))"], text=True))
ds, acc = D['ds'], D['acc']
def plain(s): return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
def A(names): return [e for s in names if s in ds and s in acc for e in ds[s][:acc[s]]]
MOV = 'eightiesmovie ninetiesmovie actionmovie romcom scarymovie superheromovie sportsmovie comedy animated xmasmovie spacemovie hsmovie truestory pixar disney bestpic sandler leobrad ferrellcarrey bondfilm'.split()
SONG = 'karaoke xmassong disneysong beatles swiftsong mjbeyonce kidsong'.split()
CITY = 'vacity texas florida california'.split()
spec = {}
def take(target, cs):
    have = {k for e in ds[target] for k in e['k']} | {plain(e['d']) for e in ds[target]}
    out = []
    for e in cs:
        if '(' in e['d'] or '"' in e['d'] or '|' in e['d']: continue
        if any(k in have for k in e['k']) or plain(e['d']) in have: continue
        have.update(e['k']); have.add(plain(e['d']))
        out.append('|'.join([e['d']] + [k for k in e['k'] if k != plain(e['d'])]))
    if out: spec[target] = out
def words(e): return re.findall(r"[a-z0-9']+", plain(e['d']))
take('d_oneword', [e for e in A(MOV) if re.fullmatch(r"[A-Za-zÀ-ÿ0-9'!.\-]+", e['d']) and not re.search(r'\d$', e['d'])])
take('d_sequels', [e for e in A(MOV) if re.search(r"\S.* (2|3|4|5|II|III|IV|Part (II|2|III|3|Two|Three))(:| -|$)", e['d']) and not re.search(r'Fantastic 4|Leonard Part', e['d'])])
take('d_cartoons', A(['adultcartoon']))
take('d_eurocities', A(['italy', 'capital']))
take('d_noneuro', A(['asia', 'africa']))
take('d_twotoms', A(['hanks']))
take('d_scities', [e for e in A(CITY) if plain(e['d']).startswith('s')])
take('d_twowordcities', [e for e in A(CITY) if len(e['d'].split()) >= 2])
def dyn(target, vocab):
    tw = [set(words(e)) for e in ds[target][:acc[target]]]
    return {w for w in vocab if sum(w in s for s in tw) >= 2}
COL = dyn('d_colorsongs', 'red blue green yellow black white purple pink orange brown gold golden silver gray grey blues'.split())
NUM = dyn('d_numbersongs', 'one two three four five six seven eight nine ten eleven twelve hundred thousand million zero first second third'.split())
take('d_colorsongs', [e for e in A(SONG) if set(words(e)) & COL])
take('d_numbersongs', [e for e in A(SONG) if (set(words(e)) & NUM) or re.search(r'\d', e['d'])])
PL = set("""america american usa alabama alaska arizona arkansas california carolina colorado dakota delaware florida georgia hawaii idaho illinois indiana iowa kansas kentucky louisiana maine maryland massachusetts michigan minnesota mississippi missouri montana nebraska nevada jersey mexico ohio oklahoma oregon pennsylvania tennessee texas utah vermont virginia wyoming
chicago memphis nashville vegas angeles francisco orleans boston detroit philadelphia miami atlanta houston dallas amarillo tulsa phoenix albuquerque galveston wichita london paris tokyo berlin rome havana kokomo africa china japan india france england ireland scotland spain italy brazil argentina jamaica russia moscow hollywood brooklyn manhattan harlem broadway alabama georgia kentucky laredo abilene luckenbach saginaw kalamazoo baltimore birmingham jackson""".split())
take('d_placesongs', [e for e in A(SONG) if set(words(e)) & PL])
FN = set("""roxanne jolene caroline billie jean eileen delilah layla angie amanda rosanna gloria jenny sara sarah mandy michelle maggie peggy sue barbara ann rhonda lola lucy sally mary jane julia martha rita prudence eleanor penny betty dorothea marjorie carolina cecilia donna diana sherry sharona valerie mona lisa allison alison iris stacy jessie jessica rosalita candy wendy carrie brandy beth emily georgia stephanie tracy veronica kim amy annie susie suzie susan clementine linda laura nikita elvira lucille ruby irene elizabeth sheila cathy kathy judy debbie windy cindy nancy charlotte anna stella sophie maria marie louise diane josie jamie michele ophelia rosie lily ronnie angelina tina dolly beverly betsy abigail""".split()) - {'jean', 'ann', 'candy', 'georgia', 'penny', 'ruby', 'carolina', 'iris', 'jamie', 'ronnie', 'kim', 'lily', 'sue', 'jane', 'mona'}
take('d_namesongs', [e for e in A(SONG) if set(words(e)) & FN])
AN = json.load(open('anchors.json'))
open(sys.argv[1], 'w').write('SPEC = ' + json.dumps({t: [[AN[t], l]] for t, l in spec.items()}, ensure_ascii=False, indent=0) + '\n')
print(sorted(COL), sorted(NUM))
for t, l in spec.items(): print(t, len(l), '|| '.join(x.split('|')[0] for x in l)[:1500])
