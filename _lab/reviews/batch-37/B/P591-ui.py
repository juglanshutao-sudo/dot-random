from native import *
import statistics
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,c in [([],[-10**9]),([1,4,8,9],[2]),([-10**9],[10**9]),([0]*100,[1]*100)]:
   p.fill('#a',','.join(map(str,a)));p.fill('#b',','.join(map(str,c)));assert not p.locator('#metrics').inner_text()
   p.click('#go');v=statistics.median(a+c);f=str(int(v))if int(v)==v else str(v);assert '中位数 '+f+' ·' in p.locator('#result').inner_text()
   assert p.locator('#aa .chip').count()==len(a) and p.locator('#bb .chip').count()==len(c)
   assert p.locator('#aa .left').count()+p.locator('#bb .left').count()==(len(a+c)+1)//2
  p.fill('#a','2,1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual empty/unequal/extreme/100+100 inputs, independent median and partition counts, stale/invalid')
