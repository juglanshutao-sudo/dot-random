import random,itertools,sys,json,subprocess,hashlib
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
cases=[]
for n in range(1,11):
 for ops in itertools.product((1,-1),repeat=n):
  s=0;valid=True
  for op in ops:
   s+=op
   if s<0:valid=False;break
  if valid:cases.append(list(ops))
rng=random.Random(717)
for i in range(25):
 ops=[];s=0
 for j in range(rng.randint(50,400)):
  op=1 if not s or rng.random()<.55 else -1;ops.append(op);s+=op
 cases.append(ops)
cases.extend([[1]*400,[1]*200+[-1]*200,[1]*150+[-1]*149+[1]*101, [1,-1]*200])
def oracle(ops,k):
 arr=[];storage=[];counter=events=peak=0;rows=[]
 for t,o in enumerate(ops):
  moved=0
  if o==1:
   if len(arr)==len(storage):
    old=storage;capacity=(len(old)+4 if k=='chunk' else 2*len(old) if k=='2' else (3*len(old)+1)//2) or 1
    storage=[None]*capacity
    for i,v in enumerate(arr):storage[i]=v;moved+=1
    counter+=moved;events+=1
   arr.append(t);storage[len(arr)-1]=t
  else:storage[len(arr)-1]=None;arr.pop()
  assert storage[:len(arr)]==arr
  slack=len(storage)-len(arr);peak=max(slack,peak)
  rows.append(dict(size=len(arr),capacity=len(storage),moved=moved,total=counter,slack=slack))
 return dict(rows=rows,size=len(arr),capacity=len(storage),total=counter,peak=peak,events=events)
for start in range(0,len(cases),64):
 cs=cases[start:start+64]
 code="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(a=>['2','1.5','chunk'].map(k=>m.simulate(a,k)))))"
 result=json.loads(subprocess.check_output(['node','-e',code,str((p/'model.js').resolve()),json.dumps(cs)]))
 for ops,a in zip(cs,result):
  for k,d in zip(('2','1.5','chunk'),a):assert d==oracle(ops,k),(ops,k,d)
print(len(cases)*3,'independent actual storage simulation runs incl all valid length<=10; exact ledger')
