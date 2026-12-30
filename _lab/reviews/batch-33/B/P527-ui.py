from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for R,C,base,ops in [(1,1,1000000,[[1,1,1,1,1000000]]*100),(3,4,-7,[[1,2,3,4,10],[2,1,2,3,-9]]),(20,20,0,[])]:
   for i,v in [('R',R),('C',C),('base',base)]:p.fill('#'+i,str(v))
   p.fill('#ops','\n'.join(','.join(map(str,x)) for x in ops));assert p.locator('#grid td').count()==0
   p.click('#go');p.select_option('#stage','final')
   exp=[base+sum(v for a,b,c,d,v in ops if a<=i<=c and b<=j<=d)for i in range(1,R+1)for j in range(1,C+1)]
   assert list(map(int,p.locator('#grid td').all_inner_texts()))==exp
   p.select_option('#stage','diff');assert p.locator('#grid td').count()==(R+1)*(C+1)
  p.fill('#ops','1,2,1,1,3');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 fresh grids incl 1×1 max update, signed overlap, empty20×20, stages, stale/invalid')
