from pathlib import Path
import json,heapq,bisect,random,subprocess
rows=json.loads(Path('evidence/experiment.json').read_text())
assert len(rows)==120
def independent(ops):
 # Python heapq gives independent true priority output; bisect finds linear sorted insertion.
 q=[];out=[];id=0
 for x in ops:
  if x['op']=='push':heapq.heappush(q,(x['p'],id));id+=1
  elif q:
   p,i=heapq.heappop(q);out.append(dict(id=i,p=p))
 return out
def instrumentation(ops,kind):
 # Independent tuple-key implementation counts explicitly specified comparison/write actions.
 H=[];out=[];cc=ww=idx=0
 def cmp(a,b):
  nonlocal cc;cc+=1;return (a>b)-(a<b)
 for x in ops:
  if x['op']=='push':
   k=(x['p'],idx);idx+=1
   if kind=='heap':
    H.append(k);ww+=1;j=len(H)-1
    while j>0:
     parent=(j-1)//2
     if cmp(H[j],H[parent])>=0:break
     H[j],H[parent]=H[parent],H[j];ww+=2;j=parent
   else:
    # descend order, conventional binary lower bound count; actual shift writes = suffix length +1
    left=0;right=len(H)
    while left<right:
     mid=(left+right)//2
     if cmp(H[mid],k)>0:left=mid+1
     else:right=mid
    pos=len(H)-bisect.bisect_left(list(reversed(H)),k)
    assert pos==left
    ww+=len(H)-pos+1;H.insert(pos,k)
  elif H:
   if kind=='array':p,i=H.pop()
   else:
    p,i=H[0];k=H.pop()
    if H:
     H[0]=k;ww+=1;j=0
     while j*2+1<len(H):
      child=j*2+1
      if child+1<len(H)and cmp(H[child+1],H[child])<0:child+=1
      if cmp(H[child],H[j])>=0:break
      H[child],H[j]=H[j],H[child];ww+=2;j=child
   out.append(dict(id=i,p=p))
 return dict(compares=cc,moves=ww,output=out)
for row in rows:
 ops=row['ops'];out=independent(ops)
 for k in ['heap','array']:
  assert row[k]['output']==out
  assert row[k]==instrumentation(ops,k)
rng=random.Random(16);cases=[[],[{'op':'pop'}],[{'op':'push','p':-1},{'op':'push','p':-1},{'op':'pop'},{'op':'pop'},{'op':'pop'}]]
for i in range(80):cases.append([{'op':'pop'}if rng.random()<.4 else {'op':'push','p':rng.randrange(-5,6)}for _ in range(rng.randrange(1,100))])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(ops=>['heap','array'].map(k=>{let {output,compares,moves}=M.run(ops,k);return{output,compares,moves}}))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for ops,r in zip(cases,o):
 for k,z in zip(['heap','array'],r):assert z==instrumentation(ops,k)and z['output']==independent(ops)
print(len(rows),'experiments plus',len(cases),'empty/pop/tie/negative random cases checked Python heapq output, independent write/compare counters')
