from native import pages,open_page,done
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  cs=[(5,'1>2,2>3,4>5',2),(4,'',4),(12,','.join(f'{i}>{i+1}'for i in range(1,12)),1),(5,'1>2,1>3,1>4,1>5',4)]
  for n,E,k in cs:
   p.fill('#n',str(n));p.fill('#edges',E);assert p.locator('#paths').inner_text()=='';p.click('#go');assert f'最少 {k} 条路径'in p.locator('#result').inner_text()
   assert p.locator('#paths .path').count()==k and p.locator('#paths .node').count()==n
   assert p.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
  p.fill('#edges','1>2,2>1');p.click('#go');assert '有向环'in p.locator('#err').inner_text()
  done(p,e,r,w,'4 independently chosen actual DAG path witnesses, 12-node chain, empty and star cases, SVG bounds and invalid cycle')
