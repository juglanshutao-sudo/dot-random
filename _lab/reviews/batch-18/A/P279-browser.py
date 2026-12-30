import sys,os,json,csv,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);archive=json.loads((p/'evidence/raw.json').read_text());rows=list(csv.DictReader(open(p/'evidence/experiment.csv')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for i,r in enumerate(archive):
   page.select_option('#sample',str(i));state=page.locator('#state').inner_text();assert f"Q={r['Q']}；真值 {r['truth']}" in state
   for id,typ in [('fixed',r['fixed']),('decider',r['decider'])]:
    coords=[[38+224*x,38+224*y] for x,y in r['cross']];s=[38+224*x for x in r['saddle']]
    if typ=='cross':want=[p+s for p in coords]
    elif typ=='A':want=[coords[0]+coords[1],coords[2]+coords[3]]
    else:want=[coords[0]+coords[3],coords[1]+coords[2]]
    actual=page.locator('#'+id+' line').evaluate_all('(ls)=>ls.map(e=>["x1","y1","x2","y2"].map(k=>+e.getAttribute(k)))')
    assert len(want)==len(actual) and all(abs(x-y)<1e-10 for a,b0 in zip(want,actual) for x,y in zip(a,b0))
    bb=page.locator('#'+id+' text').evaluate_all('(els)=>els.map(e=>{let z=e.getBBox();return [z.x,z.y,z.x+z.width,z.y+z.height]})')
    assert all(0<=a<=c<=300 and 0<=b0<=d<=300 for a,b0,c,d in bb)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  with page.expect_download() as d:page.click('#download')
  assert list(csv.DictReader(open(d.value.path())))==rows
  assert not err and not net
  page.close();print(w,'actual all156 case choices, fixed/decider line endpoints and label bboxes, complete CSV')
 b.close()
