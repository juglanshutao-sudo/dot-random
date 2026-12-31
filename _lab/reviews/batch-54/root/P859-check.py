from pathlib import Path
import sys,os,json,hashlib,base64,re,io,itertools
from PIL import Image,ImageFont,ImageDraw
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p859-named-styleset'
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));cmap=f.getBestCmap();lookup=f['GSUB'].table.LookupList.Lookup;ss=[s for q in f['GSUB'].table.FeatureList.FeatureRecord if q.FeatureTag=='ss01' for i in q.Feature.LookupListIndex for s in lookup[i].SubTable];mapping={k:v for s in ss for k,v in s.mapping.items()};assert cmap[ord('a')] in mapping
raw=[];maxadvance=0;changes=[]
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True,device_scale_factor=1);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready')
  cdp=C.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');node=cdp.send('DOM.querySelector',{'nodeId':cdp.send('DOM.getDocument')['root']['nodeId'],'selector':'#glyph'})['nodeId']
  t.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'")
  for size,s in itertools.product([29,36,53],['aha','AAA','aHa','maaa','HMM']):
   data=[]
   for active in (False,True):
    a=t.evaluate('v=>{let g=document.querySelector("#glyph");g.textContent=v.s;g.style.fontSize=v.size+"px";g.style.fontVariantAlternates=v.active?"styleset(alt-a)":"normal";g.style.fontFeatureSettings="normal";return read()}',dict(size=size,s=s,active=active))
    pil=ImageFont.truetype(io.BytesIO(font),size,layout_engine=ImageFont.Layout.RAQM);raqm=pil.getlength(s,features=['ss01' if active else '-ss01','-kern'])
    gs=[cmap[ord(x)] for x in s];gs=[mapping.get(x,x) for x in gs] if active else gs;adv=sum(f['hmtx'].metrics[x][0] for x in gs)*size/f['head'].unitsPerEm
    assert abs(raqm-adv)<.15 and abs(a['width']-adv)<=len(s)*.5+.35,(a,adv,raqm);maxadvance=max(maxadvance,abs(a['width']-adv));ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(ff)==1 and ff[0]['isCustomFont'] and ff[0]['glyphCount']==len(s)
    b=t.locator('#probe').screenshot();t.evaluate('a=>{let g=document.querySelector("#glyph");g.style.fontVariantAlternates="normal";g.style.fontFeatureSettings=String.fromCharCode(34)+"ss01"+String.fromCharCode(34)+" "+Number(a)}',active);q=t.locator('#probe').screenshot();assert b==q
    im=Image.new('L',(300,100),255);ImageDraw.Draw(im).text((10,5),s,font=pil,fill=0,features=['ss01' if active else '-ss01','-kern'])
    data.append((hashlib.sha256(b).hexdigest(),hashlib.sha256(im.tobytes()).hexdigest(),a['width']))
    raw.append({'width':width,'fontSize':size,'text':s,'active':active,'glyphs':gs,'advance':adv,'raqm':raqm,'browser':a['width'],'pixelSha':data[-1][0]})
   expected=any(cmap[ord(x)] in mapping for x in s)
   assert (data[0][0]!=data[1][0])==expected and (data[0][1]!=data[1][1])==expected,(s,data,expected)
   if expected:changes.append(data[1][2]-data[0][2])
  t.evaluate("probe.removeAttribute('style');document.querySelector('#glyph').removeAttribute('style')")
  t.locator('#variant').select_option('styleset(alt-a)');t.locator('#sample').select_option('aaaa');assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
Path(__file__).with_name('P859-fresh.json').write_text(json.dumps(raw,indent=2))
print(len(raw),'fresh native named CSS/explicit GSUB equivalent rasters with independent RAQM glyph advance, max pixel advance error',maxadvance,'changed width range',min(changes),max(changes),'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
