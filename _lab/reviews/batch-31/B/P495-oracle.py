import random,json,subprocess,itertools
rng=random.Random(495)
cs=[[[rng.randint(-9,9)for j in range(C)]for i in range(R)]for R,C in ( (rng.randint(1,8),rng.randint(1,8)) for _ in range(120))]
cs += [[[0]*20 for i in range(20)],[[10000]*20 for i in range(20)],[[-10000]*20 for i in range(20)],[[rng.randint(-10000,10000)for j in range(20)]for i in range(20)],[[0,-1],[0,-1],[1,-1]],[[1,-1,1,-1]],[[1],[-1],[1],[-1]]]
bad=[[],[[]],[[1,2],[3]],[[10001]],[[0.5]]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.solve(a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs+bad).encode()))
fmt=lambda x:{'sum':x[0],'top':x[1],'left':x[2],'bottom':x[3],'right':x[4]}
def best(L):return min(L,key=lambda t:(-t[0],*t[1:]))
for M,r in zip(cs,out):
 R,C=len(M),len(M[0]);assert r['R']==R and r['C']==C and r['transpose']==(R>C)
 # independent row-slice direct sums and vertical accumulation for every rectangle.
 choices=[]
 for l in range(C):
  for rr in range(l,C):
   col=[sum(row[l:rr+1])for row in M]
   for t in range(R):
    for b in range(t,R):choices.append((sum(col[t:b+1]),t,l,b,rr))
 ans=fmt(best(choices));assert r['best']==r['oracle']==ans and r['rectangles']==len(choices)
 N,K=(C,R)if R>C else (R,C);tr=iter(r['trace']);sofar=None
 for a in range(N):
  for b in range(a,N):
   if R>C:S=[sum(M[j][a:b+1])for j in range(K)]
   else:S=[sum(M[i][j]for i in range(a,b+1))for j in range(K)]
   options=[]
   for l in range(K):
    for rr in range(l,K):options.append((sum(S[l:rr+1]),l,a,rr,b)if R>C else (sum(S[l:rr+1]),a,l,b,rr))
   local=best(options);sofar=best([local,sofar])if sofar is not None else local
   z=next(tr);assert z==dict(a=a,b=b,sums=S,local=fmt(local),best=fmt(sofar))
 assert next(tr,None)is None
for r in out[len(cs):]:assert 'error' in r,r
print('PASS',len(cs),'independent all-rectangle row-slice sums and all local/cumulative compressed interval choices, lex tie and nonempty, 20x20 positive/negative/zero/random, 5 invalid cases')
