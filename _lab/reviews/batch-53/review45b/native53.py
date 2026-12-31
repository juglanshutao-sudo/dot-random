import functools
import sys,pathlib,json,re,hashlib,gzip,base64,io,math,itertools
from PIL import Image
import numpy as np
from scipy.ndimage import maximum_filter,minimum_filter
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2])
if n==843:
 b=base64.b64decode(re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1))
 f=TTFont(io.BytesIO(b));axes={a.axisTag:(a.minValue,a.defaultValue,a.maxValue) for a in f['fvar'].axes}
 assert axes['wdth']==(75.,100.,100.) and axes['wght']==(300.,400.,800.),axes
 @functools.lru_cache(None)
 def width(s,z,wd):
  ff=instantiateVariableFont(f,{'wdth':wd,'wght':400},inplace=False);cm=ff.getBestCmap()
  return sum(ff['hmtx'][cm[ord(x)]][0] for x in s)*z/ff['head'].unitsPerEm

raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
archive=json.loads(raw)
for c in archive['cases']:
 a=c['actual']
 if n==841:
  rel=a['contain']=='layout' or (a['parentPosition']=='relative' and a['childPosition']=='absolute')
  assert a['child']==dict(x=80+40*rel,y=10+20*rel,w=60,h=34)
  im=np.frombuffer(bytes.fromhex(c['rgb_hex']),dtype=np.uint8).reshape(c['height'],c['width'],3)
  x,y=c['point'];assert tuple(im[y,x])==(213,76,62)
 elif n==842:
  im=np.frombuffer(bytes.fromhex(c['rgba_hex']),dtype=np.uint8).reshape(c['height'],c['width'],4)
  a0=np.zeros(im.shape[:2],dtype=np.uint8);a0[40:80,70:130]=round(float(a['opacity'])*255);r=list(map(int,a['radius'].split()))
  ref=(maximum_filter if a['operator']=='dilate' else minimum_filter)(a0,size=(2*r[-1]+1,2*r[0]+1),mode='constant',cval=0)
  assert np.max(abs(im[:,:,3].astype(int)-ref.astype(int)))<=1
  if ref.max():assert np.max(abs(im[ref>0,:3].astype(int)-[23,111,162]))<=2
 elif n==843:
  assert c['font']['hash']==hashlib.sha256(b).hexdigest()
  assert abs(a['width']-width(a['text'],int(a['size'][:-2]),float(a['stretch'][:-1])))<2.1
  im=np.frombuffer(bytes.fromhex(c['rgb_hex']),dtype=np.uint8).reshape(c['height'],c['width'],3);mask=np.all(im<90,axis=2).astype(np.uint8)
  assert mask.sum()==c['blackPixels'] and hashlib.sha256(mask.tobytes()).hexdigest()==c['blackGlyphHash']==c['explicitWdthHash']
 elif n==844:
  month=lambda s:(int(s[:4])-1970)*12+int(s[5:])-1
  v=month(a['value']) if a['value'] else None
  assert v==a['valueAsNumber']
  mn=a['min'];mx=a['max'];step=a['step']
  low=bool(mn and v is not None and v<month(mn));high=bool(mx and v is not None and v>month(mx))
  mm=v is not None and step!='any' and (v-(month(mn) if mn else 0))%int(step)!=0
  assert (low,high,mm)==(a['underflow'],a['overflow'],a['mismatch']) and a['valid']==(not(low or high or mm or a['badInput']))
print('archive',len(archive['cases']),archive['browser'],'PASS',flush=True)

def exercise(page,w):
 def sel(k,v):page.select_option('#'+k,label=str(v))
 def last():return page.evaluate('window.last')
 count=0
 if n==841:
  for c,pp,cp in itertools.product(['none','layout'],['static','relative'],['absolute','fixed']):
   sel('contain',c);sel('parentPos',pp);sel('childPos',cp);a=last()
   pbound=c=='layout' or (cp=='absolute' and pp=='relative')
   assert a['parent']==dict(x=40,y=20,w=100,h=64)
   assert a['child']==dict(x=80+40*pbound,y=10+20*pbound,w=60,h=34),a
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
   # rightmost middle pixel should be red outside parent whenever containing parent
   assert im.getpixel((172 if pbound else 132,46 if pbound else 26))==(213,76,62),a
   count+=1
 elif n==842:
  # alpha extraction independent native SVG from scene cloned to transparent canvas
  # SVG filter semantics computed via scipy morphology, no UI DOM values substituted
  for op,rad,al in itertools.product(['dilate','erode'],['0','2','4 2','8','22'],['1','0.5']):
   sel('op',op);sel('radius',rad);sel('alpha',al)
   a=last();assert a['operator']==op and a['radius']==rad and a['opacity']==al
   # Actual SVG DOM rasterized by browser with no CSS checkerboard.
   encoded=page.locator('#probe').evaluate("""async el=>{let s=new XMLSerializer().serializeToString(el),b=new Blob([s],{type:'image/svg+xml'});let img=new Image;let u=URL.createObjectURL(b);img.src=u;await img.decode();let c=document.createElement('canvas');c.width=230;c.height=120;c.getContext('2d').drawImage(img,0,0);URL.revokeObjectURL(u);return c.toDataURL()}""")
   im=np.array(Image.open(io.BytesIO(base64.b64decode(encoded.split(',')[1]))).convert('RGBA'));a0=np.zeros((120,230),dtype=np.uint8);a0[40:80,70:130]=round(255*float(al));r=list(map(int,rad.split()));rx=r[0];ry=r[-1]
   ref=(maximum_filter if op=='dilate' else minimum_filter)(a0,size=(2*ry+1,2*rx+1),mode='constant',cval=0)
   assert np.max(np.abs(im[:,:,3].astype(int)-ref.astype(int)))<=1,(op,rad,al,np.unique(im[:,:,3],return_counts=True),np.unique(ref,return_counts=True))
   if ref.max():assert np.max(abs(im[ref>0,:3].astype(int)-[23,111,162]))<=2
   count+=1
 elif n==843:
  page.evaluate('document.fonts.ready')
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable')
  root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  for sample,size in itertools.product(['HHHH','WIWI'],[32,40]):
   sel('sample',sample);sel('size',size);obs=[]
   for wd in [75,87.5,100]:
    sel('stretch',wd);a=last();expected=width(sample,size,wd)
    assert a['loaded'] and a['transform']=='none' and a['variation']=='normal' and abs(a['width']-expected)<2.1,(a,expected)
    fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4,fonts
    im=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));x=np.nonzero(np.all(im<80,axis=2))[1];obs.append((a['width'],x.max()-x.min()+1))
    # independent same font axis direct setting, probe compare screenshot pixel exact
    page.locator('#glyph').evaluate("(e,wd)=>{e.style.fontStretch='100%';e.style.fontVariationSettings='\"wdth\" '+wd}",wd)
    im2=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'))
    assert np.array_equal(im,im2),(sample,size,wd,np.mean(im!=im2))
    page.locator('#glyph').evaluate("(e,wd)=>{e.style.fontStretch=wd+'%';e.style.fontVariationSettings='normal'}",wd)
    count+=1
   assert all(obs[i][0]<obs[i+1][0] and obs[i][1]<obs[i+1][1] for i in [0,1]),obs
 elif n==844:
  month=lambda s:(int(s[:4])-1970)*12+int(s[5:])-1
  for mn,mx,step in itertools.product([False,True],[False,True],['1','2','3','any']):
   page.select_option('#min',index=int(mn));page.select_option('#max',index=int(mx));sel('step',step)
   for i,s in enumerate(['1970-01','1969-12','2024-10','2024-11','2025-02','2025-06','2025-07','2025-13','']):
    page.select_option('#sample',index=i);page.click('#assign');a=last()
    v=month(s) if s and i!=7 else None
    low=mn and v is not None and v<month('2024-11');high=mx and v is not None and v>month('2025-06')
    mismatch=v is not None and step!='any' and (v-(month('2024-11') if mn else 0))%int(step)!=0
    assert a['valueAsNumber']==v and a['value']==(s if v is not None else '') and a['valid']==(not(low or high or mismatch)) and a['underflow']==bool(low) and a['overflow']==bool(high) and a['mismatch']==bool(mismatch),(a,low,high,mismatch)
    count+=1
  page.select_option('#min',index=1);page.select_option('#max',index=1);sel('step','2');page.fill('#field','2025-03');a=last();assert a['valueAsNumber']==662 and a['valid'],a
 return count
if "--oracle-only" not in sys.argv:browsers(p,exercise)
