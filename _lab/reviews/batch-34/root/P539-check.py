from pathlib import Path
import os,sys,json,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p539-text-metrics'
j=json.loads((p/'evidence/metrics.json').read_text());cases=j['cases'];assert len(cases)==60 and len({(c['width'],c['result']['text'],c['result']['font']) for c in cases})==60
d=[];a=[]
for c in cases:
 r=c['result'];q=c['independent'];assert q==r['ink']; d.append(abs(r['advance']-r['domWidth']));a.append(abs(r['left']+r['right']-r['advance']))
assert max(d)<.02 and max(a)>4
print('raw independent bbox parity and metrics',len(cases),max(d),max(a),j['browser'])
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri());pg.locator('#t').fill('fj A');assert pg.locator('#metrics').inner_html()=='';pg.locator('#f').select_option('italic 32px serif');pg.locator('#run').click()
  got=pg.evaluate('last');ref=pg.evaluate("""()=>{let x=document.createElement('canvas');x.width=400;x.height=150;let q=x.getContext('2d');q.font='italic 32px serif';q.fillText('fj A',55,80);let m=q.measureText('fj A'),a=q.getImageData(0,0,400,150).data,xx=[],yy=[];for(let i=3;i<a.length;i+=4)if(a[i]){let k=(i-3)/4;xx.push(k%400);yy.push(Math.floor(k/400))}return [m.width,Math.max(...xx)-Math.min(...xx)+1,Math.max(...yy)-Math.min(...yy)+1]}""")
  assert abs(got['advance']-ref[0])<1e-9 and got['ink']['x1']-got['ink']['x0']==ref[1] and got['ink']['y1']-got['ink']['y0']==ref[2]
  pg.locator('#t').fill(' ');pg.locator('#run').click();assert pg.evaluate('last.ink===null')
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not e;pg.close()
 b.close()
print('PASS new text independent translated raster + whitespace + native stale exact SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
