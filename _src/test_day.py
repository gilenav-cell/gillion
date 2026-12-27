# Locked rounds: two phones play today, a third opens the same room a day later. It gets the same round with the same questions and sees
# the scores under it, but yesterday's play stays out of today's totals and yesterday's 'next round' call is not followed.
import subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8767']); time.sleep(1.2)
errs = []
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return {t: D.ds[p.ds][s[0][0]].d, p: s[0][1]}; }"""
WAITQ = "([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden"
SHIFT = "(() => { const R = Date, off = %d * 864e5; class D2 extends R { constructor(...a) { if (a.length) super(...a); else super(R.now() + off); } static now() { return R.now() + off; } } window.Date = D2; })();"
def page(b, day, hash_=''):
    pg = b.new_context(viewport={'width': 390, 'height': 844}).new_page()
    pg.add_init_script("window.GILLION_FAST = true; window.GILLION_BROKERS = ['ws://127.0.0.1:8767'];" + SHIFT % day)
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(URL + hash_); return pg
def play(pg):
    pg.click('#start'); tot = 0; qs = []
    for qi in range(8):
        pg.wait_for_function(WAITQ, arg=[qi + 1]); q = pg.inner_text('#prompt'); qs.append(q)
        a = pg.evaluate(PICK, [q]); tot += a['p']; pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1])
    pg.wait_for_function("document.body.dataset.screen === 'results'"); return tot, qs
def rows(pg, sel): return pg.eval_on_selector_all(sel + ' li', "els => els.map(e => e.innerText.replace(/\\s+/g, ' ').trim())")
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    A = page(b, 0); A.click('#quick-new'); A.fill('#join-name', 'Ann'); A.click('#join-new'); A.wait_for_function("document.body.dataset.screen === 'home' && document.getElementById('room-code').textContent !== 'SOLO'"); code = A.inner_text('#room-code')
    B = page(b, 0, '#room-' + code); B.fill('#join-name', 'Bo'); B.click('#join-go')
    ta, qa = play(A); tb, qb = play(B); assert qa == qb, 'same day, same round: same questions in the same order'
    A.wait_for_function("document.querySelectorAll('#board-round li:not(.wait)').length === 2")
    C = page(b, 1, '#room-' + code); C.fill('#join-name', 'Cy'); C.click('#join-go')
    assert C.inner_text('#round-note').startswith('Round 1 of '), C.inner_text('#round-note')
    C.wait_for_function("document.getElementById('room-meta').textContent.indexOf('3 players') >= 0")
    C.wait_for_function("document.querySelectorAll('#board-round li:not(.wait)').length === 2")     # the scores under the round are there the next day
    r0 = rows(C, '#board-total'); assert all('0 rounds' in r.replace('00 rounds', '0 rounds') for r in r0 if ('Ann' in r or 'Bo' in r)), r0   # but not in today's totals
    tc, qc = play(C); assert qc == qa, 'a locked round must be the same questions the next day'
    C.wait_for_timeout(500)
    rc, tcr = rows(C, '#board-round'), rows(C, '#board-total')
    assert sum('STILL PLAYING' in r for r in rc) == 0 and len(rc) == 3 and any('Cy' in r and str(tc) in r for r in rc), rc
    assert any('Cy' in r and str(tc) in r and '1 round' in r for r in tcr) and all(('0 rounds' in r.replace('00 rounds', '0 rounds')) for r in tcr if 'Ann' in r), tcr
    ra = rows(A, '#board-total'); assert any('Ann' in r and str(ta) in r for r in ra), ra
    A.click('#next-round'); A.wait_for_timeout(600)                                   # yesterday's phone moves its room on
    assert C.inner_text('#next-round').upper() == 'NEXT ROUND', C.inner_text('#next-round')   # the next day's phone does not follow it
    print('day tests OK; errors:', errs)
finally:
    relay.terminate()
sys.exit(1 if errs else 0)
