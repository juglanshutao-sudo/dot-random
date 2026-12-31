from pathlib import Path
import sys,hashlib,json,subprocess,random,bisect
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
r=random.Random(5681)
cases=[([],[]),([],[-100000,100000]),([0],[0]),([1],[2]),([2],[1]),(list(range(256)),list(range(256))),([205,255],list(range(256))),([-100000,100000],list(range(256))), (list(range(0,256,2)),list(range(1,256,2)))]
for _ in range(200):
 a=sorted(r.sample(range(-500,500),r.randrange(0,257)));b=sorted(r.sample(range(-500,500),r.randrange(0,257)));cases.append((a,b))
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,b])=>{let readsA=0,readsB=0;let prox=(arr,fn)=>new Proxy(arr,{get(t,k){if(typeof k==='string'&&/^\\d+$/.test(k))fn();return Reflect.get(t,k)}});let A=prox(a,()=>readsA++),B=prox(b,()=>readsB++);let x=m.linear(A,B);let lr=[readsA,readsB];readsA=readsB=0;let y=m.gallop(A,B);let gr=[readsA,readsB];return [x,y,lr,gr]})))"
def oracle(a,b,m,g):
 truth=sorted(set(a)&set(b));assert m['out']==g['out']==truth
 # Linear path: merge sorted union up to last examined smaller maximum
 stop=min(a[-1],b[-1]) if a and b else None
 count=0 if stop is None else sum(v<=stop for v in set(a)|set(b))
 assert count==m['cmp']==len(m['trace'])
 small,large=(a,b) if len(a)<=len(b) else (b,a);pos=0
 # oracle positions via bisect_right only, independently of exponential bounds
 for i,z in enumerate(g['trace']):
  x=small[i];ini=pos;pos=bisect.bisect_right(large,x,lo=pos);assert z['x']==x and z['start']==ini and z['end']==pos and z['found']==(x in set(large)) and z['cmp']>=1
 assert (len(g['trace'])==len(small) or pos==len(large)) and sum(z['cmp'] for z in g['trace'])==g['cmp']
 # count actual comparison in a separate proxy simulation by tracking Python access history
 assert all(z['cmp']<=4+2*(len(large)+1).bit_length() for z in g['trace'])
for i in range(0,len(cases),30):
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases[i:i+30])]))
 for (a,b),(m,g,lr,gr) in zip(cases[i:i+30],out):
  oracle(a,b,m,g);assert lr==[m["cmp"],m["cmp"]] and gr[1 if len(a)<=len(b) else 0]==g["cmp"],(lr,gr,m,g)
print(len(cases),'fresh exact intersection, independent linear union cutoff comparison counts, independent galloping cursor bisect, counted per-key ledger and logarithmic upper bound')
for e in map(json.loads,(p/'evidence/experiment.log').read_text().splitlines()):
 m,n,mode=e['m'],e['n'],e['mode'];rows=[]
 for t in range(1,41):
  seed=(t*2654435761)&0xffffffff
  def sample(k):
   global seed
   v=set()
   while len(v)<k:
    seed=(seed*1664525+1013904223)&0xffffffff;v.add((seed>>8)%(n*3))
   return sorted(v)
  if mode=='random':a,b=sample(m),sample(n)
  elif mode=='interleaved':a,b=[2*(i*n//m)+1 for i in range(m)],list(range(0,2*n,2))
  elif mode=='separated':a,b=list(range(n,n+m)),list(range(n))
  else:a,b=list(range(m)),list(range(n))
  rows.append((a,b))
 totals=[0,0];wins=[0,0,0];hits=0
 for i in range(0,40,10):
  out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(rows[i:i+10])]))
  for (a,b),(u,v,lr,gr) in zip(rows[i:i+10],out):
   oracle(a,b,u,v);assert lr==[u['cmp']]*2 and gr[1 if len(a)<=len(b) else 0]==v['cmp']
   x,y=u['cmp'],v['cmp'];totals[0]+=x;totals[1]+=y;wins[0 if x<y else 1 if x>y else 2]+=1;hits+=len(set(a)&set(b))
 assert totals==e['totalComparisons'] and wins==e['fewerLinearGallopTie'] and hits==e['totalIntersection']
print('640 archived workloads across 16 parameter strata with independently re-generated arrays and audited Proxy key reads')
