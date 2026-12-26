import sys
from playwright.sync_api import sync_playwright
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return {t: D.ds[p.ds][s[0][0]].d, p: s[0][1]}; }"""
mode, rnd = sys.argv[1], int(sys.argv[2])
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    errs = []; pg = b.new_context(viewport={'width': 390, 'height': 844}).new_page()
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.add_init_script('window.GILLION_FAST = true;')
    pg.goto('file:///home/claude/gillion/index.html'); pg.wait_for_timeout(400)
    pg.click('#mode-' + mode); pg.wait_for_timeout(200)
    for _ in range(rnd - 1): pg.click('#round-next')
    print('note:', pg.inner_text('#round-note'))
    pg.click('#start'); tot = 0
    for qi in range(8):
        pg.wait_for_function("([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('prompt').textContent.indexOf('Name') === 0", arg=[qi + 1], timeout=20000)
        q = pg.inner_text('#prompt'); a = pg.evaluate(PICK, [q]); tot += a['p']; pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1], timeout=20000)
    pg.wait_for_function("document.body.dataset.screen === 'results'", timeout=20000)
    print(mode, rnd, 'total', pg.inner_text('#res-total'), 'expected', tot, 'errors', errs)
    b.close()
