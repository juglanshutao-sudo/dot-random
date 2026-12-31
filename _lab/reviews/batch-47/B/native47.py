import sys,pathlib,os,json,gzip,hashlib,io,math,re
from PIL import Image
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2])
f=p/'evidence/raw.json.gz'
raw=gzip.decompress(f.read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw);print('archived',len(arch['cases']),arch['browser'],flush=True)
def exercise(page,w):
 def sel(id,i):page.select_option('#'+id,index=i)
 def now():return page.evaluate('window.last')
 count=0
 if n==745:
  for mode in range(2):
   sel('mode',mode)
   for lv,l in enumerate([4,8]):
    sel('left',lv)
    for rv,r in enumerate([8,4]):
     sel('right',rv)
     for st in range(2):
      sel('style',st);a=now()
      if mode:assert abs(a['gap']-6)<.1,a
      else:assert abs(a['gap'])<.1,a
      im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');x0=page.locator('#probe').bounding_box()['x'];y0=page.locator('#probe').bounding_box()['y']
      yy=round(a['left']['y']-y0+6);row=[im.getpixel((x,yy)) for x in range(im.width)]
      red=row.count((223,67,56));blue=row.count((33,102,167))
      if mode==0:
       ex=(0,0) if st else (l,0) if l>=r else (0,r)
      else:ex=(0 if st else l,r)
      assert abs(red-ex[0])<=1 and abs(blue-ex[1])<=1,(mode,l,r,st,red,blue,ex)
      count+=1
 elif n==746:
  for ba in range(5):
   sel('base',ba)
   for sa in range(2):
    sel('sample',sa);sel('y',0);a=now();sel('y',1);b=now()
    assert abs(b['box']['y']-a['box']['y']-34)<.01 and abs(b['box']['h']-a['box']['h'])<.01,(a,b)
    assert abs(a['topFromAnchor']-b['topFromAnchor'])<.01
    if ba==0 and sa==0:alpha=a['box']['y']
    if ba==1 and sa==0:assert abs(a['box']['y']-alpha)<.01
    if ba==3:assert abs(a['centerFromAnchor'])<2.0,a
    count+=2
  # fresh non-grid anchor position with actual geometry translation
  old=page.locator('#glyph').evaluate("e=>e.getBBox().y")
  page.locator('#glyph').evaluate("e=>e.setAttribute('y','99')")
  new=page.locator('#glyph').evaluate("e=>e.getBBox().y");assert abs(new-old-17)<.01
 elif n==747:
  for fc in ['none','active']:
   page.emulate_media(forced_colors=fc)
   for ad in range(2):
    sel('adjust',ad)
    for pal in range(2):
     sel('pal',pal);a=now();assert a['active']==(fc=='active'),a
     im=Image.open(io.BytesIO(page.locator('#swatch').screenshot())).convert('RGB');bg=im.getpixel((10,33));border=im.getpixel((1,10))
     expectbg=[(230,60,65),(142,72,199)][pal];expectborder=[(17,59,136),(247,209,40)][pal]
     if fc=='none' or ad:
      assert bg==expectbg and border==expectborder,(fc,ad,pal,bg,border)
     else:
      assert bg!=expectbg and border!=expectborder,(fc,ad,pal,bg,border)
     assert a['styles']['swatch']['background']==f'rgb({bg[0]}, {bg[1]}, {bg[2]})',(a,bg)
     count+=1
 elif n==748:
  for off in range(2):
   sel('off',off)
   for solo in range(2):
    sel('solo',solo)
    for checked in [False,True]:
     # toggle via native click when enabled, programmatically only when intentionally disabled.
     page.locator('#opt').evaluate("(e,v)=>{e.checked=v;e.dispatchEvent(new InputEvent('input',{bubbles:true}));}",checked)
     a=now();expected={k:v for k,v in [('first','A'),('body','B'),('second','C'),('opt','yes'),('outer','D')] if (k!='first' or not solo) and (k not in ('body','second','opt') or not off) and (k!='opt' or checked)}
     assert dict(a['formData'])==expected,(a,expected)
     for k in ['first','body','second','opt','outer']:
      exp=bool(solo) if k=='first' else bool(off) if k in ['body','second','opt'] else False
      assert a['controls'][k]['effective']==exp,a
     count+=1
  sel('off',1);sel('solo',0);page.fill('#first','fresh');assert dict(now()['formData'])=={'first':'fresh','outer':'D'}
 return count
browsers(p,exercise)
