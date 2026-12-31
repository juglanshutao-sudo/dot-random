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
font=base64.b64decode(re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1))
f=TTFont(io.BytesIO(font))
assert f['OS/2'].usWeightClass==400 and f['post'].italicAngle==0
assert all(ord(c) in f.getBestCmap() for c in 'AgHM')
fontinfo=dict(sha256=hashlib.sha256(font).hexdigest(),weight=f['OS/2'].usWeightClass,italic=f['post'].italicAngle,names=[n.toUnicode() for n in f['name'].names if n.nameID in [1,2]])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready')
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;z-index:9999'")
  obs={}
  for syn,weight,style in itertools.product(['none','weight','style','weight style'],['400','700'],['normal','italic']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(syn=syn,weight=weight,style=style))
   fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts']
   assert a['loaded'] and len(a['faces'])==1 and a['faces'][0]['status']=='loaded'
   assert len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4,(a,fonts)
   png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('L');px=im.tobytes();sha=hashlib.sha256(px).hexdigest();area=sum(v<128 for v in px)
   obs[(syn,weight,style)]=(sha,area)
   cases.append(dict(viewport=w,declared=syn,actual=a,platformFonts=fonts,font=fontinfo,pixelHash=sha,darkArea=area,width=im.width,height=im.height,gray_hex=px.hex()))
  baseline=obs[('none','400','normal')]
  for weight,style in itertools.product(['400','700'],['normal','italic']):assert obs[('none',weight,style)]==baseline
  assert obs[('weight','700','normal')][0]!=baseline[0] and obs[('weight','700','normal')][1]>baseline[1]
  assert obs[('style','400','italic')][0]!=baseline[0]
  assert obs[('style','700','normal')]==baseline and obs[('weight','400','italic')]==baseline
  try:assert obs[('weight style','700','italic')]==baseline
  except AssertionError:negative.append(dict(assumption='missing bold/italic font leaves pixels invariant',actual=obs[('weight style','700','italic')],baseline=baseline))
  else:raise AssertionError('V0 unexpectedly passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#syn').select_option('weight style');page.locator('#weight').select_option('700');page.locator('#style').select_option('italic');assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'font-synthesis actual face and raster observations PASS')
