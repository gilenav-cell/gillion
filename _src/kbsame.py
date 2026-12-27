# With no keyboard showing, nothing about the play, home or results screens may have moved: compare the old build's boxes with the new one's.
import json, sys
from playwright.sync_api import sync_playwright
VV = open('/home/claude/gillion/kbfit.py').read().split('VV = """')[1].split('"""')[0]
WAITQ = "document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === '%d/8' && document.getElementById('countdown').hidden && document.getElementById('prompt').textContent !== 'Get ready'"
BOX = """() => { const o = {}; for (const s of ['.homemark', '.hud', '#pips', '.timer', '#prompt', '.qa', '#scene', '#answer-form', '#answer', '#lock', '#feedback', '#home-scene', '#res-scene', '#start', '.reveal']) { const e = document.querySelector(s); if (!e) continue; const r = e.getBoundingClientRect(); o[s] = [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]; }
  for (const s of ['#scene', '#home-scene', '#res-scene']) { const e = document.querySelector(s + ' svg'); if (e) { o[s + ' viewBox'] = e.getAttribute('viewBox'); o[s + ' car'] = e.querySelector('.car').getAttribute('transform'); o[s + ' short'] = e.parentNode.classList.contains('gs-short'); } }
  o.font = getComputedStyle(document.getElementById('prompt')).fontSize; o.kb = document.body.classList.contains('kb'); return o; }"""
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return D.ds[p.ds][s[0][0]].d; }"""
def run(pw, url, w, h):
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2); pg = ctx.new_page()
    pg.add_init_script(VV + "window.GILLION_QTIME = 600000;")
    pg.goto(url); pg.wait_for_timeout(400); out = {'home': pg.evaluate(BOX)}
    pg.click('#mode-c'); pg.click('#start'); pg.wait_for_function(WAITQ % 1, timeout=15000); pg.wait_for_timeout(200); out['q1'] = pg.evaluate(BOX)
    pg.fill('#answer', 'qxqxqxw jjk'); pg.press('#answer', 'Enter'); pg.wait_for_timeout(700); out['q1miss'] = pg.evaluate(BOX)
    for n in range(1, 9):
        pg.wait_for_function(WAITQ % n, timeout=15000); q = pg.text_content('#prompt'); out['q%d' % n] = pg.evaluate(BOX)
        pg.fill('#answer', pg.evaluate(PICK, [q])); pg.press('#answer', 'Enter'); pg.wait_for_timeout(2300); out['q%dreveal' % n] = pg.evaluate(BOX)
    pg.wait_for_function("document.body.dataset.screen === 'results'", timeout=15000); pg.wait_for_timeout(400); out['results'] = pg.evaluate(BOX)
    b.close(); return out
bad = 0
with sync_playwright() as pw:
    for w, h in ((412, 785), (390, 664), (430, 800), (360, 640)):
        old = run(pw, 'file:///tmp/b91/index.html', w, h); new = run(pw, 'file:///home/claude/gillion/index.html', w, h)
        diffs = []
        for k in old:
            for s in old[k]:
                if s in ('kb',) or s.endswith(' short'): continue
                if old[k][s] != new[k].get(s): diffs.append((k, s, old[k][s], new[k].get(s)))
        bad += len(diffs)
        print(f'{w}x{h} no keyboard: states compared {len(old)} | differences {len(diffs)}', diffs[:6])
print('SAME' if not bad else 'DIFFERENT')
