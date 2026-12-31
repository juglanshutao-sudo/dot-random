import sys,pathlib,json,gzip,hashlib,io,math,re,numpy as np
from PIL import Image
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw);print('archived',len(arch['cases']),arch['browser'],flush=True)
def matrix(ty,param):
 L=np.tile([.213,.715,.072],(3,1))
 if ty=='saturate':return L+(np.eye(3)-L)*float(param)
 if ty=='hueRotate':
  t=math.radians(float(param))
  S=np.array([[-.213,-.715,.928],[.143,.140,-.283],[-.787,.715,.072]])
  return L+(np.eye(3)-L)*math.cos(t)+S*math.sin(t)
 return np.array([[0,0,1],[0,1,0],[1,0,0]])
def exercise(page,w):
 def sel(id,i):page.select_option('#'+id,index=i)
 def now():return page.evaluate('window.last')
 count=0
 if n==793:
  for k in range(8):
   sel('kind',k)
   for ps in range(2):
    sel('pseudo',ps);a=now();exp=k in (0,3,4)
    assert a['matches']==exp and a['background']==('rgb(114, 209, 161)' if exp else 'rgb(235, 119, 112)'),a
    assert a['matches']==not_blocked(a['childNodes'])
    count+=1
  # Fresh combined comment/zero-length text then tab toggles actual selector.
  assert page.locator('#probe').evaluate("e=>{e.replaceChildren(document.createComment('fresh'),document.createTextNode(''));return e.matches(':empty')}")
  assert not page.locator('#probe').evaluate("e=>{e.append(document.createTextNode('\\t'));return e.matches(':empty')}")
 elif n==794:
  for ty in range(3):
   sel('type',ty)
   for pa in range(1 if ty==2 else 3):
    sel('param',pa)
    for pal in range(2):
     sel('pal',pal);a=now()
     im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
     src=im.getpixel((44,44));actual=im.getpixel((164,44));assert tuple(a['source'])==src
     expected=np.clip(matrix(a['type'],a['value'])@src,0,255)
     assert np.max(abs(np.array(actual)-expected))<=2.1,(a,actual,expected)
     count+=1
  # Fresh hue 37° not in UI presets, actual same native filter.
  page.evaluate("document.querySelector('#cm').setAttribute('type','hueRotate');document.querySelector('#cm').setAttribute('values','37')")
  im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
  assert np.max(abs(np.array(im.getpixel((164,44)))-np.clip(matrix('hueRotate',37)@im.getpixel((44,44)),0,255)))<=2.1
 elif n==795:
  for c in range(2):
   sel('contain',c)
   for o in range(2):
    sel('over',o)
    for pos in range(2):
     sel('pos',pos);page.locator('#probe').scroll_into_view_if_needed()
     a=now();placed=(pos==0 or c==1)
     assert abs(a['child']['x']-(105 if placed else 65))<.05 and abs(a['child']['y']-(35 if placed else 15))<.05
     clip=c==1 or (o==1 and placed)
     exp=['child','probe' if clip else 'child','parent' if placed else 'child']
     native=page.locator('#probe').evaluate("e=>{let r=e.getBoundingClientRect();return [[110,45],[125,45],[85,25]].map(([x,y])=>document.elementFromPoint(r.x+x,r.y+y).id)}")
     assert native==exp,(a,native,exp)
     page.evaluate("document.querySelectorAll('#probe .dot').forEach(e=>e.style.visibility='hidden')")
     im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
     colors={'child':(224,68,56),'probe':(255,255,255),'parent':(190,203,203)}
     assert [im.getpixel(q) for q in [(110,45),(125,45),(85,25)]]==[colors[k] for k in exp],(a,exp)
     page.evaluate("document.querySelectorAll('#probe .dot').forEach(e=>e.style.visibility='')")
     count+=1
 elif n==796:
  for req in range(2):
   sel('req',req)
   for k in range(8):
    sel('sample',k);page.click('#assign');a=now()
    assert re.fullmatch(r'#[0-9a-f]{6}',a['value']) and a['valid'] and not a['badInput'] and not a['missing'] and a['formData']==[['color',a['value']]],a
    if k==0:assert a['value']=='#12abef'
    if k==1:assert a['value']=='#123456'
    if k in [6,7]:assert a['value']=='#000000'
    count+=1
   page.locator('#field').fill('#9a3c71');a=now();assert a['value']=='#9a3c71' and a['lastAssigned'] is None
 return count
def not_blocked(ch):return not any(x['type']==1 or x['type']==3 and x['data'] for x in ch)
browsers(p,exercise)
