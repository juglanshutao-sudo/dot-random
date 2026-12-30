import sys,json,subprocess,itertools,random
from pathlib import Path
from functools import reduce
from operator import and_,or_
p=Path(sys.argv[1]);lines=[z for k in range(4)for z in [[4*k+j for j in range(4)],[k+4*j for j in range(4)]]]+[[0,5,10,15],[3,6,9,12]]
def win(b):
 out=[]
 for line in lines:
  q=[b[i]for i in line]
  if min(q)<0:continue
  a=reduce(and_,q);o=reduce(or_,q)
  attrs=[dict(bit=i,value=int(bool(a&(1<<i))))for i in range(4)if (a&(1<<i))or not(o&(1<<i))]
  if attrs:out.append(dict(line=line,attrs=attrs))
 return out
boards=[]
for p4 in itertools.combinations(range(16),4):
 b=[-1]*16;b[:4]=p4;boards.append(b)
rng=random.Random(132)
for i in range(1000):
 b=list(range(16));rng.shuffle(b)
 for j in rng.sample(range(16),rng.randrange(16)):b[j]=-1
 boards.append(b)
(p/'a-inputs.json').write_text(json.dumps(boards))
actual=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(require('./a-inputs.json').map(b=>M.win(b))));"],cwd=p))
for b,a in zip(boards,actual):assert a==win(b)
# find a complete no-win board and generate draw placement; three win directions by four same bits.
for _ in range(100000):
 b=list(range(16));rng.shuffle(b)
 if not win(b):break
else:raise AssertionError('no draw')
paths=[[[v,i]for i,v in enumerate([0,2,4,6])],[[v,i*4]for i,v in enumerate([1,3,5,7])],[[v,i*5]for i,v in enumerate([0,1,2,3])],[[v,i]for i,v in enumerate(b)]]
test=[]
for path in paths:
 state=dict(b=[-1]*16,chooser=1,pending=-1,winner=0,draw=False,lines=[])
 for v,i in path:
  q={**state,'pending':v};board=state['b'].copy();board[i]=v;L=win(board);player=3-state['chooser'];final={**state,'b':board,'pending':-1,'chooser':player,'winner':player if L else 0,'draw':not L and -1 not in board,'lines':L}
  test.append(dict(before=state,v=v,i=i,selected=q,after=final));state=final
(p/'a-transitions.json').write_text(json.dumps(test));(p/'a-paths.json').write_text(json.dumps(paths))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(require('./a-transitions.json').map(z=>{let a=M.choose(z.before,z.v);return [a,M.place(a,z.i)]})))"],cwd=p))
for z,a in zip(test,out):assert a==[z['selected'],z['after']]
print(len(boards),'attribute boards and',len(test),'choose/place transition cases, independent bit-and/or and actual draw/win paths PASS')
