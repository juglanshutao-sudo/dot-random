import os, json, csv, io, math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path.cwd();kind=p.name[:3];errs=[]
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.environ.get("CHROME_BIN","/workspace/shared/dot-random-browser/chromium"),args=["--no-sandbox"])
 t=b.new_page(viewport={"width":1280,"height":1000},accept_downloads=True)
 t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri())
 t.wait_for_function("document.querySelector('#metrics').innerText.length>5")
 initial=t.locator('#metrics').inner_text()
 def dl():
  with t.expect_download() as d:t.click('#export')
  text=Path(d.value.path()).read_text();assert 'Infinity' not in text and 'NaN' not in text
  return list(csv.DictReader(io.StringIO(text)))
 if kind=='p17':
  assert '时间常数' in initial and len(dl())==303
  t.click('#charge');assert '10' in t.locator('#steps').input_value();assert len(dl())==101
  t.click('#discharge');rows=dl();assert float(rows[0]['current_a'])<0
  t.locator('#R').fill('1e-300');assert t.locator('#export').is_disabled();t.click('#run');assert t.locator('#export').is_disabled() and t.locator('#status').get_attribute('data-error') is not None
  t.locator('#R').fill('1000');t.locator('#v0').fill('2');t.locator('#steps').fill('duration_ms,voltage_v\n1000,12\n1500,3\n1000,-4');t.click('#run');t.locator('#cursor').fill('500')
  assert '第 2 段' in t.locator('#info').inner_text()
 elif kind=='p18':
  assert len(dl())==10000
  t.click('#cancelcase');assert '100' in t.locator('#metrics').inner_text()
  t.locator('#parts').fill('name,sign,nominal_mm,tolerance_mm,corr_sign\nA,1,0.1,0,1\nB,1,0.2,0,1')
  t.locator('#lower').fill('0.3');t.locator('#upper').fill('0.3');t.click('#run')
  assert '100' in t.locator('#metrics').inner_text();assert {float(r['gap_mm']) for r in dl()}=={.3}
  t.locator('#lower').fill('0.3000001');assert t.locator('#export').is_disabled();t.click('#run');assert t.locator('#status').get_attribute('data-error') is not None
  t.locator('#parts').fill('name,sign,nominal_mm,tolerance_mm,corr_sign\nA,1,50,0.20,1\nB,-1,26,0.15,-1\nC,-1,23.5,0.15,-1');t.locator('#lower').fill('.2');t.locator('#upper').fill('.8');t.locator('#rho').fill('.6');t.click('#run')
 elif kind=='p19':
  r=dl();assert len(r)>0
  t.locator('#result button').nth(min(1,t.locator('#result button').count()-1)).click()
  t.click('#preset');r=dl();assert all(float(x['ratio'])==2 for x in r)
  t.locator('#minCenter').fill('9999');t.locator('#maxCenter').fill('10000');t.click('#run');assert t.locator('#export').is_disabled()
  t.locator('#mod').fill('1e-300');t.click('#run');assert t.locator('#status').get_attribute('data-error') is not None
  for key,v in [('target','2.65'),('mod','2'),('minCenter','60'),('maxCenter','100'),('maxError','2')]:t.locator('#'+key).fill(v)
  t.click('#run')
 elif kind=='p20':
  assert len(dl())==2
  t.click('#outer');assert '奇异单解' in t.locator('#metrics').inner_text();assert len(dl())==1
  t.click('#origin');assert '无穷多解' in t.locator('#metrics').inner_text();assert t.locator('#export').is_disabled()
  t.locator('#l2').fill('80');assert t.locator('#diagram').inner_html()=='' and t.locator('#export').is_disabled();t.click('#run');assert '不可达' in t.locator('#metrics').inner_text()
  t.locator('#l1').fill('120');t.locator('#x').fill('105');t.locator('#y').fill('75');t.click('#run')
  t.locator('summary').click();t.click('#fk');assert len(dl())==2
  pt=t.evaluate("()=>{let e=document.querySelector('#diagram'),p=e.createSVGPoint();p.x=300+270*50/230;p.y=300-270*40/230;let q=p.matrixTransform(e.getScreenCTM());return [q.x,q.y]}")
  t.mouse.click(*pt);print('clicked coordinates',t.locator('#x').input_value(),t.locator('#y').input_value());assert abs(float(t.locator('#x').input_value())-50)<1 and abs(float(t.locator('#y').input_value())-40)<1
  t.locator('#x').fill('105');t.locator('#y').fill('75');t.click('#run');t.locator('summary').click()
 assert not errs,errs
 assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
 t.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 t.set_viewport_size({'width':390,'height':844});t.wait_for_timeout(100)
 assert t.evaluate('document.documentElement.scrollWidth<=innerWidth'),t.evaluate('[document.documentElement.scrollWidth,innerWidth]')
 t.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 print(json.dumps({'browser':b.version,'actualEntry':initial,'desktop':1280,'mobile':390,'pageErrors':errs,'result':'PASS (core actions/download/invalid and changed inputs/mobile viewport)'},ensure_ascii=False))
 b.close()
