import sys,pathlib,os,json,gzip,hashlib,io,math,re
from PIL import Image
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw);print('archived',len(arch['cases']),arch['browser'],flush=True)
def ctm(box,origin,deg):
 x,y=(75,42) if box==0 and origin==0 else (40,24) if box==0 else (120,75) if origin==0 else (0,0)
 c=math.cos(math.radians(deg));s=math.sin(math.radians(deg))
 return [c,s,-s,c,x-c*x+s*y,y-s*x-c*y]
def exercise(page,w):
 def sel(id,i):page.select_option('#'+id,index=i)
 def now():return page.evaluate('window.last')
 count=0
 if n==761:
  for size in range(2):
   sel('size',size)
   for mode in range(2):
    sel('mode',mode)
    sel('ori',0);a=now();sel('ori',1);b=now()
    for v in [a,b]:
     ch=v['chars'];axis='y' if mode==0 else 'x';perp='x' if mode==0 else 'y'
     assert all(ch[i][axis]<ch[i+1][axis] for i in range(len(ch)-1)),v
     assert abs(ch[0][perp]-ch[1][perp])<2,v
    if mode==0:
     assert a['chars'][0]['h']>a['chars'][1]['h']*1.6
     assert abs(b['chars'][0]['h']-b['chars'][1]['h'])<1.1
    else:
     assert a['chars']==b['chars'],(a,b)
    count+=2
  # fresh sample content with real layout, independent non-grid font size
  page.evaluate("document.querySelector('#probe').style.fontSize='29px'")
  r=page.locator('#probe span').first.bounding_box();assert r['width']>20
 elif n==762:
  for bo in range(2):
   sel('box',bo)
   for ori in range(2):
    sel('origin',ori)
    for i,deg in enumerate([90,180,0]):
     sel('angle',i);a=now();exp=ctm(bo,ori,deg)
     assert all(abs(x-y)<1e-5 for x,y in zip(exp,a['ctm'])),(a,exp)
     count+=1
  page.locator('#shape').evaluate("e=>{e.style.transformBox='fill-box'; e.style.transformOrigin='50% 50%';e.style.transform='rotate(37deg)'}")
  a=page.locator('#shape').evaluate("e=>{let m=e.getCTM();return [m.a,m.b,m.c,m.d,m.e,m.f]}")
  assert all(abs(x-y)<1e-5 for x,y in zip(a,ctm(0,0,37))),a
 elif n==763:
  page.evaluate('document.fonts.ready');results={}
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument');nid=cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':'#glyph'})['nodeId']
  for sa in range(2):
   sel('sample',sa)
   for off in range(2):
    sel('off',off)
    for sk in range(2):
     sel('skip',sk);a=now();assert a['loaded'] and len(a['face'])==1
     fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(fonts)==1 and fonts[0]['isCustomFont']
     im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
     pix=list(im.getdata());red=sum(r>150 and g<100 and b<100 for r,g,b in pix)
     results[sa,off,sk]=red;count+=1
  for off in range(2):
   assert results[0,off,0]<results[0,off,1],results
   assert abs(results[1,off,0]-results[1,off,1])<5,results
  print('actual raster red counts',results,flush=True)
 elif n==764:
  for req in range(2):
   sel('req',req)
   for off in range(2):
    # actual user selection of A before disable; separate other stays selected
    sel('off',0);page.click('#clear');page.click('#a');sel('off',off)
    a=now();assert a['radios']['a']['checked'] and not a['radios']['b']['checked'] and a['valid']
    assert a['data']==([] if off else [['choice','A']]) and a['otherData']==[['choice','C']],a;count+=1
    page.click('#clear');a=now();assert a['valid']==bool(req) and not a['data'],a;count+=1
    page.click('#b');a=now();assert a['valid'] and a['data']==[['choice','B']] and a['otherData']==[['choice','C']],a;count+=1
 return count
browsers(p,exercise)
