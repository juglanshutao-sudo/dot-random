from pathlib import Path
import sys,hashlib,json,subprocess,random,runpy
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
ns=runpy.run_path(str(Path(__file__).with_name('mochikoro-oracle.py')));solve,catalog=[ns[k] for k in ['solve','catalog']]
D=catalog(4,4);print('catalog size',len(D));levels=json.loads((p/'levels.json').read_text());r=random.Random(598);cases=levels[:]
for _ in range(120):
 if r.random()<.6:
  L,C,b=r.choice(D);c={}
  for i in range(1,len(C)):
   if r.random()<.6:c[str(r.choice([j for j,v in enumerate(L) if v==i]))]=int(C[i])
 else:c={str(i):r.randint(1,7) for i in r.sample(range(16),r.randint(0,5))}
 cases.append(dict(w=4,h=4,clues=c))
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]));tot=[0,0,0]
for i,(l,v) in enumerate(zip(cases,out)):
 s=solve(l);assert len(v)==min(len(s),2);assert all(tuple(x) in s for x in v)
 if i<4:assert len(s)==1 and s[0]==tuple(l['solution'])
 else:tot[min(2,len(s))]+=1
print('4 unique levels, 120 fresh clue sets impossible/unique/multiple',tot)
