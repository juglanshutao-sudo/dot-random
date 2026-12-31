import sys,pathlib,os,json,gzip,hashlib,io,math,re
from PIL import Image,ImageChops
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw);print('archived',len(arch['cases']),arch['browser'],flush=True)
def hit(pe,fill,stroke,vis):
 if pe==0:return [vis and fill,vis and stroke,False]
 if pe==1:return [True,False,False]
 if pe==2:return [False,True,False]
 return [True,True,False]
def exercise(page,w):
 def sel(id,i):page.select_option('#'+id,index=i)
 def now():return page.evaluate('window.last')
 count=0
 if n==777:
  for mode in range(2):
   sel('mode',mode)
   for size in range(2):
    sel('size',size)
    for pos in range(2):
     sel('pos',pos);a=now();assert a['supported']
     b,r=a['base'],a['annotation']
     if mode==0:assert r['y']+r['h']/2<b['y']+b['h']/2 if pos==0 else r['y']+r['h']/2>b['y']+b['h']/2,(a,pos)
     else:assert r['x']+r['w']/2>b['x']+b['w']/2 if pos==0 else r['x']+r['w']/2<b['x']+b['w']/2,(a,pos)
     count+=1
  page.evaluate("document.querySelector('#probe').style.fontSize='29px'")
  b=page.locator('#base').bounding_box();r=page.locator('#anno').bounding_box();assert r['x']<b['x']
 elif n==778:
  for pe in range(4):
   sel('pe',pe)
   for fi in range(2):
    sel('fill',fi)
    for st in range(2):
     sel('stroke',st)
     for vi in range(2):
      sel('vis',vi);page.locator('#probe').scroll_into_view_if_needed()
      # actual native hit test with live scene (refresh via click is not used to fabricate geometry).
      exp=['shape' if k else 'bg' for k in hit(pe,bool(fi),st==0,vi==0)]
      a=page.evaluate("""()=>[[120,60],[58,60],[20,60]].map(([x,y])=>{let m=document.querySelector('#probe').getScreenCTM();let p=new DOMPoint(x,y).matrixTransform(m);return document.elementFromPoint(p.x,p.y).id})""")
      assert a==exp,(pe,fi,st,vi,a,exp)
      # click real geometric interior or stroke based on parity
      i=(pe+fi+st+vi)%3;pt=[(120,60),(58,60),(20,60)][i]
      b=page.locator('#probe').bounding_box()
      page.mouse.click(b['x']+pt[0]*b['width']/240,b['y']+pt[1]*b['height']/120)
      a=now();assert a['lastClick']['id']==exp[i],(a,exp,i)
      count+=1
 elif n==779:
  page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument')
  ids=[cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':'#'+x})['nodeId'] for x in ['ones','eights','mixed']]
  for size in range(2):
   sel('size',size);results=[]
   for mode in range(3):
    sel('num',mode);a=now();assert a['loaded'] and len(a['faces'])==1
    for id in ids:
     f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':id})['fonts'];assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==4,f
    im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
    results.append((a['widths'],im));count+=1
   prop,tab,norm=results
   assert prop[0]['eights']>prop[0]['ones']+5
   assert max(tab[0].values())-min(tab[0].values())<.1
   assert ImageChops.difference(prop[1],tab[1]).getbbox() is not None
   print('actual widths',size,[x[0] for x in results],flush=True)
 elif n==780:
  for ac in range(4):
   sel('acc',ac)
   for req in range(2):
    sel('req',req);page.click('#clear');a=now();assert a['valid']==bool(req) and a['missing']==(req==0) and not a['files'] and a['formData'][0][1]['name']=='',a;count+=1
    for file in [dict(name='fresh.bin',mimeType='application/octet-stream',buffer=b'fixture'),dict(name='fresh.txt',mimeType='text/plain',buffer=b'text12345')]:
     page.locator('#field').set_input_files(file);a=now();assert a['valid'] and not a['missing'] and not a['typeMismatch'] and a['files']==[a['formData'][0][1]]
     assert a['files'][0]==dict(name=file['name'],type=file['mimeType'],size=len(file['buffer'])),a
     count+=1
 return count
browsers(p,exercise)
