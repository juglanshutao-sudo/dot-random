from pathlib import Path
import json,gzip,hashlib
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==162
total=0
for r in R:
 s=r['seed'];n=r['n'];w=r['w'];m=r['m'];x=[];v=0
 def rand(k):
  global s
  s=(1664525*s+1013904223)%2**32;return s*k//2**32
 motif=[rand(16) for i in range(13)]
 for i in range(n):
  if m=='uniform':v=rand(256)
  elif m=='runs':
   if i==0 or rand(10)==0:v=rand(16)
  else:v=rand(16) if (rand(100)<8) else motif[i%13]
  x.append(v)
 assert x==r['x']
 for mode in ['greedy','lazy']:
  count=0
  def longest(i):
   global count
   best=0;dist=0
   end=min(n-i,255)
   for d in range(1,min(w,i)+1):
    # independently find prefix via first mismatch against repeated source bytes
    length=next((j for j,(a,b) in enumerate(zip(x[i:i+end],x[i-d:i-d+end])) if a!=b),end)
    count+=length+(length<end)
    if length>best:best=length;dist=d
   return best,dist
  y=[0,0,n>>8,n&255];tokens=[];i=0
  while i<n:
   l,d=longest(i);lazy=mode=='lazy' and l>=3 and i+1<n and longest(i+1)[0]>l
   if l<3 or lazy:y.extend([0,x[i]]);tokens.append({'i':i,'type':0,'v':x[i],'lazy':lazy});i+=1
   else:y.extend([1,d,l]);tokens.append({'i':i,'type':1,'d':d,'len':l});i+=l
  z=r[mode];assert y==z['bytes'] and tokens==z['tokens'] and count==z['scans']
  out=[];i=4
  while i<len(y):
   tag=y[i];i+=1
   if tag==0:out.append(y[i]);i+=1
   else:
    d,l=y[i:i+2];i+=2
    out.extend((out[-d:]*((l+d-1)//d))[:l])
  assert out==x
  total+=len(tokens)
print('PASS all 162 regenerated streams ×2 greedy/lazy exact independent longest-prefix tokens/comparison counts, overlapping decode, total tokens',total)
