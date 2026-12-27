# The rider stays on screen while you type: with the keyboard up, every question and every result card of a round keeps the
# street scene visible, the answer box above the keyboard, and the scene in step with the score. Closing the keyboard restores the full layout.
import sys
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
VV = open('/home/claude/gillion/kbfit.py').read().split('VV = """')[1].split('"""')[0]
WAITQ = "document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === '%d/%d' && document.getElementById('countdown').hidden && document.getElementById('prompt').textContent !== 'Get ready'"
PICK = """([q, k]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return D.ds[p.ds][s[Math.min(k, s.length - 1)][0]].d; }"""
STATE = """(vh) => { const g = s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left, r.top + window.scrollY, r.right, r.bottom + window.scrollY]; };
  const sc = document.getElementById('scene'), car = sc.querySelector('.car');
  return { off: sc.classList.contains('off'), scene: g('#scene'), form: g('#answer-form'), hud: g('.hud'), fb: g('#feedback'), card: g('.reveal'), prompt: g('#prompt'),
    k: car ? +(/scale\\(([\\d.]+)\\)/.exec(car.getAttribute('transform')) || [0, 1])[1] : 0, tag: (sc.querySelector('.gs-tag') || {}).textContent, rank: document.getElementById('rank-name').textContent,
    font: parseFloat(getComputedStyle(document.getElementById('prompt')).fontSize), kb: document.body.classList.contains('kb'), wide: document.documentElement.scrollWidth > document.documentElement.clientWidth,
    miss: (document.querySelector('#feedback .miss') || {}).textContent || '', missBox: g('#feedback .miss'), focus: document.activeElement && document.activeElement.id, bubble: g('#scene .gs-bubble'), bubbleOn: !!document.querySelector('#scene .gs-bubble.on') }; }"""
errs = []
def check(name, s, vh, floor, need_k):
    def bad(msg): errs.append(f'{name}: {msg} {s}')
    if s['off']: return bad('scene hidden')
    h = s['scene'][3] - s['scene'][1]
    if h < floor: bad(f'scene only {h:.0f}px')
    if s['scene'][1] < 0 or s['scene'][3] > vh: bad('scene not fully above the keyboard')
    if s['form'][3] > vh + 0.5: bad('answer box under the keyboard')
    if s['hud'][1] < 0: bad('score line off the top')
    if s['k'] < need_k: bad(f"rider scale {s['k']}")
    if s['wide']: bad('sideways scroll')
    if s['tag'].lower() != s['rank'].lower(): bad('scene rank differs from the score line')
    if s['card'] and (s['card'][1] < s['hud'][3] - 0.5 or s['card'][3] > s['scene'][1] + 0.5): bad('result card overlaps')
def play_round(pw, name, w, h, vh, floor, need_k, mode='c', rnd=1, of=8, daily=False):
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2); pg = ctx.new_page()
    pg.add_init_script(VV + "window.GILLION_QTIME = 600000; window.__scrolls = []; const st = window.scrollTo; window.scrollTo = function (x, y) { window.__scrolls.push([x, y]); window.__vvTop = 0; return st.apply(window, arguments); };")
    pg.on('pageerror', lambda e: errs.append(name + ' pageerror ' + str(e)))
    pg.goto(URL); pg.wait_for_timeout(300)
    pg.click('#mode-' + mode)
    for _ in range(rnd - 1): pg.click('#round-next')
    pg.click('#start'); pg.wait_for_function(WAITQ % (1, of), timeout=15000)
    full = pg.evaluate(STATE, h)                                   # keyboard still closed
    pg.evaluate("vh => window.__kb(vh)", vh); pg.wait_for_timeout(250)
    hs = []; fonts = []
    for n in range(1, of + 1):
        pg.wait_for_function(WAITQ % (n, of), timeout=15000); pg.wait_for_timeout(120)
        s = pg.evaluate(STATE, vh); check(f'{name} q{n}', s, vh, floor, need_k); hs.append(round(s['scene'][3] - s['scene'][1])); fonts.append(s['font'])
        if s['focus'] != 'answer': errs.append(f'{name} q{n}: answer box lost focus')
        q = pg.text_content('#prompt')
        if n in (2, 5):                                            # a wrong try first: the red line has to stay above the keyboard too
            pg.fill('#answer', 'qxqxqxw jjk'); pg.press('#answer', 'Enter'); pg.wait_for_timeout(450)
            m = pg.evaluate(STATE, vh); check(f'{name} q{n} miss', m, vh, floor - 20, need_k - 0.2)
            if not m['miss'] or m['missBox'][3] > vh + 0.5: errs.append(f'{name} q{n}: the try-another line is under the keyboard {m["missBox"]}')
            if m['bubbleOn'] and (m['bubble'][1] < m['scene'][1] - 0.5 or m['bubble'][3] > m['scene'][3] + 0.5): errs.append(f'{name} q{n}: speech bubble outside the scene {m["bubble"]} {m["scene"]}')
        before = pg.evaluate(STATE, vh)
        pg.fill('#answer', pg.evaluate(PICK, [q, n % 4])); pg.press('#answer', 'Enter'); pg.wait_for_timeout(2200)
        r = pg.evaluate(STATE, vh); check(f'{name} q{n} result', r, vh, floor - 24, need_k - 0.25)
        grew = (r['scene'][3] - r['scene'][1]) - (before['scene'][3] - before['scene'][1])
        if grew > 0.5: errs.append(f'{name} q{n}: scene grew {grew:.0f}px at the result')
        if not r['card']: errs.append(f'{name} q{n}: no result card')
    if not daily: pg.wait_for_function("document.body.dataset.screen === 'results'", timeout=15000)
    ok = len(pg.evaluate("window.__scrolls"))
    b.close(); return full, hs, fonts
try:
  with sync_playwright() as pw:
    for name, w, h, vh, floor, need_k, mode, rnd in (('iPhone 13 mini', 375, 812, 370, 56, 0.55, 'c', 9), ('iPhone 14/15', 390, 844, 400, 84, 0.8, 'c', 18), ('iPhone 14/15 rare', 390, 844, 400, 84, 0.8, 'r', 7),
                                                    ('Pixel 7', 412, 785, 455, 104, 0.95, 'c', 20), ('Pixel 7 tall keyboard', 412, 785, 420, 90, 0.85, 'r', 30), ('Galaxy 360', 360, 740, 400, 60, 0.6, 'c', 11), ('iPhone Pro Max', 430, 932, 470, 104, 0.95, 'c', 15)):
        full, hs, fonts = play_round(pw, name, w, h, vh, floor, need_k, mode, rnd)
        print(f'{name:22s} visible {vh}: scene heights by question {hs} | question type {sorted(set(fonts))} | before the keyboard: scene {round(full["scene"][3] - full["scene"][1])}px, type {full["font"]}')
    # The smallest phone: the scene is there for ordinary questions, and nothing is ever cut off.
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 375, 'height': 667}, device_scale_factor=2); pg = ctx.new_page(); pg.add_init_script(VV + "window.GILLION_QTIME = 600000;")
    pg.goto(URL); pg.wait_for_timeout(300); pg.click('#mode-c'); pg.click('#start'); pg.wait_for_function(WAITQ % (1, 8), timeout=15000)
    pg.evaluate("window.__kb(300)"); pg.wait_for_timeout(250); seen = 0
    for n in range(1, 9):
        pg.wait_for_function(WAITQ % (n, 8), timeout=15000); pg.wait_for_timeout(120); s = pg.evaluate(STATE, 300)
        if not s['off']: seen += 1
        if s['form'][3] > 300.5 or s['hud'][1] < 0 or s['wide']: errs.append(f'SE q{n}: cut off {s}')
        pg.fill('#answer', pg.evaluate(PICK, [pg.text_content('#prompt'), 1])); pg.press('#answer', 'Enter'); pg.wait_for_timeout(1500); r = pg.evaluate(STATE, 300)
        if r['form'][3] > 300.5 or r['tag'].lower() != r['rank'].lower(): errs.append(f'SE q{n} result: {r}')
    print(f'iPhone SE               visible 300: scene on screen for {seen} of 8 questions'); assert seen >= 6, seen
    b.close()
    # Open and close the keyboard mid-question; a page the browser slid up is brought back to the top.
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 412, 'height': 785}, device_scale_factor=2); pg = ctx.new_page()
    pg.add_init_script(VV + "window.GILLION_QTIME = 600000; window.__scrolls = []; const st = window.scrollTo; window.scrollTo = function (x, y) { window.__scrolls.push([x, y]); window.__vvTop = 0; return st.apply(window, arguments); };")
    pg.goto(URL); pg.wait_for_timeout(300); pg.click('#start'); pg.wait_for_function(WAITQ % (1, 8), timeout=15000)
    a = pg.evaluate(STATE, 785); assert not a['kb'] and round(a['scene'][3] - a['scene'][1]) == 210 and a['font'] == 23, a
    pg.evaluate("window.__vvTop = 170; window.__kb(455)"); pg.wait_for_timeout(400)
    k = pg.evaluate(STATE, 455); assert k['kb'] and not k['off'] and k['form'][3] <= 455 and k['scene'][3] - k['scene'][1] >= 104, k
    assert pg.evaluate("window.__scrolls.length") >= 1 and pg.evaluate("window.__vvTop") == 0, 'the slid page was not brought back to the top'
    n0 = pg.evaluate("window.__scrolls.length"); pg.evaluate("window.__kb(455)"); pg.wait_for_timeout(400)
    assert pg.evaluate("window.__scrolls.length") == n0, 'scrolled although nothing had slid'
    pg.evaluate("window.__kb(null)"); pg.wait_for_timeout(300)
    z = pg.evaluate(STATE, 785); assert not z['kb'] and round(z['scene'][3] - z['scene'][1]) == 210 and z['font'] == 23 and z['scene'] == a['scene'] and z['form'] == a['form'], (a, z)
    # leaving the play screen drops the typing layout's hold on other screens
    pg.evaluate("window.__kb(455)"); pg.wait_for_timeout(200); pg.click('#gohome'); pg.click('#leave-go'); pg.wait_for_function("document.body.dataset.screen === 'home'")
    hb = pg.evaluate("(() => { const r = document.getElementById('start').getBoundingClientRect(); return [r.height, getComputedStyle(document.querySelector('.wrap')).paddingTop]; })()")
    assert hb == [60, '18px'], hb
    b.close()
  assert not errs, '\n'.join(errs[:12])
  print('KEYBOARD OK')
except AssertionError as e:
  print('FAILED\n' + str(e)); sys.exit(1)
