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
fonts={}
for family in ['Genuine','Missing']:
 data=base64.b64decode(re.search(r'font-family:'+family+r';src:url\(data:font/ttf;base64,([A-Za-z0-9+/=]+)',(r/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(data));cm=f.getBestCmap();tags={x.FeatureTag for x in f['GSUB'].table.FeatureList.FeatureRecord};maps={}
 for tag in ['smcp','c2sc']:
  inds={i for rec in f['GSUB'].table.FeatureList.FeatureRecord if rec.FeatureTag==tag for i in rec.Feature.LookupListIndex}
  maps[tag]={k:v for i in inds for st in f['GSUB'].table.LookupList.Lookup[i].SubTable for k,v in st.mapping.items()}
 fonts[family]=(data,f,cm,maps,tags)
assert all(fonts['Genuine'][2][ord(c)] in fonts['Genuine'][3]['smcp' if c.islower() else 'c2sc'] for c in 'aAbB')
assert not fonts['Missing'][4]&{'smcp','c2sc'}
def model(family,caps,s):
 data,f,cm,maps,tags=fonts[family];gs=[]
 for c in s:
  g=cm[ord(c)];tag='smcp' if c.islower() else 'c2sc'
  if caps=='all-small-caps' or caps=='small-caps' and c.islower():g=maps[tag].get(g,g)
  gs.append(g)
 advs=[f['hmtx'][g][0]*48/f['head'].unitsPerEm for g in gs];w=sum(advs);font=ImageFont.truetype(io.BytesIO(data),48,layout_engine=ImageFont.Layout.RAQM);feat=['-kern','smcp' if caps!='normal' else '-smcp','c2sc' if caps=='all-small-caps' else '-c2sc']
 length=font.getlength(s,features=feat);assert abs(length-w)<.2,(family,caps,s,length,w)
 im=Image.new('L',(230,100),255);ImageDraw.Draw(im).text((10,10),s,font=font,fill=0,features=feat);mask=bytes(255 if x<90 else 0 for x in im.tobytes())
 return dict(hash=hashlib.sha256(data).hexdigest(),glyphs=gs,width=w,raqmWidth=length,raqmHash=hashlib.sha256(mask).hexdigest(),raqmBBox=Image.frombytes('L',im.size,mask).getbbox(),raqmMask=mask.hex(),features=feat)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId'];page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'");obs={}
  for family,caps,syn,s in itertools.product(['Genuine','Missing'],['normal','small-caps','all-small-caps'],['none','small-caps'],['aAbB','AAAA']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(family=family,caps=caps,syn=syn,sample=s));actualFonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];m=model(family,caps,s)
   assert a['support'] and a['loaded'] and len(actualFonts)==1 and actualFonts[0]['isCustomFont'] and actualFonts[0]['glyphCount']==4,(a,actualFonts)
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');raw=im.tobytes();mask=bytes(255 if max(q)<90 else 0 for q in im.getdata());bb=Image.frombytes('L',im.size,mask).getbbox();rh=m['raqmBBox'];refHash=None
   if family=='Genuine' or syn=='none' or caps=='normal':
    assert abs(a['width']-m['width'])<=2.1 and abs((bb[2]-bb[0])-(rh[2]-rh[0]))<=5 and abs((bb[3]-bb[1])-(rh[3]-rh[1]))<=3,(a,m['width'],bb,rh)
   if family=='Genuine':
    page.evaluate("""v=>{let g=$('glyph');g.style.fontVariantCaps='normal';g.style.fontFeatureSettings='"smcp" '+(v==='normal'?0:1)+',"c2sc" '+(v==='all-small-caps'?1:0)}""",caps)
    ref=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');refmask=bytes(255 if max(q)<90 else 0 for q in ref.getdata());refHash=hashlib.sha256(refmask).hexdigest();assert refmask==mask,(a,caps)
    page.evaluate("$('glyph').style.fontFeatureSettings='normal'")
   d=dict(viewport=w,actual=a,model=m,platformFonts=actualFonts,blackBBox=bb,blackHash=hashlib.sha256(mask).hexdigest(),explicitFeatureHash=refHash,width=im.width,height=im.height,rgb_hex=raw.hex());obs[(family,caps,syn,s)]=d;cases.append(d)
  for s in ['aAbB','AAAA']:
   for caps in ['normal','small-caps','all-small-caps']:
    assert obs[('Genuine',caps,'none',s)]['blackHash']==obs[('Genuine',caps,'small-caps',s)]['blackHash']
    assert obs[('Missing',caps,'none',s)]['blackHash']==obs[('Missing','normal','none',s)]['blackHash']
   assert obs[('Missing','all-small-caps','small-caps',s)]['blackHash']!=obs[('Missing','all-small-caps','none',s)]['blackHash']
   assert obs[('Genuine','all-small-caps','none',s)]['blackHash']!=obs[('Genuine','normal','none',s)]['blackHash']
   if s=='aAbB':
    try:assert obs[('Missing','all-small-caps','small-caps',s)]['blackHash']==obs[('Missing','all-small-caps','none',s)]['blackHash']
    except AssertionError:negative.append(dict(assumption='font missing smcp means CSS cannot alter glyphs',actual=obs[('Missing','all-small-caps','small-caps',s)]['actual']))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#family').select_option('Genuine');page.locator('#caps').select_option('all-small-caps');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native small caps features, missing feature synthesis, RAQM and raster states PASS')
