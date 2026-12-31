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
from fontTools.pens.boundsPen import BoundsPen
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));cm=f.getBestCmap();hmtx=f['hmtx'].metrics;upm=f['head'].unitsPerEm;gs=f.getGlyphSet()
maps={}
for tag in ['subs','sups']:
 idx={i for rec in f['GSUB'].table.FeatureList.FeatureRecord if rec.FeatureTag==tag for i in rec.Feature.LookupListIndex}
 maps[tag]={k:v for i in idx for st in f['GSUB'].table.LookupList.Lookup[i].SubTable for k,v in st.mapping.items()}
 assert all(cm[ord(c)] in maps[tag] for c in '1234')
fontinfo=dict(hash=hashlib.sha256(font).hexdigest(),unitsPerEm=upm,sub={c:maps['subs'][cm[ord(c)]] for c in '1234'},sup={c:maps['sups'][cm[ord(c)]] for c in '1234'})
def model(s,variant,size):
 glyphs=[cm[ord(c)] for c in s]
 if variant!='normal':glyphs=[maps['subs' if variant=='sub' else 'sups'][g] for g in glyphs]
 advances=[hmtx[g][0]*size/upm for g in glyphs];bounds=[]
 for g in glyphs:
  pen=BoundsPen(gs);gs[g].draw(pen);bounds.append(pen.bounds)
 return glyphs,sum(advances),sum(round(a) for a in advances),min(x[1] for x in bounds)*size/upm,max(x[3] for x in bounds)*size/upm
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready')
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId'];page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'");obs={}
  for variant,size,s in itertools.product(['normal','sub','super'],[40,48],['1234','1111']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(variant=variant,size=size,sample=s));fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];glyphs,width,rounded,ymin,ymax=model(s,variant,size)
   assert a['supported'] and a['loaded'] and len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4,(a,fonts)
   assert abs(a['width']-width)<=2.1,(a,width,rounded,glyphs)
   png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');rgb=im.tobytes();black=bytes(255 if R<90 and G<90 and B<90 else 0 for R,G,B in im.getdata());bbox=Image.frombytes('L',im.size,black).getbbox();assert bbox
   expectedTop=a['baseline']-ymax;expectedBottom=a['baseline']-ymin
   assert abs(bbox[1]-expectedTop)<=3 and abs(bbox[3]-expectedBottom)<=3,(a,bbox,expectedTop,expectedBottom,glyphs)
   ref=None;refhash=None
   if variant!='normal':
    ref=s.translate(str.maketrans('1234','₁₂₃₄' if variant=='sub' else '¹²³⁴'))
    assert [cm[ord(c)] for c in ref]==glyphs
    page.evaluate("v=>{$('glyph').style.fontVariantPosition='normal';$('glyph').textContent=v}",ref)
    reference=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
    mask=bytes(255 if R<90 and G<90 and B<90 else 0 for R,G,B in reference.getdata());refhash=hashlib.sha256(mask).hexdigest()
    assert mask==black,(variant,size,s,bbox,Image.frombytes('L',reference.size,mask).getbbox())
   d=dict(referenceCodepoints=ref,referenceMaskHash=refhash,viewport=w,actual=a,expectedGlyphs=glyphs,expectedWidth=width,roundedWidth=rounded,expectedY=[expectedTop,expectedBottom],blackBBox=bbox,font=fontinfo,platformFonts=fonts,blackGlyphHash=hashlib.sha256(black).hexdigest(),width=im.width,height=im.height,rgb_hex=rgb.hex());obs[(variant,size,s)]=d;cases.append(d)
  for size,s in itertools.product([40,48],['1234','1111']):
   n=obs[('normal',size,s)];sub=obs[('sub',size,s)];sup=obs[('super',size,s)];assert len({n['blackGlyphHash'],sub['blackGlyphHash'],sup['blackGlyphHash']})==3
   assert sub['actual']['width']<n['actual']['width'] and sup['actual']['width']<n['actual']['width']
   if s=='1234':
    try:assert sub['actual']['width']==n['actual']['width']
    except AssertionError:negative.append(dict(assumption='position variant only shifts baseline, preserves width',normal=n['actual'],sub=sub['actual']))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#variant').select_option('super');page.locator('#sample').select_option('1234');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native subs/sups GSUB advance, outline and bitmap cases PASS')
