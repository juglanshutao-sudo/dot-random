from native import *
from reference import bst_brute
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for weights in [[0],[0,0,0,0],[7,5,1,9,1,3],[10000,0,0,0,0,0,0,0,0,0]]:
   p.fill('#w',','.join(map(str,weights)));assert p.locator('#graphs svg').count()==0
   p.click('#go');assert f'DP最优 {bst_brute(weights)} ·' in p.locator('#result').inner_text()
   assert p.locator('#graphs svg').count()==2 and p.locator('#table tbody tr').count()==len(weights)
  p.fill('#w','1,-1');p.click('#go');assert p.locator('#err').inner_text() and p.locator('#graphs svg').count()==0
  done(p,e,req,w,'4 fresh explicit-depth optimum cases, zero mass/10 keys/tie/invalid')
