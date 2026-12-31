from pathlib import Path
import sys,os,json,math,hashlib,base64,re,io,itertools
from PIL import ImageFont,Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p811-font-ligatures'
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));mx=0;n=0;fresh=[];sweep={}
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready')
  cdp=c.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');node=cdp.send('DOM.querySelector',{'nodeId':cdp.send('DOM.getDocument')['root']['nodeId'],'selector':'#glyph'})['nodeId']
  for mode in ('common-ligatures','none'):
   t.locator('#lig').select_option(mode);t.locator('#sample').select_option('fifi');t.locator('#size').select_option('48');assert json.loads(t.locator('#output').inner_text())['ligatures']==mode
   ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(ff)==1 and ff[0]['isCustomFont'] and ff[0]['glyphCount']==(2 if mode=='common-ligatures' else 4)
  for size,s,mode in itertools.product([29,36,55],['fi','fl','fifi','flfl','fifl','abcd'],['common-ligatures','none']):
   a=t.evaluate("(v)=>{let g=document.querySelector('#glyph');g.style.fontVariantLigatures=v.mode;g.style.fontSize=v.size+'px';g.textContent=v.s;return g.getBoundingClientRect().width-1}",dict(size=size,s=s,mode=mode))
   f=ImageFont.truetype(io.BytesIO(font),size,layout_engine=ImageFont.Layout.RAQM)
   e=f.getlength(s,features=['-kern', '+liga' if mode=='common-ligatures' else '-liga']);ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];g=ff[0]['glyphCount'];expect=len(s) if mode=='none' or s=='abcd' else len(s)//2
   assert g==expect and ff[0]['isCustomFont'];mx=max(mx,abs(a-e));assert abs(a-e)<=g*.5+.15,(s,size,mode,a,e,g);fresh.append(dict(width=width,size=size,text=s,mode=mode,chrome=a,raqm=e,glyphs=g))
   sweep[(width,size,s,mode)]=a
  t.locator('#lig').select_option('common-ligatures');assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
assert any(abs(sweep[(w,s,'fifi','common-ligatures')]-sweep[(w,s,'fifi','none')])>.1 for w in (320,1440) for s in (29,36,55))
(p_out:=Path(__file__).with_name('P811-fresh.json')).write_text(json.dumps(fresh,indent=2))
print(len(fresh),'fresh 3-size isolated native CDP glyph cases vs independent FreeType/RAQM HarfBuzz shaping, max advance delta',mx,'actual controls and offline dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
