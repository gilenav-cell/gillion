import os
from playwright.sync_api import sync_playwright
proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return {t: D.ds[p.ds][s[0][0]].d, p: s[0][1]}; }"""
WAITQ = "([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden"
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'], proxy={'server': proxy} if proxy else None)
    errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, ignore_https_errors=True).new_page()
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('https://gilenav-cell.github.io/gillion/?t=' + str(os.getpid()), timeout=45000); pg.wait_for_timeout(1500)
    pg.click('#join-solo'); pg.wait_for_timeout(500); pg.click('#mode-c'); pg.wait_for_timeout(300)
    print('note:', pg.inner_text('#round-note'))
    for _ in range(3): pg.click('#round-next')
    print('note:', pg.inner_text('#round-note'))
    pg.click('#start'); tot = 0; qs = []
    for qi in range(8):
        pg.wait_for_function(WAITQ, arg=[qi + 1], timeout=25000)
        q = pg.inner_text('#prompt'); qs.append(q); a = pg.evaluate(PICK, [q]); tot += a['p']; pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1], timeout=25000)
    pg.wait_for_function("document.body.dataset.screen === 'results'", timeout=25000)
    print('round 4 total:', pg.inner_text('#res-total'), 'expected', tot, '| errors', errs)
    print('\n'.join(qs))
    b.close()
