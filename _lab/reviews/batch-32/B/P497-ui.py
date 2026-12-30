from native import pages,open_page,done
from scipy.special import jn_zeros
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  for m,n in [(0,1),(5,6),(3,4),(1,2)]:
   p.fill('#m',str(m));p.fill('#n',str(n));assert p.locator('#rows tr').count()==0
   p.click('#solve');assert p.locator('#rows tr').count()==2 and p.locator('#conv tr').count()==5
   assert p.locator('#metrics b').nth(3).inner_text()==str(n-1)
   actual=p.locator('#metrics b').first.inner_text()
   import re
   val=float(re.search(r'[\d.]+',actual).group())
   assert abs(val-jn_zeros(m,n)[-1])<1e-3,(actual,m,n)
  p.fill('#m','6');p.click('#solve');assert p.locator('#metrics b').count()==0
  p.click('#reset');assert p.locator('#rows tr').count()==2
  assert p.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
  done(p,e,r,w,'four independent root modes, actual displayed radial node count and scipy root, stale/invalid/reset/SVG bounds')
