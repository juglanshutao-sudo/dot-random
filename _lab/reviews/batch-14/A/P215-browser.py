import sys,os,csv,json,math
from pathlib import Path
from playwright.sync_api import sync_playwright
import numpy as np
ns={};exec(Path(__file__).with_name('P215-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());raw=list(csv.DictReader(open(p/'evidence/experiment.csv')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri());num=0
  for cid in [1,4,7,12,18,24]:
   c=rows[cid-1];page.select_option('#case',str(cid));page.locator('#sample').focus();page.keyboard.press('Home');assert '点 0' in page.locator('#point').inner_text();page.keyboard.press('End');assert '点 152' in page.locator('#point').inner_text()
   for box,tag in [('am','Affine'),('cm','Correct')]:
    val=float(page.locator(f'#{box} [data-k="max"]').inner_text());assert abs(val-c['max'+tag])<=5e-6*max(1,c['max'+tag])
   dims=page.locator('#affine').evaluate('e=>[e.width,e.height]');N=dims[0];assert dims==[256,256]
   sample_xy=[];pred=[[],[]]
   for x in range(9,N-5,13):
    for y in range(9,N-5,13):
     P=np.array([2*(x+.5)/N-1,1-2*(y+.5)/N]);a,t,xyz,bary=ns['oracle'](c['screen'],c['depth'],P)
     # Avoid the intentionally antialiased polygon outline and red selected marker.
     if min(abs(bary))<.04 or np.linalg.norm(P-np.array(c['samples'][152]['P']))<.08:continue
     if min(bary)<0:cs=[[234,232,219]]*2
     else:
      if any(abs(v*10-round(v*10))<.001 for v in np.r_[a,t]):continue
      cs=[[46,92,110] if (math.floor(u*10)+math.floor(v*10))%2 else [229,173,76] for u,v in (a,t)]
     sample_xy.append([x,y])
     for j in range(2):pred[j].append(cs[j])
   for j,id in enumerate(['affine','correct']):
    actual=page.locator('#'+id).evaluate('(el,pts)=>pts.map(([x,y])=>Array.from(el.getContext("2d").getImageData(x,y,1,1).data).slice(0,3))',sample_xy)
    assert actual==pred[j],(cid,id,next((i for i,(a,b) in enumerate(zip(actual,pred[j])) if a!=b),None))
   num+=2*len(sample_xy);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  with page.expect_download() as d:page.click('#export')
  assert list(csv.DictReader(open(d.value.path())))==raw
  assert not err and not net
  page.close();print(w,'6 real triangle demos, 0/152 sample slider, independent canvas pixel colors',num,'actual full3672 CSV')
 b.close()
