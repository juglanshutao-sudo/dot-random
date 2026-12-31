import pathlib,sys,json,gzip,hashlib,base64,re,io,numpy as np,itertools,math
from PIL import Image
from fontTools.ttLib import TTFont
from urllib.parse import parse_qs
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2])
def composite(op,a,b):
 # Porter-Duff via independent premultiplied contribution coefficients
 if op=='over':r,bv=a,b*(1-a)
 elif op=='in':r,bv=a*b,0
 elif op=='out':r,bv=a*(1-b),0
 elif op=='atop':r,bv=a*b,b*(1-a)
 elif op=='xor':r,bv=a*(1-b),b*(1-a)
 else:r,bv=.5*a,.5*b
 al=r+bv
 return [round(255*r/al),0,round(255*bv/al),round(255*al)] if al else [0,0,0,0]
def verify_composite(im,op,alpha):
 y,x=np.mgrid[:120,:230];A=(x>=30)&(x<110)&(y>=20)&(y<80);B=(x>=85)&(x<165)&(y>=40)&(y<100)
 for aa,bb in itertools.product([False,True],repeat=2):
  mask=(A==aa)&(B==bb);expected=composite(op,alpha*aa,alpha*bb)
  assert np.max(abs(im[mask].astype(int)-expected))<=4,(op,alpha,aa,bb,expected,np.unique(im[mask],axis=0)[:8])
def norm(s):return s.replace('\r\n','\n').replace('\r','\n')
def wrapcheck(a):
 val=a['value'];s=norm(a['serialized'])
 if a['wrap']=='soft':assert s==val
 else:
  assert s.replace('\n','')==val.replace('\n','')
  # every original manual newline remains in the serialized stream
  pos=0
  for i,c in enumerate(val):
   if c=='\n':
    assert pos<len(s) and s[pos]=='\n';pos+=1
   else:
    while pos<len(s) and s[pos]=='\n':pos+=1
    assert pos<len(s) and s[pos]==c;pos+=1
  assert len(s.split('\n'))>=len(val.split('\n'))
  if any(len(x)>a['cols']+1 for x in val.split('\n')):assert len(s)>len(val)
if n==859:
 b=base64.b64decode(re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(b));cmap=f.getBestCmap();mp={}
 g=f['GSUB'].table
 for fr in g.FeatureList.FeatureRecord:
  if fr.FeatureTag=='ss01':
   for k in fr.Feature.LookupListIndex:
    for st in g.LookupList.Lookup[k].SubTable:
     if hasattr(st,'mapping'):mp.update(st.mapping)
 assert cmap[ord('a')] in mp and cmap[ord('H')] not in mp,mp
 def fontwidth(s,size,on):
  glyphs=[cmap[ord(c)] for c in s]
  if on:glyphs=[mp.get(x,x) for x in glyphs]
  return sum(f['hmtx'][x][0] for x in glyphs)*size/f['head'].unitsPerEm
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
archive=json.loads(raw)
for c in archive['cases']:
 a=c['actual']
 if n==857:
  match=not a['value'] and a['placeholder'] is not None
  assert a['matches']==match and a['defaultValue']==a['valueAttribute'] and a['background']==('rgb(130, 216, 176)' if match else 'rgb(229, 151, 142)')
 elif n==858:
  im=np.frombuffer(bytes.fromhex(c['rgba_hex']),dtype=np.uint8).reshape(c['height'],c['width'],4);verify_composite(im,a['operator'],float(a['alpha']))
 elif n==859:
  active=a['variant']!='normal';expected=fontwidth(a['text'],int(a['size'][:-2]),active);assert abs(a['width']-expected)<=len(a['text'])*.5+.1
  im=np.frombuffer(bytes.fromhex(c['rgb_hex']),dtype=np.uint8).reshape(c['height'],c['width'],3);mask=(np.all(im<90,axis=2)*255).astype(np.uint8)
  assert hashlib.sha256(mask.tobytes()).hexdigest()==c['blackGlyphHash']==c['explicitSs01Hash']
  assert len(c['platformFonts'])==1 and c['platformFonts'][0]['isCustomFont']
 else:
  wrapcheck(a);d=parse_qs(c['intercepted']['postData'])['message'][0];assert norm(d)==norm(a['serialized']) and d==c['decoded'] and d.replace('\r\n','').find('\n')==-1
print('verified archive',len(archive['cases']),archive['browser'],'PASS',flush=True)

def exercise(page,w):
 def sel(k,v):page.select_option('#'+k,value=str(v))
 def last():return page.evaluate('window.last')
 count=0
 if n==857:
  for hint in ['示例占位','','none']:
   sel('hint',hint)
   page.click('#defEmpty');page.click('#reset');page.wait_for_function("last.value===''")
   def ck(val,default):
    nonlocal count
    a=last();match=not val and hint!='none'
    assert a['value']==val and a['defaultValue']==default and a['matches']==match and a['valueAttribute']==default
    assert a['background']==('rgb(130, 216, 176)' if match else 'rgb(229, 151, 142)');count+=1
   ck('','');page.click('#defSeed');ck('SEED','SEED');page.click('#valueClear');ck('','SEED')
   # freshly edit arbitrary text, then clear default while dirty
   page.fill('#field','青😀X');ck('青😀X','SEED');page.click('#defEmpty');ck('青😀X','')
   page.fill('#field','');ck('','');page.click('#defSeed');ck('','SEED')
   page.click('#reset');page.wait_for_function("last.value==='SEED'");ck('SEED','SEED')
 elif n==858:
  def raster():
   enc=page.locator('#probe').evaluate("""async el=>{let s=new XMLSerializer().serializeToString(el),b=new Blob([s],{type:'image/svg+xml'}),u=URL.createObjectURL(b),img=new Image;img.src=u;await img.decode();let c=document.createElement('canvas');c.width=230;c.height=120;c.getContext('2d').drawImage(img,0,0);URL.revokeObjectURL(u);return c.toDataURL()}""")
   return np.array(Image.open(io.BytesIO(base64.b64decode(enc.split(',')[1]))).convert('RGBA'))
  for op,alpha in itertools.product(['over','in','out','atop','xor','arithmetic'],['1','0.5']):
   sel('op',op);sel('alpha',alpha);verify_composite(raster(),op,float(alpha));count+=1
  # fresh unequal source opacities on isolated SVG; independent expected overlap
  sel('op','over');page.locator('#a').evaluate("e=>e.setAttribute('flood-opacity','0.25')");page.locator('#b').evaluate("e=>e.setAttribute('flood-opacity','0.8')")
  im=raster();assert np.max(abs(im[60,95].astype(int)-composite('over',.25,.8)))<=4
 elif n==859:
  page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable')
  root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  for text,size in itertools.product(['a','aaaa','HHHH'],[40,48]):
   sel('sample',text);sel('size',size);rows=[]
   for active in [False,True]:
    sel('variant','styleset(alt-a)' if active else 'normal');a=last();assert a['loaded'] and a['supported']
    exp=fontwidth(text,size,active);assert abs(a['width']-exp)<=len(text)*.5+.1,(a,exp)
    ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(ff)==1 and ff[0]['isCustomFont'] and ff[0]['glyphCount']==len(text)
    im=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'))
    rows.append((a['width'],im))
    page.locator('#glyph').evaluate("(e,on)=>{e.style.fontVariantAlternates='normal';e.style.fontFeatureSettings='\"ss01\" '+(on?'1':'0')}",active)
    im2=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));assert np.array_equal(im,im2)
    page.locator('#glyph').evaluate("(e,on)=>{e.style.fontVariantAlternates=on?'styleset(alt-a)':'normal';e.style.fontFeatureSettings='normal'}",active);count+=1
   if text=='HHHH':assert np.array_equal(rows[0][1],rows[1][1])
   else:assert rows[0][0]<rows[1][0] and not np.array_equal(rows[0][1],rows[1][1])
 elif n==860:
  for wrap,cols in itertools.product(['soft','hard'],[8,12]):
   sel('wrap',wrap);sel('cols',cols)
   for text in ['0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ','1234567890\nabcdefghijklmnop','foo','x'*31+'\n\n'+'y'*15]:
    page.fill('#field',text);a=last();assert a['value']==text and a['wrap']==wrap and a['cols']==cols
    wrapcheck(a);count+=1
   page.click('#sample');wrapcheck(last());page.click('#line');wrapcheck(last());count+=2
 return count
if '--oracle-only' not in sys.argv:browsers(p,exercise)
