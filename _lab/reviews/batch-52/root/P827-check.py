from pathlib import Path
import sys,os,json,math,hashlib,base64,re,io,itertools
from PIL import ImageFont,Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p827-font-variant-position'
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));mx=0;fresh=[];profiles={};counts={}
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True,device_scale_factor=1);t=C.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready')
  cdp=C.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');node=cdp.send('DOM.querySelector',{'nodeId':cdp.send('DOM.getDocument')['root']['nodeId'],'selector':'#glyph'})['nodeId']
  for mode in ('normal','sub','super'):
   t.locator('#variant').select_option(mode);t.locator('#size').select_option('48');t.locator('#sample').select_option('1234');a=json.loads(t.locator('#output').inner_text());assert a['variant']==mode and a['supported'] and a['loaded']
  t.evaluate("document.querySelector('#probe').style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'")
  for size,s,mode in itertools.product([29,37,53],['1234','1111','4321','2143'],['normal','sub','super']):
   a=t.evaluate("(v)=>{let g=document.querySelector('#glyph'),p=document.querySelector('#probe');p.style.fontSize=v.size+'px';g.style.fontVariantPosition=v.mode;g.textContent=v.s;return read()}",dict(size=size,s=s,mode=mode))
   f=ImageFont.truetype(io.BytesIO(font),size,layout_engine=ImageFont.Layout.RAQM);features=['-kern']+(['subs'] if mode=='sub' else ['sups'] if mode=='super' else ['-subs','-sups']);e=f.getlength(s,features=features);ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(ff)==1 and ff[0]['isCustomFont'] and ff[0]['glyphCount']==len(s)
   mx=max(mx,abs(a['width']-e));assert abs(a['width']-e)<=len(s)*.5+.15,(a,e,ff)
   im=Image.open(io.BytesIO(t.locator('#probe').screenshot())).convert('RGB');black=[(i%im.width,i//im.width) for i,(R,G,B) in enumerate(im.getdata()) if max(R,G,B)<90];assert black
   centroid=sum(y for x,y in black)/len(black)-a['baseline'];key=(width,size,s,mode);profiles[key]=centroid;counts[key]=len(black);fresh.append(dict(width=width,size=size,text=s,mode=mode,chrome=a['width'],raqm=e,centroidBelowBaseline=centroid,glyphCount=ff[0]['glyphCount'],blackCount=len(black)))
  for size,s in itertools.product([29,37,53],['1234','1111','4321','2143']):
   k=(width,size,s);assert profiles[k+('sub',)]>profiles[k+('super',)]+1 and counts[k+('normal',)]>counts[k+('sub',)] and counts[k+('normal',)]>counts[k+('super',)]
  t.evaluate("document.querySelector('#probe').removeAttribute('style')");t.locator('#variant').select_option('normal');assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
Path(__file__).with_name('P827-fresh.json').write_text(json.dumps(fresh,indent=2))
print(len(fresh),'new independent FreeType/RAQM subs/sups shape vs real CDP count/advance and native bitmap centroid/area at 29/37/53px; maximum advance delta',mx,'sub-super relative centroid minimum',min(profiles[(w,s,t,'sub')]-profiles[(w,s,t,'super')] for w in [1440,320] for s in [29,37,53] for t in ['1234','1111','4321','2143']),'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
