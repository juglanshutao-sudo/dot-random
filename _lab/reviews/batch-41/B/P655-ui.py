from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P655-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for s in ['甲🙂乙甲🙂','a'*60,'','abacdcab']:
   p.fill('#a',s);assert p.locator('#table').inner_text()=='';p.click('#go')
   dp=[[j-i+1 if j>=i else 0 for j in range(60)]for i in range(60)]if len(s)==60 else R.reference(s)
   k=dp[0][-1]if dp else 0;assert f'最长长度 {k}'==p.locator('#result').inner_text()
   table=p.locator('#table tbody tr').all()
   for i,row in enumerate(table):
    vals=row.locator('td').all_inner_texts()[1:];assert vals==[str(dp[i][j])if i<=j else '·'for j in range(len(s))]
   t=p.locator('#witness').inner_text().removeprefix('见证：');v,ix=t.split(' · 码点位置：');idx=list(map(int,ix.strip().split(', ')))if ix.strip()else[];assert v==v[::-1]==''.join(s[i]for i in idx) and len(v)==k and idx==sorted(set(idx))
  p.fill('#a','🙂'*61);p.click('#go');assert '60' in p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual Unicode/maximum-length/empty/ambiguous strings; every DP cell/witness and stale >60 invalid')
