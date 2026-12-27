# The lock, as a player sees it: play a round today, come back on later days, and the round, its questions and its score are all still there.
import sys
from playwright.sync_api import sync_playwright
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return {t: D.ds[p.ds][s[0][0]].d, p: s[0][1]}; }"""
SHIFT = """(() => { const R = Date, off = %d * 864e5; class D2 extends R { constructor(...a) { if (a.length) super(...a); else super(R.now() + off); } static now() { return R.now() + off; } } window.Date = D2; })();"""
def home(pg):
    return dict(note=pg.inner_text('#round-note'), played=pg.inner_text('#played') if pg.is_visible('#played') else '', daily=pg.inner_text('#dly-kicker') if pg.query_selector('#dly-kicker') else '')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 390, 'height': 844}); errs = []
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.add_init_script('window.GILLION_FAST = true;')
    pg.goto('file:///home/claude/gillion/index.html'); pg.wait_for_timeout(400)
    pg.click('#mode-c'); pg.wait_for_timeout(200); pg.click('#round-next'); pg.click('#round-next')
    pg.click('#start'); tot = 0; qs = []
    for qi in range(8):
        pg.wait_for_function("([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('prompt').textContent.indexOf('Name') === 0", arg=[qi + 1], timeout=20000)
        q = pg.inner_text('#prompt'); qs.append(q); a = pg.evaluate(PICK, [q]); tot += a['p']; pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1], timeout=20000)
    pg.wait_for_function("document.body.dataset.screen === 'results'", timeout=20000)
    print('today: Closest 3 scored', pg.inner_text('#res-total'), 'expected', tot)
    pg.close()
    for days in (1, 3, 40):
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.add_init_script('window.GILLION_FAST = true;' + SHIFT % days)
        pg.goto('file:///home/claude/gillion/index.html'); pg.wait_for_timeout(500)
        h = home(pg)
        same = pg.evaluate("""([qs]) => { const E = window.GillionEngine.create(window.GILLION_DATA); const d = Math.round((Date.now() - Date.UTC(2026, 11, 26, 5)) / 864e5); const got = E.round('c', 3, d).prompts.map(p => p.q).sort().join('|'); return [d, got === qs.slice().sort().join('|')]; }""", [qs])
        print('+%d days:' % days, h, '| engine day', same[0], 'same 8 questions', same[1])
        pg.close()
    print('errors', errs); b.close()
