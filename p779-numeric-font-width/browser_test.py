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
font=base64.b64decode(re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));tags=sorted({x.FeatureTag for x in f['GSUB'].table.FeatureList.FeatureRecord});assert {'pnum','tnum'}<=set(tags);assert all(ord(c) in f.getBestCmap() for c in '0123456789')
fontinfo=dict(hash=hashlib.sha256(font).hexdigest(),GSUB=tags,unitsPerEm=f['head'].unitsPerEm)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready')
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#ones'})['nodeId']
  page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;z-index:9999'");obs={}
  for num,size in itertools.product(['normal','proportional-nums','tabular-nums'],[32,40]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(num=num,size=size))
   fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert a['loaded'] and len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4,(a,fonts)
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');rgb=im.tobytes();mask=[1 if R>150 and G<90 and B<90 else 0 for R,G,B in im.getdata()];redxs=sorted({i%im.width for i,val in enumerate(mask) if val});assert redxs
   black=bytes(1 if R<90 and G<90 and B<90 else 0 for R,G,B in im.getdata()); d=dict(blackGlyphHash=hashlib.sha256(black).hexdigest(),blackPixels=sum(black),viewport=w,actual=a,font=fontinfo,platformFonts=fonts,redLineXs=redxs,width=im.width,height=im.height,rgb_hex=rgb.hex(),pixelHash=hashlib.sha256(rgb).hexdigest());obs[(num,size)]=d;cases.append(d)
  for size in [32,40]:
   prop=obs[('proportional-nums',size)];tab=obs[('tabular-nums',size)];widths=prop['actual']['widths'];tw=tab['actual']['widths']
   assert widths['eights']-widths['ones']>4 and max(tw.values())-min(tw.values())<.1,(prop,tab)
   assert prop['blackGlyphHash']!=tab['blackGlyphHash'] and prop['pixelHash']!=tab['pixelHash'] and len(tab['redLineXs'])<=2 and len(prop['redLineXs'])>2
   try:assert widths['ones']==widths['eights']
   except AssertionError:negative.append(dict(assumption='all sample digits same width by default',proportional=widths,tabular=tw))
   else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#num').select_option('tabular-nums');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native OpenType numeral widths and raster observations PASS')
