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
    with server([sys.executable,'-m','rag_app.run','serve','--port','{port}'],REPO,'/health') as base:
        page=browser.new_page()
        chunk={'id':'pg18-test-001','text':'HAVING filters groups after calculating totals.','source_url':'https://www.postgresql.org/docs/18/tutorial-agg.html'}
        def response(route):
            q=route.request.post_data_json['question']
            supported='filter groups' in q
            route.fulfill(json={'status':'generated' if supported else 'insufficient_evidence','message':'Answer generated. Check its citations.' if supported else 'Insufficient evidence: no supporting source citation was provided.','answer':'Use HAVING [pg18-test-001].' if supported else 'The supplied evidence does not contain Amazon targets.','retrieved_chunks':[chunk],'sources':[]})
        page.route('**/ask',response)
        page.goto(base)
        page.locator('#question').fill('What was Amazon?s internal DEA target last week?')
        page.get_by_role('button',name='Generate an answer',exact=True).click()
        expect(page.locator('#status')).to_contain_text('Insufficient evidence')
        expect(page.get_by_text(chunk['text'],exact=True)).not_to_be_visible()
        page.get_by_text('Retrieval candidates ? not supporting evidence',exact=True).click()
        expect(page.get_by_text(chunk['text'],exact=True)).to_be_visible()
        passed('RAG #3: unsupported UI fixture clearly refuses; unrelated candidates collapsed and labeled')
        page.locator('#question').fill('How do I filter groups after calculating totals?')
        page.get_by_role('button',name='Generate an answer',exact=True).click()
        expect(page.locator('#status')).to_contain_text('Answer generated')
        page.locator('.citation-link').click()
        expect(page.locator('#evidence-pg18-test-001')).to_be_visible()
        page.evaluate("() => { const target=document.createElement('div'); target.id='abbreviated-test'; document.body.append(target); answerText(target,'Use HAVING [pg18-test-001, 002].',[{id:'pg18-test-001'},{id:'pg18-test-002'}]); }")
        expect(page.locator('#abbreviated-test .citation-link')).to_have_count(2)
        page.set_viewport_size({'width':390,'height':844})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.screenshot(path=str(QA/'rag-review-fixes.png'),full_page=True)
        passed('RAG #3: supported HAVING UI fixture retains working citation and narrow layout')
    browser.close()
print("Screenshots:", QA)
