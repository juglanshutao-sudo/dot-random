from pathlib import Path
import sys,runpy,hashlib,json,subprocess,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
oracle=runpy.run_path(str(Path(__file__).with_name('sashigane-oracle.py')))['solve'];levels=json.loads((p/'levels.json').read_text())
rng=random.Random(2451);cases=levels+[{'n':4,'clues':{str(i):rng.choice(['○','3','4','5','6','←','→','↑','↓']) for i in rng.sample(range(16),rng.randint(0,5))}} for _ in range(120)]
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))"
D=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]))
norm=lambda t:frozenset(tuple(v) for v in t)
total=[0,0,0]
for i,(q,d) in enumerate(zip(cases,D)):
 s=oracle(q,limit=2)
 if i<4:assert len(s)==1 and norm(s[0])==norm(q['solution'])
 assert len(d)==len(s)
 if len(s)==1:assert norm(s[0])==norm(d[0])
 # validate each model answer through independent region and clue structure
 for sol in d:
  n=q['n'];ret=set()
  for b,h,v in sol:
   y,x=divmod(b,n);r,u=divmod(h,n);w,c=divmod(v,n)
   assert y==r and x==c and u!=x and w!=y
   pts={y*n+a for a in range(min(x,u),max(x,u)+1)}|{a*n+x for a in range(min(y,w),max(y,w)+1)}
   assert not (ret&pts);ret|=pts
   for a in pts:
    mark=q['clues'].get(str(a))
    if mark:assert (a==b and mark in ['○',str(len(pts))]) or (a==h and mark==('→' if u<x else '←')) or (a==v and mark==('↓' if w<y else '↑'))
  assert len(ret)==n*n
 if i>=4:total[len(s)]+=1
print('4 levels independent unique; 120 fresh clues, impossible/unique/multiple',total)
