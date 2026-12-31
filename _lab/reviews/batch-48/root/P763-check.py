from pathlib import Path
import os,sys,json,hashlib,gzip,io
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p763-underline-skip-ink'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];data=json.loads(raw)
def count(im):
 a=np.array(im);return ((a[:,:,0]>150)&(a[:,:,1]<90)&(a[:,:,2]<90)).sum(axis=1)
for z in data['cases']:
 pix=Image.frombytes('RGB',(z['width'],z['height']),bytes.fromhex(z['rgb_hex']));rows=count(pix);assert list(rows)==z['redPerRow'] and rows.sum()==z['redPixels']
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready');cdp=c.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  results={}
  for sample in ('gypq','HIME'):
   for off in ('1','3'):
    for skip in ('auto','none'):
     t.locator('#sample').select_option(sample);t.locator('#off').select_option(off);t.locator('#skip').select_option(skip);a=json.loads(t.locator('#output').inner_text());assert a['text']==sample and a['skip']==skip and a['offset']==off+'px' and a['loaded']
     font=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(font)==1 and font[0]['isCustomFont'] and font[0]['glyphCount']==4
     im=Image.open(io.BytesIO(t.locator('#probe').screenshot())).convert('RGB');results[sample,off,skip]=count(im).sum()
  for off in ['1','3']:
   assert 0<results['gypq',off,'auto']<results['gypq',off,'none']
   assert 0<results['HIME',off,'auto']==results['HIME',off,'none']
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(width,[(k,int(v)) for k,v in results.items()]);c.close()
 b.close()
print(len(data['cases']),'archive pixel rows +16 actual CDP verified native UI states PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
