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
from fontTools.varLib.instancer import instantiateVariableFont
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));axes={x.axisTag:(x.minValue,x.defaultValue,x.maxValue) for x in f['fvar'].axes};assert axes['wdth']==(75,100,100) and axes['wght']==(300,400,800)
fontinfo=dict(hash=hashlib.sha256(font).hexdigest(),axes=axes)
models={}
for stretch in [75,87.5,100]:
 inst=instantiateVariableFont(TTFont(io.BytesIO(font)),{'wdth':stretch,'wght':400},inplace=True);cm=inst.getBestCmap();hmtx=inst['hmtx'].metrics;upm=inst['head'].unitsPerEm
 for size,text in itertools.product([32,40],['HHHH','WIWI']):
  advs=[hmtx[cm[ord(ch)]][0]*size/upm for ch in text];models[(stretch,size,text)]=(sum(advs),sum(round(v) for v in advs))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId'];page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'");obs={}
  for stretch,size,s in itertools.product([75,87.5,100],[32,40],['HHHH','WIWI']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(stretch=stretch,size=size,sample=s));fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];expected,rounded=models[(stretch,size,s)]
   assert a['loaded'] and a['weight']=='400' and a['transform']=='none' and len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4
   assert abs(a['width']-expected)<=2.1,(a,expected,rounded)
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');rgb=im.tobytes();mask=bytes(1 if max(q)<90 else 0 for q in im.getdata());sha=hashlib.sha256(mask).hexdigest()
   page.evaluate("""v=>{let g=$('glyph');g.style.fontStretch='100%';g.style.fontVariationSettings='"wdth" '+v}""",stretch)
   ref=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');refmask=bytes(1 if max(q)<90 else 0 for q in ref.getdata());assert refmask==mask,(a,stretch)
   page.evaluate("$('glyph').style.fontVariationSettings='normal'")
   d=dict(viewport=w,actual=a,expectedWidth=expected,roundedWidth=rounded,font=fontinfo,platformFonts=fonts,blackPixels=sum(mask),blackGlyphHash=sha,explicitWdthHash=hashlib.sha256(refmask).hexdigest(),width=im.width,height=im.height,rgb_hex=rgb.hex());obs[(stretch,size,s)]=d;cases.append(d)
  for size,s in itertools.product([32,40],['HHHH','WIWI']):
   a,b1,c=[obs[(stretch,size,s)] for stretch in [75,87.5,100]];assert a['actual']['width']<b1['actual']['width']<c['actual']['width'] and len({a['blackGlyphHash'],b1['blackGlyphHash'],c['blackGlyphHash']})==3
   if s=='HHHH':
    try:assert a['actual']['width']==c['actual']['width']
    except AssertionError:negative.append(dict(assumption='font-stretch leaves glyph advance unchanged',narrow=a['actual'],regular=c['actual']))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#stretch').select_option('75');page.locator('#sample').select_option('HHHH');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'variable Open Sans wdth native advance and explicit-axis raster PASS')
