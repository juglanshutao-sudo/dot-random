from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P670-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,edges,rf in [(64,[[0,63]],True),(4,[[0,1],[1,2],[2,0],[2,3],[2,3]],False),(1,[],False),(5,[[0,0],[2,3]],True)]:
   p.fill('#n',str(n));p.fill('#a','\n'.join(f'{i} {j}'for i,j in edges));p.locator('#mode').set_checked(rf);assert not p.locator('#table').inner_text();p.click('#go');r,M=R.ref(n,edges,rf)
   assert [x.split('\t')[1:]for x in p.locator('#table tbody tr').all_inner_texts()]==[['1'if v else'·'for v in row]for row in M]
   count=sum(map(sum,M));add=count-sum(int(x).bit_count()for x in r['initial']);assert p.locator('#result').inner_text()==f'可达对 {count} · 新增 {add} · BFS一致 true'
   assert p.locator('#buckets .card').all_inner_texts()==[f"位查询 {r['tests']} · 行OR {r['updates']}",f"BFS邻边扫描 {r['scans']}（初始种子另计）"]
  p.fill('#a','0 64');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual graph modes 64 bit boundary/cycle/duplicate/self-loop/empty, every grid and exact operation counters, stale invalid')
