import json,random,subprocess
rng=random.Random(62)
P=[]
for i in range(100):
 P.append([dict(op=rng.choice(['ADD','SUB']),dst=rng.randrange(8),a=rng.randrange(8),b=rng.randrange(8)) for _ in range(1+rng.randrange(24))])
js="""const M=require('./model.js');const p=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(p.map(q=>[M.simulate(q,false),M.simulate(q,true)])))"""
res=json.loads(subprocess.run(['node','-e',js],input=json.dumps(P),text=True,check=True,capture_output=True).stdout)
def i32(x):return (x+2**31)%2**32-2**31
for prog,models in zip(P,res):
 for forward,m in zip((False,True),models):
  # Explicit independent earliest legal schedule constraints from all prior producers.
  R=list(range(8));schedules=[]
  for i,q in enumerate(prog):
   f=1 if i==0 else schedules[-1][1]
   d=f+1
   e=d
   for regid in (q['a'],q['b']):
    prod=next((j for j in range(i-1,-1,-1) if prog[j]['dst']==regid),None)
    if prod is not None:e=max(e,schedules[prod][2 if forward else 4])
   x=R[q['a']];y=R[q['b']];v=i32(x+y if q['op']=='ADD' else x-y);R[q['dst']]=v
   schedules.append((f,e,e+1,e+2,e+3,v,x,y))
   row=m['schedule'][i]
   assert [row[k] for k in ('IF','IDend','EX','MEM','WB','value')]==list(schedules[-1][:6]);assert [z['value']for z in row['operands']]==[x,y]
  assert R==m['regs'] and m['cycles']==schedules[-1][4]
  assert m['stalls']==sum(e-f-1 for f,e,*_ in schedules)
  R=list(range(8))
  for t in m['trace']:
   c=t['cycle'];expected={k:[]for k in ('IF','ID','EX','MEM','WB')}
   for i,(f,e,ex,me,wb,v,*_) in enumerate(schedules):
    if c==f:expected['IF'].append(i+1)
    if f+1<=c<=e:expected['ID'].append(i+1)
    for k,j in [('EX',ex),('MEM',me),('WB',wb)]:
     if c==j:expected[k].append(i+1)
    if c==wb:R[prog[i]['dst']]=v
   assert expected==t['stages'] and R==t['regs']
print('100 random instruction sequences x two modes matched sequential integer results, youngest RAW predecessor, every schedule/operand/trace register state')
