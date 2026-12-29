from pathlib import Path
import os,csv,json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1200,'height':940},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
 assert page.locator('#plots svg').count()==2
 assert page.evaluate('current.ma.valid&&current.mb.valid')
 assert page.evaluate('(()=>{let items=[{id:1,w:10,h:10},{id:2,w:10,h:10}];return !validate(items,{placed:[{...items[0],x:0,y:0},{...items[1],x:5,y:0}],left:[]},20,20)})()')
 assert page.evaluate('JSON.stringify(compare(21,24,"area"))===JSON.stringify(compare(21,24,"area"))')
 page.locator('#bench').click();rows=page.evaluate('rows');assert len(rows)==60 and all(x['valid'] for x in rows);assert any(x['shelfArea']>x['shortArea'] for x in rows)
 (ROOT/'evidence/experiment.json').write_text(json.dumps(rows,indent=2))
 with page.expect_download() as d:page.locator('#exportExperiment').click()
 d.value.save_as(ROOT/'evidence/benchmark.csv');assert len(list(csv.DictReader((ROOT/'evidence/benchmark.csv').open())))==60
 page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
 page.locator('#loadWitness').click();assert page.evaluate('cfg.seed===35&&current.ma.area>current.mb.area')
 with page.expect_download() as d:page.locator('#csv').click()
 d.value.save_as(ROOT/'evidence/witness-layout.csv');r=list(csv.DictReader((ROOT/'evidence/witness-layout.csv').open()));assert len(r)==48
 for m in ['shelf','short']:
  q=[x for x in r if x['method']==m and x['placed']=='1']
  assert len({x['id'] for x in q})==len(q)
  for i,a in enumerate(q):
   x,y,w,h=map(int,[a['x'],a['y'],a['width'],a['height']]);assert 0<=x and 0<=y and x+w<=240 and y+h<=160
   for z in q[i+1:]:
    X,Y,W,H=map(int,[z['x'],z['y'],z['width'],z['height']]);assert not(x<X+W and x+w>X and y<Y+H and y+h>Y)
 page.locator('#count').fill('10');assert page.locator('#csv').is_disabled();page.locator('#order').select_option('arrival');page.locator('#run').click();assert page.evaluate('current.items.length===10')
 page.locator('#seed').fill('');page.locator('#run').click();assert page.locator('#csv').is_disabled() and '填写' in page.locator('#message').inner_text()
 page.locator('#bench').click();assert page.locator('#exportExperiment').is_disabled()
 page.locator('#seed').fill('0');page.locator('#run').click();assert page.evaluate('cfg.seed===0&&current.ma.valid&&current.mb.valid')
 page.locator('#seed').fill('1.5');page.locator('#run').click();assert page.locator('#csv').is_disabled()
 page.locator('#seed').fill('35');page.locator('#run').click()
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth===innerWidth');page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
 assert not errors,errors
 print('PASS 60 paired cases, overlap rejection, deterministic, actual experiment CSV, reverse witness seed35 legal layout independently checked with Python; stale invalidation, blank/fraction seed rejected and explicit zero accepted; no mobile overflow/page errors')
 for k in ['shelfArea','shortArea','shelfCount','shortCount']:print(k,sum(x[k] for x in rows)/len(rows))
 print('wins (short/shelf/tie)',sum(x['shortArea']>x['shelfArea'] for x in rows),sum(x['shortArea']<x['shelfArea'] for x in rows),sum(x['shortArea']==x['shelfArea'] for x in rows))
 b.close()
