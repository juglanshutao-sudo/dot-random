import json,subprocess,collections
rows=json.load(open('evidence/experiment.json'));assert len(rows)==192
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([a,b])=>M.compare(a,b))))"
# return pair lists only, avoid duplication in review output logs
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps([[r['a'],r['b']] for r in rows]).encode()))
total=0
for r,m in zip(rows,out):
 s=r['seed'];n=r['n'];kind=r['kind'];a=[];b=[]
 def rng():
  global s
  s=(1664525*s+1013904223)%2**32;return s/2**32
 for i in range(n):
  x,y=rng(),rng();a.append(i if kind=='unique' else 0 if kind=='skew' and x<.8 else int(x*32));b.append(n-1-i if kind=='unique' else 100+int(y*32) if kind=='disjoint' else 0 if kind=='skew' and y<.8 else int(y*32))
 assert a==r['a'] and b==r['b']
 pairs=[(i,j) for i,x in enumerate(a) for j,y in enumerate(b) if x==y]
 assert r['count']==len(pairs)
 assert pairs==list(map(tuple,m['hash']['pairs'])) and sorted(map(tuple,m['merge']['pairs']))==pairs
 assert r['hash']==dict(lookups=2*n,inserts=len(set(b)),retainedRefs=n,bucketCount=len(set(b)))
 def merge(a):
  if len(a)<2:return a,0
  l,c=merge(a[:len(a)//2]);rr,d=merge(a[len(a)//2:]);o=[];checks=c+d
  while l and rr:
   checks+=1;o.append(l.pop(0) if l[0]<=rr[0] else rr.pop(0))
  return o+l+rr,checks
 l,c1=merge(a);rr,c2=merge(b);scan=0;i=j=0
 while i<n and j<n:
  scan+=1
  if l[i]<rr[j]:i+=1
  elif l[i]>rr[j]:j+=1
  else:
   x=l[i];p=i+1;q=j+1
   while p<n and l[p]==x:p+=1
   while q<n and rr[q]==x:q+=1
   scan+=(p-i-1)+(p<n)+(q-j-1)+(q<n)
   i,j=p,q
 assert r['merge']==dict(sortComparisons=c1+c2,scanComparisons=scan,retainedRefs=2*n)
 total+=len(pairs)
print('PASS 192 full generated join inputs,',total,'exact duplicate-aware brute-force result pairs and independent sort/scan/hash counts')
