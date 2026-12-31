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
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));cm=f.getBestCmap();hmtx=f['hmtx'].metrics;upm=f['head'].unitsPerEm;indices={i for rec in f['GSUB'].table.FeatureList.FeatureRecord if rec.FeatureTag=='liga' for i in rec.Feature.LookupListIndex}
mapping={}
for i in indices:
 for st in f['GSUB'].table.LookupList.Lookup[i].SubTable:
  for first,ls in st.ligatures.items():
   for li in ls:mapping[tuple([first]+li.Component)]=li.LigGlyph
fi=(cm[ord('f')],cm[ord('i')]);fl=(cm[ord('f')],cm[ord('l')]);assert fi in mapping and fl in mapping
fontinfo=dict(hash=hashlib.sha256(font).hexdigest(),unitsPerEm=upm,ligaLookupIndices=sorted(indices),fi=mapping[fi],fl=mapping[fl])
def model(s,lig,size):
 gs=[cm[ord(c)] for c in s]
 if lig=='common-ligatures' and s in ['fifi','flfl']:gs=[mapping[tuple(gs[:2])],mapping[tuple(gs[2:])]]
 return len(gs),sum(hmtx[g][0] for g in gs)*size/upm,sum(round(hmtx[g][0]*size/upm) for g in gs)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready')
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId'];page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'");obs={}
  for lig,size,s in itertools.product(['common-ligatures','none'],[40,48],['fifi','flfl','abcd']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(lig=lig,size=size,sample=s))
   fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];count,width,rounded=model(s,lig,size)
   assert a['loaded'] and len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==count,(a,fonts,count,width)
   assert abs(a['width']-width)<=count*.5+.08,(a,width,count);assert abs(a['width']-rounded)<.08,(a,rounded)
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');rgb=im.tobytes();black=bytes(1 if R<90 and G<90 and B<90 else 0 for R,G,B in im.getdata());d=dict(viewport=w,actual=a,expectedWidth=width,expectedRoundedWidth=rounded,expectedGlyphs=count,font=fontinfo,platformFonts=fonts,blackPixels=sum(black),blackGlyphHash=hashlib.sha256(black).hexdigest(),width=im.width,height=im.height,rgb_hex=rgb.hex());obs[(lig,size,s)]=d;cases.append(d)
  for size in [40,48]:
   for s in ['fifi','flfl']:
    a=obs[('common-ligatures',size,s)];n=obs[('none',size,s)];assert a['blackGlyphHash']!=n['blackGlyphHash']
    if s=='fifi' and size==48:
     try:assert a['actual']['width']==n['actual']['width']
     except AssertionError:negative.append(dict(assumption='ligatures only change glyph appearance, not advance',common=a['actual']['width'],none=n['actual']['width']))
     else:raise AssertionError('V0 passed')
   assert obs[('common-ligatures',size,'abcd')]['blackGlyphHash']==obs[('none',size,'abcd')]['blackGlyphHash']
  page.evaluate("probe.removeAttribute('style')");page.locator('#lig').select_option('common-ligatures');page.locator('#sample').select_option('fifi');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native liga GSUB/glyph count/advance/raster PASS')
