# The Gillion mark is the way home from every screen; a round left in the middle is kept and START carries it on.
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8771']); time.sleep(1.0)
errs = []
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return {t: D.ds[p.ds][s[0][0]].d, p: s[0][1]}; }"""
SCR = "document.body.dataset.screen"
def WAITQ(n, of=8): return "document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === '%d/%d' && document.getElementById('countdown').hidden && document.getElementById('resume').hidden" % (n, of)
def page(b, qtime=None, day=None, w=390, h=844, fast=True, ctx=None, room=False):
    ctx = ctx or b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2)
    pg = ctx.new_page()
    pg.add_init_script(("window.GILLION_FAST = true;" if fast else '') + (f"window.GILLION_QTIME = {qtime};" if qtime else '') + (f"window.GILLION_DAY = {day};" if day is not None else '') + ("window.GILLION_BROKERS = ['ws://127.0.0.1:8771'];" if room else ''))
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)))
    pg.goto(URL); pg.wait_for_timeout(300); return pg
def answer(pg, n, of=8):
    pg.wait_for_function(WAITQ(n, of)); q = pg.inner_text('#prompt'); a = pg.evaluate(PICK, [q])
    pg.fill('#answer', a['t']); pg.press('#answer', 'Enter'); return q, a['p']
def left(pg): return pg.evaluate("JSON.parse(localStorage.getItem('gillion.left') || '{}')")
def mark_ok(pg, name):
    assert pg.is_visible('#gohome'), name
    box = pg.eval_on_selector('#gohome', "e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; }")
    assert box[0] >= 0 and box[1] >= 0 and box[3] - box[1] >= 26 and box[2] - box[0] >= 70, (name, box)
    assert pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"), name
    hit = pg.evaluate("(() => { const r = document.getElementById('gohome').getBoundingClientRect(); const e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return !!(e && e.closest('#gohome')); })()")
    assert hit, (name, 'mark is covered')
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])

    # 1. Home and the join screen: no small mark; the big wordmark is the link.
    A = page(b, room=True)
    assert A.evaluate(SCR) == 'home' and A.is_hidden('#gohome')
    A.click('#home .wordmark'); assert A.evaluate(SCR) == 'home'
    A.click('#quick-new'); A.wait_for_function(SCR + " === 'lobby'"); assert A.is_hidden('#gohome')
    A.click('#lobby .wordmark'); A.wait_for_function(SCR + " === 'home'")
    assert A.is_visible('#quick-join') and A.is_hidden('#roombar')                    # nothing about the room changed

    # 2. A fresh round, left during the 3-2-1: nothing to keep, no question asked.
    A.close(); A = page(b, fast=False)
    A.click('#start'); A.wait_for_function(SCR + " === 'play'"); assert A.is_visible('#countdown')
    mark_ok(A, 'countdown'); A.click('#gohome'); A.wait_for_function(SCR + " === 'home'")
    assert A.is_hidden('#leave') and left(A) == {} and A.is_hidden('#played')
    A.wait_for_timeout(2600); assert A.evaluate(SCR) == 'home'                           # the countdown is really stopped
    A.close()

    # 3. Mid-round: it asks first. Keep playing leaves everything alone.
    A = page(b, qtime=6000)
    A.click('#start'); tot = 0; qs = []
    for n in (1, 2):
        q, p = answer(A, n); qs.append(q); tot += p
    A.wait_for_function(WAITQ(3)); q3 = A.inner_text('#prompt'); mark_ok(A, 'play')
    A.screenshot(path='shot_home_play.png')
    A.click('#gohome'); assert A.is_visible('#leave') and A.evaluate(SCR) == 'play'
    assert A.inner_text('#leave-main') == 'Leave this round?' and 'clock on this question keeps running' in A.inner_text('#leave-sub') and 'START' in A.inner_text('#leave-sub')
    A.screenshot(path='shot_home_leave.png')
    A.click('#leave-stay'); assert A.is_hidden('#leave') and A.inner_text('#prompt') == q3 and A.inner_text('#q-count') == '3/8'
    assert A.evaluate("document.activeElement.id") == 'answer'
    # ...and leaving keeps the round: back in with the same question and whatever is left of its clock.
    A.click('#gohome'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'")
    L = left(A); assert list(L.keys()) == ['r-1001'] or len(L) == 1, L
    g = list(L.values())[0]; assert g['phase'] == 'answer' and g['i'] == 2 and len(g['log']) == 2 and g['total'] == tot
    assert A.evaluate("localStorage.getItem('gillion.game')") is None
    assert A.is_visible('#played') and '2 of 8 answered' in A.inner_text('#played') and 'START picks it back up' in A.inner_text('#played')
    A.screenshot(path='shot_home_left.png')
    A.reload(); A.wait_for_timeout(300); assert A.evaluate(SCR) == 'home' and '2 of 8 answered' in A.inner_text('#played')      # a reload stays home
    A.click('#start'); A.wait_for_function(WAITQ(3)); assert A.inner_text('#prompt') == q3 and A.inner_text('#bank') == str(tot)
    secs = int(A.inner_text('#secs')); assert secs <= 6, secs                              # no fresh clock
    # 4. Left with the clock running, back after it ran out: that question is out of time, the next waits for a tap.
    A.click('#gohome'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'")
    A.wait_for_timeout(6500)
    A.click('#start'); A.wait_for_function(SCR + " === 'play'"); assert A.is_visible('#resume')
    assert A.inner_text('#resume-main') == 'Time ran out on question 3 while you were away.'
    mark_ok(A, 'resume panel')
    # leaving again from the welcome-back panel changes nothing
    A.click('#gohome'); assert A.is_visible('#leave'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'")
    assert '2 of 8 answered' in A.inner_text('#played')
    A.click('#start'); A.wait_for_function(SCR + " === 'play'"); assert A.inner_text('#resume-main') == 'Time ran out on question 3 while you were away.'
    A.click('#resume-go'); q, p = answer(A, 4); tot += p; assert q not in qs and q != q3
    # 5. Left during a reveal: the next question waits; nothing is lost.
    A.wait_for_function("document.getElementById('play').dataset.phase === 'reveal'") if A.evaluate("document.getElementById('play').dataset.phase") == 'reveal' else None
    A.close()

    # 5 (own page, real reveal time). The sheet holds the next question back; leaving at a reveal resumes on the next one.
    A = page(b, fast=False); A.click('#start'); A.wait_for_function(WAITQ(1), timeout=8000)
    q1 = A.inner_text('#prompt'); a = A.evaluate(PICK, [q1]); A.fill('#answer', a['t']); A.press('#answer', 'Enter')
    A.wait_for_function("document.getElementById('play').dataset.phase === 'reveal'")
    A.click('#gohome'); assert A.is_visible('#leave') and 'clock' not in A.inner_text('#leave-sub')
    A.wait_for_timeout(3800); assert A.inner_text('#q-count') == '1/8' and A.evaluate("document.getElementById('play').dataset.phase") == 'reveal'
    A.click('#leave-stay'); A.wait_for_function(WAITQ(2)); assert int(A.inner_text('#secs')) >= 24
    q2 = A.inner_text('#prompt'); a2 = A.evaluate(PICK, [q2]); A.fill('#answer', a2['t']); A.press('#answer', 'Enter')
    A.wait_for_function("document.getElementById('play').dataset.phase === 'reveal'")
    A.click('#gohome'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'")
    A.wait_for_timeout(3600); assert A.evaluate(SCR) == 'home'                           # the reveal timer is really stopped
    assert '2 of 8 answered' in A.inner_text('#played')
    # another round in between does not wipe it
    A.click('#round-next'); assert A.is_hidden('#played'); A.click('#round-prev'); assert '2 of 8 answered' in A.inner_text('#played')
    A.click('#mode-c'); assert A.is_hidden('#played'); A.click('#mode-r'); assert '2 of 8 answered' in A.inner_text('#played')
    A.click('#start'); A.wait_for_function(SCR + " === 'play'"); assert A.is_visible('#resume') and A.inner_text('#resume-main') == 'Welcome back.'
    A.click('#resume-go'); A.wait_for_function(WAITQ(3)); assert A.inner_text('#bank') == str(a['p'] + a2['p']) and int(A.inner_text('#secs')) >= 24
    A.close()

    # 6. Two rounds left open at once, each finished later with the right total; the record empties as they finish.
    A = page(b); totals = {}
    A.click('#start'); q, p = answer(A, 1); totals[1] = p; A.wait_for_function(WAITQ(2)); A.click('#gohome'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'")
    A.click('#round-next'); A.click('#start'); totals[2] = 0
    for n in (1, 2, 3):
        q, p = answer(A, n); totals[2] += p
    A.wait_for_function(WAITQ(4)); A.click('#gohome'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'")
    assert len(left(A)) == 2 and '3 of 8 answered' in A.inner_text('#played')
    A.click('#start'); A.wait_for_function(WAITQ(4))
    for n in range(4, 9):
        q, p = answer(A, n); totals[2] += p
    A.wait_for_function(SCR + " === 'results'"); assert A.inner_text('#res-total') == str(totals[2]) and 'ROUND 2' in A.inner_text('#res-kicker').upper()
    assert len(left(A)) == 1
    # 7. Results: the mark goes straight home, no question asked.
    mark_ok(A, 'results'); A.screenshot(path='shot_home_results.png'); A.click('#gohome'); A.wait_for_function(SCR + " === 'home'"); assert A.is_hidden('#leave')
    assert 'scored ' + str(totals[2]) in A.inner_text('#played')
    A.click('#round-prev'); assert '1 of 8 answered' in A.inner_text('#played')
    A.click('#start'); A.wait_for_function(WAITQ(2))
    for n in range(2, 9):
        q, p = answer(A, n); totals[1] += p
    A.wait_for_function(SCR + " === 'results'"); assert A.inner_text('#res-total') == str(totals[1]) and 'ROUND 1' in A.inner_text('#res-kicker').upper()
    assert left(A) == {} and A.evaluate("localStorage.getItem('gillion.left')") is None
    # a finished round can still be played again from the top, as before
    A.click('#gohome'); A.wait_for_function(SCR + " === 'home'"); A.click('#start'); A.wait_for_function(WAITQ(1)); A.click('#gohome'); A.click('#leave-go')
    A.wait_for_function(SCR + " === 'home'"); assert '0 of 8 answered' in A.inner_text('#played')
    # 8. Scoreboard screen and back.
    if A.is_visible('#open-scores'):
        A.click('#open-scores'); A.wait_for_function(SCR + " === 'scores'"); mark_ok(A, 'scores'); A.click('#gohome'); A.wait_for_function(SCR + " === 'home'")
    A.close()

    # 9. Yesterday's unfinished round is forgotten.
    ctx = b.new_context(viewport={'width': 390, 'height': 844}); A = page(b, day=4100, ctx=ctx)
    A.click('#start'); answer(A, 1); A.wait_for_function(WAITQ(2)); A.click('#gohome'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'"); assert len(left(A)) == 1
    A.close(); A = page(b, day=4101, ctx=ctx); assert A.evaluate(SCR) == 'home' and A.is_hidden('#played')
    A.click('#start'); A.wait_for_function(WAITQ(1)); A.close(); ctx.close()

    # 10. Daily Challenge: leaving keeps the locked answers and the running clock; the card picks it back up.
    A = page(b, qtime=6000, day=4200)
    A.click('#daily-open'); A.wait_for_function(SCR + " === 'daily'"); mark_ok(A, 'daily intro'); A.screenshot(path='shot_home_daily.png')
    A.click('#gohome'); A.wait_for_function(SCR + " === 'home'"); assert A.is_hidden('#leave')
    A.click('#daily-open'); A.fill('#dly-name', 'Tess'); A.click('#dly-start')
    q, p = answer(A, 1, 5); dt = p; A.wait_for_function(WAITQ(2, 5)); dq2 = A.inner_text('#prompt')
    A.click('#gohome'); assert A.is_visible('#leave') and A.inner_text('#leave-main') == 'Leave the Daily Challenge?' and 'Daily Challenge card' in A.inner_text('#leave-sub')
    A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'")
    assert 'In progress' in A.inner_text('#daily-sub') and A.inner_text('#daily-go') == 'RESUME' and left(A) == {}
    A.click('#daily-open'); A.wait_for_function(SCR + " === 'daily'"); assert A.is_visible('#dly-mid'); A.click('#dly-next')
    A.wait_for_function(WAITQ(2, 5)); assert A.inner_text('#prompt') == dq2 and int(A.inner_text('#secs')) <= 6
    A.click('#gohome'); A.click('#leave-go'); A.wait_for_function(SCR + " === 'home'"); A.wait_for_timeout(6500)
    A.click('#daily-open'); A.wait_for_function(SCR + " === 'daily'"); assert 'Time ran out on question 2' in A.inner_text('#dly-mid-note')
    A.click('#dly-next')
    for n in (3, 4, 5):
        q, p = answer(A, n, 5); dt += p
    A.wait_for_function(SCR + " === 'daily'"); assert A.is_visible('#dly-mid'); A.click('#dly-next')
    for n in (1, 2, 3, 4, 5):
        q, p = answer(A, n, 5); dt += p
    A.wait_for_function(SCR + " === 'daily' && !document.getElementById('dly-done').hidden")
    assert A.inner_text('#dly-total').replace(',', '') == str(dt), (A.inner_text('#dly-total'), dt)
    mark_ok(A, 'daily done'); A.click('#gohome'); A.wait_for_function(SCR + " === 'home'"); assert A.inner_text('#daily-go') == 'BOARD'
    A.close()

    # 11. Small and large phones: the mark fits, covers nothing it should not, and the play screen keeps its room.
    for (w, h) in ((320, 568), (360, 740), (390, 844), (430, 932)):
        A = page(b, w=w, h=h, qtime=20000)
        A.click('#mode-c'); A.click('#start'); A.wait_for_function(WAITQ(1)); mark_ok(A, 'play %d' % w)
        r = A.evaluate("(() => { const m = document.getElementById('gohome').getBoundingClientRect(); const out = []; for (const id of ['q-count', 'q-cat', 'bag', 'bank', 'rank-name']) { const e = document.getElementById(id).getBoundingClientRect(); if (!(e.right <= m.left || e.left >= m.right || e.bottom <= m.top + 5 || e.top >= m.bottom - 9)) out.push(id); } return [out, document.querySelector('.hud').getBoundingClientRect().top]; })()")
        assert r[0] == [] and r[1] == 18, (w, r)
        A.screenshot(path='shot_home_play_%d.png' % w)
        A.close()
    b.close()
  assert not errs, errs
  print('HOME MARK OK')
except Exception as e:
  print('FAILED', repr(e), errs); raise
finally:
  relay.kill()
