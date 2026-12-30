import random,json,subprocess,itertools
rng=random.Random(41);cases=[[],[dict(l=0,r=1,lc=False,rc=False),dict(l=1,r=2,lc=False,rc=False)],[dict(l=0,r=1,lc=False,rc=False),dict(l=1,r=2,lc=False,rc=False),dict(l=1,r=1,lc=True,rc=True)],[dict(l=0,r=0,lc=False,rc=True)]]
for i in range(220):
 v=[]
 for j in range(rng.randrange(33)):
  l,r=sorted([rng.randrange(-100,101),rng.randrange(-100,101)])
  v.append(dict(l=l,r=r,lc=bool(rng.randrange(2)),rc=bool(rng.randrange(2))))
 cases.append(v)
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(M.union)))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for v,r in zip(cases,o):
 # Each atomic integer point and open interval (midpoint half-integer): reconstruct consecutive covered runs.
 included=lambda x,t: (x>t['l']or x==t['l']and t['lc'])and(x<t['r']or x==t['r']and t['rc'])
 covered={i for i in range(-200,201)if any(included(i/2,t)for t in v)}
 groups=[]
 for i in sorted(covered):
  if groups and groups[-1][-1]+1==i:groups[-1].append(i)
  else:groups.append([i])
 components=[dict(l=g[0]//2,r=(g[-1]+1)//2,lc=g[0]%2==0,rc=g[-1]%2==0)for g in groups]
 # Open unit-interval atoms exactly unit of union length.
 length=sum(i%2 for i in covered)
 endpoints=sorted({x for t in v if t['l']<t['r']for x in [t['l'],t['r']]})
 seg=[dict(l=l,r=h,count=sum(t['l']<(l+h)/2<t['r']for t in v))for l,h in zip(endpoints,endpoints[1:])]
 integers=[i//2 for i in sorted(covered)if i%2==0]
 assert r==dict(components=components,length=length,segments=seg,integers=integers),(v,r,components)
print(len(cases),'interval sets via independent atomic point/open-span membership reconstruction; exact components, length, multiplicities, integer samples')
