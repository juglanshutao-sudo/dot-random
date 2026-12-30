import random,json,subprocess,collections
rng=random.Random(511);alphabet=['A','B','C','汉','🌿','é','\u0301',' ','\t','\n']
cases=[[''.join(rng.choices(alphabet,k=rng.randrange(0,65))),''.join(rng.choices(alphabet,k=rng.randrange(0,12)))]for _ in range(180)]
cases += [['',''],['','a'],['ABBAAB','AB'],['🌿x🌿','🌿🌿'],['x'*1024,'x'*128],['a'*1024,'z'],['汉'*512+'😀'*512,'😀汉'],['A'*1024,''],['e\u0301é','é']]
bad=[['x'*1025,'a'],['a','x'*129],[None,'a']]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.solve(...a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cases+bad).encode()))
def fmt(l,r,s):return dict(l=l,r=r,length=r-l,text=s[l:r])
for (s,t),r in zip(cases,out):
 need=collections.Counter(t);assert dict(r['need'])==dict(need);assert r['a']==list(s)and r['b']==list(t)
 # Independently locate earliest covering endpoint for every left boundary via occurrence index lists.
 occurrences={c:[i for i,x in enumerate(s)if x==c]for c in need}
 import bisect
 opts=[];checks=0
 if t:
  for l in range(len(s)):
   end=l-1
   for c,n in need.items():
    pos=bisect.bisect_left(occurrences[c],l)+n-1
    if pos>=len(occurrences[c]):end=None;break
    end=max(end,occurrences[c][pos])
   if end is None:checks+=len(s)-l
   else:checks+=end-l+1;opts.append((end-l+1,l,end+1))
  ans=fmt(min(opts)[1],min(opts)[2],s)if opts else None
 else:ans=fmt(0,0,s)
 assert r['best']==r['oracle']==ans and r['checks']==checks
 best=None if t else fmt(0,0,s)
 for z in r['trace']:
  l,rr=z['l'],z['r'];have=collections.Counter(s[l:rr]);missing=sum(max(0,n-have[c])for c,n in need.items())
  assert 0<=l<=rr<=len(s)and z['missing']==missing
  if z['action']=='覆盖候选':
   assert not missing and z['c']is None
   if best is None or rr-l<best['length']:best=fmt(l,rr,s)
  elif z['action']=='加入':assert z['c']==s[rr-1]
  elif z['action']=='移出':assert z['c']==s[l-1]
  else:raise AssertionError(z)
  assert z['best']==({k:v for k,v in best.items()if k!='text'}if best is not None else None)
 assert best==ans
for r in out[len(cases):]:assert 'error'in r
print('PASS',len(cases),'independent occurrence-index shortest-cover search, exact tie/empty/no-match/codepoint bounds, all recorded sliding-window multiset deficits/candidate snapshots, 3 invalid cases')
