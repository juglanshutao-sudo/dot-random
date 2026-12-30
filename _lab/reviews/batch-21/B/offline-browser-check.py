"""Independent smoke check. Call on a temporary copied project only."""
import json, sys, hashlib, os
from pathlib import Path
from playwright.sync_api import sync_playwright
file=Path(sys.argv[1]).resolve()
results=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv("CHROME_BIN","/usr/bin/chromium"),args=['--no-sandbox'])
    for v in [(1440,900),(320,844)]:
        ctx=b.new_context(viewport={'width':v[0],'height':v[1]},offline=True)
        page=ctx.new_page(); errors=[]; requests=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
        page.goto(file.as_uri(),wait_until='load');page.wait_for_timeout(100)
        size=page.evaluate('''() => ({viewport:innerWidth,document:document.documentElement.scrollWidth,body:document.body.scrollWidth,buttons:document.querySelectorAll('button').length,text:document.body.innerText.slice(0,120)})''')
        results.append(dict(viewport=v,size=size,errors=errors,external_requests=requests))
        ctx.close()
    b.close()
print(json.dumps(dict(sha256=hashlib.sha256(file.read_bytes()).hexdigest(),results=results),ensure_ascii=False))
assert all(not x['errors'] and not x['external_requests'] and x['size']['document']<=x['size']['viewport'] for x in results),results
