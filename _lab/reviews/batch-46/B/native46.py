import sys,pathlib,os,json,gzip,hashlib,io,math,re
from PIL import Image,ImageChops
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2])
f=p/'evidence/raw.json.gz'
if f.exists():
 raw=gzip.decompress(f.read_bytes());s=(p/'evidence/raw.sha256').read_text().split()[0];assert hashlib.sha256(raw).hexdigest()==s
 arch=json.loads(raw);print('archived',len(arch['cases']),arch['browser'],flush=True)
else: arch=None
if arch:
 for row in arch['cases']:
  a=row['actual']
  if n==729:
   assert (a['words'][0]['x']>0)==(a['position']=='inside')
   y0=a['words'][0]['y'];assert any(v['y']>y0 and v['x']==0 for v in a['words'])
  elif n==730:
   x=a['bbox']['x'];width=a['bbox']['w'];ref=a['referenceX'];mode=a['anchor'];rtl=a['direction']=='rtl'
   expected=ref-width/2 if mode=='middle' else ref if (mode=='end')==rtl else ref-width
   assert abs(x-expected)<1.2
  elif n==731:
   assert row['platformFonts'][0]['isCustomFont'] and row['font']['weight']==400 and row['font']['italic']==0
   assert len(bytes.fromhex(row['gray_hex']))==row['width']*row['height']
  elif n==732:
   assert a['utf16']==len(a['value'].encode('utf-16-le'))//2 and a['codePoints']==len(a['value'])
def exercise(page,w):
 def sel(id,i):page.select_option('#'+id,index=i)
 def now():return page.evaluate('window.last')
 count=0
 if n==729:
  for kind in range(3):
   sel('kind',kind)
   for size in range(2):
    sel('size',size)
    sel('pos',0);outside=now();sel('pos',1);inside=now()
    assert outside['words'][0]['x']==0 and inside['words'][0]['x']>0,(outside,inside)
    for a in [outside,inside]:
     ys=sorted(set(round(x['y'],3) for x in a['words']));assert len(ys)>1,a
     for y in ys[1:]:
      assert min(x['x'] for x in a['words'] if round(x['y'],3)==y)<1,a
     count+=1
  # fresh width not in original choices, measured by natural Range geometry.
  page.evaluate("document.querySelector('#probe').style.width='140px'")
  a=page.locator('#item').evaluate("e=>{let p=e.getBoundingClientRect();return [...e.querySelectorAll('span')].map(s=>{let r=s.getBoundingClientRect();return [r.x-p.x,r.y-p.y]})}")
  assert a[0][0]>0 and len(set(x[1] for x in a))>1
 elif n==730:
  for d in range(2):
   sel('dir',d)
   for anchor in range(3):
    sel('anchor',anchor)
    for sample in range(3):
     sel('sample',sample);a=now();x=a['bbox']['x'];width=a['bbox']['w'];ref=a['referenceX']
     expected=ref-width/2 if anchor==1 else ref if (anchor==0)==(d==0) else ref-width
     assert abs(x-expected)<1.2,(a,expected)
     # computed bbox and rendered blue rectangle attributes agree.
     assert abs(float(page.locator('#bbox').get_attribute('x'))-x)<.01
     count+=1
  page.evaluate("document.querySelector('#glyph').setAttribute('x', '105')")
  a=page.locator('#glyph').evaluate("e=>({x:e.getBBox().x,w:e.getBBox().width})");assert abs(a['x']-105)<1.2,a
 elif n==731:
  page.evaluate('document.fonts.ready');assert now()['loaded']
  # CDP verifies single actual custom face, not fallback.
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable')
  doc=cdp.send('DOM.getDocument');nid=cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':'#glyph'})['nodeId']
  def pixels():return Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
  imgs={}
  for sy in range(4):
   sel('syn',sy)
   for wt in range(2):
    sel('weight',wt)
    for st in range(2):
     sel('style',st);a=now()
     assert a['loaded'] and len(a['faces'])==1 and a['faces'][0]['weight']=='400',a
     f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts']
     assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==4,f
     imgs[sy,wt,st]=pixels();count+=1
  def delta(x,y):return ImageChops.difference(imgs[x],imgs[y]).getbbox() is not None
  base=(0,0,0)
  for wt in range(2):
   for st in range(2):
    assert not delta(base,(0,wt,st)),(wt,st)
  assert delta(base,(1,1,0)) and not delta(base,(1,0,1))
  assert delta(base,(2,0,1)) and not delta(base,(2,1,0))
  assert delta(base,(3,1,1))
 elif n==732:
  def verify(expected=None):
   a=now();s=a['value'];assert a['utf16']==len(s.encode('utf-16-le'))//2 and a['codePoints']==len(s),a
   if expected is not None:assert s==expected,a
   return a
  for i,limit in enumerate([3,4,8]):
   sel('max',i);page.click('#clear')
   page.locator('#field').focus();page.keyboard.insert_text('Z😀Q😀')
   a=verify();assert a['utf16']<=limit and a['valid'],a;count+=1
   page.click('#assign');a=verify('A😀B');assert a['utf16']==4 and a['graphemes']==3 and a['valid'] and not a['tooLong'];count+=1
   page.click('#family');a=verify('👨‍👩‍👧‍👦');assert a['utf16']==11 and a['codePoints']==7 and a['graphemes']==1 and a['valid'];count+=1
   page.click('#clear');page.locator('#field').focus();page.keyboard.insert_text('e\u0301Z')
   a=verify('e\u0301Z');assert a['graphemes']==2;count+=1
  # User-entered then lower cap: tooLong after user editing and cap change.
  sel('max',2);page.click('#clear');page.locator('#field').focus();page.keyboard.insert_text('ABCDE')
  sel('max',0);a=verify('ABCDE');assert a['tooLong'] and not a['valid'],a;count+=1
 return count
browsers(p,exercise)
