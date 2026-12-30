from pathlib import Path
import os,sys,json,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p555-size-containment'
rows=json.loads((p/'evidence/geometry.json').read_text())['cases'];assert len(rows)==72
count=0
for rec in rows:
 r=rec['actual'];d=[r['pw'],r['ph']] if r['cont'] else [r['w'],r['h']]
 assert r['item']==d and r['child']==[r['w'],r['h']] and r['outer']==([d[0]+58,max(d[1],30)] if r['layout']=='grid' else d)
 if r['cont'] and any(a>b for a,b in zip(r['child'],r['item'])):count+=1
print('72 independent dimension predictions, overflow cases',count);assert count==24
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#layout').select_option('grid');pg.locator('#child').select_option('180,110');pg.locator('#placeholder').select_option('0,0')
  ref=pg.evaluate("""()=>['normal','contained'].map(id=>{const el=document.getElementById(id),item=el.querySelector('.item'),inner=el.querySelector('.inner'),sib=el.querySelector('.sibling');return [item.getBoundingClientRect().width,el.getBoundingClientRect().width,inner.getBoundingClientRect().width,Math.round(sib.getBoundingClientRect().left-item.getBoundingClientRect().left)]})""")
  assert ref==[[180,238,180,188],[0,58,180,8]],ref
  pg.locator('#placeholder').select_option('220,100');assert '220 × 100' in pg.locator('#containedResult').inner_text();pg.locator('#batch').click();assert pg.locator('#table tr').count()==36 and '不符 0' in pg.locator('#summary').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS actual rect + sibling offset dual width, fresh control paths SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
