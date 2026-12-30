from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('shape',str(Path(__file__).with_name('P604-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for f,n in [(72,85),(120,35),(96,60)]:
   p.select_option('#f',str(f));p.select_option('#n',str(n))
   rows=[]
   for m in ['none','inset','circle']:
    a=p.evaluate('''m=>{let e=document.getElementById(m).querySelector('.text'),b=e.getBoundingClientRect(),x=e.querySelector('.float'),f=x.getBoundingClientRect(),r=document.createRange();r.selectNode(e.lastChild);return {float:[f.x-b.x,f.y-b.y,f.width,f.height],box:[b.width,b.height],rects:[...r.getClientRects()].filter(z=>z.width>0).map(z=>[z.x-b.x,z.y-b.y,z.width,z.height]),css:getComputedStyle(x).shapeOutside}}''',m)
    R.check(dict(mode=m,f=f,n=n,**a));rows.append(a)
   assert rows[0]['rects']==rows[1]['rects'] and rows[2]['rects'][0][0]<rows[0]['rects'][0][0]
  done(p,e,req,w,'3 fresh circle/rect shape-wrap controls, direct actual Range rects and independent line-band circle geometry')
