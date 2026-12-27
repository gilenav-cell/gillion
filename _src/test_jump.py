# Tap the round number, type a round, land on it.
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2).new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.add_init_script('window.GILLION_FAST = true;'); pg.goto('file:///home/claude/gillion/index.html'); pg.wait_for_timeout(400)
    box0 = pg.eval_on_selector('.roundbox', 'e => e.getBoundingClientRect().height')
    pg.screenshot(path='shot_jump_0.png', clip={'x': 0, 'y': pg.eval_on_selector('.roundbox', 'e => e.getBoundingClientRect().top') - 20, 'width': 390, 'height': 190})
    count = int(pg.inner_text('#round-note').split(' of ')[1].split(' ')[0])
    pg.click('#round-num'); assert pg.is_visible('#round-type') and not pg.is_visible('#round-num') and pg.evaluate("document.activeElement.id") == 'round-type'
    assert pg.inner_text('#round-note') == 'Type a round from 1 to %d' % count, pg.inner_text('#round-note')
    box1 = pg.eval_on_selector('.roundbox', 'e => e.getBoundingClientRect().height'); assert abs(box0 - box1) < 1, (box0, box1)       # nothing jumps when the box opens
    pg.keyboard.type('1x2'); assert pg.input_value('#round-type') == '12'
    pg.screenshot(path='shot_jump_1.png', clip={'x': 0, 'y': pg.eval_on_selector('.roundbox', 'e => e.getBoundingClientRect().top') - 20, 'width': 390, 'height': 190})
    pg.keyboard.press('Enter'); assert pg.is_visible('#round-num') and not pg.is_visible('#round-type')
    assert pg.inner_text('#round-num') == '12' and pg.inner_text('#start-num') == '12' and pg.inner_text('#round-note').startswith('Round 12 of'), pg.inner_text('#round-note')
    pg.click('#round-num'); pg.keyboard.type('999'); pg.click('#mascot') if pg.query_selector('#mascot') and pg.is_visible('#mascot') else pg.evaluate("document.getElementById('round-type').blur()")
    assert pg.inner_text('#round-num') == '%02d' % count, pg.inner_text('#round-num')                  # past the end lands on the last round
    pg.click('#round-num'); pg.keyboard.press('Escape'); assert pg.inner_text('#round-num') == '%02d' % count and pg.is_visible('#round-num')
    pg.click('#round-num'); pg.evaluate("document.getElementById('round-type').blur()"); assert pg.inner_text('#round-num') == '%02d' % count     # nothing typed: nothing changes
    pg.click('#round-num'); pg.keyboard.type('0'); pg.keyboard.press('Enter'); assert pg.inner_text('#round-num') == '%02d' % count
    pg.click('#round-num'); pg.keyboard.type('7'); pg.click('#round-next'); assert pg.inner_text('#round-num') == '08', pg.inner_text('#round-num')   # typed 7, then the arrow: 8
    pg.click('#round-num'); pg.keyboard.type('3'); pg.click('#start'); pg.wait_for_function("document.body.dataset.screen === 'play' && document.getElementById('play').dataset.phase === 'answer'", timeout=20000)
    assert pg.evaluate("JSON.parse(localStorage.getItem('gillion.v1') || '{}').round") == 3      # typed 3, tapped START: round 3 is the one that starts
    print('jump tests OK; errors', errs); b.close()
