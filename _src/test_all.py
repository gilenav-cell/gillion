import os
import json, sys, time
from playwright.sync_api import sync_playwright
r=json.load(open('/home/claude/gillion/rounds_built.json'))
PICK = """([q, w]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); const a = w ? s[s.length - 1] : s[0]; return {t: D.ds[p.ds][a[0]].d, p: a[1]}; }"""
WAITQ = "([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden && document.getElementById('resume').hidden"
errs=[]
def answer(pg, qi, tot, w=0):
    pg.wait_for_function(WAITQ, arg=[qi+1])
    a=pg.evaluate(PICK,[pg.inner_text('#prompt'), w]); pg.fill('#answer', a['t']); pg.press('#answer','Enter')
    pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi+1])
    return tot + a['p']
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    played=0
    for day in [int(x) for x in os.environ.get('GDAYS', '0,1,2').split(',')]:
        pg=b.new_context(viewport={'width':390,'height':844}).new_page(); pg.add_init_script('window.GILLION_FAST = true; window.GILLION_DAY = %d;' % day)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file:///home/claude/gillion/index.html')
        per=pg.evaluate('window.GILLION_DATA.perDay')
        for mode in 'rc':
            pg.click('#mode-'+mode)
            while pg.is_enabled('#round-prev'): pg.click('#round-prev')
            cnt = pg.evaluate("([m, d]) => window.GillionEngine.create(window.GILLION_DATA).round(m, 1, d).count", [mode, day])
            for rnd in range(cnt):
                info = pg.evaluate("([m, n, d]) => { const x = window.GillionEngine.create(window.GILLION_DATA).round(m, n, d); return {turn: x.cycle, row: +x.slots[0].split(':')[1]}; }", [mode, rnd + 1, day])
                row = info['row']                          # a block's first turn is dealt exactly as written; later turns are reshuffled
                pg.click('#start'); tot=0; seenq=set()
                for qi in range(8):
                    pg.wait_for_function(WAITQ, arg=[qi+1]); q=pg.inner_text('#prompt')
                    if info['turn'] == 0: assert q in r[mode][row], (day, mode, rnd, q)
                    assert q not in seenq; seenq.add(q)
                    if (rnd+qi)%5==0:
                        pg.fill('#answer','zzzzqqq'); pg.press('#answer','Enter'); pg.wait_for_selector('#feedback .miss')
                    tot=answer(pg, qi, tot, (rnd+qi)%2)
                    assert pg.inner_text('#bank')==str(tot) or pg.evaluate("document.body.dataset.screen")=='results'
                pg.wait_for_function("document.body.dataset.screen === 'results'")
                assert pg.inner_text('#res-total') == str(tot), (mode, rnd, pg.inner_text('#res-total'), tot)
                assert pg.locator('#res-bag svg').count()==1 and pg.locator('#tower .floor.you').count()==1
                last = rnd == cnt - 1
                want = 'NEXT ROUND' if not last else ('ON TO CLOSEST ROUND 1' if mode == 'r' else 'ALL OF TODAY\u2019S ROUNDS PLAYED')
                assert pg.inner_text('#next-round').upper() == want, pg.inner_text('#next-round')
                pg.click('#next-round'); assert pg.evaluate('document.body.dataset.screen')=='home'
                played+=1
        pg.context.close()
    pg=b.new_context(viewport={'width':390,'height':844}).new_page(); pg.add_init_script('window.GILLION_FAST = true; window.GILLION_DAY = 0;')
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto('file:///home/claude/gillion/index.html')
    print('all', played, 'rounds played OK across 3 days')
    pg.click('#mode-r'); pg.click('#start'); tot=0
    for qi in range(2): tot=answer(pg, qi, tot)
    pg.wait_for_function(WAITQ, arg=[3]); q3=pg.inner_text('#prompt')
    # leaving mid-question: the clock keeps running. Still time left after a reload -> straight back into the same question.
    dl=pg.evaluate("JSON.parse(localStorage.getItem('gillion.game')).dl"); pg.wait_for_timeout(1100); pg.reload()
    pg.wait_for_function(WAITQ, arg=[3]); assert pg.inner_text('#prompt')==q3 and pg.is_hidden('#resume')
    assert pg.inner_text('#bank')==str(tot) and pg.locator('#pips i').count()==8 and int(pg.inner_text('#secs'))<=24
    assert pg.evaluate("JSON.parse(localStorage.getItem('gillion.game')).dl")==dl
    # time ran out while away -> that question scores 0 and the next one waits for a tap
    pg.evaluate("(() => { const o = JSON.parse(localStorage.getItem('gillion.game')); o.dl = Date.now() - 4000; localStorage.setItem('gillion.game', JSON.stringify(o)); })()")
    pg.evaluate("window.addEventListener('pagehide', e => e.stopImmediatePropagation(), true)"); pg.reload(); pg.wait_for_selector('#resume:not([hidden])')
    assert 'Time ran out on question 3' in pg.inner_text('#resume-main') and pg.inner_text('#bank')==str(tot)
    pg.wait_for_timeout(700); assert pg.is_visible('#resume')                                  # nothing starts by itself
    pg.click('#resume-go'); pg.wait_for_function(WAITQ, arg=[4]); assert pg.inner_text('#prompt')!=q3
    for qi in range(3,8): tot=answer(pg, qi, tot)
    pg.wait_for_function("document.body.dataset.screen === 'results'"); assert pg.inner_text('#res-total')==str(tot)
    pg.reload(); pg.wait_for_timeout(200); assert pg.evaluate('document.body.dataset.screen')=='home' and pg.is_hidden('#resume')
    # timeouts: nobody answers
    pt=b.new_context(viewport={'width':390,'height':844}).new_page(); pt.add_init_script('window.GILLION_FAST = true; window.GILLION_QTIME = 90;')
    pt.on('pageerror', lambda e: errs.append(str(e))); pt.goto('file:///home/claude/gillion/index.html')
    pt.click('#start'); pt.wait_for_function("document.body.dataset.screen === 'results'", timeout=20000)
    assert pt.inner_text('#res-total')=='0' and pt.inner_text('#res-rank').lower()=='broke'
    ps=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2).new_page(); ps.add_init_script('window.GILLION_FAST = true;'); ps.goto('file:///home/claude/gillion/index.html')
    ps.click('#start'); t=0
    for qi in range(8): t=answer(ps, qi, t, 0 if qi<5 else 1)
    ps.wait_for_timeout(900); ps.screenshot(path='/home/claude/gillion/shot_res3.png')
    b.close()
print('resume + timeout OK; errors:', errs); sys.exit(1 if errs else 0)
