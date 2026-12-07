"""AI-written local browser regressions; synthetic data, no paid model calls.
Requires Playwright and its Chromium browser. Run directly with Python.
"""
from contextlib import contextmanager
from datetime import datetime, timezone
import http.cookiejar
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
from urllib.request import Request, urlopen, build_opener, HTTPCookieProcessor
from playwright.sync_api import sync_playwright, expect
REPO=Path(__file__).resolve().parents[1]
ROOT=REPO/'unused-portfolio-sentinel'
QA=Path(tempfile.mkdtemp(prefix='review-browser-'))
results=[]
def passed(name):
    results.append(name)
    print('PASS',name,flush=True)
@contextmanager
def server(command, directory, health, overrides=None):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    base = f'http://127.0.0.1:{port}'
    environment = dict(os.environ)
    environment.update(overrides or {})
    environment.update({'OPENAI_API_KEY': '', 'OPENAI_MODEL': '', 'PYTHONUTF8': '1'})
    command = [part.replace('{port}', str(port)) for part in command]
    if directory == ROOT:
        environment.update(APP_MODE='development', APP_ORIGIN=base,
                           APP_DATABASE=str(QA / 'portfolio.sqlite3'),
                           APP_SECRET='disposable-browser-test-key-' + 'a' * 40,
                           STUDIO_LIVE_RELOAD='0')
    with tempfile.TemporaryFile(mode='w+b') as log:
        process = subprocess.Popen(command, cwd=directory, env=environment, stdout=log, stderr=log)
        try:
            for _ in range(80):
                if process.poll() is not None:
                    raise RuntimeError('Local preview exited: ' + str(directory))
                try:
                    with urlopen(base + health, timeout=1) as response:
                        if response.status == 200:
                            break
                except OSError:
                    time.sleep(.15)
            else:
                raise RuntimeError('Local preview not ready: ' + str(directory))
            yield base
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()



with sync_playwright() as pw:
    browser=pw.chromium.launch()
    group=REPO
    with server([sys.executable,'-X','utf8','component/preview.py','--shared-checkout',str(Path(sys.argv[1]).resolve()),'--port','{port}'],group,'/review.html') as base:
        page=browser.new_page()
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(base+'/review.html?demo=snapshot')
        expect(page.locator('#summary')).to_contain_text('6 cited extract(s)')
        page.route('**/reader-sample.json',lambda r:r.fulfill(status=503,body='Unavailable'))
        page.get_by_role('button',name='Reload evidence').click()
        expect(page.locator('#status')).to_contain_text('HTTP 503')
        page.locator('#filters').evaluate("f=>f.dispatchEvent(new Event('submit',{cancelable:true}))")
        expect(page.locator('#materials article')).to_have_count(0)
        page.unroute('**/reader-sample.json')
        page.get_by_role('button',name='Reload evidence').click()
        expect(page.locator('#summary')).to_contain_text('6 cited extract(s)')
        passed('Group #1: failed snapshot reload/filter cannot restore old evidence; recovery works')
        for suffix in ('?library=bad%21','?library=','?library=unknown_valid_ID',''):
            page.goto(base+'/review.html'+suffix)
            expect(page.locator('#status')).not_to_have_text('Loading permitted published evidence?')
            expect(page.locator('#materials article')).to_have_count(0)
            expect(page.locator('#summary')).to_contain_text('No loaded evidence')
        passed('Group #3: malformed, empty, unknown IDs and no explicit mode never load a sample')
        teacher=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))
        def request(path,payload=None):
            raw=None if payload is None else json.dumps(payload).encode()
            with teacher.open(Request(base+path,data=raw,headers={} if raw is None else {'Content-Type':'application/json'})) as response:
                return json.load(response)
        workspace=request('/api/workspace',{})['workspace']
        fixture=request('/api/fixture');fixture['permitted']=True
        source=request('/api/import',fixture)
        for fmt in ('guide','questions'):
            draft=request('/api/prepare',{'source':source['id'],'format':fmt})
            request('/api/drafts/'+draft['id']+'/review',{'action':'approve','checked':True,'note':'AI automated regression on synthetic fixture; not human retry.'})
        page.goto(base+'/review.html?library='+workspace)
        expect(page.locator('#summary')).to_contain_text('2 material(s), 12 cited extract(s)')
        cards=page.locator('#materials article')
        assert cards.nth(0).locator('.question').count()+cards.nth(1).locator('.question').count()==6
        for card in cards.all():
            if card.locator('.question').count():
                card.locator('summary').first.click()
                expect(card.locator('.question').first).to_be_visible()
                expect(card.get_by_text('Published learning prompt; not a source quotation.').first).to_be_visible()
                expect(card.locator('.comparison').first).to_be_visible()
        page.locator('#query').fill('Explain this passage in your own words')
        page.get_by_role('button',name='Apply filters').click()
        expect(page.locator('#summary')).to_contain_text('1 material(s)')
        passed('Group #2: real backend question prompts render, retain context/citations and are searchable; guide unchanged')
        page.locator('#query').fill('')
        page.get_by_role('button',name='Apply filters').click()
        request('/api/sources/'+source['id']+'/revise',{'text':fixture['text']+'\n\nSynthetic corrected material.','version':1})
        page.route('**/api/library/*',lambda r:r.abort())
        page.get_by_role('button',name='Reload evidence').click()
        expect(page.locator('#summary')).to_contain_text('Please retry')
        page.locator('#filters').evaluate("f=>f.dispatchEvent(new Event('submit',{cancelable:true}))")
        expect(page.locator('#materials article')).to_have_count(0)
        page.unroute('**/api/library/*')
        page.get_by_role('button',name='Reload evidence').click()
        expect(page.locator('#summary')).to_contain_text('0 material(s)')
        passed('Group #1/#3: anonymous valid live load; withdrawal plus network failure never revives stale content')
        page.goto(base+'/review.html?demo=snapshot')
        expect(page.locator('#summary')).to_contain_text('6 cited extract(s)')
        page.set_viewport_size({'width':390,'height':844})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.screenshot(path=str(QA/'group-review-fixes.png'),full_page=True)
        assert not errors,errors
        passed('Group: explicit snapshot remains usable at 390px with no script errors')
        page.close()
    browser.close()
print("Screenshots:", QA)
