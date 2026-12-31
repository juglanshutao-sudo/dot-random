import pathlib,sys,json,gzip,hashlib,io,math,re,numpy as np,unicodedata,base64
from PIL import Image
from fontTools.ttLib import TTFont
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw);print('archived',len(arch['cases']),arch['browser'],flush=True)
def transfer(a,r):
 c=r/255;ty=a['type'];v=[float(x) for x in a['table'].split()]
 if ty=='table':
  i=min(len(v)-2,int(c*(len(v)-1)));f=c*(len(v)-1)-i;return 255*((1-f)*v[i]+f*v[i+1])
 if ty=='discrete':return 255*v[min(len(v)-1,int(c*len(v)))]
 return 255*max(0,min(1,float(a['slope'])*c+float(a['intercept'])))
def pat(kind,s):
 letter=lambda c:unicodedata.category(c).startswith('L')
 if kind==0:return all(letter(c) and unicodedata.name(c,'').startswith('GREEK') for c in s)
 if kind==1:return all(letter(c) and ord(c)>127 for c in s)
 if kind==2:return all(c in 'bcdfghjklmnpqrstvwxyz' for c in s)
 return True
def font_info():
 s=(p/'index.html').read_text();m=re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',s);b=base64.b64decode(m.group(1));f=TTFont(io.BytesIO(b));gsub=f['GSUB'].table;cmap=f.getBestCmap();maps={}
 for tag in ['subs','sups']:
  mp={}
  for row in gsub.FeatureList.FeatureRecord:
   if row.FeatureTag==tag:
    for i in row.Feature.LookupListIndex:
     for sub in gsub.LookupList.Lookup[i].SubTable:
      if hasattr(sub,'mapping'):mp.update(sub.mapping)
  maps[tag]=mp
 return f,cmap,maps
def exercise(page,w):
 def sel(id,i):page.select_option('#'+id,index=i)
 def now():return page.evaluate('window.last')
 count=0
 if n==825:
  for over in range(2):
   sel('over',over)
   for dis in range(2):
    sel('display',dis)
    for i,request in enumerate([0,30,100,-20]):
     sel('offset',i);a=now();assert a['scrollTop']==(max(0,min(80,request)) if over else 0),a
     assert a['floatboxHeight']==(50 if over or dis else 12),a;count+=1
  for over in range(2):
   sel('over',over);r=page.locator('#scroll').evaluate("e=>{e.scrollTop=57;return e.scrollTop}")
   assert r==(57 if over else 0)
 elif n==826:
  for ty in range(3):
   sel('kind',ty)
   for tab in range(2):
    sel('table',tab);a=now();im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
    for i,r in enumerate([0,64,128,192,255]):
     assert im.getpixel((20+46*i,27))==(r,100,160)
     z=im.getpixel((20+46*i,78));assert z[1:]==(100,160) and abs(z[0]-transfer(a,r))<=2.1,(a,r,z,transfer(a,r))
    count+=1
  # fresh non-grid linear slope/intercept on same renderer
  page.locator('#func').evaluate("e=>{e.setAttribute('type','linear');e.setAttribute('slope','0.31');e.setAttribute('intercept','0.27')}")
  im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');assert abs(im.getpixel((112,78))[0]-(.31*128+.27*255))<=2.1
 elif n==827:
  f,cmap,maps=font_info();page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument');nid=cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':'#glyph'})['nodeId']
  for size in range(2):
   sel('size',size)
   for sample in range(2):
    sel('sample',sample);obs=[]
    for v,tag in enumerate([None,'subs','sups']):
     sel('variant',v);a=now();assert a['loaded'] and a['supported']
     glyphs=[cmap[ord(x)] for x in a['text']]
     if tag:glyphs=[maps[tag][x] for x in glyphs]
     width=sum(f['hmtx'][x][0] for x in glyphs)*float(a['size'][:-2])/f['head'].unitsPerEm
     assert abs(width-a['width'])<3,(a,width)
     fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4
     im=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));black=np.all(im<90,axis=2);ys=np.where(black)[0];obs.append((ys.mean(),black));count+=1
    assert obs[1][0]>obs[0][0] and obs[2][0]<obs[0][0],[(a,b.sum()) for a,b in obs]
 elif n==828:
  inputs=['','Ωβ','α2','abc','é漢','Ж','bcd','xYz','😀','ζ','ñ','中','b-d']
  for kind in range(4):
   sel('kind',kind)
   for req in range(2):
    sel('req',req)
    for s in inputs:
     page.fill('#field',s);a=now();expect=pat(kind,s) if s else not req
     assert a['valid']==expect and a['missing']==(not s and bool(req)) and a['mismatch']==(bool(s) and not pat(kind,s)),(kind,s,a,expect)
     assert a['compilesV']==(kind!=3)
     count+=1
 return count
browsers(p,exercise)
