from native import pages,open_page,done
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  for n,m in [(0,1),(31,97),(255,1000000007),(100000,10**59+9)]:
   a=0;f=1%m
   for _ in range(n):a,f=f,(a+f)%m
   p.fill('#n',str(n));p.fill('#m',str(m));assert p.locator('#cards').inner_text()=='';p.click('#go')
   assert p.locator('#result').inner_text()==f'三算法完全一致 · F({n}) mod {m} = {a}'
   assert p.locator('#cards .card').count()==3
   p.select_option('#which','matrix');assert p.locator('#trace tbody tr').count()==n.bit_length()
  p.fill('#m','0');p.click('#go');assert '模数m'in p.locator('#err').inner_text()
  done(p,e,r,w,'4 independent modular recurrence values, actual 60-digit modulus/max n, empty stale, matrix trace and invalid UI')
