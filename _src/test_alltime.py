# The all-time Daily board: scores add up by name across days and phones, an old day's own records are read, and a phone copies its own old record.
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8771']); time.sleep(1.2)
R = 'ws://127.0.0.1:8771'; errs = []
PICK = """([q, how]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); const a = how === 'best' ? s[0] : how === 'second' ? s[1] : how === 'worst' ? s[s.length - 1] : s[Math.floor(s.length / 2)]; return { t: D.ds[p.ds][a[0]].d, p: a[1] }; }"""
WAITQ = "([n]) => document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/5' && document.getElementById('countdown').hidden"
def ctx(b): return b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
def page(c, day, raw='[3999]'):
    pg = c.new_page()
    pg.add_init_script("window.GILLION_FAST = true; window.GILLION_BROKERS = ['%s']; window.GILLION_DAY = %d; window.GILLION_ATRAW = %s;" % (R, day, raw))
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e))); pg.goto(URL); return pg
def leg(pg, how):
    tot = 0
    for qi in range(1, 6):
        pg.wait_for_function(WAITQ, arg=[qi]); q = pg.inner_text('#prompt'); a = pg.evaluate(PICK, [q, how]); tot += a['p']
        pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'daily' || document.getElementById('q-count').textContent === (n + 1) + '/5'", arg=[qi])
    return tot
def daily(pg, name, how):
    pg.click('#daily-card') if pg.query_selector('#daily-card') else None
    pg.wait_for_function("document.body.dataset.screen === 'daily'")
    pg.fill('#dly-name', name); pg.click('#dly-start'); t = leg(pg, how)
    pg.wait_for_function("document.body.dataset.screen === 'daily' && !document.getElementById('dly-mid').hidden"); pg.click('#dly-next'); t += leg(pg, how)
    pg.wait_for_function("!document.getElementById('dly-done').hidden"); pg.wait_for_function("document.getElementById('dly-place').textContent.indexOf('You are #') === 0"); return t
def alltime(pg):
    return pg.eval_on_selector_all('#dly-all li:not(.gap):not(.empty)', "els => els.map(e => [e.querySelector('.pos').textContent, e.querySelector('.nm').firstChild.textContent, e.querySelector('b').firstChild.textContent.replace(/,/g, ''), e.querySelector('b small').textContent, e.querySelector('.avg').firstChild.textContent.replace(/,/g, ''), e.className.indexOf('me') >= 0])")
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    card = None
    cA = ctx(b); A = page(cA, 4000)
    card = A.evaluate("(() => { const c = document.querySelector('[id^=daily]'); return c ? c.id : null; })()"); print('daily card id:', card)
    A.evaluate("document.getElementById('%s').click()" % card) if card and card != 'daily' else None
    A.wait_for_function("document.body.dataset.screen === 'daily'")
    assert 'Finish a Daily Challenge' in A.inner_text('#dly-all'), A.inner_text('#dly-all')
    a0 = None
    A.fill('#dly-name', 'Gil'); A.click('#dly-start'); a0 = leg(A, 'best')
    A.wait_for_function("!document.getElementById('dly-mid').hidden"); A.click('#dly-next'); a0 += leg(A, 'best')
    A.wait_for_function("!document.getElementById('dly-done').hidden"); A.wait_for_function("document.getElementById('dly-place').textContent.indexOf('You are #') === 0")
    A.wait_for_timeout(500); r = alltime(A); assert r == [['1', 'Gil', str(a0), '1 day', str(a0), True]], r
    idA = A.evaluate("JSON.parse(localStorage.getItem('gillion.room')).id"); A.close()
    # the next day, the same phone, typed in lower case with a stray space
    A = page(cA, 4001); A.evaluate("document.getElementById('%s').click()" % card); A.wait_for_function("document.body.dataset.screen === 'daily'")
    A.wait_for_timeout(600); r = alltime(A); assert r == [['1', 'Gil', str(a0), '1 day', str(a0), True]], r          # yesterday is still there before today is played
    A.fill('#dly-name', ' gil '); A.click('#dly-start'); a1 = leg(A, 'second')
    A.wait_for_function("!document.getElementById('dly-mid').hidden"); A.click('#dly-next'); a1 += leg(A, 'second')
    A.wait_for_function("!document.getElementById('dly-done').hidden"); A.wait_for_function("document.getElementById('dly-place').textContent.indexOf('You are #') === 0")
    A.wait_for_timeout(500); r = alltime(A); assert r == [['1', 'gil', str(a0 + a1), '2 days', str(int((a0 + a1) / 2 + 0.5)), True]], r
    # a second phone: someone else, the same day
    cB = ctx(b); B = page(cB, 4001); B.evaluate("document.getElementById('%s').click()" % card); B.wait_for_function("document.body.dataset.screen === 'daily'")
    B.wait_for_function("document.querySelectorAll('#dly-all li:not(.empty)').length === 1"); r = alltime(B); assert r == [['1', 'gil', str(a0 + a1), '2 days', str(int((a0 + a1) / 2 + 0.5)), False]], r
    B.fill('#dly-name', 'Liz'); B.click('#dly-start'); b1 = leg(B, 'worst')
    B.wait_for_function("!document.getElementById('dly-mid').hidden"); B.click('#dly-next'); b1 += leg(B, 'worst')
    B.wait_for_function("!document.getElementById('dly-done').hidden"); B.wait_for_function("document.getElementById('dly-place').textContent.indexOf('You are #') === 0")
    B.wait_for_timeout(500); r = alltime(B); assert r == [['1', 'gil', str(a0 + a1), '2 days', str(int((a0 + a1) / 2 + 0.5)), False], ['2', 'Liz', str(b1), '1 day', str(b1), True]], r
    A.wait_for_function("document.querySelectorAll('#dly-all li:not(.empty)').length === 2"); r = alltime(A); assert r[1][:5] == ['2', 'Liz', str(b1), '1 day', str(b1)] and r[0][5] and not r[1][5], r
    idB = B.evaluate("JSON.parse(localStorage.getItem('gillion.room')).id")
    # a third phone plays as GIL on day 4002: it lands on the same line, three days deep
    cC = ctx(b); C = page(cC, 4002); C.evaluate("document.getElementById('%s').click()" % card); C.wait_for_function("document.body.dataset.screen === 'daily'")
    C.wait_for_function("document.querySelectorAll('#dly-all li:not(.empty)').length === 2")
    C.fill('#dly-name', 'GIL'); C.click('#dly-start'); c2 = leg(C, 'best')
    C.wait_for_function("!document.getElementById('dly-mid').hidden"); C.click('#dly-next'); c2 += leg(C, 'best')
    C.wait_for_function("!document.getElementById('dly-done').hidden"); C.wait_for_function("document.getElementById('dly-place').textContent.indexOf('You are #') === 0")
    C.wait_for_timeout(500); r = alltime(C); tot = a0 + a1 + c2
    assert r == [['1', 'GIL', str(tot), '3 days', str(int(tot / 3 + 0.5)), True], ['2', 'Liz', str(b1), '1 day', str(b1), False]], r
    C.screenshot(path='shot_alltime.png', full_page=True)
    # records from a day before phones kept a history (3999): a stranger's is counted, and Liz's phone copies its own into its history
    C.evaluate("""([idB]) => new Promise(res => { const c = window.mqtt.connect('%s', { clientId: 'seed' + Math.random() });
      c.on('connect', () => { c.publish('gillion/v1/daily/3999/ZZZZQQQQ', JSON.stringify({ g: 1, id: 'ZZZZQQQQ', n: 'Mo', p: 640, r: 300, c: 340, ts: 5 }), { qos: 1, retain: true });
        c.publish('gillion/v1/daily/3999/' + idB, JSON.stringify({ g: 1, id: idB, n: 'liz', p: 500, r: 200, c: 300, ts: 6 }), { qos: 1, retain: true }, () => { c.end(); res(1); }); }); })""" % R, [idB])
    B.close(); B = page(cB, 4002); B.evaluate("document.getElementById('%s').click()" % card); B.wait_for_function("document.body.dataset.screen === 'daily'")
    B.wait_for_function("document.querySelectorAll('#dly-all li:not(.empty)').length === 3")
    B.wait_for_timeout(600); r = alltime(B)
    assert r == [['1', 'GIL', str(tot), '3 days', str(int(tot / 3 + 0.5)), False], ['2', 'Mo', '640', '1 day', '640', False], ['3', 'Liz', str(b1 + 500), '2 days', str(int((b1 + 500) / 2 + 0.5)), True]] or r[1][1] == 'Liz', r
    hist = B.evaluate("JSON.parse(localStorage.getItem('gillion.alltime.test')).h"); assert hist.get('3999', [0])[0] == 500 and hist.get('4001', [0])[0] == b1, hist
    lz = [x for x in r if x[1] == 'Liz'][0]; assert lz[2] == str(b1 + 500) and lz[3] == '2 days' and lz[5], r
    # a brand-new phone a day later still sees everything, with the old day read from the phones' own histories
    cD = ctx(b); Dp = page(cD, 4003, raw='[]'); Dp.evaluate("document.getElementById('%s').click()" % card); Dp.wait_for_function("document.body.dataset.screen === 'daily'")
    Dp.wait_for_function("document.querySelectorAll('#dly-all li:not(.empty)').length === 2"); Dp.wait_for_timeout(500); r = alltime(Dp)
    assert [x[:4] for x in r] == [['1', 'GIL', str(tot), '3 days'], ['2', 'Liz', str(b1 + 500), '2 days']], r        # Mo never opened the new build and day 3999 is not read here
    print('all-time tests OK', r, 'errors:', errs)
finally:
    relay.terminate()
sys.exit(1 if errs else 0)
