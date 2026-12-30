import sys,os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);archive=json.loads((p/'evidence/experiment.json').read_text());rows=list(csv.DictReader(open(p/'evidence/experiment.csv')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport=dict(width=w,height=900),offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for r in archive:
   page.select_option('#case',str(r['id']))
   for id,k,ek in [('ear','em','e'),('fan','fm','f')]:
    pols=page.locator(f'#{id} polygon').all()
    want=r[ek]+[r['p']];assert len(pols)==len(want)
    for el,p1 in zip(pols,want):assert el.get_attribute('points')==' '.join(','.join(str(10+10*x) for x in pt) for pt in p1)
    for stat in ['n','area2','signed2','nonpositive','zero','gap','overlap','outside','skipped','sampled']:assert int(page.locator(f'#{k} [data-k="{stat}"]').inner_text())==r[id][stat]
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  with page.expect_download() as d:page.click('#export')
  assert list(csv.DictReader(open(d.value.path())))==rows
  assert not err and not net
  page.close();print(w,'real all40 cases selection, polygon coordinate arrays and all visible metrics/CSV, no error/network/overflow')
 b.close()
