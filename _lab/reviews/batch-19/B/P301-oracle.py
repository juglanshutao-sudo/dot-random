import gzip,json,hashlib,math,bisect
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read());assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment.sha256').read().split()[0]
rows=json.loads(raw);assert len(rows)==240
maxdiff=0
for r in rows:
 n,ty,b,seed=[r[k] for k in ['n','type','b','seed']];s=seed;x=[]
 def rand():
  global s
  s=(1664525*s+1013904223)%2**32;return s/2**32
 for i in range(n):
  u=rand()
  if ty=='uniform':v=u
  elif ty=='multi':v=(.15 if rand()<.5 else .85)+(u-.5)*.08
  elif ty=='skew':v=u**8
  else:v=max(0,min(1,(i%5)*.25+(u-.5)*.0002))
  x.append(v)
 assert all(abs(a-d)<1e-15 for a,d in zip(x,r['x']))
 x=r['x'];sortedx=sorted(x)
 edge=[j/b for j in range(b+1)]
 # bin membership exact double multiply as implementation, independent rank bin by sorted order
 counts=[0]*b;bins=sorted(min(b-1,math.floor(v*b)) for v in x)
 for j in bins:counts[j]+=1
 assert counts==r['counts']
 for z in r['rows']:
  q=z['q'];idx=math.ceil(q*n)-1;j=bins[idx];exact=sortedx[idx];estimate=(j+.5)/b
  lo=bisect.bisect_left(sortedx,estimate);hi=bisect.bisect_right(sortedx,estimate)
  assert z==dict(q=q,bin=j,estimate=estimate,exact=exact,abs=abs(estimate-exact),rankError=max(0,lo/n-q,q-hi/n),lowerRank=lo,upperRank=hi)
  assert abs(estimate-exact)<=.5/b+1e-15
 assert r['exactSlots']==n and r['histogramSlots']==b
print('PASS 240 generated raw histograms, all720 query results, independent rank bin and bisect tie-aware rank error; midpoint bound')
