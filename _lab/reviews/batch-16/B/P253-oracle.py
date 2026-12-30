import gzip,json,hashlib,bisect,collections
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read());assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment.sha256').read().split()[0]
rows=json.loads(raw);assert len(rows)==144
MASK=2**32-1
def gen(s):
 while True:
  s=(s+0x9e3779b9)&MASK;x=s
  x=((x^(x>>16))*0x21f0aaad)&MASK
  x=((x^(x>>15))*0x735a2d97)&MASK
  yield x^(x>>15)
def draw(g,n):
 while True:
  x=next(g)
  if x<(2**32//n)*n:return x%n
for r in rows:
 w,n,ty,k,seed=[r[x] for x in ('w','n','type','k','seed')]
 assert w==[1 if ty=='uniform' else int(i%3!=0) if ty=='zeros' else (10000 if i==0 else 1) if ty=='skew' else i+1 for i in range(n)]
 total=sum(w);table=r['table'];assert table['total']==total
 cdf=[];s=0
 for x in w:s+=x;cdf.append(s)
 assert cdf==table['cdf']
 mass=[0]*n
 for i,(cut,alias) in enumerate(zip(table['cut'],table['alias'])):
  assert 0<=cut<=total and 0<=alias<n
  mass[i]+=cut;mass[alias]+=total-cut
 assert mass==[n*x for x in w]
 assert r['prob']==[x/total for x in w]
 ar=gen(seed);cr=gen(seed^0xe37d19a3);a=[];b=[];ops=0
 for _ in range(k):
  j=draw(ar,n);v=draw(ar,total);a.append(j if v<table['cut'][j] else table['alias'][j])
  x=draw(cr,total);idx=bisect.bisect_right(cdf,x);b.append(idx)
  # count binary search comparisons by simulating interval sizes separately
  l,h=0,n-1
  while l<h:
   m=(l+h)//2;ops+=1
   if idx<=m:h=m
   else:l=m+1
 for key,inds,c,rands in [('alias',a,k,2*k),('cdf',b,ops,k)]:
  e=r[key];cnt=collections.Counter(inds)
  assert e['samples']==inds and e['counts']==[cnt[i] for i in range(n)]
  assert e['comparisons']==c and e['randomInts']==rands and all(w[i]>0 for i in inds)
print('PASS 144 tables exact integer probability mass, 288000 samples independent PRNG + bisect, all counts and operations')
