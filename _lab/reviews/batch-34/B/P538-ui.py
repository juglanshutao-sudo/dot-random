from native import *
from PIL import Image,ImageChops
import io
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for text,d,width,over in [('ABCDEFGHIJKLMN1234567890','ltr',80,True),('تجربة قياس النص العربي والحروف','rtl',120,True),('AB','ltr',200,False)]:
   p.fill('#txt',text);p.select_option('#dir',d);p.select_option('#w',str(width))
   a=p.evaluate('''()=>['clip','ellipsis'].map(id=>{let n=document.getElementById(id),r=document.createRange();r.selectNodeContents(n);return [n.clientWidth,n.scrollWidth,r.getBoundingClientRect().width,n.textContent,getComputedStyle(n).direction,getComputedStyle(n).textOverflow]})''')
   assert a[0][:-1]==a[1][:-1] and [a[0][-1],a[1][-1]]==['clip','ellipsis']
   assert a[0][0]==width and (a[0][1]>width)==over and a[0][3:5]==[text,d]
   assert ('实测溢出' if over else '未溢出') in p.locator('#status').inner_text()
   el=p.locator('#clip');el.scroll_into_view_if_needed()
   box0=el.bounding_box()
   # Same raster lane with exact same origin, only native text-overflow toggled.
   imgs=[]
   for v in ['clip','ellipsis']:
    el.evaluate('(n,v)=>n.style.textOverflow=v',v)
    assert el.evaluate('n=>getComputedStyle(n).textOverflow')==v
    assert el.bounding_box()==box0
    imgs.append(Image.open(io.BytesIO(el.screenshot(animations='disabled'))).convert('RGB'))
   el.evaluate('n=>n.style.removeProperty("text-overflow")')
   assert el.evaluate('n=>getComputedStyle(n).textOverflow')=='clip'
   diff=ImageChops.difference(*imgs);nd=sum(any(t) for t in diff.getdata())
   print('CONTROLLED PIXELS',w,d,width,over,diff.getbbox(),nd,flush=True)
   assert bool(nd)==over
  p.fill('#txt','');assert p.locator('#rows tr').count()==0 and p.locator('#error').inner_text()
  done(p,e,req,w,'3 fresh actual LTR/RTL/short cases, both lanes native geometry+computed CSS, same-origin raster toggle, invalid clear')
