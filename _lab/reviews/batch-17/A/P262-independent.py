import sys,json,subprocess,itertools,collections
from pathlib import Path
p=Path(sys.argv[1])
def feedback(s,g):
 exact=sum(a==b for a,b in zip(s,g));common=sum((collections.Counter(s)&collections.Counter(g)).values());return (exact,common-exact)
def remaining(c,h):return [s for s in c if all(feedback(s,g)==tuple(f) for g,f in h)]
def hint(c):
 def worst(g):
  return max(collections.Counter(feedback(s,g) for s in c).values())
 return min(c,key=worst) if c else None
js="const M=require('./core');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i),h=p.history.slice(),steps=[];while(1){let c=M.filter(M.codes(p.n,p.k),h),g=M.hint(c),f=M.feedback(p.secret,g);steps.push({count:c.length,guess:g,f});h.push({guess:g,f});if(f[0]===p.n)break}return {p,steps}})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));res=[]
for d in data:
 P=d['p'];h=[(x['guess'],x['f']) for x in P['history']];c=list(itertools.product(range(P['k']),repeat=P['n']));path=[]
 for step in d['steps']:
  c=remaining(c,h);g=hint(c);f=feedback(P['secret'],g)
  assert len(c)==step['count'] and list(g)==step['guess'] and list(f)==step['f']
  h.append((g,f));path.append(dict(count=len(c),guess=g,f=f))
 res.append(dict(p=P,steps=path));print(P['n'],P['k'],'independent minimax/candidate filter steps',len(path))
cases=list(itertools.product(list(itertools.product(range(4),repeat=3)),repeat=2))
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.feedback(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
assert out==[list(feedback(*a)) for a in cases]
print(len(cases),'all 3-position/4-symbol secret-guess pairs exact')
print(json.dumps(res))
