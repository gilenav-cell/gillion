# Keyboard-up fit survey: for every question in the bank, at several phone sizes with the keyboard showing,
# is the street scene (the character) on screen, how tall is it, and does everything down to the answer box fit above the keyboard?
# usage: python3 kbfit.py [index.html]      prints one line per phone
import sys, json
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/' + (sys.argv[1] if len(sys.argv) > 1 else 'index.html')
VV = """(() => { const L = []; let h = null;
  const fake = { get height() { return h == null ? window.innerHeight : h; }, get width() { return window.innerWidth; }, get offsetTop() { return window.__vvTop || 0; }, get offsetLeft() { return 0; }, get scale() { return 1; },
    addEventListener(t, f) { L.push([t, f]); }, removeEventListener() {} };
  Object.defineProperty(window, 'visualViewport', { get() { return fake; }, configurable: true });
  window.__kb = hh => { h = hh; L.forEach(([t, f]) => { if (t === 'resize') f(new Event('resize')); }); };
})();"""
PHONES = [('iPhone SE', 375, 667, 300), ('iPhone 13 mini', 375, 812, 370), ('iPhone 14/15', 390, 844, 400), ('iPhone 16', 393, 852, 410), ('iPhone Pro Max', 430, 932, 470),
          ('Pixel 7 (tall keyboard)', 412, 785, 420), ('Pixel 7', 412, 785, 455), ('Galaxy S (360 wide)', 360, 740, 400), ('Pixel 7, no keyboard', 412, 785, 785)]
SURVEY = """async (vh) => {
  const D = window.GILLION_DATA, sc = document.getElementById('scene'), form = document.getElementById('answer-form'), pr = document.getElementById('prompt');
  const seen = new Set(), out = { n: 0, off: 0, cut: 0, hs: [], worst: [] };
  window.__kb(vh);
  for (const p of D.prompts) { if (seen.has(p.q)) continue; seen.add(p.q);
    pr.textContent = p.q; document.getElementById('q-cat').textContent = p.c || '';
    window.dispatchEvent(new Event('resize'));
    const off = sc.classList.contains('off'), h = off ? 0 : sc.getBoundingClientRect().height, fb = form.getBoundingClientRect().bottom + window.scrollY;
    out.n++; if (off) out.off++; if (fb > vh + 0.5) out.cut++; out.hs.push(Math.round(h));
    if (off || fb > vh + 0.5) { if (out.worst.length < 3) out.worst.push([p.q.length, Math.round(fb - vh), p.q.slice(0, 60)]); }
  }
  out.hs.sort((a, b) => a - b); const q = f => out.hs[Math.floor((out.hs.length - 1) * f)];
  return { n: out.n, off: out.off, cut: out.cut, min: q(0), p10: q(0.1), med: q(0.5), p90: q(0.9), worst: out.worst };
}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for name, w, h, vh in PHONES:
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2); pg = ctx.new_page()
        pg.add_init_script(VV + "window.GILLION_QTIME = 600000;")
        pg.goto(URL); pg.wait_for_timeout(300)
        pg.click('#mode-c'); pg.click('#start')
        pg.wait_for_function("document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === '1/8' && document.getElementById('countdown').hidden && document.getElementById('prompt').textContent !== 'Get ready'", timeout=15000)
        r = pg.evaluate(SURVEY, vh)
        print(f"{name:26s} {w}x{h} visible {vh}: questions {r['n']} | scene hidden {r['off']} ({100*r['off']//r['n']}%) | answer box cut off {r['cut']} | scene height min {r['min']} p10 {r['p10']} median {r['med']} p90 {r['p90']}", r['worst'][:1])
        ctx.close()
    b.close()
