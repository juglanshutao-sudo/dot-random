from pathlib import Path
import os,sys,json,hashlib,collections,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p699-font-kerning'
f=p/'evidence/raw.json';raw=f.read_bytes();dig=[x for x in (p/'evidence').iterdir() if 'sha256' in x.name];assert not dig or hashlib.sha256(raw).hexdigest()==dig[0].read_text().split()[0]
data=json.loads(raw)['cases'];pairs={};changes=0
for c in data:
 a=c['actual'];m=a['measure'];delta=m['normal']['width']-m['none']['width'];ad=m['auto']['width']-m['none']['width'];assert abs(delta-a['delta'])<1e-9 and abs(ad-a['autoDelta'])<1e-9
 assert all(abs(v['width']-v['range'])<.04 and v['css']==key for key,v in m.items());assert all(v for v in c['fonts'].values());changes+=delta!=0
 pairs.setdefault((a['font'],a['size'],a['text']),[]).append((delta,ad))
assert all(len(x)==2 and x[0]==x[1] for x in pairs.values())
fresh=0;maxerr=0
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#font').select_option('serif');t.locator('#size').select_option('48');t.locator('#text').select_option('0');r=t.evaluate('record');assert r['text']=='AV' and abs(r['delta']-(r['measure']['normal']['width']-r['measure']['none']['width']))<1e-9
  assert not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  # Fresh harness with different texts/sizes; independently measure canvas fontKerning widths vs DOM inline range.
  for font in ['serif','sans-serif','monospace']:
   for size in [19,37]:
    for text in ['VAV','WAVE','TT','AVAV','Ty']:
     t.set_content('<style>body{margin:0}span{display:inline-block;white-space:pre;letter-spacing:normal}</style><span id="s"></span><canvas id="c"></canvas>')
     for mode in ['normal','none','auto']:
      a=t.evaluate("""v=>{let s=document.querySelector('#s');s.textContent=v.text;s.style.fontFamily=v.font;s.style.fontSize=v.size+'px';s.style.fontKerning=v.mode;let c=document.querySelector('#c').getContext('2d');c.font=v.size+'px '+v.font;c.fontKerning=v.mode;let r=new Range();r.selectNodeContents(s);return {w:s.getBoundingClientRect().width,range:r.getBoundingClientRect().width,canvas:c.measureText(v.text).width,css:getComputedStyle(s).fontKerning}}""",dict(font=font,size=size,text=text,mode=mode))
      assert a['css']==mode and abs(a['w']-a['range'])<=.04
      d=abs(a['w']-a['canvas']);maxerr=max(maxerr,d);assert d<.12,(width,font,size,text,mode,a)
      fresh+=1
  c.close()
 b.close()
print(len(data),'archived native font records;',changes,'normal vs none differs;',fresh,'fresh DOM/Range/Canvas measurement comparisons, max delta',maxerr,'actual offline dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
