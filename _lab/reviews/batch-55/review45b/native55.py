import pathlib,sys,json,gzip,hashlib,base64,re,io,numpy as np,itertools,math
from PIL import Image
from fontTools.ttLib import TTFont
from urllib.parse import parse_qs
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2])
def bg_model(a):
 h,w=108,148;y,x=np.mgrid[:h,:w];off={'border-box':0,'padding-box':8,'content-box':24}
 o=off[a['origin']];c=off[a['clip']];ws,hs=[int(v[:-2])for v in a['imageSize'].split()]
 clip=(x>=c)&(x<w-c)&(y>=c)&(y<h-c);red=clip&(x>=o)&(x<o+ws)&(y>=o)&(y<o+hs)
 im=np.full((h,w,3),255,dtype=np.uint8);im[clip]=[122,201,166];im[red]=[216,71,56];return im
def disp_model(a):
 # sample inverse displacement according to x/y channel values
 M={'red':{'R':1,'G':0},'lime':{'R':0,'G':1},'yellow':{'R':1,'G':1}}
 c=M[a['map']];dx=int(a['scale']*(c[a['x']]-.5));dy=int(a['scale']*(c[a['y']]-.5))
 y,x=np.mgrid[:120,:230];inside=(x+dx>=70)&(x+dx<130)&(y+dy>=40)&(y+dy<80);im=np.zeros((120,230,4),np.uint8);im[inside]=[23,111,162,255];return im
def submission(val,action):
 success=bool(val) or action in ['skip','reqSkip','direct'];submitter={'normal':'normal','reqNormal':'normal','skip':'skip','reqSkip':'skip'}.get(action)
 events=[dict(type='invalid',id='field')] if not success else [] if action=='direct' else [dict(type='submit',submitter=submitter,data=[['message',val]]+([['action',submitter]]if submitter else []))]
 fields={'message':[val]}
 if submitter:fields['action']=[submitter]
 return success,events,fields
if n==875:
 fonts={}
 for family in ['Genuine','Missing']:
  data=base64.b64decode(re.search('font-family:'+family+r';src:url\(data:[^;,]+;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));font=TTFont(io.BytesIO(data));maps={}
  g=font['GSUB'].table
  for tag in ['smcp','c2sc']:
   mp={}
   for rec in g.FeatureList.FeatureRecord:
    if rec.FeatureTag==tag:
     for j in rec.Feature.LookupListIndex:
      for st in g.LookupList.Lookup[j].SubTable:
       if hasattr(st,'mapping'):mp.update(st.mapping)
   maps[tag]=mp
  fonts[family]=(data,font,font.getBestCmap(),maps)
 assert all(fonts['Genuine'][3][t]for t in ['smcp','c2sc']) and not any(fonts['Missing'][3].values())
 def glyph_model(fam,caps,text):
  b,f,c,m=fonts[fam];glyphs=[]
  for char in text:
   g=c[ord(char)]
   if caps!='normal' and char.islower():g=m['smcp'].get(g,g)
   if caps=='all-small-caps' and char.isupper():g=m['c2sc'].get(g,g)
   glyphs.append(g)
  return glyphs,sum(f['hmtx'][g][0]*48/f['head'].unitsPerEm for g in glyphs)
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
archive=json.loads(raw)
for c in archive['cases']:
 a=c['actual']
 if n==873:
  im=np.frombuffer(bytes.fromhex(c['rgb_hex']),np.uint8).reshape(c['height'],c['width'],3);assert np.array_equal(im,bg_model(a))
 elif n==874:
  im=np.frombuffer(bytes.fromhex(c['rgba_hex']),np.uint8).reshape(c['height'],c['width'],4);assert np.max(abs(im.astype(int)-disp_model(a).astype(int)))<=1
 elif n==875:
  fam=a['family'];caps=a['caps'];syn=a['synthesis'];gs,w0=glyph_model(fam,caps,a['text'])
  assert gs==c['model']['glyphs'] and abs(w0-c['model']['width'])<1e-10
  im=np.frombuffer(bytes.fromhex(c['rgb_hex']),np.uint8).reshape(c['height'],c['width'],3);mask=(np.all(im<90,axis=2)*255).astype(np.uint8)
  assert hashlib.sha256(mask.tobytes()).hexdigest()==c['blackHash'];assert c['explicitFeatureHash']==c['blackHash'] if fam=='Genuine' else c['explicitFeatureHash'] is None
 else:
  success,events,fields=submission(c['input'],c['method']);assert a['events']==events and a['valid']==bool(c['input'])
  if success:assert parse_qs(c['request']['postData'],keep_blank_values=True)==fields
  else:assert c['request'] is None
print('archive',len(archive['cases']),archive['browser'],'PASS',flush=True)
def exercise(page,w):
 def sel(k,v):page.select_option('#'+k,value=str(v))
 def last():return page.evaluate('window.last')
 count=0
 if n==873:
  for o,c,s in itertools.product(['border-box','padding-box','content-box'],['border-box','padding-box','content-box'],['50 34','116 68']):
   for id,v in [('origin',o),('clip',c),('size',s)]:sel(id,v)
   a=last();assert a['origin']==o and a['clip']==c
   # hide surrounding content and align origin to absolute integer for full-pixel capture only
   page.evaluate("""()=>{document.body.style.background='white';document.querySelector('main').style.visibility='hidden';let p=document.getElementById('probe');p.style.position='fixed';p.style.left='0';p.style.top='0';p.style.margin='0';p.style.visibility='visible';p.style.outline='none';p.style.zIndex='9999'}""")
   im=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));assert np.array_equal(im,bg_model(a)),(o,c,s)
   page.evaluate("""()=>{document.body.style.background='';document.querySelector('main').style.visibility='';let p=document.getElementById('probe');for(let k of ['position','left','top','margin','visibility','outline','z-index'])p.style.removeProperty(k)}""");count+=1
 elif n==874:
  def raster():
   enc=page.locator('#probe').evaluate("""async el=>{let s=new XMLSerializer().serializeToString(el),b=new Blob([s],{type:'image/svg+xml'}),u=URL.createObjectURL(b),img=new Image;img.src=u;await img.decode();let c=document.createElement('canvas');c.width=230;c.height=120;c.getContext('2d').drawImage(img,0,0);URL.revokeObjectURL(u);return c.toDataURL()}""")
   return np.array(Image.open(io.BytesIO(base64.b64decode(enc.split(',')[1]))).convert('RGBA'))
  for m,ch,s in itertools.product(['red','lime','yellow'],['RG','GR'],[0,8,16]):
   for id,v in [('map',m),('channel',ch),('scale',s)]:sel(id,v)
   a=last();assert np.max(abs(raster().astype(int)-disp_model(a).astype(int)))<=1;count+=1
  # fresh negative scale reverses sample movement
  sel('map','red');sel('channel','RG');page.locator('#dm').evaluate("e=>e.setAttribute('scale','-12')")
  a=last();a['scale']=-12;assert np.max(abs(raster().astype(int)-disp_model(a).astype(int)))<=1
 elif n==875:
  page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId'];obs={}
  for fam,text,caps,syn in itertools.product(['Genuine','Missing'],['aAbB','AAAA'],['normal','small-caps','all-small-caps'],['none','small-caps']):
   for id,v in [('family',fam),('sample',text),('caps',caps),('syn',syn)]:sel(id,v)
   page.evaluate('document.fonts.ready');a=last();assert a['loaded'] and a['support']
   ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(ff)==1 and ff[0]['isCustomFont'] and ff[0]['glyphCount']==4
   gs,expected=glyph_model(fam,caps,text)
   if fam=='Genuine' or syn=='none' or caps=='normal':assert abs(a['width']-expected)<2.1
   im=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));obs[(fam,text,caps,syn)]=im
   if fam=='Genuine':
    page.locator('#glyph').evaluate("(e,caps)=>{e.style.fontVariantCaps='normal';e.style.fontFeatureSettings='\"smcp\" '+(caps==='normal'?0:1)+',\"c2sc\" '+(caps==='all-small-caps'?1:0)}",caps)
    ref=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));assert np.array_equal(im,ref)
    page.locator('#glyph').evaluate("(e,caps)=>{e.style.fontVariantCaps=caps;e.style.fontFeatureSettings='normal'}",caps)
   count+=1
  for text,caps in itertools.product(['aAbB','AAAA'],['normal','small-caps','all-small-caps']):
   assert np.array_equal(obs[('Genuine',text,caps,'none')],obs[('Genuine',text,caps,'small-caps')])
   assert np.array_equal(obs[('Missing',text,caps,'none')],obs[('Missing',text,'normal','none')])
   if caps=='all-small-caps':assert not np.array_equal(obs[('Missing',text,caps,'none')],obs[('Missing',text,caps,'small-caps')])
 elif n==876:
  for val,act in itertools.product(['','新😀Value & ='],['normal','skip','reqNormal','reqSkip','reqNone','direct']):
   page.fill('#field',val);page.click('#'+act);a=last();ok,events,fields=submission(val,act)
   assert a['events']==events and a['valid']==bool(val),(a,val,act,events)
   count+=1
 return count
if '--oracle-only' not in sys.argv:browsers(p,exercise)
