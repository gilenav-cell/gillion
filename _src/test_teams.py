import json, subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8767']); time.sleep(1.2)
errs = []
PICK = """([q, how]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); const a = how === 'best' ? s[0] : how === 'worst' ? s[s.length - 1] : s[Math.floor(s.length / 2)]; if (p.m === 'r') { const e = D.ds[p.ds] ? D.ds[p.ds][a[0]] : null; return { t: e ? e.d : String(a[0]), p: a[1] }; } return { t: String(a[0]), p: a[1] }; }"""
WAITQ = "([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden"
def page(b, hash_=''):
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    pg = ctx.new_page(); pg.add_init_script("window.GILLION_FAST = true; window.GILLION_BROKERS = ['ws://127.0.0.1:8767'];")
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)))
    pg.goto(URL + hash_); return pg
def play(pg):
    pg.click('#start')
    for qi in range(8):
        pg.wait_for_function(WAITQ, arg=[qi + 1])
        pg.fill('#answer', pg.evaluate(ANS, pg.inner_text('#prompt'))); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1])
    pg.wait_for_function("document.body.dataset.screen === 'results'"); return int(pg.inner_text('#res-total'))
def teams(pg):
    return pg.eval_on_selector_all('#board-teams li', "els => els.map(e => [e.dataset.team, e.querySelector('.pos').textContent, e.querySelector('b').firstChild.textContent, e.querySelector('.pts').textContent, e.querySelector('.nm small').textContent])")
def pick(pg, t):
    if pg.is_hidden('#teampick'): pg.click('#room-teams')
    pg.click(f'#tp-grid button[data-team="{t}"]')
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    src = open('/home/claude/gillion/test_room.py').read()
    ANS = None
    A = page(b); A.click('#quick-new'); A.fill('#join-name', 'Gil'); A.click('#join-new')
    A.wait_for_function("!document.getElementById('roombar').hidden"); code = A.inner_text('#room-code')
    assert A.is_visible('#room-teams') and A.is_hidden('#teampick') and 'tap to pick' in A.inner_text('#room-teams')
    P = [A]
    for nm in ['Ciana', 'Dana', 'Eli', 'Fay']:
        pg = page(b, '#room-' + code); pg.fill('#join-name', nm); pg.click('#join-go'); pg.wait_for_function("!document.getElementById('roombar').hidden"); P.append(pg)
    for pg in P: pg.wait_for_function("document.getElementById('room-meta').textContent.includes('5 players')")
    # Gil+Ciana red, Dana+Eli blue, Fay no team
    pick(A, 1); pick(P[1], 1); pick(P[2], 2); pick(P[3], 3); pick(P[3], 2)      # Eli switches green -> blue before the round
    A.wait_for_function("document.querySelector('#tp-grid button[data-team=\"2\"] small').textContent === 'Dana, Eli'")
    assert A.inner_text('#tp-grid button[data-team="1"] small') == 'Ciana, Gil' and A.inner_text('#tp-grid button[data-team="3"] small') == 'Nobody yet'
    assert A.get_attribute('#tp-grid button[data-team="1"]', 'aria-pressed') == 'true' and A.inner_text('#room-teams').startswith('Team Red')
    A.screenshot(path='shot_teams_home.png')
    # answers: a mix so teams differ
    ANS = """(q) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); if (p.m !== 'r') return String(p.a && p.a[0] ? p.a[0][0] : 1); const s = p.a.slice().sort((a, b) => b[1] - a[1]); const a = s[Math.floor(s.length * window.__lvl)]; const e = D.ds[p.ds][a[0]]; return e.d; }"""
    lv = [0.0, 0.9, 0.5, 0.5, 0.2]
    for pg, l in zip(P, lv): pg.evaluate(f"window.__lvl = {l}")
    sc = [play(P[0])]
    t = teams(A); assert len(t) == 2 and t[0][0] == '1' and t[0][1] == '1' and t[0][2] == str(sc[0]) and 'Ciana (playing)' in t[0][4] and 'needs two teams' in A.inner_text('#teams-note'), t
    sc.append(play(P[1])); sc.append(play(P[2]))
    A.wait_for_function("document.getElementById('teams-note').textContent.includes('1 still playing')")
    sc.append(play(P[3])); sc.append(play(P[4]))
    rnd = lambda x: int(x + 0.5)
    red, blue = sc[0] + sc[1], sc[2] + sc[3]; assert red != blue, (red, blue)
    w = '1' if red > blue else '2'
    for pg in P:
        pg.wait_for_function("document.querySelectorAll('#board-teams li').length === 2 && !document.getElementById('teams-note').textContent.includes('playing')")
        t = teams(pg); d = {r[0]: r for r in t}
        assert not pg.query_selector('#board-teams b small') and d['1'][2] == str(red) and d['2'][2] == str(blue) and t[0][0] == w and t[0][1] == '+1' and t[0][3].startswith('1 point ') and t[1][3].startswith('0 points'), (t, sc)
        assert 'takes the point' in pg.inner_text('#teams-note')
        assert len(pg.query_selector_all('#board-round li')) == 5
    A.screenshot(path='shot_teams_results.png', full_page=True)
    r1 = (red, blue, w)
    # round 2: Ciana switches to Blue first; round 1 must not change
    for pg in P: pg.click('#next-round'); pg.wait_for_function("document.body.dataset.screen === 'home'")
    pick(P[1], 2)
    for pg, l in zip(P, [0.5, 0.0, 0.0, 0.3, 0.5]): pg.evaluate(f"window.__lvl = {l}")
    s2 = [play(pg) for pg in P]
    red2, blue2 = s2[0], rnd((s2[1] + s2[2] + s2[3]) / 3); assert blue2 > red2
    exp = {'1': (1 if w == '1' else 0), '2': (1 if w == '2' else 0) + 1}
    for pg in P:
        pg.wait_for_function("!document.getElementById('teams-note').textContent.includes('playing') && document.querySelector('#board-teams li') && document.querySelector('#board-teams li').dataset.team === '2' && document.querySelector('#board-teams li .pos').textContent === '+1'")
        d = {r[0]: r for r in teams(pg)}
        assert len(pg.query_selector_all('#board-teams b small')) == 2 and d['1'][2] == str(red2) and d['2'][2] == str(blue2) and d['1'][3].startswith(f"{exp['1']} point") and d['2'][3].startswith(f"{exp['2']} point"), (teams(pg), exp)
    # reload a phone: team and tally survive
    P[2].reload(); P[2].wait_for_function("!document.getElementById('roombar').hidden && document.getElementById('room-teams').textContent.includes('Blue " + str(exp['2']) + "')")
    assert P[2].inner_text('#room-teams').startswith('Team Blue')
    # leaving a team
    P[4].click('#next-round'); P[4].wait_for_function("document.body.dataset.screen === 'home'"); P[4].screenshot(path='shot_teams_home2.png')
    pick(P[4], 4); A.wait_for_function("document.getElementById('room-teams').textContent.length > 0"); P[4].click('#tp-none')
    P[4].wait_for_function("document.getElementById('room-teams').textContent.startsWith('Teams')")
    # a room with nobody on a team shows no team board
    Z = page(b); Z.click('#quick-new'); Z.fill('#join-name', 'Zed'); Z.click('#join-new'); Z.wait_for_function("!document.getElementById('roombar').hidden")
    Z.evaluate("window.__lvl = 0.5"); play(Z); assert Z.is_hidden('#teams-live') and Z.is_visible('#board-round')
    print('teams tests OK; errors:', errs, 'r1', r1, 'r2', (red2, blue2))
finally:
    relay.terminate()
