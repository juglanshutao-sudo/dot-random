from native import *
from reference import rooms_ref
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[[3,6],[0,3],[3,3],[3,4]],[[0,100]]*40,[],[[0,2],[1,4],[2,3],[3,5],[5,5],[4,6]]]:
   p.fill('#a','\n'.join(f'{s} {e}'for s,e in a));assert p.locator('#timeline').inner_html()=='';p.click('#go');k=rooms_ref(a)
   assert f'最少房间 {k} · 最大重叠下界 {k}'==p.locator('#result').inner_text();cells=p.locator('#table td:nth-child(4)').all_inner_texts();rooms=[-1 if x=='无'else int(x)-1 for x in cells]
   for i,(s,e0) in enumerate(a):
    assert (rooms[i]<0)==(s==e0)
    for j,(t,u) in enumerate(a[:i]):
     if rooms[i]==rooms[j] and rooms[i]>=0:assert max(s,t)>=min(e0,u)
   assert p.locator('.job').count()==sum(s<e0 for s,e0 in a)
  p.fill('#a','4 0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 inputs including 40 simultaneous, zero/end-start/empty; actual witness assignment and invalid')
