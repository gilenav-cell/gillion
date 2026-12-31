# Build a deepen spec for Daily-only (d_) lists by carrying over answers that already exist in deepened regular lists.
# usage: python3 xfer.py out.py   (rules below)
import json, subprocess, sys, re, unicodedata
D = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('./data.js');const D=window.GILLION_DATA;const acc={};for(const p of D.prompts){if(p.m==='r'&&!acc[p.ds])acc[p.ds]=p.a.length}console.log(JSON.stringify({ds:D.ds,acc}))"], text=True, cwd='.'))
ds, acc = D['ds'], D['acc']
FROZEN = set('oscaractor salad sleuth wrestlemove warmovie milbase casino instr fabric telecom'.split())
def plain(s): return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
def ok(name): return name in ds and name in acc
def accepted(name): return ds[name][:acc[name]]
COPY = {'d_hockey': ['nhlplayer'], 'd_influencers': ['influencer'], 'd_womenathletes': ['womenathlete'], 'd_reptiles': ['reptile'], 'd_sitdown': ['sitdown'],
        'd_cookout': ['cookout'], 'd_coaches': ['coach'], 'd_breakfast': ['breakfast'], 'd_kidsbooks': ['kidsbook'], 'd_softdrinks': ['soda'], 'd_before1900': ['founders']}
PEOPLE = 'popstar rnbsinger director author tvhost model scientist fighter golfer racer wrestler painter qb nbaplayer nhlplayer olympian coach guitarist mlbplayer nflplayer soccer worldleader influencer childstar rapper countrysinger womenathlete tennis tvchef anchor explorer announcer comedian founders'.split()
FIRST = {'d_chrises': ['chris', 'christopher'], 'd_michaels': ['michael', 'mike'], 'd_toms': ['tom', 'tommy', 'thomas']}
FOODS = 'cheese pasta veg spice fruit sandwich bread soup cookie pie cake pastry dessert seafood sushi chinese indian southern mideast seasian french mexfood cocktail wine liquor tea coffee beefcut delimeat italian appetizer potato icecream breakfast condiment pizzatop burgertop thanksgiving'.split()
ANIMALS = 'bird reptile insect zoo sea'.split()
LETTER = {'d_pfoods': ('p', FOODS), 'd_mfoods': ('m', FOODS), 'd_sfoods': ('s', FOODS), 'd_tfoods': ('t', FOODS), 'd_bfoods': ('b', FOODS), 'd_cfoods': ('c', FOODS),
          'd_canimals': ('c', ANIMALS), 'd_banimals': ('b', ANIMALS), 'd_sanimals': ('s', ANIMALS)}
BADWORD = re.compile(r'porn|\bsex|\bshit|fuck|\bass\b|bitch|damn|\(|"')
spec = {}
def take(target, cands):
    have = {k for e in ds[target] for k in e['k']} | {plain(e['d']) for e in ds[target]}
    out = []
    for e in cands:
        if BADWORD.search(e['d'].lower()): continue
        if any(k in have for k in e['k']) or plain(e['d']) in have: continue
        have.update(e['k']); have.add(plain(e['d']))
        al = [k for k in e['k'] if k != plain(e['d']) and '|' not in k and ';' not in k]
        out.append('|'.join([e['d']] + al))
    if out: spec[target] = out
for t, srcs in COPY.items():
    take(t, [e for s in srcs if ok(s) and s not in FROZEN for e in accepted(s)])
for t, firsts in FIRST.items():
    take(t, [e for s in PEOPLE if ok(s) for e in accepted(s) if plain(e['d']).split(' ')[0] in firsts and len(e['d'].split()) >= 2 and ' and ' not in e['d'] and '&' not in e['d']])
for t, (L, srcs) in LETTER.items():
    def first(d):
        d = plain(d); d = re.sub(r'^(the|a|an) ', '', d); return d[:1]
    take(t, [e for s in srcs if ok(s) and s not in FROZEN for e in accepted(s) if first(e['d']) == L])
A = json.load(open('anchors.json'))
open(sys.argv[1], 'w').write('SPEC = ' + json.dumps({t: [[A[t], l]] for t, l in spec.items()}, ensure_ascii=False, indent=0) + '\n')
print({t: len(l) for t, l in spec.items()}, sum(len(l) for l in spec.values()))
