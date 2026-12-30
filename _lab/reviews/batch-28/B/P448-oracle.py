import random,itertools,subprocess,json
rng=random.Random(448)
cases=[(p,[rng.randrange(p) for i in range(rng.randint(0,9))]) for p in [2,3] for _ in range(70)]
cases += [(p,[rng.randrange(p) for i in range(rng.randint(0,40))]) for p in [2,3,5,7,11,17,101] for _ in range(12)]
cases += [(2,[0]*63+[1]),(101,[0]*64),(101,[100]*64),(5,[0,1,1,2,3,0,3,3]),(2,[]),(101,[100])]
def possible(s,p,k):
 # consistency via forward elimination, independent of author BM and RREF.
 a=[[s[i-j] for j in range(1,k+1)]+[s[i]] for i in range(k,len(s))]
 row=0
 for c in range(k):
  q=next((i for i in range(row,len(a)) if a[i][c]%p),None)
  if q is None:continue
  a[q],a[row]=a[row],a[q]
  inv=pow(a[row][c],-1,p)
  for i in range(row+1,len(a)):
   f=a[i][c]*inv%p
   if f:a[i]=[(x-f*y)%p for x,y in zip(a[i],a[row])]
  row+=1
 return not any(not any(v%p for v in r[:-1]) and r[-1]%p for r in a)
def minimal(s,p):
 return next(k for k in range(len(s)+1) if possible(s,p,k))
def check(s,p,L,C):
 assert len(C)==L+1 and C[0]==1 and all(0<=x<p for x in C)
 assert all((s[i]+sum(C[j]*s[i-j] for j in range(1,L+1)))%p==0 for i in range(L,len(s)))
code="""const m=require('./model.js');const cs=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cs.map(([p,s])=>{let r=m.bm(s,p);return {r,extended:m.extend(s,p,r,16),oracle:m.oracle(s,p)}})))"""
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cases).encode()))
trace_count=0;brute_count=0
for (p,s),z in zip(cases,out):
 r=z['r'];L=r['L'];C=r['C'];check(s,p,L,C)
 assert L==minimal(s,p)==z['oracle']
 assert r['coeff']==[-x%p for x in C[1:]]
 if p<=3 and len(s)<=9:
  def brute(k):return any(all((s[i]-sum(c[j-1]*s[i-j] for j in range(1,k+1)))%p==0 for i in range(k,len(s))) for c in itertools.product(range(p),repeat=k))
  assert L==next(k for k in range(len(s)+1) if brute(k));brute_count+=1
 assert z['extended'][:len(s)]==s and len(z['extended'])==len(s)+16;check(z['extended'],p,L,C)
 assert len(r['trace'])==len(s)
 for i,t in enumerate(r['trace']):
  prefix=s[:i+1];assert t['n']==i and t['value']==s[i]
  check(prefix,p,t['L'],t['C'])
  assert t['L']==minimal(prefix,p)
  trace_count+=1
print('PASS',len(cases),'field sequences: independent modular elimination minimum length,',brute_count,'brute recurrence coefficient searches,',trace_count,'prefix traces, and 16-term extension checks')
