#!/usr/bin/env python3
"""Smoke test for the Roam prototype.

Setup (once):  pip install playwright && playwright install chromium
Run:           python3 tools/smoke_test.py

It serves ../prototype on a local port, blocks all outside network (fonts, tiles, Wikipedia),
and checks the main flows. Exits with 1 if anything fails.
"""
import base64, functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'prototype')
PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==')
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': 'x-requested-with'}
results = []

def check(name, ok, detail=''):
    results.append(ok); print(('PASS ' if ok else 'FAIL ') + name + (f'  ({detail})' if detail and not ok else ''))

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def block_outside(page):
    def tiles(route):
        if route.request.method == 'OPTIONS': return route.fulfill(status=204, headers=CORS)
        route.fulfill(status=200, content_type='image/png', headers=CORS, body=PNG)
    page.route('https://tile.openstreetmap.org/**', tiles)
    for u in ['https://en.wikipedia.org/**', 'https://server.arcgisonline.com/**', 'https://fonts.googleapis.com/**', 'https://fonts.gstatic.com/**']:
        page.route(u, lambda r: r.abort())

def main():
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{server.server_address[1]}/index.html'
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 1440, 'height': 900}); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); block_outside(pg)
        pg.goto(base); pg.wait_for_selector('.htabbar'); pg.wait_for_timeout(500)
        check('home tabs', pg.eval_on_selector_all('.htabbar .tab', 'els => els.map(e => e.textContent.trim())') == ['Feed', 'Map', 'Friends', 'Agent', 'About'])
        check('no sample people or posts', pg.locator('.post').count() == 0 and 'Sign up' in pg.inner_text('#feedposts') + pg.inner_text('.feedwrap'))
        check('no Demo trip button for visitors', pg.locator('[data-act=demo]').count() == 0)
        pg.click('[data-act=signup]'); pg.click('.modal button[type=submit]')
        check('signup asks for a name first', 'name' in pg.inner_text('#su-err').lower())
        pg.fill('#su-n', 'Test Student'); pg.fill('#su-e', 'test@example.com'); pg.fill('#su-p', 'short'); pg.click('.modal button[type=submit]')
        check('signup wants a longer password', '8' in pg.inner_text('#su-err'))
        pg.fill('#su-p', 'long-enough-1'); pg.click('.modal button[type=submit]')
        check('signup needs the 13+ box ticked', '13' in pg.inner_text('#su-err'))
        pg.click('.modal [data-act=login]'); check('login form opens from signup', pg.locator('#li-e').count() == 1)
        pg.click('.modal [data-act=close]')
        pg.click('.tab[data-t=friends]'); check('signed-out Friends tab asks to sign up', 'Sign up to add friends' in pg.inner_text('.friendspage'))
        pg.click('.tab[data-t=map]'); pg.wait_for_function('window.__roamMap'); pg.wait_for_timeout(400)
        check('map has no sample friends or trip pin', 'No friends' in pg.inner_text('#mapside') and 'Spring Break' not in pg.inner_text('#map'))
        pg.goto(base + '?dev=1'); pg.wait_for_selector('.htabbar'); pg.wait_for_timeout(300)
        pg.click('.tab[data-t=feed]'); pg.click('.feedside [data-act=open-trip]'); pg.wait_for_selector('.stops')
        check('sample trip day 1 has 6 stops (2 are options)', pg.locator('.stops .stop').count() == 6 and pg.locator('.stop.pending').count() == 2)
        check('three open votes in the side panel', pg.locator('.side .prop.open').count() == 3)
        check('every stop says where it came from', pg.locator('.stops .stop .from').count() == 6)
        pg.click('.prop.open >> nth=0 >> [data-act=vote][data-v=y]'); pg.wait_for_timeout(300)
        check('approving a vote turns an option into a stop', pg.locator('.stop.pending').count() == 1)
        pg.click('.tab[data-t=agent]'); 
        pg.fill('#agentq', 'What is on day 2?'); pg.press('#agentq', 'Enter'); pg.wait_for_selector('.alist', timeout=5000)
        check('agent answers the question asked (day 2 plan)', 'Louvre' in pg.inner_text('.chatlog .alist'))
        pg.fill('#agentq', 'Are we over budget?'); pg.press('#agentq', 'Enter'); pg.wait_for_function("document.querySelector('.chatlog').innerText.includes('per person')", timeout=5000)
        check('agent answers the budget question', '$450' in pg.inner_text('.chatlog'))
        pg.click('.asuggest .chipbtn >> nth=4'); pg.wait_for_selector('.aopt', timeout=5000); pg.click('.aopt [data-act=agent-book] >> nth=0')
        for who in ['m0', 'm1']:
            pg.select_option('#agentside select', who); pg.click('.chatlog .prop.open [data-act=vote][data-v=y]'); pg.wait_for_timeout(200)
        pg.click('[data-act=agent-votes]'); pg.click('.daychip >> nth=2'); pg.wait_for_timeout(300)
        check('agent booking needs a group vote, then shows as booked', pg.locator('.chip.booked').count() >= 1)
        pg.click('.tab[data-t=saved]')
        pg.fill('#urlin', 'Check this https://www.instagram.com/reel/Cabc123xyz/?igsh=abc&utm_source=qr'); pg.wait_for_timeout(150)
        check('reel link is recognised as an Instagram Reel', 'Reel' in pg.inner_text('#srcchip'))
        pg.fill('#pn', 'Rooftop bar from a reel'); pg.click('form[data-form=link] button[type=submit]'); pg.wait_for_selector('.pcard')
        check('reel is saved with a clean link', pg.locator('.pcard a[href="https://www.instagram.com/reel/Cabc123xyz/"]').count() == 1)
        pg.click('.pcard [data-act=saved-preview]')
        check('reel preview embeds the Instagram page', pg.locator('iframe.igembed[src*="instagram.com/reel/Cabc123xyz/embed"]').count() == 1)
        sw = pg.evaluate('navigator.serviceWorker.ready.then(r => !!r.active)')
        check('service worker is active', sw is True)
        check('no JavaScript errors on desktop', not errs, '; '.join(errs[:3]))
        m = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); mp = m.new_page(); merrs = []
        mp.on('pageerror', lambda e: merrs.append(str(e))); block_outside(mp)
        mp.goto(base + '?dev=1'); mp.wait_for_selector('.htabbar'); mp.wait_for_timeout(400)
        check('phone: feed fits the screen', mp.evaluate('document.documentElement.scrollWidth') <= 390)
        mp.click('.feedside [data-act=open-trip]'); mp.wait_for_selector('.stops')
        check('phone: trip page fits the screen', mp.evaluate('document.documentElement.scrollWidth') <= 390)
        check('no JavaScript errors on phone', not merrs, '; '.join(merrs[:3]))
        b.close()
    server.shutdown()
    print(f'\n{sum(results)}/{len(results)} checks passed')
    sys.exit(0 if all(results) else 1)

if __name__ == '__main__':
    main()
