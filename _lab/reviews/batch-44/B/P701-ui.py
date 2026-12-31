from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P701-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for seq,k,cost in [([0,1,2,0,3,0,4,1,2,3,4],3,777),([],16,0),([0,1,0,1,2,0,2],1,1000)]:
   for id,v in [('a',' '.join(map(str,seq))),('k',k),('p',cost)]:p.fill('#'+id,str(v))
   assert not p.locator('#table').inner_text();p.click('#go');r=R.ref(seq,k,cost)
   ex=[]
   for x in r['rows']:
    frames=' '.join(('∅'if f['v']is None else str(f['v']))+':'+str(f['b'])for f in x['frames'])
    ex.append([str(x['v']),frames+' '+('命中'if x['hits'][0]else'缺页'),str(x['hand']),str(x['stepScan']),','.join(map(str,x['lru']))+' '+('命中'if x['hits'][1]else'缺页'),','.join(map(str,x['fifo']))+' '+('命中'if x['hits'][2]else'缺页')])
   assert [v.locator('td').all_inner_texts()for v in p.locator('#table tbody tr').all()]==ex
   assert p.locator('#result').inner_text()=='缺页 CLOCK/LRU/FIFO '+' / '.join(map(str,r['miss']))
   assert p.locator('#buckets .card').all_inner_texts()==['假设成本 '+' / '.join(map(str,r['cost'])),f"CLOCK候选访问 {r['scan']}"]
  p.fill('#a','32');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual cache traces incl repeated references/empty/capacity1, every frame/bit/hand/scan/cost and stale invalid')
