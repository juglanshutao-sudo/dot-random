from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for seed,ops,keys in [('0','+ -999\n+ 999\n? 5\nsplit 0',[-999,999]),('4294967295','+ 0\n+ 0\n- 0\n? 0',[]),('17','\n'.join('+ '+str(i) for i in range(32)),list(range(32)))]:
   p.fill('#seed',seed);p.fill('#ops',ops);assert p.locator('#trace tbody tr').count()==0
   p.click('#go');assert str(len(keys))+' 个键' in p.locator('#result').inner_text()
   assert p.locator('#trace tbody tr').count()==len(ops.splitlines())
   if 'split' in ops:assert p.locator('#graphs .card').count()==3
  p.fill('#ops','+ 1000');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual operation lists incl extremes/duplicates/split/32 keys, invalid and stale')
