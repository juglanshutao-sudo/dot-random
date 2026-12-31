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
from PIL import ImageFont,ImageDraw,features
assert features.check('raqm')
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));cm=f.getBestCmap();hmtx=f['hmtx'].metrics;upm=f['head'].unitsPerEm
indices={i for rec in f['GSUB'].table.FeatureList.FeatureRecord if rec.FeatureTag=='ss01' for i in rec.Feature.LookupListIndex}
mapping={k:v for i in indices for st in f['GSUB'].table.LookupList.Lookup[i].SubTable for k,v in st.mapping.items()};assert cm[ord('a')] in mapping
fontinfo=dict(hash=hashlib.sha256(font).hexdigest(),unitsPerEm=upm,ss01={k:v for k,v in mapping.items()},raqm=features.version('raqm'))
def independent(s,active,size):
 gs=[cm[ord(c)] for c in s];gs=[mapping.get(g,g) for g in gs] if active else gs;advs=[hmtx[g][0]*size/upm for g in gs];w=sum(advs)
 rf=ImageFont.truetype(io.BytesIO(font),size,layout_engine=ImageFont.Layout.RAQM);args=['ss01' if active else '-ss01','-kern'];length=rf.getlength(s,features=args)
 assert abs(length-w)<.15,(s,active,size,length,w)
 im=Image.new('L',(230,100),255);ImageDraw.Draw(im).text((10,10),s,fill=0,font=rf,features=args)
 mask=bytes(255 if x<90 else 0 for x in im.tobytes());bbox=Image.frombytes('L',im.size,mask).getbbox()
 return dict(width=w,rounded=sum(round(a) for a in advs),glyphs=gs,raqmWidth=length,raqmHash=hashlib.sha256(mask).hexdigest(),raqmBBox=bbox,raqmMask=mask.hex())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId'];page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'");obs={}
  for active,size,s in itertools.product([False,True],[40,48],['a','aaaa','HHHH']):
   opt='styleset(alt-a)' if active else 'normal';a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(variant=opt,size=size,sample=s));fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];model=independent(s,active,size)
   assert a['supported'] and a['loaded'] and len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==len(s)
   assert abs(a['width']-model['width'])<=len(s)*.5+.1,(a,model['width'])
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');rgb=im.tobytes();mask=bytes(255 if max(q)<90 else 0 for q in im.getdata());bbox=Image.frombytes('L',im.size,mask).getbbox()
   # Match independent RAQM ink extent allowing per-glyph quantization and hinting.
   rb=model['raqmBBox'];assert abs((bbox[2]-bbox[0])-(rb[2]-rb[0]))<=len(s)*.5+3 and abs((bbox[3]-bbox[1])-(rb[3]-rb[1]))<=3,(a,bbox,rb)
   page.evaluate("""v=>{let g=$('glyph');g.style.fontVariantAlternates='normal';g.style.fontFeatureSettings='"ss01" '+(v?'1':'0')}""",active)
   ref=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');refmask=bytes(255 if max(q)<90 else 0 for q in ref.getdata());assert refmask==mask,(a,active)
   page.evaluate("$('glyph').style.fontFeatureSettings='normal'")
   d=dict(viewport=w,actual=a,model=model,font=fontinfo,platformFonts=fonts,blackBBox=bbox,blackGlyphHash=hashlib.sha256(mask).hexdigest(),explicitSs01Hash=hashlib.sha256(refmask).hexdigest(),width=im.width,height=im.height,rgb_hex=rgb.hex());obs[(active,size,s)]=d;cases.append(d)
  for size,s in itertools.product([40,48],['a','aaaa','HHHH']):
   n=obs[(False,size,s)];a=obs[(True,size,s)]
   if s=='HHHH':assert n['blackGlyphHash']==a['blackGlyphHash'] and n['model']['raqmHash']==a['model']['raqmHash']
   else:
    assert n['blackGlyphHash']!=a['blackGlyphHash'] and n['model']['raqmHash']!=a['model']['raqmHash'] and n['actual']['width']<a['actual']['width']
    if s=='aaaa':
     try:assert n['actual']['width']==a['actual']['width']
     except AssertionError:negative.append(dict(assumption='named stylistic set does not change advance',normal=n['actual'],alternate=a['actual']))
     else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#variant').select_option('styleset(alt-a)');page.locator('#sample').select_option('aaaa');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native named ss01 CSS, GSUB, RAQM and bitmap states PASS')
