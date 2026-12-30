from native import pages,open_page,done
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  cs=[('1,2\n1,3\n1,2\n1,3\n4,4','0','1,3',4,2),('0,0','0','',1,1),('\n'.join(f'{(i+1)%12},{i}'for i in range(12)),'0','0',12,12)]
  for rows,start,F,reach,minimum in cs:
   p.fill('#rows',rows);p.fill('#start',start);p.fill('#final',F);assert p.locator('#table').inner_text()=='';p.click('#go')
   assert f'可达 {reach} · 最小 {minimum}'in p.locator('#result').inner_text()
   assert p.locator('#reduced tbody tr').count()==minimum
   p.select_option('#pick','0');assert p.locator('#groups .group').count()>=1
  p.fill('#rows','15,0');p.click('#go');assert '后继'in p.locator('#err').inner_text()
  done(p,e,r,w,'3 independent DFA states including unreachable and full 12-state cycle, actual quotient rows, partition select, invalid/stale')
