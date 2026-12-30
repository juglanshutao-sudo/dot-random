from pathlib import Path
import sys,json,math,bisect,collections
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==160
assert len({(r['n'],r['seed'],r['type']) for r in rows})==160
def replay(a,x,inter):
 l=0;h=len(a)-1;trace=[];fallback=False;k=0;limit=2*math.ceil(math.log2(max(2,len(a))))
 def read(i,kind):
  trace.append(dict(i=i,value=a[i],kind=kind,l=l,h=h));return a[i]
 while l<=h:
  if inter and k==limit:fallback=True
  if inter and not fallback:
   k+=1;lo=read(l,'left')
   if l==h:return dict(index=l if lo==x else -1,probes=len(trace),trace=trace,fallback=fallback)
   hi=read(h,'right')
   if not lo<=x<=hi:return dict(index=-1,probes=len(trace),trace=trace,fallback=fallback)
   if lo==hi:return dict(index=l,probes=len(trace),trace=trace,fallback=fallback)
   f=l+math.floor((x-lo)/(hi-lo)*(h-l));m=max(l,min(h,f));kind='estimate'
  else:m=(l+h)//2;kind='binary'
  v=read(m,kind)
  if v==x:return dict(index=m,probes=len(trace),trace=trace,fallback=fallback)
  if v<x:l=m+1
  else:h=m-1
 return dict(index=-1,probes=len(trace),trace=trace,fallback=fallback)
totals=collections.defaultdict(lambda:[0,0,0,0]);count=0
for r in rows:
 a=r['a'];assert sorted(a)==a and len(a)==r['n'] and len(r['queries'])==6
 for q in r['queries']:
  x=q['x'];i=bisect.bisect_left(a,x);found=i<len(a) and a[i]==x
  for mode in ['binary','interpolation']:
   z=q[mode];assert (z['index']>=0)==found and (not found or a[z['index']]==x)
   assert z==replay(a,x,mode=='interpolation'),(r['seed'],r['type'],r['n'],x,mode)
  t=totals[r['type']];t[0]+=1;t[1]+=q['binary']['probes'];t[2]+=q['interpolation']['probes'];t[3]+=q['interpolation']['fallback'];count+=1
assert count==960
print('960 queries and both traces verified, includes duplicate values, out-of-range; counts per type: ',dict(totals))
