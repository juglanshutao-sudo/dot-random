import os,pathlib,json,itertools,io,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parent;cases=[];negative=[]
def save(b):
 raw=json.dumps(dict(browser=b.version,cases=cases,negative=negative),ensure_ascii=False).encode()
 (r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
def check(page,w,extra=''):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(r/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
import base64,re
from fontTools.ttLib import TTFont
font=base64.b64decode(re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));assert f['OS/2'].usWeightClass==400 and f['post'].italicAngle==0 and all(ord(c) in f.getBestCmap() for c in 'gypqHIME')
fontinfo=dict(hash=hashlib.sha256(font).hexdigest(),weight=f['OS/2'].usWeightClass)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready')
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;z-index:9999'");obs={}
  for skip,sample,off in itertools.product(['auto','none'],['gypq','HIME'],[1,3]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(skip=skip,sample=sample,off=off))
   fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert a['loaded'] and len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4,(a,fonts)
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');rgb=im.tobytes();red=[1 if R>150 and G<90 and B<90 else 0 for R,G,B in im.getdata()];counts=[sum(red[y*im.width:(y+1)*im.width]) for y in range(im.height)];total=sum(counts);assert total>0
   a={'viewport':w,'actual':a,'font':fontinfo,'platformFonts':fonts,'redPixels':total,'redPerRow':counts,'width':im.width,'height':im.height,'rgb_hex':rgb.hex()};obs[(skip,sample,off)]=a;cases.append(a)
  for off in [1,3]:
   assert obs[('auto','gypq',off)]['redPixels']<obs[('none','gypq',off)]['redPixels']
   assert obs[('auto','HIME',off)]['redPixels']==obs[('none','HIME',off)]['redPixels']
   try:assert obs[('auto','gypq',off)]['redPixels']==obs[('none','gypq',off)]['redPixels']
   except AssertionError:negative.append(dict(assumption='auto underline raster same as none',auto=obs[('auto','gypq',off)]['redPixels'],none=obs[('none','gypq',off)]['redPixels']))
   else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#skip').select_option('auto');page.locator('#sample').select_option('gypq');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'verified native decoration skip-ink pixel observations PASS')
