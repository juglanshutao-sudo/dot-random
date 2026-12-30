from native import pages,open_page,done
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  for s,t,expect in [('🌿x🌿aa','🌿🌿','最短长度 3 · [0, 3)'),('AABBA','AA','最短长度 2 · [0, 2)'),('abc','','最短长度 0'),('abc','z','不存在覆盖窗口')]:
   p.fill('#s',s);p.fill('#t',t);assert p.locator('#chars').inner_text()=='';p.click('#go');assert expect in p.locator('#result').inner_text()
   assert p.locator('#chars .chip').count()==len(s)
   if t and s and p.locator('#pick option').count():p.select_option('#pick','0');assert '尚缺'in p.locator('#info').inner_text()
  p.fill('#s','x'*1025);p.click('#go');assert '最多'in p.locator('#err').inner_text()
  done(p,e,r,w,'4 independent repeated/codepoint/empty/no-match window cases, trace selector, actual chips and stale/invalid')
