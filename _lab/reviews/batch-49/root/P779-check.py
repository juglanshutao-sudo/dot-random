from pathlib import Path
import os,sys,json,hashlib,gzip,io,re,base64
from PIL import Image
from fontTools.ttLib import TTFont
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p779-numeric-font-width'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];data=json.loads(raw)
font=base64.b64decode(re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(font));cmap=f.getBestCmap();upm=f['head'].unitsPerEm
props={}
for tag in ['pnum','tnum']:
 mapping={}
 for record in f['GSUB'].table.FeatureList.FeatureRecord:
  if record.FeatureTag!=tag:continue
  for i in record.Feature.LookupListIndex:
   for sub in f['GSUB'].table.LookupList.Lookup[i].SubTable:
    st=getattr(sub,'ExtSubTable',sub);mapping.update(getattr(st,'mapping',{}))
 props[tag]={str(i):f['hmtx'].metrics[mapping.get(cmap[ord(str(i))],cmap[ord(str(i))])][0] for i in range(10)}
assert len(set(props['tnum'].values()))==1 and len(set(props['pnum'].values()))>1
def pixels(buf,w,h):
 a=np.frombuffer(buf,dtype=np.uint8).reshape(h,w,3);m=(a[:,:,0]>150)&(a[:,:,1]<90)&(a[:,:,2]<90);return sorted(np.where(m.any(axis=0))[0].tolist())
for z in data['cases']:
 buf=bytes.fromhex(z['rgb_hex']);assert hashlib.sha256(buf).hexdigest()==z['pixelHash'];assert pixels(buf,z['width'],z['height'])==z['redLineXs']
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready');cdp=c.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#ones'})['nodeId']
  for size in ('32','40'):
   t.locator('#size').select_option(size);out={}
   for mode,tag in [('proportional-nums','pnum'),('tabular-nums','tnum')]:
    t.locator('#num').select_option(mode);a=json.loads(t.locator('#output').inner_text());assert a['variant']==mode and a['loaded']
    font_used=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(font_used)==1 and font_used[0]['isCustomFont'] and font_used[0]['glyphCount']==4
    v=a['widths'];expected={name:sum(props[tag][d] for d in sample)*int(size)/upm for name,sample in [('ones','1111'),('eights','8888'),('mixed','0123')]}
    assert abs(v['ones']-expected['ones'])<2.01 and abs(v['eights']-expected['eights'])<2.01, (size,tag,v,expected)
    im=Image.open(io.BytesIO(t.locator('#probe').screenshot())).convert('RGB');red=pixels(im.tobytes(),im.width,im.height);assert red;out[tag]=(v,red)
   assert max(out['tnum'][0].values())-min(out['tnum'][0].values())<.1
   assert len(out['tnum'][1])<=2 and len(out['pnum'][1])>2
  # Independently measure isolated digits at fresh 36px; no app file mutation.
  vals=t.evaluate("""()=>{let s=document.createElement('span');s.style.cssText='font:36px NumFace;position:absolute;visibility:hidden;white-space:nowrap;font-kerning:none';document.body.append(s);let out={};for(let tag of ['proportional-nums','tabular-nums']){s.style.fontVariantNumeric=tag;out[tag]=[];for(let d of '0123456789'){s.textContent=d;out[tag].push(s.getBoundingClientRect().width)}}s.remove();return out}""")
  for tag,mode in [('pnum','proportional-nums'),('tnum','tabular-nums')]:
   for i,v in enumerate(vals[mode]):assert abs(v-props[tag][str(i)]*36/upm)<.55,(tag,i,v,props[tag][str(i)]*36/upm)
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');print(width,'fresh isolated digit advances',vals);c.close()
 b.close()
print(len(data['cases']),'archive raster hashes and red line positions; OpenType GSUB/hmtx independent oracle; 8 live controls and 40 fresh isolated advances PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
