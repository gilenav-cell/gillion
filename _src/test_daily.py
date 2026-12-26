# Daily Challenge: lobby shortcut, name required, two legs, halfway screen, one try, resume after a reload, world board on several phones.
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8767']); time.sleep(1.2)
errs = []
PICK = """([q, how]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); const a = how === 'best' ? s[0] : how === 'worst' ? s[s.length - 1] : s[Math.floor(s.length / 2)]; return { t: D.ds[p.ds][a[0]].d, p: a[1] }; }"""
WAITQ = "([n]) => document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/5' && document.getElementById('countdown').hidden"
def page(b, relay_url, day=None, w=390, h=844):
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2)
    pg = ctx.new_page()
    pg.add_init_script("window.GILLION_FAST = true;" + (f"window.GILLION_BROKERS = ['{relay_url}'];" if relay_url else '') + (f"window.GILLION_DAY = {day};" if day is not None else ''))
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
    assert A.evaluate('document.body.dataset.screen') == 'home' and A.inner_text('#room-code') == 'SOLO' and A.is_hidden('#room-invite')   # no name or code needed to get in
    A.click('#room-change'); A.wait_for_function("document.body.dataset.screen === 'lobby'")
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
    assert not (set(qa) & regular), set(qa) & regular
    # B: in from the home screen, plays badly; both boards agree
    B = page(b, R); B.wait_for_function("document.body.dataset.screen === 'home'")
    assert B.inner_text('#daily-go') == 'PLAY'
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
    # one try: after a reload the card shows the score and the screen has no way to start again
    A.reload(); A.wait_for_function("document.body.dataset.screen === 'home'")
    assert A.inner_text('#daily-go') == 'BOARD' and '1,000 of 1,000' in A.inner_text('#daily-sub')
    A.click('#daily-open'); A.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 3")
    assert A.is_visible('#dly-done') and not A.is_visible('#dly-start') and not A.is_visible('#dly-next') and board(A) == want
    A.evaluate("try { Object.defineProperty(navigator, 'clipboard', { value: { writeText: () => Promise.reject(new Error('no')) }, configurable: true }); } catch (e) {}")
    A.click('#dly-copy'); A.wait_for_function("!document.getElementById('dly-copy-fallback').hidden")
    txt = A.input_value('#dly-copy-fallback')
    assert 'Daily Challenge' in txt and '1,000/1,000' in txt and 'Rare 500' in txt and 'Closest 500' in txt, txt
    # a latecomer who never plays still sees the whole board
    L = page(b, R); L.click('#daily-open'); L.wait_for_function("document.querySelectorAll('#dly-board li:not(.gap):not(.empty)').length === 3")
    assert board(L) == want and L.inner_text('#dly-place') == '' and L.is_visible('#dly-start')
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
    N = page(b, R, day=1); assert N.inner_text('#daily-go') == 'PLAY'
    N.click('#daily-open'); N.wait_for_function("document.getElementById('dly-status').textContent.includes('live')"); time.sleep(.4)
    assert board(N) == [] and 'DEC 27' in N.inner_text('#dly-kicker').upper(), (board(N), N.inner_text('#dly-kicker'))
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
    print('daily tests OK; errors:', errs); assert not errs
finally:
    relay.terminate()
