from common import *
from importlib.machinery import SourceFileLoader
import itertools
R=SourceFileLoader('R',str(Path(__file__).with_name('P541-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for n,d,s in [(14,0,4294967295),(14,100,0),(11,72,173),(1,100,1),(9,35,626)]:
   pg.locator('#n').fill(str(n));pg.locator('#d').fill(str(d));pg.locator('#s').fill(str(s));assert pg.locator('#graph circle').count()==0
   pg.locator('#gen').click();A=R.gen(n,d,s)
   e={(i,j) for i,j in itertools.combinations(range(n),2) if A[i][j]}
   assert set(tuple(map(int,row.split())) for row in pg.locator('#e').input_value().splitlines())==e
   vals=pg.locator('#metrics b').all_inner_texts()
   c=[int(i.strip()) for i in vals[0].split(',')]; assert R.check(A,dict(best=c,exact=c,nodes=int(vals[1]),subsets=int(vals[3])))==len(c)
   assert pg.locator('#graph circle[fill="#3457b5"]').count()==len(c)
  pg.locator('#e').fill('0 1\n1 0');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#graph circle').count()==0 and pg.locator('#metrics b').count()==0
  print('PASS actual offline',w,'five graphs seed/edges/witness/node colors/counts; stale/duplicate rejection')
