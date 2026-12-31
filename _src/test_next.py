# Free choice of rounds in a room: the button always says NEXT ROUND, never offers a round the group has moved past, and scores and team points add up.
import subprocess, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8772']); time.sleep(1.2)
errs = []
WAITQ = "([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden"
ANS = "([q, l]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q), s = p.a.slice().sort((a, b) => b[1] - a[1]), a = s[Math.floor(s.length * l)], e = D.ds[p.ds] && D.ds[p.ds][a[0]]; return e ? e.d : String(a[0]); }"
def page(b, h=''):
    p = b.new_context(viewport={'width': 390, 'height': 844}).new_page()
    p.add_init_script("window.GILLION_FAST = true; window.GILLION_BROKERS = ['ws://127.0.0.1:8772'];"); p.on('pageerror', lambda e: errs.append(str(e))); p.goto(URL + h); return p
def answer(p, q, l):
    p.wait_for_function(WAITQ, arg=[q]); p.fill('#answer', p.evaluate(ANS, [p.inner_text('#prompt'), l])); p.press('#answer', 'Enter')
    p.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[q])
def play(p, l, frm=1):
    if frm == 1: p.click('#start')
    for q in range(frm, 9): answer(p, q, l)
    p.wait_for_function("document.body.dataset.screen === 'results'"); time.sleep(.3); assert p.inner_text('#next-round') == 'NEXT ROUND'; return int(p.inner_text('#res-total'))
def setr(p, m, n):
    p.click('#mode-' + m)
    while int(p.inner_text('#round-num')) != n: p.click('#round-next' if int(p.inner_text('#round-num')) < n else '#round-prev')
def at(p): return (p.evaluate('document.body.dataset.screen'), p.evaluate('document.body.dataset.mode'), int(p.inner_text('#round-num')))
def nxt(p, want):
    time.sleep(.3); assert p.inner_text('#next-round') == 'NEXT ROUND', p.inner_text('#next-round'); p.click('#next-round'); time.sleep(.3); assert at(p) == ('home',) + want, (at(p), want)
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for teams in (True, False):
        A = page(b); A.click('#quick-new'); A.fill('#join-name', 'Ann'); A.click('#join-new'); A.wait_for_function("!document.getElementById('roombar').hidden"); code = A.inner_text('#room-code'); P = [A]
        for n in ['Bob', 'Cat', 'Dan']:
            p = page(b, '#room-' + code); p.fill('#join-name', n); p.click('#join-go'); p.wait_for_function("!document.getElementById('roombar').hidden"); P.append(p)
        if teams:
            for p, t in zip(P, [1, 1, 2, 2]): p.click('#room-teams'); p.click(f'#tp-grid button[data-team="{t}"]')
        tot, pts = [0] * 4, [0, 0]
        def rnd(ls):
            sc = [play(p, l) for p, l in zip(P, ls)]
            for i in range(4): tot[i] += sc[i]
            r, u = sc[0] + sc[1], sc[2] + sc[3]; pts[0] += r >= u; pts[1] += u >= r
            for p in P:
                want = sorted(zip(['Ann', 'Bob', 'Cat', 'Dan'], tot), key=lambda x: (-x[1], x[0])); time.sleep(.4)
                got = p.eval_on_selector_all('#board-total li', "e => e.map(x => [x.querySelector('.nm').firstChild.textContent, +x.querySelector('b').firstChild.textContent])")
                assert got == [list(x) for x in want], (got, want)
                if teams:
                    g = p.eval_on_selector_all('#board-teams li', "e => Object.fromEntries(e.map(x => [x.dataset.team, [+x.querySelector('b').firstChild.textContent, parseInt(x.querySelector('.pts').textContent)]]))")
                    assert g == {'1': [r, pts[0]], '2': [u, pts[1]]}, (g, r, u, pts)
        rnd([0, .5, .9, .3]);  [nxt(p, ('r', 2)) for p in P]
        for p in P: setr(p, 'c', 5)                                             # the group picks another mode and number by hand
        rnd([.1, .2, .3, .1]); [nxt(p, ('c', 6)) for p in P]                    # used to offer the old Rare 2
        for p in P: setr(p, 'r', 12)
        rnd([.5, .1, 0, .2]);  [nxt(p, ('r', 13)) for p in P]
        for p in P: setr(p, 'r', 3)                                             # a lower number than the last announced one
        rnd([.2, 0, .3, .1]);  [nxt(p, ('r', 4)) for p in P]
        # a slow player: the room moves on while Dan is mid-round (and his phone reloads); he still lands where the room is and does not drag it back
        D = P[3]; D.click('#start'); [answer(D, q, .2) for q in range(1, 4)]
        for p in P[:3]: play(p, .1)
        for p in P[:3]: nxt(p, ('r', 5))
        setr(A, 'c', 9)
        D.reload(); D.wait_for_function("document.body.dataset.screen === 'play'"); time.sleep(.5)
        if D.is_visible('#resume'): D.click('#resume-go')
        play(D, .2, 4); nxt(D, ('r', 5)); assert at(A) == ('home', 'c', 9), at(A)
        # the feedback link: last thing on the home and results screens, opens in its own tab, never on the question screen
        for sel, last in (('#home', True), ('#results', True)):
            a = A.locator(sel + ' .fb a'); assert a.count() == 1 and a.get_attribute('target') == '_blank' and 'docs.google.com/forms/d/e/' in a.get_attribute('href')
            assert A.evaluate("s => document.querySelector(s).lastElementChild.className", sel) == 'fb'
        assert A.is_visible('#home .fb a') and A.locator('#play .fb').count() == 0
        for p in P: p.context.close()
    print('next-round tests OK; errors:', errs)
finally: relay.terminate()
raise SystemExit(1 if errs else 0)
