"""Shared browser setup for independent reviewer scripts; copied project cwd."""
from contextlib import contextmanager
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
@contextmanager
def pages():
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
  try:
   yield b
  finally:b.close()
def open_page(b,w):
 p=b.new_page(viewport={'width':w,'height':844},offline=True)
 err=[];req=[]
 p.on('pageerror',lambda e:err.append(str(e)))
 p.on('request',lambda r:req.append(r.url)if r.url.startswith(('http://','https://'))else None)
 p.goto(Path('index.html').resolve().as_uri())
 return p,err,req
def done(p,e,r,w,detail):
 assert not e and not r and p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,e,r,p.evaluate('document.documentElement.scrollWidth'))
 print(w,'PASS',detail,'| zero page errors/external requests/whole-page overflow',flush=True)
 p.close()
