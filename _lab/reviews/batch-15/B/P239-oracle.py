import json,random,subprocess,functools
rng=random.Random(239);cases=[]
for _ in range(140):
 grammar=[['S',rng.choice(['a','b','AB','SS','AS','BS'])]]
 for lhs in 'SAB':
  for rhs in ['a','b']+[a+b for a in 'SAB' for b in 'SAB']:
   if rng.random()<.25:grammar.append([lhs,rhs])
 word=''.join(rng.choice('ab') for i in range(rng.randrange(0,13)))
 cases.append([grammar,word])
cases.extend([[ [['S','SS'],['S','a']], 'a'*24 ],[[['S','AB'],['A','a'],['B','b']],'ab']])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (g,w),r in zip(cases,out):
 @functools.lru_cache(None)
 def derives(a,i,j):
  if j-i==1:return [a,w[i]] in g
  return any(derives(b[0],i,k) and derives(b[1],k,j) for aa,b in g if aa==a and len(b)==2 for k in range(i+1,j))
 n=len(w);chart=[[[] if i>j else [a for a in sorted(set(x[0] for x in g)) if derives(a,i,j+1)] for j in range(n)] for i in range(n)]
 assert r['chart']==chart and r['accepted']==(bool(w) and derives('S',0,n))
print('PASS 142 strict binary/terminal grammars independent top-down memoized derivability every chart cell and empty/max length')
