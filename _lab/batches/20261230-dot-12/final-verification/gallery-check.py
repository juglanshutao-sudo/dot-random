from pathlib import Path
import os,re
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[4];assert (r/'index.html').exists()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,height in ((1440,900),(390,844)):
  c=b.new_context(viewport={'width':width,'height':height},offline=True);p=c.new_page();err=[];remote=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);p.goto((r/'index.html').as_uri());assert p.locator('article').count()==193;assert p.locator('#count').inner_text()=='193 项';entries=p.locator('article .primary').evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))');assert len(entries)==193 and len(set(entries))==193 and all((r/e).is_file() for e in entries);thumbs=p.locator('article img').evaluate_all('(els)=>els.map(e=>e.getAttribute("src"))');assert len(thumbs)==193 and all((r/e).is_file() for e in thumbs);p.locator('#search').fill('P192');assert p.locator('#count').inner_text()=='1 项';assert p.locator('article:not(.hidden) h2').inner_text()=='四变量真值棋盘';p.locator('#group').select_option('历史迁移');assert p.locator('#count').inner_text()=='0 项';p.locator('#search').fill('');assert p.locator('#count').inner_text()=='1 项';p.locator('#group').select_option('全部');assert p.locator('#count').inner_text()=='193 项';assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not err,err;assert not remote,remote;c.close();print(width,'193 unique entry links and real screenshots, search/filter and offline width PASS')
 b.close()
