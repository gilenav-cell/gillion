import sys, json
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
errors = []
def new_page(b, init):
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, has_touch=True, is_mobile=True)
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    pg = ctx.new_page(); pg.add_init_script(init)
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errors.append('console: ' + m.text) if m.type == 'error' and 'fonts' not in m.text and 'ERR_' not in m.text else None)
    pg.goto(URL); return pg
PICK = """([q, how]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q), ents = D.ds[p.ds];
  const sorted = p.a.slice().sort((a, b) => b[1] - a[1]); const a = how === 'best' ? sorted[0] : how === 'worst' ? sorted[sorted.length - 1] : sorted[Math.floor(sorted.length / 2)];
  const e = ents[a[0]]; const alias = e.k[e.k.length - 1];
  return { text: how === 'mid' ? alias : e.d, pts: window.GillionEngine.create(D).judge(p, how === 'mid' ? alias : e.d).pts }; }"""
played = 0
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = new_page(b, 'window.GILLION_FAST = true;')
    assert pg.inner_text('#round-num') == '01' and pg.get_attribute('#mode-r', 'aria-checked') == 'true'
    for mode in ['r', 'c']:
        pg.click('#mode-' + mode)
        assert pg.evaluate('document.body.dataset.mode') == mode
        nrounds = pg.evaluate('window.GILLION_DATA.rounds.%s.length' % mode)
        for rnd in range(1, nrounds + 2):           # one past the end to prove wrap-around works
            assert pg.inner_text('#round-num') == '%02d' % rnd, (pg.inner_text('#round-num'), rnd)
            pg.click('#start')
            expect, total = [], 0
            for qi in range(8):
                pg.wait_for_function("([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden", arg=[qi + 1])
                q = pg.inner_text('#prompt')
                how = ['best', 'mid', 'worst'][(rnd + qi) % 3]
                if (rnd + qi) % 4 == 0:              # a wrong guess first must not score or end the question
                    pg.fill('#answer', 'zzzzqqq'); pg.press('#answer', 'Enter')
                    pg.wait_for_selector('#feedback .miss')
                    assert pg.evaluate("document.getElementById('play').dataset.phase") == 'answer'
                a = pg.evaluate(PICK, [q, how])
                pg.fill('#answer', a['text'])
                if qi % 2: pg.press('#answer', 'Enter')
                else: pg.click('#lock')
                expect.append(a['pts']); total += a['pts']
                pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1])
            pg.wait_for_function("document.body.dataset.screen === 'results'")
            assert pg.inner_text('#res-total') == str(total), (mode, rnd, pg.inner_text('#res-total'), total)
            got = [int(x) for x in pg.eval_on_selector_all('#recap .p', 'els => els.map(e => e.textContent)')]
            assert got == expect, (mode, rnd, got, expect)
            assert pg.locator('#tower .floor.you').count() == 1 and pg.locator('#tower .floor').count() == 6
            played += 1
            if rnd == 1:
                pg.click('#copy'); pg.wait_for_function("document.getElementById('copy').textContent !== 'Copy my result'")
            pg.click('#next-round')
            assert pg.evaluate('document.body.dataset.screen') == 'home'
        assert 'repeat' in pg.inner_text('#round-note')
        for _ in range(nrounds + 1): pg.click('#round-prev')
    # scorekeeper
    pg.click('#open-scores')
    for n in ['Gil', 'Ciana', 'Dana']:
        pg.fill('#player-name', n); pg.press('#player-name', 'Enter')
    assert pg.locator('#standings .row').count() == 3
    for i, v in enumerate([410, 655, 300]):
        pg.fill('#score-%d' % i, str(v))
    pg.click('.sc-title')
    pg.wait_for_function("document.querySelector('#standings .row .pname').firstChild.textContent === 'Ciana'")
    assert pg.eval_on_selector_all('#standings .ptotal', 'e => e.map(x => x.textContent)') == ['655', '410', '300']
    pg.click('#sc-back'); pg.click('#round-next'); pg.click('#open-scores')
    pg.fill('#score-0', '500'); pg.click('.sc-title')
    pg.wait_for_function("document.querySelector('#standings .row .pname').firstChild.textContent === 'Gil'")
    assert pg.eval_on_selector_all('#standings .ptotal', 'e => e.map(x => x.textContent)') == ['910', '655', '300']
    assert 'Gil with 500' in pg.inner_text('#sc-winner') or pg.is_hidden('#sc-winner')
    assert pg.inner_text('#standings .pname i') == 'YOU'
    pg.click('#sc-back')                                   # play a round: my bankroll must fill in by itself
    rn = pg.inner_text('#round-num'); pg.click('#start'); mine = 0
    for qi in range(8):
        pg.wait_for_function("([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden", arg=[qi + 1])
        a = pg.evaluate(PICK, [pg.inner_text('#prompt'), 'best']); pg.fill('#answer', a['text']); pg.press('#answer', 'Enter'); mine += a['pts']
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1])
    pg.wait_for_function("document.body.dataset.screen === 'results'"); assert mine == 800
    pg.click('#res-scores')
    assert pg.input_value('#score-0') == '800', pg.input_value('#score-0')
    assert pg.inner_text('#sc-back') == 'NEXT ROUND' and pg.is_visible('#sc-results')
    pg.fill('#score-1', '800'); pg.click('.sc-title'); pg.wait_for_timeout(120)
    assert 'tied' in pg.inner_text('#sc-winner').lower() and 'Gil and Ciana' in pg.inner_text('#sc-winner') or 'Ciana and Gil' in pg.inner_text('#sc-winner'), pg.inner_text('#sc-winner')
    pg.fill('#score-1', '650'); pg.click('.sc-title'); pg.wait_for_timeout(120)
    assert 'Gil with 800' in pg.inner_text('#sc-winner')
    pg.click('#sc-results'); assert pg.evaluate('document.body.dataset.screen') == 'results'
    pg.click('#res-scores'); pg.click('#sc-back')
    assert pg.evaluate('document.body.dataset.screen') == 'home' and int(pg.inner_text('#round-num')) == int(rn) + 1
    pg.click('#round-prev'); pg.click('#open-scores'); assert pg.inner_text('#sc-back') == 'BACK TO THE GAME'
    assert pg.eval_on_selector_all('#standings .ptotal', 'e => e.map(x => x.textContent)') == ['1710', '1305', '300']
    pg.fill('#player-name', 'gil'); pg.press('#player-name', 'Enter'); assert pg.locator('#standings .row').count() == 3   # no duplicate names
    pg.fill('#player-name', '')
    pg.reload(); pg.click('#open-scores')            # survives a reload
    assert pg.eval_on_selector_all('#standings .ptotal', 'e => e.map(x => x.textContent)') == ['1710', '1305', '300']
    pg.click('#sc-reset'); pg.click('#sc-reset'); assert pg.locator('#standings .row').count() == 0
    # nobody answers: every question times out, score 0, rank Broke
    pt = new_page(b, 'window.GILLION_FAST = true; window.GILLION_QTIME = 90;')
    pt.click('#start'); pt.wait_for_function("document.body.dataset.screen === 'results'", timeout=20000)
    assert pt.inner_text('#res-total') == '0' and pt.inner_text('#res-rank').lower() == 'broke'
    assert pt.locator('#recap li').count() == 8
    # real-speed look: screenshots of home, a reveal, results, scorekeeper
    ps = new_page(b, '')
    ps.screenshot(path='shot_home.png')
    ps.click('#start'); ps.wait_for_function("document.getElementById('play').dataset.phase === 'answer' && document.getElementById('countdown').hidden", timeout=8000)
    ps.fill('#answer', 'Narnia'); ps.press('#answer', 'Enter'); ps.wait_for_timeout(350); ps.screenshot(path='shot_miss.png')
    a = ps.evaluate(PICK, [ps.inner_text('#prompt'), 'best']); ps.fill('#answer', a['text']); ps.press('#answer', 'Enter'); ps.wait_for_timeout(500)
    ps.screenshot(path='shot_reveal.png')
    for qi in range(1, 8):
        ps.wait_for_function("([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8'", arg=[qi + 1], timeout=8000)
        a = ps.evaluate(PICK, [ps.inner_text('#prompt'), ['best', 'mid', 'worst'][qi % 3]]); ps.fill('#answer', a['text']); ps.press('#answer', 'Enter')
    ps.wait_for_function("document.body.dataset.screen === 'results'", timeout=8000); ps.wait_for_timeout(900)
    ps.screenshot(path='shot_results.png', full_page=True)
    ps.click('#res-scores')
    for n in ['Gil', 'Ciana']:
        ps.fill('#player-name', n); ps.press('#player-name', 'Enter')
    ps.fill('#score-1', '610'); ps.fill('#player-name', 'Dana'); ps.press('#player-name', 'Enter'); ps.fill('#score-2', '290'); ps.click('.sc-title'); ps.wait_for_timeout(250)
    ps.screenshot(path='shot_scores.png')
    b.close()
print('rounds played start to finish:', played, '| errors:', errors[:5])
sys.exit(1 if errors else 0)
