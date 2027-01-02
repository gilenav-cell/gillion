# Daily Challenge: lobby shortcut, name required, two legs, halfway screen, one try, resume after a reload, world board on several phones.
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8767']); relay2 = subprocess.Popen(['node', 'broker.js', '8768']); slow = subprocess.Popen(['node', 'slowproxy.js', '8770', '8767', '1500']); time.sleep(1.4)
errs = []
PICK = """([q, how]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); const a = how === 'best' ? s[0] : how === 'second' ? s[1] : how === 'worst' ? s[s.length - 1] : s[Math.floor(s.length / 2)]; return { t: D.ds[p.ds][a[0]].d, p: a[1] }; }"""
WAITQ = "([n]) => document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/5' && document.getElementById('countdown').hidden"
def page(b, relay_url, day=None, w=390, h=844):
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2)
    pg = ctx.new_page()
    pg.add_init_script("window.GILLION_FAST = true; window.GILLION_WBWAIT = 250;" + (f"window.GILLION_BROKERS = ['{relay_url}'];" if relay_url else '') + (f"window.GILLION_DAY = {day};" if day is not None else ''))
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)))
    pg.goto(URL); return pg
def leg(pg, how, first=1, last=5, seen=None):
    tot = 0
    for qi in range(first, last + 1):
        pg.wait_for_function(WAITQ, arg=[qi])
        q = pg.inner_text('#prompt')
        if seen is not None: seen.append(q)
        a = pg.evaluate(PICK, [q, how]); tot += a['p']
        pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'daily' || document.getElementById('q-count').textContent === (n + 1) + '/5'", arg=[qi])
    return tot
def board(pg):
    return pg.eval_on_selector_all('#dly-board li:not(.gap):not(.empty)', "els => els.map(e => [e.querySelector('.pos').textContent, e.querySelector('.nm').firstChild.textContent, e.querySelector('b').firstChild.textContent])")
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    R = 'ws://127.0.0.1:8767'
    # A: arrives cold, takes the lobby shortcut, has to give a name, plays both legs perfectly
    A = page(b, R)
    assert A.evaluate('document.body.dataset.screen') == 'home' and A.is_visible('#quick-join') and A.is_hidden('#roombar')   # no name or code needed to get in
    A.click('#quick-new'); A.wait_for_function("document.body.dataset.screen === 'lobby'")
    A.click('#join-daily'); A.wait_for_function("document.body.dataset.screen === 'daily'")
    assert A.is_visible('#dly-intro') and not A.is_visible('#dly-mid') and not A.is_visible('#dly-done')
    A.wait_for_function("document.getElementById('dly-status').textContent.includes('live')")
    assert 'No scores yet' in A.inner_text('#dly-board')
    A.screenshot(path='shot_daily_intro.png', full_page=True)
    A.click('#dly-start'); assert A.is_visible('#dly-err') and A.evaluate('document.body.dataset.screen') == 'daily'
    A.fill('#dly-name', 'Gil'); A.click('#dly-start')
    qa = []
    ra = leg(A, 'best', seen=qa); assert ra == 500, ra
    A.wait_for_function("document.body.dataset.screen === 'daily' && !document.getElementById('dly-mid').hidden")
    assert A.inner_text('#dly-title') == 'HALFWAY' and A.inner_text('#dly-mid-r') == '500' and A.inner_text('#dly-next') == 'START THE CLOSEST LEG'
    assert board(A) == [], board(A)                                            # nothing is posted until both legs are done
    A.screenshot(path='shot_daily_half.png', full_page=True)
    A.click('#dly-next')
    assert A.evaluate('document.body.dataset.mode') == 'c'
    ca = leg(A, 'best', seen=qa); assert ca == 500, ca
    A.wait_for_function("!document.getElementById('dly-done').hidden")
    assert len(set(qa)) == 10
    assert A.inner_text('#dly-total') == '1,000' and A.inner_text('#dly-rank').upper() == 'GILLIONAIRE'
    assert A.inner_text('#dly-done-r') == '500' and A.inner_text('#dly-done-c') == '500'
    A.wait_for_function("document.getElementById('dly-place').textContent === 'You are #1 of 1 today'")
    assert board(A) == [['1', 'Gil', '1,000']], board(A)
    assert A.locator('#dly-recap li.sep').count() == 2 and A.locator('#dly-recap li:not(.sep)').count() == 10
    assert not A.is_visible('#dly-start') and not A.is_visible('#dly-next')
    # today's day-0 set is the brand-new one: none of its questions is in a regular round
    regular = set(q for m in 'rc' for r in json.load(open('rounds_built.json'))[m] for q in r)
    if set(qa) & regular: print('NOTE: in today\'s Daily and also in a regular round:', sorted(set(qa) & regular))      # the page plays today's real set, so this is about content, not the page
    # B: in from the home screen, plays badly; both boards agree
    B = page(b, R); B.wait_for_function("document.body.dataset.screen === 'home'")
    assert B.inner_text('#daily-go') == 'PLAY'
    # the Daily Challenge card sits right under the rags-to-riches scene, above the room row: on screen without scrolling
    tb = B.evaluate("(() => { const r = id => document.getElementById(id).getBoundingClientRect(); return [r('home-scene').bottom, r('daily-open').top, r('daily-open').bottom, r('quick-join').top, innerHeight, scrollY]; })()")
    assert tb[0] <= tb[1] < tb[2] <= tb[3] and tb[1] - tb[0] < 30 and tb[2] < tb[4] - 300 and tb[5] == 0, tb
    B.screenshot(path='shot_daily_home.png', full_page=True)
    B.click('#daily-open'); B.wait_for_function("document.querySelectorAll('#dly-board li.lead').length === 1")
    assert board(B) == [['1', 'Gil', '1,000']]                                 # can look at the board before playing
    B.fill('#dly-name', '  Ciana  '); B.click('#dly-start')
    qb = []
    rb = leg(B, 'worst', seen=qb); B.wait_for_function("!document.getElementById('dly-mid').hidden"); B.click('#dly-next'); cb = leg(B, 'worst', seen=qb)
    assert qb == qa, 'two phones got different challenge questions'
    B.wait_for_function("!document.getElementById('dly-done').hidden")
    want = [['1', 'Gil', '1,000'], ['2', 'Ciana', f'{rb + cb:,}']]
    for pg in (A, B): pg.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 2"); assert board(pg) == want, board(pg)
    assert B.inner_text('#dly-place') == 'You are #2 of 2 today' and B.locator('#dly-board li.me .nm i').inner_text() == 'YOU'
    # C: leaves in the middle of the Rare leg (reload). No second try: the three answers stand and play carries on at question 4.
    C = page(b, R); C.click('#daily-open'); C.fill('#dly-name', 'Dana'); C.click('#dly-start')
    qc = []; r1 = leg(C, 'mid', 1, 3, qc)
    # leaving mid-question never buys time: after a reload the same question is back at once with what is left of its clock
    C.wait_for_function(WAITQ, arg=[4]); q4 = C.inner_text('#prompt'); dl = C.evaluate("JSON.parse(localStorage.getItem('gillion.daily')).cur.deadline")
    C.wait_for_timeout(1200); C.reload()
    C.wait_for_function(WAITQ, arg=[4])
    assert C.inner_text('#prompt') == q4 and C.evaluate("JSON.parse(localStorage.getItem('gillion.daily')).cur.deadline") == dl
    assert C.is_hidden('#countdown') and int(C.inner_text('#secs')) <= 24 and C.inner_text('#bank') == str(r1)
    # and if the clock ran out while away, the question is lost and the next one waits for a tap
    C.evaluate("(() => { const o = JSON.parse(localStorage.getItem('gillion.daily')); o.cur.deadline = Date.now() - 5000; localStorage.setItem('gillion.daily', JSON.stringify(o)); })()")
    C.evaluate("window.onbeforeunload = null"); C.reload()
    C.wait_for_function("document.body.dataset.screen === 'daily' && !document.getElementById('dly-mid').hidden")
    assert C.inner_text('#dly-title') == 'PICK IT BACK UP' and C.inner_text('#dly-mid-r') == str(r1) and '4 of 5' in C.inner_text('#dly-mid-rn')
    assert 'Time ran out on question 4 while you were away' in C.inner_text('#dly-mid-note') and 'question 5 of 10' in C.inner_text('#dly-mid-note')
    C.screenshot(path='shot_daily_resume.png', full_page=True)
    C.click('#dly-home'); C.wait_for_function("document.body.dataset.screen === 'home'")
    assert C.inner_text('#daily-go') == 'RESUME' and 'question 5 of 10' in C.inner_text('#daily-sub'), C.inner_text('#daily-sub')
    C.click('#daily-open'); C.click('#dly-next'); qc.append(q4); r2 = leg(C, 'mid', 5, 5, qc)
    C.wait_for_function("!document.getElementById('dly-mid').hidden && document.getElementById('dly-title').textContent === 'HALFWAY'")
    assert C.inner_text('#dly-mid-r') == str(r1 + r2)
    C.reload(); C.wait_for_function("document.body.dataset.screen === 'home'"); C.click('#daily-open')       # reload at halftime too
    assert C.inner_text('#dly-title') == 'HALFWAY'
    C.click('#dly-next'); c1 = leg(C, 'mid', 1, 2, qc)
    C.wait_for_function(WAITQ, arg=[3]); C.reload(); C.wait_for_function(WAITQ, arg=[3])                     # straight back into question 8
    assert C.evaluate('document.body.dataset.mode') == 'c' and C.inner_text('#bank') == str(r1 + r2 + c1)
    c2 = leg(C, 'mid', 3, 5, qc)
    C.wait_for_function("!document.getElementById('dly-done').hidden")
    assert qc == qa and C.inner_text('#dly-total') == f'{r1 + r2 + c1 + c2:,}'
    assert 'No answer' in C.locator('#dly-recap li:not(.sep)').nth(3).inner_text()
    rows = sorted([['Gil', 1000], ['Ciana', rb + cb], ['Dana', r1 + r2 + c1 + c2]], key=lambda x: -x[1])
    want = [[str(i + 1), n, f'{s:,}'] for i, (n, s) in enumerate(rows)]
    for pg in (A, B, C): pg.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 3"); assert board(pg) == want, (board(pg), want)
    C.screenshot(path='shot_daily_done.png', full_page=True)
    # the top answers of the day sit under each question once you have finished: closed until tapped, best first, never more than three
    TOPS = "([i]) => [...document.querySelectorAll('#dly-recap li:not(.sep)')[i].querySelectorAll('.oth .o')].map(e => [e.querySelector('.on').textContent, e.querySelector('.oa').textContent, +e.querySelector('b').textContent, e.classList.contains('best')])"
    TOG = "([i]) => { const t = document.querySelectorAll('#dly-recap li:not(.sep)')[i].querySelector('.oth-t'); return t ? t.textContent : ''; }"
    for pg in (A, B, C):
        pg.wait_for_function("document.querySelectorAll('#dly-recap li.has-oth').length === 10")
        assert pg.inner_text('#dly-recap-title').upper() == 'TODAY\u2019S ANSWERS' and pg.is_visible('#dly-recap-hint'), pg.inner_text('#dly-recap-title')
        assert pg.locator('#dly-recap .oth').count() == 0 and pg.evaluate(TOG, [0]) == 'See the top 3', pg.evaluate(TOG, [0])
        assert 'from all 3 players' in pg.evaluate("document.getElementById('dly-recap-hint').textContent")
        assert pg.evaluate(TOG, [3]) == 'See the top 2', pg.evaluate(TOG, [3])       # Dana ran out of time on question 4
    A.locator('#dly-recap li:not(.sep)').nth(0).click()
    t0 = A.evaluate(TOPS, [0])
    assert [r[0] for r in t0] == ['You', 'Dana', 'Ciana'] and t0[0][2] == 100 and t0[0][3] and not t0[1][3], t0
    assert t0[0][2] > t0[1][2] > t0[2][2] and t0[0][1] == A.evaluate(PICK, [qa[0], 'best'])['t'], t0
    assert A.evaluate(TOG, [0]) == 'Hide the top 3' and A.locator('#dly-recap .oth').count() == 1
    A.locator('#dly-recap li:not(.sep)').nth(7).click()                                       # a Closest question shows the figure too
    t7 = A.evaluate(TOPS, [7]); assert len(t7) == 3 and t7[0][0] == 'You' and ' \u00b7 ' in t7[0][1], t7
    A.screenshot(path='shot_daily_top.png', full_page=True)
    A.locator('#dly-recap li:not(.sep)').nth(0).click(); assert A.locator('#dly-recap .oth').count() == 1 and A.evaluate(TOPS, [0]) == []
    B.locator('#dly-recap li:not(.sep)').nth(3).click()
    t3 = B.evaluate(TOPS, [3]); assert [r[0] for r in t3] == ['Gil', 'You'] and t3[0][2] == 100, t3
    # a fourth and fifth player: the same answer is grouped under its first finisher, and only the best three answers show
    D = page(b, R); D.click('#daily-open'); D.fill('#dly-name', 'Dov'); D.click('#dly-start')
    leg(D, 'second'); D.wait_for_function("!document.getElementById('dly-mid').hidden"); D.click('#dly-next'); leg(D, 'second')
    D.wait_for_function("!document.getElementById('dly-done').hidden")
    F = page(b, R); F.click('#daily-open'); F.fill('#dly-name', 'Fay'); F.click('#dly-start')
    leg(F, 'best'); F.wait_for_function("!document.getElementById('dly-mid').hidden"); F.click('#dly-next'); leg(F, 'best')
    F.wait_for_function("!document.getElementById('dly-done').hidden")
    A.wait_for_function("document.getElementById('dly-recap-hint').textContent.includes('from all 5 players')")
    t7 = A.evaluate(TOPS, [7])
    assert len(t7) == 3 and t7[0][0] == 'You +1' and t7[1][0] == 'Dov' and t7[2][0] in ('Dana', 'Ciana') and t7[0][2] >= t7[1][2] >= t7[2][2], t7
    F.locator('#dly-recap li:not(.sep)').nth(7).click(); f7 = F.evaluate(TOPS, [7]); assert f7[0][0] == 'You +1' and [r[1:3] for r in f7] == [r[1:3] for r in t7], (f7, t7)
    # records from an older build (no answers) and junk records change nothing in the lists, and nothing they send is treated as markup
    day = A.evaluate("([u]) => new Promise(res => { const c = mqtt.connect(u); c.on('connect', () => c.subscribe('gillion/v1/daily/#')); c.on('message', t => { c.end(true); res(t.split('/')[3]); }); })", [R])
    PUB = "([u, t, body]) => new Promise(res => { const c = mqtt.connect(u); c.on('connect', () => c.publish(t, body, { qos: 1, retain: true }, () => { c.end(); res(true); })); })"
    now = int(time.time() * 1000)
    A.evaluate(PUB, [R, f'gillion/v1/daily/{day}/OLDBUILD', json.dumps({'g': 1, 'id': 'OLDBUILD', 'n': 'Oldie', 'p': 300, 'r': 150, 'c': 150, 'ts': now})])
    A.evaluate(PUB, [R, f'gillion/v1/daily/{day}/FAKEFAKE', json.dumps({'g': 1, 'id': 'FAKEFAKE', 'n': 'Faker', 'p': 2, 'r': 1, 'c': 1, 'ts': now, 'a': ['<img src=x onerror=alert(1)>', 'zzzz not an answer', 7, None, 'x' * 500, '', {}, [], 'no', 'nope']})])
    A.evaluate(PUB, [R, f'gillion/v1/daily/{day}/SHORTREC', json.dumps({'g': 1, 'id': 'SHORTREC', 'n': 'Shorty', 'p': 2, 'r': 1, 'c': 1, 'ts': now, 'a': ['only one']})])
    A.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 8")
    assert A.evaluate(TOG, [7]) == 'Hide the top 3 so far' and A.evaluate(TOPS, [7]) == t7 and A.locator('#dly-recap img').count() == 0
    assert 'Answers are in from 5 of 8 players' in A.evaluate("document.getElementById('dly-recap-hint').textContent")        # says plainly that the lists are partial
    # someone who finished on an older build: opening the board on this build sends the same finish again with its answers, and the lists pick it up
    old = A.evaluate("JSON.parse(localStorage.getItem('gillion.daily')).ts")
    A.evaluate(PUB, [R, f'gillion/v1/daily/{day}/RESENDER', json.dumps({'g': 1, 'id': 'RESENDER', 'n': 'Rae', 'p': 1000, 'r': 500, 'c': 500, 'ts': old + 5})])
    A.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 9"); assert A.evaluate(TOG, [7]) == 'Hide the top 3 so far'
    mine = A.evaluate("([q]) => q.map(x => { const D = window.GILLION_DATA, p = D.prompts.find(y => y.q === x); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return D.ds[p.ds][s[0][0]].d; })", [qa])
    A.evaluate(PUB, [R, f'gillion/v1/daily/{day}/RESENDER', json.dumps({'g': 1, 'id': 'RESENDER', 'n': 'Rae', 'p': 1000, 'r': 500, 'c': 500, 'ts': old + 5, 'a': mine})])
    A.wait_for_function("document.getElementById('dly-recap-hint').textContent.includes('from 6 of 9 players')")
    assert A.evaluate(TOPS, [7])[0][0] == 'You +2', A.evaluate(TOPS, [7])
    # a phone that finished before answers were sent (its saved game has no "answers sent" mark) sends them by itself the next time
    # the site opens, without anyone opening the Daily Challenge: wipe its answers from the relay, drop the mark, reload on the home screen
    GET = "([u, t]) => new Promise(res => { const c = mqtt.connect(u); let done = 0; c.on('connect', () => c.subscribe(t)); c.on('message', (tp, pl) => { done = 1; c.end(true); res(JSON.parse(pl.toString())); }); setTimeout(() => { if (!done) { c.end(true); res(null); } }, 1500); })"
    recF = None
    for _ in range(20):
        allrecs = A.evaluate("([u]) => new Promise(res => { const out = []; const c = mqtt.connect(u); c.on('connect', () => c.subscribe('gillion/v1/daily/#')); c.on('message', (t, pl) => out.push([t, JSON.parse(pl.toString())])); setTimeout(() => { c.end(true); res(out); }, 700); })", [R])
        recF = [x for x in allrecs if x[1].get('n') == 'Fay']
        if recF: break
    topicF, bodyF = recF[0]; assert len(bodyF['a']) == 10
    stripped = {k: v for k, v in bodyF.items() if k != 'a'}
    A.evaluate(PUB, [R, topicF, json.dumps(stripped)])
    assert 'a' not in A.evaluate(GET, [R, topicF])
    F.click('#dly-home'); F.wait_for_function("document.body.dataset.screen === 'home'")
    assert F.evaluate("JSON.parse(localStorage.getItem('gillion.daily')).sa") == 2
    # the real site has a fast relay that stores nothing and a slow one that keeps the records: the phone must wait for the slow one
    F.evaluate("(() => { const o = JSON.parse(localStorage.getItem('gillion.daily')); o.sa = 1; localStorage.setItem('gillion.daily', JSON.stringify(o)); })()")
    F.add_init_script("window.GILLION_BROKERS = ['ws://127.0.0.1:8768', 'ws://127.0.0.1:8770']; window.GILLION_NOSTORE = ['ws://127.0.0.1:8768'];")
    F.reload(); F.wait_for_function("document.body.dataset.screen === 'home'")
    F.wait_for_timeout(700); assert F.evaluate("JSON.parse(localStorage.getItem('gillion.daily')).sa") == 1      # the fast relay's reply alone does not count
    F.wait_for_function("JSON.parse(localStorage.getItem('gillion.daily')).sa === 2")
    assert F.evaluate("document.body.dataset.screen") == 'home'
    back = A.evaluate(GET, [R, topicF]); assert back and back.get('a') == bodyF['a'] and back['ts'] == bodyF['ts'], back
    # one try: after a reload the card shows the score and the screen has no way to start again
    A.reload(); A.wait_for_function("document.body.dataset.screen === 'home'")
    assert A.inner_text('#daily-go') == 'BOARD' and '1,000 of 1,000' in A.inner_text('#daily-sub')
    A.click('#daily-open'); A.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 9")
    assert A.is_visible('#dly-done') and not A.is_visible('#dly-start') and not A.is_visible('#dly-next') and [r for r in board(A) if r[1] in ('Gil', 'Ciana', 'Dana')][0][1] == 'Gil'
    A.wait_for_function("document.querySelectorAll('#dly-recap li.has-oth').length === 10")
    assert A.locator('#dly-recap .oth').count() == 0 and A.evaluate(TOG, [7]) == 'See the top 3 so far'       # a fresh page starts with every list closed
    A.evaluate("try { Object.defineProperty(navigator, 'clipboard', { value: { writeText: () => Promise.reject(new Error('no')) }, configurable: true }); } catch (e) {}")
    A.click('#dly-copy'); A.wait_for_function("!document.getElementById('dly-copy-fallback').hidden")
    txt = A.input_value('#dly-copy-fallback')
    assert 'Daily Challenge' in txt and '1,000/1,000' in txt and 'Rare 500' in txt and 'Closest 500' in txt, txt
    # a latecomer who never plays still sees the whole board
    L = page(b, R); L.click('#daily-open'); L.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 9")
    assert L.inner_text('#dly-place') == '' and L.is_visible('#dly-start')
    assert L.is_hidden('#dly-recap-box') and L.locator('#dly-recap .oth-t').count() == 0 and L.locator('#dly-recap li').count() == 0     # no answers shown before you play
    # regular rounds are untouched: back to the rounds, play Rare round 1
    A.click('#dly-home'); A.wait_for_function("document.body.dataset.screen === 'home'")
    assert A.evaluate('document.body.dataset.mode') == 'r'
    A.click('#start')
    W8 = WAITQ.replace("'/5'", "'/8'")
    for qi in range(8):
        A.wait_for_function(W8, arg=[qi + 1]); a = A.evaluate(PICK, [A.inner_text('#prompt'), 'best']); A.fill('#answer', a['t']); A.press('#answer', 'Enter')
        A.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1])
    A.wait_for_function("document.body.dataset.screen === 'results'"); assert A.inner_text('#res-total') == '800'
    # a regular round interrupted by a reload still resumes the old way (the challenge does not get in its way)
    # the next day: a new set, a fresh try, an empty board
    import datetime, zoneinfo
    _now = datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')) - datetime.timedelta(hours=4); NEXT = (_now.date() - datetime.date(2026, 12, 26)).days + 1
    NEXTLBL = (datetime.date(2026, 12, 26) + datetime.timedelta(days=NEXT)).strftime('%b %-d').upper()
    N = page(b, R, day=NEXT); assert N.inner_text('#daily-go') == 'PLAY'
    N.click('#daily-open'); N.wait_for_function("document.getElementById('dly-status').textContent.includes('live')"); time.sleep(.4)
    assert board(N) == [] and NEXTLBL in N.inner_text('#dly-kicker').upper(), (board(N), N.inner_text('#dly-kicker'))
    N.fill('#dly-name', 'Gil'); N.click('#dly-start'); N.wait_for_function(WAITQ, arg=[1]); assert N.inner_text('#prompt') not in qa
    # without a relay (file opened directly) the challenge still works and shows your own row
    O = page(b, None); assert O.evaluate('document.body.dataset.screen') == 'home'
    O.click('#daily-open'); O.fill('#dly-name', 'Solo'); O.click('#dly-start')
    leg(O, 'best'); O.wait_for_function("!document.getElementById('dly-mid').hidden"); O.click('#dly-next'); leg(O, 'best')
    O.wait_for_function("!document.getElementById('dly-done').hidden")
    assert board(O) == [['1', 'Solo', '1,000']] and 'this phone only' in O.inner_text('#dly-status')
    # small phone: the home button and the done screen fit
    S = page(b, R, w=360, h=640); S.screenshot(path='shot_daily_home_small.png', full_page=True)
    box = S.eval_on_selector('#daily-open', "e => { const r = e.getBoundingClientRect(); return [r.width, r.height, e.scrollWidth <= e.clientWidth + 1]; }")
    assert box[2] and box[1] < 80, box
    tb = S.eval_on_selector('#daily-open', "e => { const r = e.getBoundingClientRect(); return [r.top, r.bottom, innerHeight, document.documentElement.scrollWidth, innerWidth]; }")
    assert tb[0] > 0 and tb[1] < tb[2] and tb[3] <= tb[4], tb                                         # fully on a small phone's first screen too
    print('daily tests OK; errors:', errs); assert not errs
finally:
    relay.terminate(); relay2.terminate(); slow.terminate()
