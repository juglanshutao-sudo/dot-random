from pathlib import Path
import sys,json,gzip,hashlib,subprocess
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip()
rows=json.loads(raw);assert len(rows)==162
def generate(n,s,mode):
 def rand():
  nonlocal s
  s=(s*1664525+1013904223)%2**32
  return s
 motif=[rand()>>28 for _ in range(13)]
 a=[];v=0
 for i in range(n):
  if mode=='uniform':v=rand()>>24
  elif mode=='runs':
   if i==0 or rand()/2**32<.1:v=rand()>>28
  else:v=(rand()>>28) if rand()/2**32<.08 else motif[i%13]
  a.append(v)
 return bytes(a)
def encode(x,w,mode):
 n=len(x);i=0;tokens=[];buf=bytearray([0,0,n>>8,n&255]);scans=0
 def match(i):
  nonlocal scans
  k=min(255,n-i);scores=[]
  for d in range(1,min(w,i)+1):
   # longest common prefix against shifted slice; overlap allowed.
   a=x[i:i+k];b=x[i-d:i-d+k]
   j=next((j for j,(u,v) in enumerate(zip(a,b)) if u!=v),k)
   scans+=j+(j<k);scores.append((j,-d))
  l,d=max(scores,default=(0,0));return l,-d
 while i<n:
  l,d=match(i);skip=mode=='lazy' and l>=3 and i+1<n and match(i+1)[0]>l
  if l<3 or skip:tokens.append(dict(i=i,type=0,v=x[i],lazy=skip));buf.extend([0,x[i]]);i+=1
  else:tokens.append(dict(i=i,type=1,d=d,len=l));buf.extend([1,d,l]);i+=l
 return dict(bytes=list(buf),tokens=tokens,scans=scans)
def decode(a,w):
 n=int.from_bytes(bytes(a[2:4]),'big');out=bytearray();i=4
 while i<len(a):
  if a[i]==0:out.append(a[i+1]);i+=2
  else:
   d,l=a[i+1:i+3];assert 1<=d<=min(w,len(out)) and l>=3
   hist=out[-d:];out.extend((hist*((l+d-1)//d))[:l]);i+=3
 assert len(out)==n
 return bytes(out)
extra=[([],1),([0]*2048,255),([1,2,3]*400,3),(list(range(256))*4,255),([5,6,5,6,5,6,6,5,6,5,6],8)]
ext=json.loads(subprocess.check_output(['node','-e','const M=require("./model");console.log(JSON.stringify('+json.dumps(extra)+'.map(([x,w])=>({x,w,greedy:M.encode(x,w,"greedy"),lazy:M.encode(x,w,"lazy")}))))'],cwd=p))
wins=loss=ties=0
for j,g in enumerate(rows+ext):
 x=bytes(g['x']);w=g['w']
 if j<len(rows):assert x==generate(g['n'],g['seed'],g['m'])
 for k in ('greedy','lazy'):
  assert encode(x,w,k)==g[k],(j,k)
  assert decode(g[k]['bytes'],w)==x
 if j<len(rows):
  delta=len(g['greedy']['bytes'])-len(g['lazy']['bytes'])
  wins+=delta>0;loss+=delta<0;ties+=delta==0
print('PASS',len(rows),'archived seeded and',len(ext),'additional including 2048 overlap, exact tokens, scans, byte encoding, independent periodic decoder; lazy win/loss/tie',wins,loss,ties)
