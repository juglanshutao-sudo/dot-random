from pathlib import Path
import sys,runpy,hashlib,json,subprocess,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
solve=runpy.run_path(str(Path(__file__).with_name('heteromino-oracle.py')))['exact_cover']
levels=json.loads((p/'levels.json').read_text());print('levels schema',str(levels)[:180])
def model(l):
 return json.loads(subprocess.check_output(['node','-e',"let m=require(process.argv[1]);let l=JSON.parse(process.argv[2]);console.log(JSON.stringify(m.solve(l)))",str((p/'core.js').resolve()),json.dumps(l)]))
def normalize(s):return frozenset(frozenset(t) for t in s)
def check(l,unique=False):
 n=l['n'];cells=[divmod(i,n) for i in range(n*n) if i not in l['black']];ss=solve(cells);v=model(l)
 if unique:assert len(ss)==1
 assert len(v)==min(len(ss),2)
 oracle={normalize([[i*n+j for i,j in t] for t in s]) for s in ss}
 assert all(normalize(s) in oracle for s in v)
 return len(ss)
for l in levels:print('level',check(l,True))
r=random.Random(674)
count=[0,0,0]
for _ in range(90):
 n=4;k=r.choice([3,6,9,12,15]);l={'n':n,'black':sorted(set(range(n*n))-set(r.sample(range(n*n),k)))};count[min(check(l),2)]+=1
print('90 fresh 4x4 random boards unsolved/unique/multiple',count)
