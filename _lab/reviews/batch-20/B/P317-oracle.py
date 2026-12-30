import gzip,json,hashlib
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read());assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment.sha256').read().split()[0]
rows=json.loads(raw);assert len(rows)==192
mask=2**32-1
def gen(s):
 while True:
  s=(s+0x9e3779b9)&mask;x=s
  x=((x^(x>>16))*0x21f0aaad)&mask
  x=((x^(x>>15))*0x735a2d97)&mask
  yield x^(x>>15)
def draw(g,n):
 while True:
  x=next(g)
  if x<(2**32//n)*n:return x%n
steps=0
for r in rows:
 n,ty,seed,k0=[r[k] for k in ['n','type','seed','k']]
 g=gen(seed);x=[draw(g,5 if ty=='duplicate' else 100000) for _ in range(n)]
 if ty in ['sorted','reverse']:x.sort(reverse=ty=='reverse')
 assert x==r['x']
 for result in r['results']:
  a=x.copy();k=k0;g=gen(seed);cost=0;trace=[]
  for t in result['trace']:
   p=result['p'];pc=0
   if p=='first':pivot=a[0]
   elif p=='random':pivot=a[draw(g,len(a))]
   else:pivot=sorted([a[0],a[len(a)//2],a[-1]])[1];pc=3
   L=[v for v in a if v<pivot];E=[v for v in a if v==pivot];G=[v for v in a if v>pivot]
   assert t==dict(n=len(a),k=k,pivot=pivot,pivotComparisons=pc,less=len(L),equal=len(E),greater=len(G))
   cost+=len(a)+pc;steps+=1
   if k<len(L):a=L
   elif k<len(L)+len(E):break
   else:k-=len(L)+len(E);a=G
  assert result['value']==pivot==sorted(x)[k0] and result['comparisons']==cost
print('PASS all192 inputs 576 strategy traces',steps,'partition states independent PRNG/order-statistic/multiset counts')
