# Screenshots of the play screen as a phone shows it with the keyboard up (only the part above the keyboard is captured).
# usage: python3 kbshot.py OUTPREFIX WIDTH HEIGHT VISIBLE [index.html] [mode] [round]
import sys
from playwright.sync_api import sync_playwright
out, w, h, vh = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
URL = 'file:///home/claude/gillion/' + (sys.argv[5] if len(sys.argv) > 5 else 'index.html')
mode = sys.argv[6] if len(sys.argv) > 6 else 'c'; rnd = int(sys.argv[7]) if len(sys.argv) > 7 else 9
VV = open('/home/claude/gillion/kbfit.py').read().split('VV = """')[1].split('"""')[0]
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return D.ds[p.ds][s[Math.min(3, s.length - 1)][0]].d; }"""
WAITQ = "document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === '%d/8' && document.getElementById('countdown').hidden && document.getElementById('prompt').textContent !== 'Get ready'"
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2); pg = ctx.new_page()
    pg.add_init_script(VV + "window.GILLION_QTIME = 600000;")
    pg.goto(URL); pg.wait_for_timeout(300)
    pg.evaluate("(r) => { const S = JSON.parse(localStorage.getItem('gillion.v2') || 'null'); }", rnd)
    pg.click('#mode-' + mode)
    for _ in range(rnd - 1): pg.click('#round-next') if pg.query_selector('#round-next') else None
    pg.click('#start'); pg.wait_for_function(WAITQ % 1, timeout=15000)
    clip = {'x': 0, 'y': 0, 'width': w, 'height': vh}
    def shot(tag): pg.screenshot(path=f'{out}_{tag}.png', clip=clip)
    pg.evaluate("vh => window.__kb(vh)", vh); pg.wait_for_timeout(400); shot('q1')
    pg.fill('#answer', 'qxqxqxw jjk'); pg.press('#answer', 'Enter'); pg.wait_for_timeout(500); shot('q1miss')
    q = pg.text_content('#prompt'); pg.fill('#answer', pg.evaluate(PICK, [q])); pg.press('#answer', 'Enter'); pg.wait_for_timeout(1500); shot('q1reveal')
    n = 2
    while n <= 5:
        pg.wait_for_function(WAITQ % n, timeout=15000); pg.wait_for_timeout(350); shot('q%d' % n)
        q = pg.text_content('#prompt'); pg.fill('#answer', pg.evaluate(PICK, [q])); pg.press('#answer', 'Enter'); pg.wait_for_timeout(1700); shot('q%dreveal' % n); n += 1
    print('ok', out)
    b.close()
