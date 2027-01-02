# The world board when the relay comes back empty: it keeps trying, never says "0 players" while it looks, and remembers scores it has seen.
import subprocess, time, json
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'; errs = []
def rec(i, n, r, c): return json.dumps({'g': 1, 'id': i, 'n': n, 'p': r + c, 'r': r, 'c': c, 'ts': int(time.time() * 1000) - 60000, 'a': [''] * 10})
def seed(port):
    js = "const c=require('mqtt').connect('ws://127.0.0.1:%d');c.on('connect',()=>{let k=0;const go=(t,b)=>c.publish(t,b,{qos:1,retain:true},()=>{if(++k===2)c.end()});go('gillion/v1/daily/4001/AAAAAAAA',%s);go('gillion/v1/daily/4001/BBBBBBBB',%s)})" % (port, json.dumps(rec('AAAAAAAA', 'Ann', 200, 250)), json.dumps(rec('BBBBBBBB', 'Bob', 150, 150)))
    subprocess.run(['node', '-e', js], check=True, timeout=20)
def ctx(b, port):
    c = b.new_context(viewport={'width': 390, 'height': 844}); c.add_init_script("window.GILLION_FAST=true;window.GILLION_BROKERS=['ws://127.0.0.1:%d'];window.GILLION_DAY=4001;window.GILLION_ATRAW=[];window.GILLION_WBWAIT=700;" % port); return c
def daily(pg): pg.evaluate("document.getElementById('home').querySelector('[id*=daily],[id*=dly]').click()")
rows = "[...document.querySelectorAll('#dly-board li:not(.empty):not(.gap)')].map(x=>x.innerText.replace(/\\s+/g,' '))"
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    r = subprocess.Popen(['node', 'broker_flaky.js', '8781', '3']); time.sleep(1.2)
    try:
        seed(8781); pg = ctx(b, 8782).new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(URL); daily(pg)
        pg.wait_for_function("document.body.dataset.screen==='daily'"); pg.wait_for_timeout(900)
        t = pg.inner_text('#dly-status'); assert '0 players' not in t, t
        pg.wait_for_function("document.querySelectorAll('#dly-board li:not(.empty)').length===2", timeout=15000); got = pg.evaluate(rows); assert 'Ann' in got[0] and 'Bob' in got[1], got
        assert '2 players' in pg.inner_text('#dly-status'), pg.inner_text('#dly-status')
    finally: r.terminate(); r.wait()
    # now every connection is empty: the scores seen before stay; a new phone ends on an honest empty board
    r = subprocess.Popen(['node', 'broker_flaky.js', '8781', '999']); time.sleep(1.2)
    try:
        pg.wait_for_timeout(400); pg.reload(); daily(pg); pg.wait_for_timeout(1500); got = pg.evaluate(rows); assert len(got) == 2, got
        q = ctx(b, 8782).new_page(); q.on('pageerror', lambda e: errs.append(str(e))); q.goto(URL); daily(q); q.wait_for_function("document.getElementById('dly-status').textContent.indexOf('0 players')>=0", timeout=20000)
        assert 'No scores yet' in q.inner_text('#dly-board')
    finally: r.terminate()
print('flaky relay tests OK; errors:', errs); raise SystemExit(1 if errs else 0)
