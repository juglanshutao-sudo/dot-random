from native import *
import math
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n in [0,1,1234567890123456789**2-1,10**120-1]:
   p.fill('#a',str(n));assert p.locator('#table tr').count()==0;p.click('#go')
   r=math.isqrt(n);assert f'整数根 {r} · 牛顿 一致' in p.locator('#result').inner_text()
   assert '满足区间' in p.locator('#metrics').inner_text()
   p.select_option('#mode','bit');assert p.locator('#table tbody tr').count()==(max(1,n.bit_length())+1)//2
   p.select_option('#mode','newton');assert (p.locator('#table tbody tr').count()>0)==bool(n)
  p.fill('#a','-1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 fresh huge/square/zero integer sqrt controls, exact displayed root and bit/Newton mode, stale/invalid')
