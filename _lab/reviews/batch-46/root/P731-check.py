from pathlib import Path
import sys,os,hashlib,json,io
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p731-font-synthesis'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True)
  t=c.new_page();errs=[];external=[];t.on('pageerror',lambda e:errs.append(str(e)));t.on('request',lambda q:external.append(q.url) if q.url.startswith(('http:','https:')) else None)
  t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready');cdp=c.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument');node=cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':'#glyph'})['nodeId']
  imgs={};reads={}
  for s in ('none','weight','style','weight style'):
   for wt in ('400','700'):
    for st in ('normal','italic'):
     t.locator('#syn').select_option(s);t.locator('#weight').select_option(wt);t.locator('#style').select_option(st);v=json.loads(t.locator('#output').inner_text());assert v['weight']==wt and v['style']==st and v['loaded'];assert len(v['faces'])==1 and v['faces'][0]['weight']=='400';fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']>0,fonts
     imgs[s,wt,st]=Image.open(io.BytesIO(t.locator('#probe').screenshot())).convert('RGB');reads[s,wt,st]=fonts
  ref=imgs['none','400','normal']
  def diff(a,b):
   assert a.size==b.size
   return sum(px!=(0,0,0) for px in ImageChops.difference(a,b).getdata())
  for wt,st in [('700','normal'),('400','italic'),('700','italic')]:
   assert diff(ref,imgs['none',wt,st])==0
  assert diff(ref,imgs['weight','700','normal'])>0
  assert diff(ref,imgs['style','400','italic'])>0
  assert diff(ref,imgs['weight','400','italic'])==0
  assert diff(ref,imgs['style','700','normal'])==0
  assert diff(ref,imgs['weight style','700','italic'])>0
  assert not errs and not external and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(width,'16 native states, custom font',reads['none','400','normal'],'changed pixels bold/italic/both',*[diff(ref,imgs[k]) for k in [('weight','700','normal'),('style','400','italic'),('weight style','700','italic')]])
  c.close()
 b.close()
print('PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
