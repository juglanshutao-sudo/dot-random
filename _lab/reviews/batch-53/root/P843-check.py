from pathlib import Path
import sys,os,json,math,hashlib,base64,re,io,itertools
from PIL import ImageFont,Image
from playwright.sync_api import sync_playwright
from fontTools.ttLib import TTFont
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p843-variable-font-width'
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));axes=[a.axisTag for a in f['fvar'].axes];assert 'wdth' in axes and 'wght' in axes
mx=0;fresh=[];deltas=[]
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True,device_scale_factor=1);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:net.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready')
  cdp=C.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');node=cdp.send('DOM.querySelector',{'nodeId':cdp.send('DOM.getDocument')['root']['nodeId'],'selector':'#glyph'})['nodeId']
  for mode in ('75','87.5','100'):
   t.locator('#stretch').select_option(mode);t.locator('#size').select_option('40');t.locator('#sample').select_option('HHHH');a=json.loads(t.locator('#output').inner_text());assert a['loaded'] and a['transform']=='none'
  t.evaluate("document.querySelector('#probe').style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'")
  for size,s,wd in itertools.product([29,37,41],['WHIM','MIMI','WWWW'],[77,85,95]):
   a=t.evaluate('(v)=>{let g=document.querySelector("#glyph");g.style.fontStretch=v.wd+"%";g.style.fontSize=v.size+"px";g.style.fontVariationSettings="normal";g.textContent=v.s;return read()}',dict(size=size,s=s,wd=wd))
   pil=ImageFont.truetype(io.BytesIO(font),size,layout_engine=ImageFont.Layout.RAQM);pil.set_variation_by_axes([wd if axis=='wdth' else 400 if axis=='wght' else aa.defaultValue for axis,aa in zip(axes,f['fvar'].axes)]);e=pil.getlength(s,features=['-kern'])
   ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(ff)==1 and ff[0]['isCustomFont'] and ff[0]['glyphCount']==len(s)
   mx=max(mx,abs(a['width']-e));assert abs(a['width']-e)<=len(s)*.5+.2,(a,e,ff)
   im=t.locator('#probe').screenshot();t.evaluate("(wd)=>{let g=document.querySelector('#glyph');g.style.fontStretch='100%';g.style.fontVariationSettings=String.fromCharCode(34)+'wdth'+String.fromCharCode(34)+' '+wd}",wd);explicit=t.locator('#probe').screenshot();assert im==explicit,(size,s,wd)
   fresh.append(dict(width=width,size=size,text=s,wdth=wd,chrome=a['width'],raqm=e,pixelSHA256=hashlib.sha256(im).hexdigest()))
  for k in [0,1]:pass
  t.evaluate("document.querySelector('#probe').removeAttribute('style');document.querySelector('#glyph').style.fontVariationSettings='normal'");t.locator('#sample').select_option('WIWI');t.locator('#stretch').select_option('75');assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
for i in range(0,len(fresh),3):
 a,b,c=fresh[i:i+3];assert a['chrome']<c['chrome'];deltas.append(c['chrome']-a['chrome'])
Path(__file__).with_name('P843-fresh.json').write_text(json.dumps(fresh,indent=2))
print(len(fresh),'new independent RAQM variable axis instances vs actual Chromium CDP advance/identical explicit wdth raster; max width delta',mx,'native wdth change min-max',min(deltas),max(deltas),'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
