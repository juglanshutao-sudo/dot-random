"""Reusable independent reviewer helpers for offline browser and candidate model access."""
from pathlib import Path
import sys,os,subprocess,json,hashlib,random
from contextlib import contextmanager
from playwright.sync_api import sync_playwright
def candidate(p, code):
    return json.loads(subprocess.check_output(['node','-'],input=code.encode(),cwd=p))
def sha(p):
    return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
@contextmanager
def page_at(p,width):
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
        ctx=br.new_context(viewport={'width':width,'height':850},offline=True)
        pg=ctx.new_page(); errors=[]; net=[]
        pg.on('pageerror',lambda e:errors.append(str(e)))
        pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
        pg.goto((p/'index.html').as_uri(),timeout=120000)
        yield pg
        assert pg.evaluate('document.documentElement.scrollWidth')<=width,(width,pg.evaluate('document.documentElement.scrollWidth'))
        assert not errors and not net,(errors,net)
        ctx.close();br.close()
def fit(pg,width):
    assert pg.evaluate('document.documentElement.scrollWidth')<=width,(width,pg.evaluate('document.documentElement.scrollWidth'))
