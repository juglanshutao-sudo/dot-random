from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P665-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for mode,h,font,a in [('empty',24,24,'-8px'),('text',48,16,'baseline'),('hidden',48,20,'8px'),('text',24,20,'top'),('hidden',24,16,'bottom')]:
   for id,v in [('mode',mode),('height',h),('font',font),('align',a)]:p.select_option('#'+id,value=str(v))
   r=p.evaluate('record');assert [r[k]for k in ['mode','h','font','align']]==[mode,h,font,a];R.check(r)
   v=p.evaluate("()=>{let row=document.querySelector('#row').getBoundingClientRect(),box=document.querySelector('#box').getBoundingClientRect(),inr=document.querySelector('#innerMarker');return [row.height,document.querySelector('#parentMarker').getBoundingClientRect().bottom-row.y,inr?inr.getBoundingClientRect().bottom-row.y:null,box.y-row.y,box.bottom-row.y,getComputedStyle(document.querySelector('#box')).verticalAlign]}")
   assert v==[r[k]for k in ['lineHeight','base','inner','top','bottom','css']]
  done(p,e,req,w,'5 actual native empty/text/hidden + offset/top/bottom; separate direct DOM baseline and geometry measurements exact')
