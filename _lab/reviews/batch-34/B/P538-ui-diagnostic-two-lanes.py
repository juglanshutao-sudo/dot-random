from native import *
from PIL import Image,ImageChops
import io
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for text,d,width,over in [('ABCDEFGHIJKLMN1234567890','ltr',80,True),('تجربة قياس النص العربي والحروف','rtl',120,True),('AB','ltr',200,False)]:
   p.fill('#txt',text);p.select_option('#dir',d);p.select_option('#w',str(width))
   a=p.evaluate('''()=>['clip','ellipsis'].map(id=>{let n=document.getElementById(id),r=document.createRange();r.selectNodeContents(n);return [n.clientWidth,n.scrollWidth,r.getBoundingClientRect().width,n.textContent,getComputedStyle(n).direction]})''')
   assert a[0]==a[1] and a[0][0]==width and (a[0][1]>width)==over and a[0][3:]==[text,d]
   assert ('实测溢出' if over else '未溢出') in p.locator('#status').inner_text()
   imgs=[Image.open(io.BytesIO(p.locator('#'+key).screenshot(animations='disabled'))).convert('RGB') for key in ['clip','ellipsis']]
   diff=ImageChops.difference(*imgs);print('PIXEL DIAGNOSTIC',w,repr(text),d,width,over,diff.getbbox(),sum(any(t) for t in diff.getdata()),[im.size for im in imgs],flush=True);assert bool(diff.getbbox())==over
  p.fill('#txt','');assert p.locator('#rows tr').count()==0 and p.locator('#error').inner_text()
  done(p,e,req,w,'3 fresh actual LTR/RTL/short cases, native range and screenshot diff, invalid clear')
