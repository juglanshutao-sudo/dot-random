from pathlib import Path
import os,sys,json,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p571-zoom-transform'
rows=json.loads((p/'evidence/geometry.json').read_text())['cases'];assert len(rows)==72
for rec in rows:
 r=rec['actual'];s=r['s'];o={'start':0,'center':.5,'end':1}[r['o']];z=r['mode']=='zoom'
 assert r['rect']==([0,0,80*s,50*s] if z else [80*(1-s)*o,50*(1-s)*o,80*s,50*s])
 assert r['offset']==[80,50] and r['siblingX']==(80*s+8 if z else 88) and r['footprint']==([80*s+48,max(50*s,30)] if z else [128,50])
print('72 independent geometry predictions, max sibling departure',max(abs(x['actual']['siblingX']-88) for x in rows))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#scale').select_option('2');pg.locator('#origin').select_option('end')
  v=pg.evaluate("""()=>['transform','zoom'].map(id=>{let el=document.getElementById(id),r=el.getBoundingClientRect(),b=el.querySelector('.target').getBoundingClientRect(),s=el.querySelector('.sibling').getBoundingClientRect();return [b.x-r.x,b.y-r.y,b.width,s.x-r.x,r.width]})""")
  assert v==[[-80,-50,160,88,128],[0,0,160,168,208]],v
  pg.locator('#scale').select_option('0.5');assert '48.00' in pg.locator('#zoomResult').inner_text();pg.locator('#batch').click();assert pg.locator('#table tr').count()==36;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS fresh native actual rects and sibling offset dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
